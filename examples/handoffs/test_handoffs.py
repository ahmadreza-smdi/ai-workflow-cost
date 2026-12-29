from collections import defaultdict
from itertools import product
from pathlib import Path
import tempfile
import unittest

from handoffs import Trial, bounds, score
from reproduce import render, study

HERE = Path(__file__).resolve().parent


class Counts(unittest.TestCase):
    def setUp(self):
        self.t = Trial(3080, 2040, 2059, 220, 225, 593)

    def test_primary(self):
        self.assertEqual(self.t.union, 1038)
        self.assertEqual(self.t.perfect, (2853, 2877))
        self.assertEqual(self.t.allocate(0, 0, 25), (2828, 2852))
        self.assertEqual(self.t.allocate(0, 25, 0), (2853, 2852))
        self.assertEqual(self.t.allocate(25, 0, 0), (2828, 2877))

    def test_thresholds(self):
        for errors, lo, hi, answer in ((23, 1, 47, "B"), (24, 0, 48, "unresolved"),
                                       (25, -1, 49, "unresolved"), (1038, 19, 19, "B")):
            r = self.t.report(errors)
            self.assertEqual((r["min_b_minus_a"], r["max_b_minus_a"], r["more_final_matches"]),
                             (lo, hi, answer))

    def test_complete(self):
        observed = ((220, 0), (200, 25), (593, 0))
        self.assertEqual(self.t.report(25, observed)["more_final_matches"], "A")
        self.assertEqual(self.t.report(None, observed)["min_b_minus_a"], -1)

    def test_partial(self):
        result = self.t.report(25, ((0, 0), (0, 0), (0, 2)))
        self.assertEqual(result["min_b_minus_a"], 1)
        self.assertEqual(result["max_b_minus_a"], 47)

    def test_parity(self):
        # A tie need not be possible between two attainable extremes.
        self.assertEqual(bounds(1, 1, 0, 1), (-1, 1))
        self.assertEqual(Trial(2, 1, 1, 1, 1, 0).report(1)["more_final_matches"], "unresolved")

    def test_impossible(self):
        for invalid in (-1, 0.1, "2", True, 1039):
            with self.assertRaises(ValueError):
                self.t.report(invalid)
        for args in [(0, 0, 0, 0, 0, 0), (6, 5, 6, 1, 2, 1),
                     (1, 0, 0, 1, 1, 0), (2, 1, 0, 1, -1, 1)]:
            with self.assertRaises(ValueError):
                Trial(*args)
        with self.assertRaises(ValueError):
            self.t.report(1, ((0, 2), (0, 0), (0, 0)))
        with self.assertRaises(ValueError):
            self.t.report(1038, ((0, 0), (1, 0), (0, 0)))

    def test_every_small_placement(self):
        for a, b, common in product(range(6), repeat=3):
            values = defaultdict(list)
            for x, y, z in product(range(a+1), range(b+1), range(common+1)):
                values[x+y+z].append(x-y)
            for e, scores in values.items():
                self.assertEqual(bounds(a, b, common, e), (min(scores), max(scores)))
            self.assertEqual(bounds(a, b, common), (-b, a))

    def test_shared_cancel(self):
        self.assertEqual(Trial(4, 0, 0, 0, 0, 4).report()["more_final_matches"], "tie")
        self.assertEqual(Trial(3, 3, 1, 0, 0, 0).report(0)["more_final_matches"], "A")

    def test_all_thresholds(self):
        items = list(study())
        self.assertEqual(len(items), 60)
        for row in items:
            trial = Trial(**{k: row[k] for k in Trial.__annotations__})
            results = [trial.report(i) for i in range(trial.union + 1)]
            gap = row["perfect_b_minus_a"]
            flipped = [i for i, r in enumerate(results)
                       if gap > 0 and r["min_b_minus_a"] < 0 or gap < 0 and r["max_b_minus_a"] > 0]
            self.assertEqual(row["first_possible_reversal"], min(flipped, default=""))
        self.assertEqual(render(), (HERE / "comparisons.csv").read_bytes())


class Files(unittest.TestCase):
    def run_trial(self, review, errors=None, a=None):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "reviews.csv"
            p.write_text(review, encoding="utf-8")
            return score(HERE/"roster.csv", a or HERE/"trial-A.csv", HERE/"trial-B.csv", p, errors)

    def setUp(self):
        self.reviews = (HERE / "reviews.csv").read_text(encoding="utf-8")

    def test_example(self):
        r = self.run_trial(self.reviews)
        self.assertEqual((r["min_b_minus_a"], r["max_b_minus_a"]), (-2, 0))
        self.assertEqual(self.run_trial(self.reviews, 1)["more_final_matches"], "A")
        self.assertEqual(self.run_trial(self.reviews, 3)["more_final_matches"], "A")
        self.assertEqual(self.run_trial(self.reviews, 2)["more_final_matches"], "unresolved")

    def test_bad_rows(self):
        for change in ("", "T12,miss", "T18,miss", "T13,defer", "T13,unknown,match", "T13,", "=X,match"):
            with self.assertRaises(ValueError):
                self.run_trial(self.reviews.replace("T13,unknown", change))

    def test_coverage(self):
        with self.assertRaises(ValueError):
            self.run_trial(self.reviews, a=HERE/"reviews.csv")
        with self.assertRaises(ValueError):
            self.run_trial(self.reviews + "T11,miss\n")
        with self.assertRaises(ValueError):
            self.run_trial(self.reviews, 0)

    def test_order(self):
        first, *rows = self.reviews.splitlines()
        self.assertEqual(self.run_trial(self.reviews), self.run_trial("\n".join([first, *reversed(rows)])))


if __name__ == "__main__":
    unittest.main()
