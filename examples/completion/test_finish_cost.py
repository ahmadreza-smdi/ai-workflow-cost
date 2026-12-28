from itertools import product
from pathlib import Path
import tempfile
import unittest

from finish_cost import SCALE, classify, costs, money, project, run, units
from replay import HERE, NAMES, PAIRED, scenario, summary


class Examples(unittest.TestCase):
    def test_table(self):
        self.assertEqual(summary(), (HERE / "scenarios.csv").read_text(encoding="utf-8"))

    def test_claims(self):
        values = [(scenario(x)["conditional_totals"]) for x in NAMES]
        self.assertEqual([x["B_minus_A"] for x in values], [
            ["-1.60", "-1.60"], ["0.00", "0.00"], ["2.40", "2.40"],
            ["-1.60", "2.40"], ["2.00", "2.00"], ["-10.00", "-10.00"]])
        self.assertEqual(values[4]["A_finished"], ["29.00", "35.00"])
        self.assertEqual(values[4]["B_finished"], ["31.00", "37.00"])

    def test_original(self):
        x = scenario("tie")
        a, b = [v["summary"] for v in x["recorded"]["workflows"]]
        self.assertEqual((a["accepted_results"], b["accepted_results"]), (3, 2))
        self.assertEqual((a["total_cost"], b["total_cost"]), ("24", "18.4"))
        self.assertEqual(x["unfinished"], {"A_only": 0, "B_only": 1, "both": 0})

    def test_ties(self):
        for lo, hi, label in [(0, 0, "equal"), (0, 1, "A_lower_or_equal"),
                              (-1, 0, "B_lower_or_equal"), (1, 3, "A_lower"),
                              (-3, -1, "B_lower"), (-1, 1, "either_lower")]:
            self.assertEqual(classify(lo, hi), label)

    def test_nano(self):
        self.assertEqual(money(1), "0.000000001")
        self.assertEqual(money(-1), "-0.000000001")
        self.assertEqual(units("999999999999.999999999"), 10 ** 21 - 1)
        self.assertEqual(units(money(10 ** 27 + 1)), 10 ** 27 + 1)

    def test_independent_enumeration(self):
        intervals = [(l, h) for l in range(3) for h in range(l, 3)]
        for a, b in product(range(3), repeat=2):
            for left, right, shared in product(intervals, repeat=3):
                exact = [(a + x + z, b + y + z) for x, y, z in product(
                    *(range(lo, hi + 1) for lo, hi in (left, right, shared)))]
                v = project(a * SCALE, b * SCALE, *[
                    [x * SCALE for x in s] for s in (left, right, shared)])
                for label, series in zip(["A_finished", "B_finished", "B_minus_A"],
                                         [[i for i, j in exact], [j for i, j in exact],
                                          [j - i for i, j in exact]]):
                    self.assertEqual(v[label], [f"{min(series)}.00", f"{max(series)}.00"])


class Inputs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.a, self.b, self.extra = [Path(tmp.name) / x for x in ("a", "b", "costs")]
        for f, source in zip((self.a, self.b), PAIRED):
            f.write_bytes(source.read_bytes())
        self.extra.write_bytes(b"result_id,low,high\nC,1,2\n")

    def read(self):
        return run(self.a, self.b, self.extra, "task", "rule", "USD")

    def test_shared_id_cost(self):
        self.a.write_bytes(self.b.read_bytes())
        out = self.read()
        self.assertEqual(out["unfinished"]["both"], 1)
        self.assertEqual(out["conditional_totals"]["B_minus_A"], ["0.00", "0.00"])

    def test_retry_accepted(self):
        self.b.write_bytes(self.b.read_bytes() + b"C,2,accepted,1,0,2,0\n")
        self.extra.write_bytes(b"result_id,low,high\n")
        out = self.read()
        self.assertEqual(out["conditional_totals"]["B_finished"], ["21.40"] * 2)
        self.assertFalse(any(out["unfinished"].values()))

    def test_retry_open(self):
        self.b.write_bytes(self.b.read_bytes() + b"C,2,rejected,1,0,2,0\n")
        out = self.read()
        self.assertEqual(out["unfinished"]["B_only"], 1)
        self.assertEqual(out["conditional_totals"]["B_finished"], ["22.40", "23.40"])

    def test_no_passes(self):
        self.a.write_bytes(self.a.read_bytes().replace(b"accepted", b"error"))
        self.extra.write_bytes(b"result_id,low,high\nA,0,0\nB,0,0\nC,0,0\n")
        out = self.read()
        self.assertIsNone(out["recorded"]["workflows"][0]["summary"]["cost_per_accepted_result"])
        self.assertEqual(out["unfinished"], {"A_only": 2, "B_only": 0, "both": 1})

    def test_same_file(self):
        with self.assertRaises(ValueError):
            run(self.a, self.a, self.extra, "task", "rule", "USD")

    def test_mismatch(self):
        self.b.write_bytes(self.b.read_bytes().replace(b"C,1", b"D,1"))
        with self.assertRaises(ValueError):
            self.read()

    def test_already_accepted(self):
        self.a.write_bytes(self.a.read_bytes() + b"A,2,error,0,0,0,0\n")
        with self.assertRaises(ValueError):
            self.read()

    def test_missing_extra_duplicate(self):
        for rows in ("", "X,1,2", "A,0,1\nC,0,1", "C,1,2\n C ,4,5", "C,1", "C,1,2,3"):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                costs(("result_id,low,high\n" + rows).encode(), {"C"})

    def test_bad_values(self):
        for row in (",1", "2,1", "0,-1", "0,NaN", "0,1e2", "0,0.0000000001", "0,1000000000000"):
            with self.subTest(row=row), self.assertRaises(ValueError):
                costs(("result_id,low,high\nC," + row).encode(), {"C"})

    def test_zero_and_header(self):
        self.assertEqual(costs(b"\xef\xbb\xbfresult_id,low,high\nC,0,0\n", {"C"}), {"C": (0, 0)})
        for header in ("", "result_id,low,low", "id,low,high"):
            with self.assertRaises(ValueError):
                costs(header.encode(), set())


if __name__ == "__main__":
    unittest.main()
