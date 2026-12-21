"""Verify the calculator and published aggregates without the dataset or internet."""
import csv
import hashlib
import itertools
import json
import math
import unittest
from collections import Counter
from fractions import Fraction

from audit import audit
from reproduce import HERE, classify, comparison, distribution, quantile


def rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class Audit(unittest.TestCase):
    def test_selective_only(self):
        r = audit(3080, 308, 206, 0, 0, random_sample=True)
        self.assertEqual((r["found"], r["unseen"]), (206, 2772))
        self.assertIsNone(r["estimated_rate"])
        self.assertEqual((r["lower"], r["upper"]), (206 / 3080, 2978 / 3080))

    def test_design_confirmation(self):
        self.assertIsNone(audit(100, 8, 3, 2, 1)["estimated_rate"])
        self.assertEqual(audit(100, 8, 3, 2, 1, random_sample=True)["estimated_rate"], 0.49)

    def test_census(self):
        for k in range(11):
            r = audit(10, k, k, 10 - k, 0)
            self.assertEqual(r["basis"], "census")
            self.assertEqual((r["estimated_rate"], r["lower"], r["upper"]), (k / 10,) * 3)

    def test_zero_flags(self):
        r = audit(100, 0, 0, 5, 0, random_sample=True)
        self.assertEqual((r["estimated_rate"], r["upper"]), (0, 0.95))

    def test_bad_values(self):
        for args in [(0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (3, 2, 0, 2, 0),
                     (2, 2, 3, 0, 0), (8, 1, 1, 1, 2), (8, 0, 0, 2, -1),
                     (4, True, 0, 1, 1), (10.5, 1, 1, 1, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                audit(*args)
        with self.assertRaises(ValueError):
            audit(20, 1, 0, 3, 1, random_sample="yes")

    def test_every_small_batch(self):
        for n in range(1, 10):
            for k in range(n + 1):
                for t in range(k + 1):
                    for s in range(n - k + 1):
                        if not k + s:
                            continue
                        for x in range(s + 1):
                            r = audit(n, k, t, s, x, random_sample=True)
                            self.assertLessEqual(r["lower"], r["upper"])
                            if r["estimated_rate"] is not None:
                                self.assertLessEqual(r["lower"], r["estimated_rate"])
                                self.assertLessEqual(r["estimated_rate"], r["upper"])

    def test_enumerated_subsets(self):
        for r in range(9):
            for bad in range(r + 1):
                for s in range(r + 1):
                    values = [sum(i < bad for i in subset)
                              for subset in itertools.combinations(range(r), s)]
                    total, counts = distribution(r, bad, s)
                    self.assertEqual(dict(counts), Counter(values))
                    self.assertEqual(total, len(values))
                    for q in (1, 39):
                        self.assertEqual(quantile(total, counts, q),
                                         sorted(values)[math.ceil(q * total / 40) - 1])
                    if s:
                        estimates = [audit(3 + r, 3, 2, s, x, random_sample=True)["estimated_rate"]
                                     for x in values]
                        avg = sum(estimates) / total
                        self.assertAlmostEqual(avg, (2 + bad) / (3 + r))
                        variance = sum((x - avg) ** 2 for x in estimates) / total
                        self.assertAlmostEqual(math.sqrt(variance),
                                               comparison(3 + r, 2 + bad, 3, 2, s, None)["estimate_sd"])

    def test_ties_and_unknown_words(self):
        train = [(("red",), "a"), (("green",), "b")]
        test = [(("red", "red"), "a"), (("blue",), "b"), (("green",), "b")]
        ordered, d = classify(["b", "a"], train, test)
        self.assertEqual(ordered, [(2, 1), (3, 0), (1, 0)])
        self.assertEqual((d["score_ties_at_top"], d["no_known_tokens"]), (1, 1))


class Study(unittest.TestCase):
    def setUp(self):
        self.r = json.loads((HERE / "results.json").read_text(encoding="utf-8"))

    def test_design_record(self):
        pins = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
        self.assertEqual(pins["design"], hashlib.sha256((HERE / "design.json").read_bytes()).hexdigest())

    def test_illustrations(self):
        for row in self.r["illustrations"]:
            r = audit(self.r["n"], row["priority"], row["priority_flags"], row["other"],
                      row["other_flags"], random_sample=True)
            self.assertTrue(r.items() <= row.items())
        self.assertEqual([x["found"] for x in self.r["illustrations"]], [64, 167, 206])

    def test_splits(self):
        plans = rows("plans.csv")
        self.assertEqual(len(plans), 309)
        prev = 0
        for k, p in enumerate(plans):
            t = int(p["priority_flags"])
            self.assertIn(t - prev, (0, 1))
            self.assertEqual(int(p["priority"]), k)
            self.assertEqual(int(p["random_reviews"]), 308 - k)
            self.assertAlmostEqual(float(p["expected_found"]) + float(p["expected_missed"]), 619)
            if k < 308:
                self.assertAlmostEqual(float(p["mean_estimate"]), 619 / 3080)
            else:
                self.assertEqual(p["mean_estimate"], "")
            prev = t
        self.assertEqual(prev, 206)
        for record in self.r["comparisons"]:
            row = plans[record["priority"]]
            self.assertEqual(row, {k: "" if v is None else str(v) for k, v in record.items()})

    def test_exact_tables(self):
        dist = rows("distributions.csv")
        self.assertEqual(len(dist), 373)
        for plan in self.r["comparisons"]:
            k = plan["priority"]
            group = [r for r in dist if int(r["priority"]) == k]
            prob = [Fraction(int(r["subset_count"]), int(r["all_subsets"])) for r in group]
            self.assertEqual(sum(prob), 1)
            mean = sum(int(r["found"]) * p for r, p in zip(group, prob))
            self.assertAlmostEqual(float(mean), plan["expected_found"])
            if k < 308:
                avg = sum(float(r["estimated_rate"]) * float(p) for r, p in zip(group, prob))
                self.assertAlmostEqual(avg, 619 / 3080)


if __name__ == "__main__":
    unittest.main()
