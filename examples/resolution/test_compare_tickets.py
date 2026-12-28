import csv
import itertools
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

import compare_tickets as c

HERE = Path(__file__).resolve().parent
FILE = HERE / "tickets.csv"


def sample(t, fee="72"):
    return c.evaluate(FILE, "56", fee, 360, t, 168)


def outcomes(a, b):
    if not a.clear or not b.clear:
        return "zero_possible"
    signs = set()
    for x in range(a.clear, a.possible + 1):
        for y in range(b.clear, b.possible + 1):
            X, Y = Fraction(a.fee, x), Fraction(b.fee, y)
            signs.add("A" if X < Y else "B" if X > Y else "tie")
    if {"A", "B"} <= signs:
        return "either"
    return "_or_".join(sorted(signs))


class PriceTests(unittest.TestCase):
    def test_one_cent(self):
        for fee, result in [("74.66", "B"), ("74.67", "either")]:
            r = sample(480, fee)
            self.assertEqual(r["decision"], result)
            self.assertEqual(r["B"]["highest_fee_for_strict_win"], "74.66")
            self.assertEqual(r["A"]["best"]["display"], "9.33")
            self.assertEqual(r["B"]["worst"]["display"], "9.33")
            self.assertNotEqual(r["A"]["best"]["exact"], r["B"]["worst"]["exact"])

    def test_scenarios(self):
        with (HERE / "scenarios.csv").open(encoding="utf-8") as src:
            rows = list(csv.DictReader(src))
        self.assertEqual(len(rows), 12)
        self.assertEqual({(r["fee_b"], int(r["final_a"]), int(r["final_b"])) for r in rows},
                         set(itertools.product(["72.00", "74.66", "74.67"], [5, 6], [8, 9])))
        for r in rows:
            x = Fraction(56, int(r["final_a"]))
            y = Fraction(r["fee_b"]) / int(r["final_b"])
            self.assertEqual((r["exact_a"], r["exact_b"]), (str(x), str(y)))
            self.assertEqual(r["lower"], "A" if x < y else "B")
        self.assertEqual(sum(r["lower"] == "A" for r in rows), 1)

    def test_all_small_batches(self):
        plans = [c.Plan(*p) for p in itertools.product(range(7), range(4), range(4))]
        for a, b in itertools.product(plans, repeat=2):
            r = c.compare(a, b)
            self.assertEqual(r["decision"], outcomes(a, b))
            cap = r["B"]["highest_fee_for_strict_win"]
            if cap is None:
                self.assertTrue(not a.clear or not b.clear or a.fee == 0)
            else:
                fee = c.money(cap)
                self.assertEqual(outcomes(a, c.Plan(fee, b.clear, b.pending)), "B")
                self.assertNotEqual(outcomes(a, c.Plan(fee+1, b.clear, b.pending)), "B")

    def test_zero_and_ties(self):
        p = c.Plan(0, 1, 2)
        self.assertEqual(c.compare(p, p)["decision"], "tie")
        a = c.Plan(100, 1, 1)
        b = c.Plan(100, 1, 0)
        self.assertEqual(c.compare(a, b)["decision"], "A_or_tie")
        self.assertEqual(c.compare(b, a)["decision"], "B_or_tie")
        self.assertEqual(c.compare(a, b)["A"]["highest_fee_for_strict_win"], "0.99")
        for empty in (c.Plan(100, 0, 0), c.Plan(0, 0, 2)):
            r = c.compare(empty, a)
            self.assertEqual(r["decision"], "zero_possible")
            self.assertIsNone(r["A"]["worst"])
            self.assertIsNone(r["B"]["highest_fee_for_strict_win"])

    def test_parsing_and_rounding(self):
        for v in ("۷۴٫۶۶", "٧٤٫٦٦", "74.66"):
            self.assertEqual(c.money(v), 7466)
        for v in ("", "1e2", "1.235", "-1", "1,000", "1000000.01", "¢"):
            self.assertRaises(ValueError, c.money, v)
        self.assertEqual(c.unit(1, 2), {"exact": "1/200", "display": "0.01"})
        self.assertIsNone(c.unit(100, 0))

    def test_limits(self):
        for bad in ((-1, 1, 1), (100000001, 1, 1), (0, 999999, 2), (0, 2, -1), (1.0, 3, 0)):
            self.assertRaises(ValueError, c.Plan, *bad)
        x = c.Plan(100000000, 1, 0)
        y = c.Plan(100000000, 1000000, 0)
        self.assertEqual(c.compare(x, y)["B"]["highest_fee_for_strict_win"], "999999999999.99")


class EvidenceTests(unittest.TestCase):
    def test_milestones(self):
        for at, ca, pa, cb, pb, verdict in [
            (360, 5, 3, 8, 1, "either"), (407, 5, 3, 8, 1, "either"),
            (408, 5, 2, 8, 1, "either"), (479, 5, 2, 8, 1, "either"),
            (480, 5, 1, 8, 1, "B"), (515, 5, 1, 8, 1, "B"), (516, 6, 0, 9, 0, "B")
        ]:
            r = sample(at)
            self.assertEqual((r["A"]["clear"], r["A"]["pending"], r["B"]["clear"],
                              r["B"]["pending"], r["decision"]), (ca, pa, cb, pb, verdict))
            for plan in "AB":
                self.assertEqual(sum(r["counts"][plan].values()), 12)

    def test_first_return(self):
        self.assertEqual(sample(407)["counts"]["A"]["linked"], 0)
        self.assertEqual(sample(408)["counts"]["A"]["linked"], 1)
        self.assertEqual(sample(479)["counts"]["A"]["reopened"], 1)
        self.assertEqual(sample(480)["counts"]["A"]["reopened"], 2)

    def run_csv(self, text):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "data.csv"
            f.write_text(text, encoding="utf-8")
            return c.snapshot(f, 360, 480, 168)

    def test_late_repeat(self):
        r = self.run_csv(FILE.read_text().replace("312,480", "312,481"))
        self.assertEqual(r["A"]["clear"], 6)

    def test_future_blind(self):
        text = FILE.read_text().replace("348,,", "348,481,linked")
        self.assertEqual(self.run_csv(text), sample(480)["counts"])

    def test_invalid_data(self):
        s = FILE.read_text()
        for bad in ("", "T01,A,25,,\n", "T12,A,,,", "T12,B,361,,", "T12,B,,2,linked",
                    "T12,B,12,12,linked", "T12,B,12,14,", "T12,B,12,,linked", "T12,B,12,15,new",
                    "T12,B,12,1,linked", "T12,B,,,extra,", "T12,C,,,", "=1,B,,,"):
            self.assertRaises(ValueError, self.run_csv, s.replace("T12,B,,,\n", bad+"\n" if bad else ""))
        self.assertRaises(ValueError, self.run_csv, "wrong\n")
        self.assertRaises(ValueError, self.run_csv, s.splitlines()[0])

    def test_invalid_times(self):
        for params in ((-1, 360, 168), (360, 359, 168), (360, 360, 0), (360, 360, -1)):
            self.assertRaises(ValueError, c.snapshot, FILE, *params)


if __name__ == "__main__":
    unittest.main()
