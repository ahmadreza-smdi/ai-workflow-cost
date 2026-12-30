from collections import Counter
import csv
from fractions import Fraction
import unittest

from misroutes import HERE, bill, compare, summarize, tie


def records(name):
    with (HERE / name).open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src))


class Costs(unittest.TestCase):
    def test_bill(self):
        self.assertEqual(bill(619, 8, 5), 651)
        self.assertEqual(bill(634, 4, 5), 650)
        self.assertEqual(bill(0, 0, 5), 0)

    def test_bad_input(self):
        for args in [(10, 11, 1), (-1, 0, 1), (10, -1, 1), (1, 1, 0), (3, True, 2)]:
            with self.assertRaises(ValueError):
                bill(*args)

    def test_ties(self):
        self.assertEqual(tie(619, 634, 8, 4), "19/4")
        self.assertEqual(tie(619, 634, 6, 6), "none")
        self.assertEqual(tie(3, 3, 2, 2), "all")
        self.assertEqual(tie(3, 4, 1, 2), "none")
        self.assertEqual(tie(3, 3, 1, 2), "1")

    def test_small(self):
        rows = [("a", "a", "b"), ("a", "b", "b"), ("b", "a", "b")]
        topics, cases = summarize(rows, ["a", "b"], "example")
        a = topics[0]
        self.assertEqual((a["errors_A"], a["errors_B"]), (2, 2))
        self.assertEqual((a["reference_A"], a["reference_B"]), (1, 2))
        self.assertEqual((a["destination_A"], a["destination_B"]), (1, 0))
        self.assertEqual(sum(r["opposite"] for r in cases), 8)

    def test_bad_topics(self):
        for labels in (["x"], ["a", "a"]):
            with self.assertRaises(ValueError):
                summarize([("a", "a", "a")], labels, "test")

    def test_counters(self):
        for scope in ("all", "singletons"):
            part = [r for r in records("topics.csv") if r["sample"] == scope]
            self.assertEqual(len(part), 77)
            for m in "AB":
                total = int(part[0]["errors_" + m])
                for name in ("reference_", "destination_"):
                    self.assertEqual(sum(int(r[name + m]) for r in part), total)
                for r in part:
                    self.assertLessEqual(int(r["reference_" + m]) + int(r["destination_" + m]), total)

    def test_fractions(self):
        for row in records("topics.csv"):
            for kind in ("reference", "destination"):
                value = row[kind + "_tie_at"]
                if value in ("none", "all"):
                    continue
                q = Fraction(value)
                self.assertGreaterEqual(q, 1)
                a, b = [int(row["errors_" + m]) + (q - 1) * int(row[kind + "_" + m]) for m in "AB"]
                self.assertEqual(a, b)

    def test_every_example(self):
        counts = {(r["sample"], r["topic"]): r for r in records("topics.csv")}
        cases = records("comparisons.csv")
        self.assertEqual(len(cases), 616)
        self.assertEqual(len({(r["sample"], r["topic"], r["multiplier"]) for r in cases}), len(cases))
        for row in cases:
            source = counts[row["sample"], row["topic"]]
            for policy in ("reference", "destination"):
                costs = []
                for m in "AB":
                    hits = int(source[policy + "_" + m])
                    price = int(source["errors_" + m]) - hits + hits * int(row["multiplier"])
                    self.assertEqual(int(row[policy + "_" + m]), price)
                    costs.append(price)
                self.assertEqual(compare(*costs), row[policy + "_cheaper"])

    def test_aggregate(self):
        data = records("comparisons.csv")
        totals = records("summary.csv")
        self.assertEqual(len(totals), 8)
        for row in totals:
            keep = [r for r in data if (r["sample"], r["multiplier"]) == (row["sample"], row["multiplier"])]
            self.assertEqual(len(keep), 77)
            count = Counter((r["reference_cheaper"], r["destination_cheaper"]) for r in keep)
            self.assertEqual(int(row["opposite"]), count["A", "B"] + count["B", "A"])

    def test_exclusion(self):
        cases = [r for r in records("comparisons.csv") if r["topic"] == "automatic_top_up" and r["multiplier"] == "5"]
        self.assertEqual([r["destination_A"] for r in cases], ["651", "650"])
        self.assertEqual([r["destination_B"] for r in cases], ["650", "649"])


if __name__ == "__main__":
    unittest.main()
