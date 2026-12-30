"""Independent counts, boundary checks and a fictional two-topic example."""
from collections import Counter
import csv
from fractions import Fraction
from math import comb
import unittest

from mix import read, estimate
from moves import BASE, count_moves


def load(name):
    with (BASE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def histogram(data):
    # For categories with the same delta, assign some down, some up and leave
    # the rest unchanged. This route never lists individual category pairs.
    groups = Counter(b - a for _, _, a, b, _ in data)
    states = Counter({(0, 0, 0): 1})
    for delta, size in groups.items():
        updated = Counter()
        for (down, up, score), count in states.items():
            for i in range(min(size, 2 - down) + 1):
                for j in range(min(size - i, 2 - up) + 1):
                    ways = comb(size, i) * comb(size - i, j)
                    updated[down + i, up + j, score + (j - i) * delta] += ways * count
        states = updated
    return {d: n for (down, up, d), n in states.items() if down == up == 2}


class Sensitivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = read(BASE / "weights.csv")
        cls.start, cls.counts, cls.wins = count_moves(cls.data)

    def test_denominator(self):
        self.assertEqual(self.start, -15)
        self.assertEqual(self.counts.total(), comb(77, 4) * 6)
        self.assertEqual(self.counts.total(), 8119650)

    def test_grouped_count(self):
        self.assertEqual(histogram(self.data), self.counts)
        self.assertEqual({-d: n for d, n in self.counts.items()}, self.counts)

    def test_margins(self):
        records = load("directions.csv")
        self.assertEqual(len(records), len(self.counts))
        for row, d in zip(records, sorted(self.counts)):
            margin = self.start + Fraction(32 * d, 40)
            self.assertEqual(int(row["D"]), d)
            self.assertEqual(int(row["direction_count"]), self.counts[d])
            self.assertEqual(Fraction(row["new_minus_old_weighted_matches"]), margin)
            self.assertEqual(row["winner"], "new" if margin > 0 else "old")
            self.assertNotEqual(margin, 0)

    def test_reversals(self):
        self.assertEqual([list(map(str, r)) for r in self.wins],
                         [list(r.values()) for r in load("reversals.csv")])
        self.assertEqual(Counter(r[-1] for r in self.wins), {19: 6, 20: 1})
        for a, b, c, d, delta in self.wins:
            self.assertEqual(len({a, b, c, d}), 4)
            self.assertEqual({c, d}, {"unable_to_verify_identity", "why_verify_identity"})
            weights = {a: 8, b: 8, c: 72, d: 72}
            r = estimate([(*row[:4], weights.get(row[0], 40)) for row in self.data])
            self.assertEqual(r["total_weight"], 3080)
            self.assertEqual(r["margin"], "1" if delta == 20 else "1/5")

    def test_ties(self):
        rows = [(x, 40, 35, 35, 1) for x in "abcd"]
        self.assertEqual(count_moves(rows), (0, Counter({0: 6}), []))

    def test_invalid_design(self):
        for rows in (self.data[:3], self.data * 2,
                     self.data[1:] + [("short", 39, 38, 37, 1)]):
            with self.assertRaises(ValueError):
                count_moves(rows)

    def test_own_mix(self):
        data = read(BASE / "example.csv")
        self.assertEqual(estimate(data)["margin"], "-40")
        self.assertEqual(estimate([(*r[:4], r[1]) for r in data])["margin"], "10")
        self.assertEqual(estimate([(*r[:4], w) for r, w in zip(data, (2, 1))])["higher"], "tie")


if __name__ == "__main__":
    unittest.main()
