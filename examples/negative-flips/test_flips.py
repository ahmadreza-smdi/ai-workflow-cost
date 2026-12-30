import itertools
from collections import defaultdict
import tempfile
import unittest
from pathlib import Path
from flips import bounds, compare_files, scenario, score


class TestBounds(unittest.TestCase):
    def enumerate(self, binary):
        # Independent categories: both right, lost, fixed, same miss, different miss.
        atoms = [(1, 1, 0, 0, 0), (1, 0, 1, 0, 1), (0, 1, 1, 0, 0),
                 (0, 0, 0, 0, 0), (0, 0, 1, 1, 0)]
        if binary:
            atoms.pop()
        for n in range(1, 11):
            actual = defaultdict(set)
            for batch in itertools.combinations_with_replacement(atoms, n):
                a, b, d, w, loss = map(sum, zip(*batch))
                for x, y in ((None, None), (d, None), (d, w)):
                    actual[a, b, x, y].add(loss)
            domain = range(n+1)
            for a, b, d in itertools.product(domain, domain, [None, *domain]):
                for w in ([None] if d is None else [None, *domain]):
                    values = actual.get((a, b, d, w))
                    if not values:
                        with self.assertRaises(ValueError):
                            bounds(n, a, b, d, binary=binary, changed_wrong=w)
                        continue
                    r = bounds(n, a, b, d, binary=binary, changed_wrong=w)
                    self.assertEqual(values, set(range(r['loss_min'], r['loss_max']+1)))
                    self.assertEqual({x+b-a for x in values},
                                     set(range(r['fix_min'], r['fix_max']+1)))

    def test_binary(self):
        self.enumerate(True)

    def test_multiclass(self):
        self.enumerate(False)

    def test_malformed(self):
        for v in [(0, 0, 0), (2, -1, 1), (2, 1, 3), (2, 2, 1, 3), (2, 0, 1, -1),
                  (2, 1, True), (2, 1.0, 0), ('10', 1, 1), (2, 1, 1, False)]:
            self.assertRaises(ValueError, bounds, *v)

    def test_extra_count(self):
        for v in [-1, 3, 0.1, True]:
            self.assertRaises(ValueError, bounds, 4, 2, 2, 2, changed_wrong=v)
        self.assertRaises(ValueError, bounds, 4, 2, 2, changed_wrong=0)

    def test_parity(self):
        self.assertRaises(ValueError, bounds, 8, 5, 6, 4, changed_wrong=0)
        self.assertEqual(bounds(8, 5, 6, 4, changed_wrong=1)['loss_max'], 1)

    def test_tied_totals(self):
        self.assertEqual(bounds(100, 80, 80)['loss_max'], 20)

    def test_identical(self):
        self.assertEqual(bounds(100, 80, 80, 0)['loss_max'], 0)

    def test_all_changed(self):
        self.assertEqual(bounds(10, 4, 2, 10)['loss_min'], 4)

    def test_zero_correct(self):
        self.assertEqual(bounds(8, 0, 0, 6)['fix_max'], 0)

    def test_matched(self):
        self.assertEqual(scenario(bounds(3080, 2446, 2461, 351, changed_wrong=116)),
                         {'value_min': -1250, 'value_max': -1250, 'allowance_status': 'over'})

    def test_equal_values(self):
        self.assertEqual(scenario(bounds(30, 12, 14), 3, 3, 5),
                         {'value_min': 6, 'value_max': 6, 'allowance_status': 'unresolved'})

    def test_value_order(self):
        r = bounds(30, 12, 14)
        self.assertEqual(scenario(r, 10, 0, 12),
                         {'value_min': 20, 'value_max': 140, 'allowance_status': 'within'})
        self.assertEqual(scenario(r, 0, 10, 12)['value_min'], -120)
        self.assertRaises(ValueError, scenario, r, 2, -1)

    def test_invalid_labels(self):
        for x in [[], [('X', '', 'A')], [('X', ' C', 'A')]]:
            self.assertRaises(ValueError, score, x)

    def compare(self, a, b):
        with tempfile.TemporaryDirectory() as d:
            paths = [Path(d)/x for x in ('a.csv', 'b.csv')]
            for p, rows in zip(paths, (a, b)):
                p.write_text("id,truth,prediction\n"+rows, encoding='utf-8-sig')
            return compare_files(*paths)

    def test_reorder(self):
        r = self.compare("A,y,n\nB,y,y\nC,y,n\n", "B,y,n\nC,y,x\nA,y,y\n")
        self.assertEqual((r['losses'], r['fixes'], r['wrong_to_other_wrong']), (1, 1, 1))

    def test_bad_rows(self):
        for b in ["B,y,y", "A,x,y", "A,y,y\nA,y,y", ",y,y", "A,y,y,x", "A,y,", "A,y"]:
            self.assertRaises(ValueError, self.compare, "A,y,y", b)

    def test_id_strings(self):
        self.assertRaises(ValueError, self.compare, '1,n,y', '01,n,y')


if __name__ == '__main__':
    unittest.main()
