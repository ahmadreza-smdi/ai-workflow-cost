"""Reference checks for acceptance overlap. Run unittest discovery from the project root."""
import csv
from itertools import product
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import accepted_overlap as tool

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "examples" / "overlap"
HEADER = "result_id,attempt_id,outcome,model_cost,tool_cost,review_cost,other_cost\n"
RULE = ("Invoice routing", "Reviewer accepts the route without corrections", "USD")


def cli(*args):
    return subprocess.run([sys.executable, "-B", str(ROOT / "accepted_overlap.py"), *args],
                          capture_output=True, text=True, timeout=15)


class Ranges(unittest.TestCase):
    def test_all_pairings_through_seven_cases(self):
        for n in range(1, 8):
            observed = {}
            for pairs in product(((0, 0), (0, 1), (1, 0), (1, 1)), repeat=n):
                a, b = map(sum, zip(*pairs))
                observed.setdefault((a, b), set()).add((
                    pairs.count((1, 1)), sum(x != y for x, y in pairs)))
            for (a, b), tables in observed.items():
                r = tool.bounds(n, a, b)
                self.assertEqual(len(tables), r["feasible_tables"])
                self.assertEqual(tables, set(zip(
                    range(r["both_max"], r["both_min"] - 1, -1),
                    range(r["changed_min"], r["changed_max"] + 1, r["changed_step"]))))

    def test_invalid_counts(self):
        for args in [(0, 0, 0), (-1, 0, 0), (2, 3, 0), (2, 0, 3), (2, -1, 1),
                     (2, 1, -1), (1, True, 0), (9.0, 4, 4), (5, 1, "1")]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                tool.bounds(*args)

    def test_counts_cli_includes_no_observations(self):
        p = cli("counts", "100", "80", "80")
        self.assertEqual(p.returncode, 0, p.stderr)
        r = json.loads(p.stdout)
        self.assertNotIn("changed", r)
        self.assertEqual((r["changed_min"], r["changed_max"], r["feasible_tables"]), (0, 40, 21))

    def test_invalid_cli_emits_no_partial_json(self):
        for args in [("counts", "2", "1.5", "1"), ("counts", "2", "3", "1"),
                     ("ledgers", "missing", "unknown", "--task", "t", "--criterion", "c",
                      "--currency", "USD")]:
            p = cli(*args)
            self.assertEqual((p.returncode, p.stdout), (2, ""))
            self.assertNotIn("Traceback", p.stderr)

    def test_all_splits_csv(self):
        with (EX / "all-splits.csv").open(newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(len(rows), 21)
        for i, row in enumerate(rows):
            self.assertEqual(tuple(map(int, row.values())), (80-i, i, i, 20-i, 2*i))


class Pairings(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.left = Path(d.name) / "left.csv"
        self.right = Path(d.name) / "right.csv"

    def fixtures(self, left, right):
        self.left.write_text(HEADER + left, encoding="utf-8-sig")
        self.right.write_text(HEADER + right, encoding="utf-8")

    def test_switched_and_same(self):
        for offer, cells in [("switched", (60, 20, 20, 0, 40)), ("same", (80, 0, 0, 20, 0))]:
            r = tool.paired(EX / "current.csv", EX / (offer + ".csv"), *RULE)
            self.assertEqual(tuple(r[k] for k in ("both", "only_a", "only_b", "neither", "changed")), cells)
            for key in ["costs_a", "costs_b"]:
                self.assertEqual(r[key]["cost_per_accepted_result"], "0.625000000")
                self.assertEqual(r[key]["cost_per_accepted_result_exact_fraction"],
                                 dict(numerator_cost="50.00", denominator_results=80))

    def test_successful_report_omits_personal_inputs(self):
        p = cli("ledgers", str(EX/"current.csv"), str(EX/"switched.csv"), "--task", "FictionalName",
                "--criterion", "PrivateRule", "--currency", "USD")
        self.assertEqual((p.returncode, p.stderr), (0, ""))
        self.assertEqual(json.loads(p.stdout)["changed"], 40)
        for secret in ("FictionalName", "PrivateRule", "current.csv", "I001", "I100"):
            self.assertNotIn(secret, p.stdout)

    def test_retries_bom_spaces_and_order(self):
        self.fixtures(" y ,1,error,2,0,0,0\n x,1,rejected,2,0,0,0\nx,2, accepted ,2,0,0,0\n",
                      "x,1,rejected,0,0,0,0\ny,1,error,0,0,0,0\n")
        a = tool.paired(self.left, self.right, *RULE)
        b = tool.paired(self.right, self.left, *RULE)
        self.assertEqual((a["cases"], a["only_a"], a["only_b"], a["neither"]), (2, 1, 0, 1))
        self.assertEqual((b["only_a"], b["only_b"], b["changed"]), (0, 1, 1))
        self.assertEqual(a["costs_a"]["attempts"], 3)
        self.assertEqual(a["costs_a"]["cost_per_accepted_result"], "6.000000000")
        self.assertIsNone(a["costs_b"]["cost_per_accepted_result"])

    def test_unmatched_and_invalid_files(self):
        first = "x,1,accepted,1,0,0,0\n"
        for other in ["y,1,accepted,1,0,0,0\n", "x,1,pending,1,0,0,0\n", "x,1,accepted,,0,0,0\n",
                      first+"x,2,accepted,1,0,0,0\n", ""]:
            self.fixtures(first, other)
            with self.assertRaises(ValueError):
                tool.paired(self.left, self.right, *RULE)

    def test_no_aliases(self):
        self.left.write_text(HEADER + "x,1,error,0,0,0,0\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            tool.paired(self.left, self.left, *RULE)
        try:
            os.link(self.left, self.right)
        except OSError:
            self.skipTest("Hard links unavailable")
        with self.assertRaises(ValueError):
            tool.paired(self.left, self.right, *RULE)

    def test_edited_after_validation(self):
        self.fixtures("x,1,accepted,1,0,0,0\n", "x,1,rejected,1,0,0,0\n")
        report = tool.compare(self.left, self.right, *RULE, "A", "B")
        self.right.write_bytes(self.left.read_bytes())
        with patch.object(tool, "compare", return_value=report):
            with self.assertRaisesRegex(ValueError, "changed"):
                tool.paired(self.left, self.right, *RULE)


if __name__ == "__main__":
    unittest.main()
