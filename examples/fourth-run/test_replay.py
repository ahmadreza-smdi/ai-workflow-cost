"""Independent arithmetic and input checks. Run with python3 -m unittest."""
import unittest

import replay


class FourthTest(unittest.TestCase):
    def setUp(self):
        self.raw = (replay.ROOT / 'patterns.csv').read_bytes()

    def test_published_output(self):
        self.assertEqual(replay.render(), (replay.ROOT / 'fourth-run.csv').read_bytes())

    def test_keep_leading_zeros(self):
        with self.assertRaises(ValueError):
            replay.dataset(self.raw.replace(b',0001,', b',1,', 1))

    def test_every_order(self):
        for model, counts in replay.dataset(self.raw).items():
            records = list(replay.compare(model, counts))
            self.assertEqual(len(records), 12)
            for row in records:
                i = row['reserved_run'] - 1
                late = counts['1' * i + '0' + '1' * (3 - i)]
                self.assertEqual(row['failed_last_only'], late)
                self.assertEqual(row['passed_first_three'], counts['1111'] + late)
                self.assertEqual(row['passed_first_two'], sum(
                    row[k] for k in ('failed_both_remaining', 'failed_third_only',
                                     'failed_last_only', 'passed_all_four')))

    def test_worked_example(self):
        rows = list(replay.compare('sample', {'1111': 22, '1110': 4, '1101': 3, '1100': 1}))
        self.assertEqual([x['passed_first_three'] for x in rows[:2]], [26, 25])
        self.assertEqual([x['failed_last_pct_of_three_passes'] for x in rows[:2]], ['15.38', '12.00'])

    def test_empty_denominator(self):
        self.assertTrue(all(x['failed_last_pct_of_three_passes'] == 'NA'
                            for x in replay.compare('none', {'0000': 2})))
