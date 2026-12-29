import csv
from collections import Counter
from decimal import Decimal
import io
from pathlib import Path
import tempfile
import unittest

import compare_units as model


class Comparison(unittest.TestCase):
    def test_rebuild(self):
        out = io.StringIO()
        model.emit(out)
        self.assertEqual(out.getvalue(), (model.HERE / 'comparison.csv').read_text(encoding='ascii'))

    def test_counts(self):
        grid = model.replay()
        self.assertEqual(len(grid), 44)
        self.assertTrue(all(r['cheaper_per_unit'] for r in grid))
        self.assertEqual(Counter(r['total_vs_manual'] for r in grid),
                         {'more': 12, 'less': 31, 'tie': 1})

    def test_distributions(self):
        for m, n, z in [(0, 2, 0), (30, 3, 0), (32, 3, 1), (33, 4, 0)]:
            bills = [r for r in model.replay() if r['minutes'] == m]
            self.assertEqual(sum(r['total_vs_manual'] == 'more' for r in bills), n)
            self.assertEqual(sum(r['total_vs_manual'] == 'tie' for r in bills), z)

    def test_same_unit_different_direction(self):
        for k, expected in [(2, ('6.40', '536.00', '611.00', '11.00')),
                            (3, ('7.60', '524.00', '599.00', '-1.00'))]:
            x = model.compare(k, 30)
            self.assertEqual(x['per_recovered_usd'], '7.50')
            self.assertEqual(x['manual_per_request_usd'], '8.00')
            self.assertEqual(tuple(x[f] for f in ('avoided_per_recovery_usd', 'remaining_usd',
                                                  'total_usd', 'extra_vs_manual_usd')), expected)

    def test_cross_check_against_the_value_of_the_accepted_jobs(self):
        for row in model.replay():
            # Independent path using the ten repairs actually displaced.
            value = Decimal(4) + Decimal('1.2') * row['plan_fixes']
            fee = Decimal(6) + Decimal(row['minutes']) / 20
            self.assertEqual(value, Decimal(row['avoided_per_recovery_usd']))
            self.assertEqual(fee, Decimal(row['per_recovered_usd']))
            self.assertEqual((fee - value) * 10, Decimal(row['extra_vs_manual_usd']))

    def test_boundary(self):
        self.assertEqual(model.compare(3, 32)['total_vs_manual'], 'tie')
        self.assertEqual(model.compare(3, 33)['extra_vs_manual_usd'], '0.50')

    def test_invalid_inputs(self):
        for k, m in [(0, -1), (-1, 0), (11, 0), (0, 1), (1.0, 30), (True, 30)]:
            with self.assertRaises(ValueError):
                model.compare(k, m)

    def changed(self, change):
        with model.SOURCE.open(newline='', encoding='utf-8') as stream:
            rows = list(csv.reader(stream))
        change(rows)
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'changed.csv'
            with p.open('w', newline='', encoding='utf-8') as stream:
                csv.writer(stream).writerows(rows)
            return model.replay(p)

    def test_reordered(self):
        self.assertEqual(self.changed(lambda rows: rows.insert(1, rows.pop())), model.replay())

    def test_missing_or_duplicate(self):
        for change in (lambda rows: rows.pop(), lambda rows: rows.append(rows[1])):
            with self.assertRaises(ValueError):
                self.changed(change)

    def test_wrong_header_or_row_size(self):
        for change in (lambda rows: rows[0].reverse(), lambda rows: rows[4].pop(),
                       lambda rows: rows[3].append('')):
            with self.assertRaises(ValueError):
                self.changed(change)

    def test_changed_dollar_amount_or_acceptance_count(self):
        for col in (3, 7, 9, 10, 11, 12):
            with self.assertRaises(ValueError):
                self.changed(lambda rows: rows[1].__setitem__(col, '999'))


if __name__ == '__main__':
    unittest.main()
