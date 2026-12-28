from fractions import Fraction
from pathlib import Path
import unittest

from capacity import assess, saved, trial


class Acceptance(unittest.TestCase):
    def test_rounding(self):
        r = assess(3080, 2267, 2040, 90, 815)
        self.assertEqual(round(100 * r["matches"] / r["routed"], 1), 90.0)
        self.assertEqual(r["minimum_matches"], 2041)
        self.assertTrue(r["capacity_met"])
        self.assertFalse(r["both_met"])
        self.assertTrue(assess(3080, 2267, 2041, 90, 815)["both_met"])

    def test_boundary(self):
        self.assertEqual(assess(3080, 2262, 2059, 90, 815)["over_limit"], 3)
        self.assertFalse(assess(3080, 2262, 2059, 90, 817)["both_met"])
        self.assertTrue(assess(3080, 2262, 2059, 90, 818)["both_met"])

    def test_zero_automation(self):
        r = assess(12, 0, 0, 90, 12)
        self.assertIsNone(r["both_met"])
        self.assertIsNone(r["accuracy_met"])
        self.assertTrue(r["capacity_met"])

    def test_zero_handoffs(self):
        self.assertTrue(assess(5, 5, 5, 100, 0)["both_met"])
        self.assertFalse(assess(5, 4, 4, 100, 0)["both_met"])

    def test_invalid_budget(self):
        for value in (True, None, 2.5, -1):
            with self.assertRaises(ValueError):
                assess(12, 5, 4, 95, value)

    def test_all_saved_boundaries(self):
        for subset in ("all", "unseen"):
            for pct in (80, 85, 90, 95, 98):
                for row in saved(815, pct, subset):
                    correct = Fraction(row["matches"], row["routed"]) >= Fraction(pct, 100)
                    h = row["handoffs"]
                    for limit in (0, max(0, h - 1), h, h + 1):
                        r = assess(row["requests"], row["routed"], row["matches"], pct, limit)
                        self.assertEqual(r["both_met"], correct and h <= limit)
                        self.assertEqual(r["capacity_met"], h <= limit)

    def test_ten_comparisons(self):
        rows = saved()
        self.assertEqual(len(rows), 10)
        self.assertEqual(sum(r["accuracy_met"] for r in rows), 4)
        self.assertEqual(sum(r["capacity_met"] for r in rows), 6)
        self.assertEqual(sum(r["both_met"] for r in rows), 0)
        for limit, count in [(817, 0), (818, 1), (843, 2), (857, 3), (883, 4)]:
            self.assertEqual(sum(r["both_met"] for r in saved(limit)), count)

    def test_roster(self):
        paths = [Path(__file__).parent / n for n in ("roster.csv", "trial-A.csv", "trial-B.csv")]
        self.assertTrue(all(r["both_met"] for r in trial(paths, 2, 80)))
        self.assertFalse(any(r["both_met"] for r in trial(paths, 1, 80)))
        self.assertFalse(any(r["both_met"] for r in trial(paths, 2, 90)))


if __name__ == "__main__":
    unittest.main()
