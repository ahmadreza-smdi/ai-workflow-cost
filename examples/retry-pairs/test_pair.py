import itertools
from pathlib import Path
import unittest
import pair

A = [("A", 0), ("B", 1), ("C", 0), ("D", 1)]
B = A[1:] + A[:1]


class PairTest(unittest.TestCase):
    def test_false_saving(self):
        r = pair.compare(A, B)
        self.assertEqual((r["id_saving_cents"], r["row_saving_cents"]), (-200, 1400))
        self.assertEqual((r["wrong_score"], r["displaced"]), (4, 4))

    def test_order_invariant(self):
        fixed = lambda r: {k: v for k, v in r.items() if k.startswith("id_")}
        for scores in itertools.product((0, 1), repeat=4):
            second = [(a, y) for (a, _), y in zip(A, scores)]
            expected = fixed(pair.compare(A, second))
            for order in itertools.permutations(second):
                self.assertEqual(fixed(pair.compare(A, order)), expected)

    def test_exhaustive(self):
        for aa, bb in itertools.product(itertools.product((0, 1), repeat=3), repeat=2):
            x = [(k, y) for k, y in zip("abc", aa)]
            y = [(k, v) for k, v in zip("abc", bb)]
            for order in itertools.permutations(y):
                r = pair.compare(x, order, 27, 128)
                self.assertEqual(r["id_bill_cents"], sum(27 + 128 * (1-q) for p, q in zip(aa, bb) if not p))
                self.assertEqual(r["id_lost"], sum(p > q for p, q in zip(aa, bb)))
                self.assertEqual(r["row_lost"], sum(p > q for p, (_, q) in zip(aa, order)))
                self.assertEqual(r["displaced"], sum(i != j for (i, _), (j, _) in zip(x, order)))

    def test_same_score_different_id(self):
        self.assertEqual(pair.compare(A, A[2:]+A[:2])["wrong_score"], 0)
        self.assertEqual(pair.compare(A, A[2:]+A[:2])["displaced"], 4)

    def test_unmatched(self):
        with self.assertRaises(ValueError):
            pair.compare(A, B[1:])
        with self.assertRaises(ValueError):
            pair.compare(A, B[:-1]+[("X", 0)])

    def test_duplicate(self):
        for t in (A + A, []):
            with self.assertRaises(ValueError):
                pair.compare(t, t)

    def test_exact_strings(self):
        t = pair.parse("\ufefftask_id,pass\r\n01,0\r\n1,1\r\na,0\r\nA,1\r\n")
        self.assertEqual(pair.compare(t, t[::-1])["id_fixed"], 0)
        self.assertEqual(len(dict(t)), 4)

    def test_bad_rows(self):
        for bad in ["", "a,0\na,0", "b,true", "a,1.0", " A,1", "A,1,", "=A,0",
                    ",1", "a,2", "a,01", "a,1\n\n", "a" * 65 + ",0", "b,0\rz,1"]:
            with self.assertRaises(ValueError):
                pair.parse("task_id,pass\n" + bad)

    def test_limit(self):
        with self.assertRaises(ValueError):
            pair.parse("task_id,pass\n" + "\n".join(f"{i},1" for i in range(5001)))

    def test_money(self):
        for cost in [-1, "1.5", "+4", "02", 10 ** 7, True]:
            with self.assertRaises(ValueError):
                pair.compare(A, B, retry=cost)
        self.assertEqual(pair.compare(A, B, 0, 0)["id_bill_cents"], 0)
        self.assertEqual(pair.compare([("A", 1)], [("A", 0)])["id_bill_cents"], 0)

    def test_archive(self):
        root = Path(__file__).resolve().parent
        rows = list(pair.table((root / "trials.csv").read_bytes()))
        self.assertEqual(pair.render(rows), (root / "comparisons.csv").read_bytes())
        self.assertEqual(len(rows), 96)
        self.assertEqual(sum(r["id_saving_cents"] * r["row_saving_cents"] < 0 for r in rows), 11)
        example, = [r for r in rows if r["domain"] == "telecom" and r["configuration"] == pair.AGENTS[1]
                    and r["first"] == 1 and r["second"] == 2]
        self.assertEqual((example["id_fixed"], example["row_fixed"]), (7, 22))

    def test_missing_last(self):
        p = Path(__file__).resolve().parent / "trials.csv"
        with self.assertRaises(ValueError):
            list(pair.table(p.read_bytes().rsplit(b"\n", 2)[0]))


if __name__ == "__main__":
    unittest.main()
