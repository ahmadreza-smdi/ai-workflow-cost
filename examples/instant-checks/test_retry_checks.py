from collections import Counter
import csv
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import retry_checks as r


class RetryChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repeats, cls.plans = r.calculate(r.samples())
        cls.example = [row for row in cls.plans if row['configuration'] == 'gpt-4.1-2025-04-14']
        cls.first = {row['instant_checks']: row for row in cls.example[:8]}

    def test_tables(self):
        self.assertIn('768 policy rows', r.verify())

    def test_cost_unit(self):
        row = next(x for x in self.repeats if x['configuration'] == 'gpt-4.1-2025-04-14')
        self.assertEqual((row['successful_runs'], row['tasks_ever_passed']), (156, 57))
        self.assertEqual([row[k] for k in ('all_runs_usd_per_successful_run',
                         'all_runs_usd_per_task_ever_passed', 'stop_at_first_pass_usd_per_task_ever_passed')],
                         ['2.92', '8.00', '5.46'])

    def test_choices(self):
        self.assertEqual([(t['paid_attempts'], t['paid_checks'], t['total_cents'])
                          for t in self.first.values()],
                         [(456, 0, 45600), (330, 114, 34140), (382, 114, 39340),
                          (416, 114, 42740), (316, 186, 33460), (322, 186, 34060),
                          (371, 191, 39010), (311, 251, 33610)])

    def test_rank_changes(self):
        self.assertEqual(Counter(x['instant_checks'] for x in self.example if x['lowest_cost']),
                         {'after_1_2': 22, 'after_1_2_3': 2})

    def test_tied_plans(self):
        # 65 checks at ten cents offset five avoided attempts at 130 cents.
        _, rows = r.calculate(r.samples(), 130, 10)
        winners = [x['instant_checks'] for x in rows if x['lowest_cost']
                   and x['configuration'] == 'gpt-4.1-2025-04-14' and x['run_order'] == '1-2-3-4']
        self.assertEqual(winners, ['after_1_2', 'after_1_2_3'])

    def test_stop_when_checked(self):
        data = {s: int(s == '1011') for s in r.MASKS}
        self.assertEqual(r.totals(data, (1,)), (1, 1))
        self.assertEqual(r.totals(data, (2,)), (4, 1))
        self.assertEqual(r.totals(data, (2, 3)), (3, 2))

    def test_all_fail(self):
        a, b = r.calculate(r.custom('1' + ',0' * 15))
        self.assertTrue(all(v['all_runs_usd_per_task_ever_passed'] == '' for v in a))
        self.assertTrue(all(v['paid_attempts'] == 4 and v['usd_per_task_ever_passed'] == '' for v in b))

    def test_all_pass(self):
        a, b = r.calculate(r.custom('0,' * 15 + '7'))
        self.assertEqual(len(b), 192)
        self.assertEqual(a[0]['tasks_ever_passed'], 7)
        self.assertEqual(b[7]['paid_attempts'], 7)
        self.assertEqual(b[7]['paid_checks'], 7)

    def test_prices(self):
        for price in (-1, 1_000_001, None, False, 1.5, '2'):
            with self.assertRaises(ValueError):
                r.calculate(r.samples(), 10, price)
        with self.assertRaises(ValueError):
            r.calculate(r.samples(), 0, 10)

    def test_invalid_histogram(self):
        for text in ['0,' * 15 + '0', '1,0', '1,' * 16, '1,' * 15 + '1000000',
                     '1,' * 15 + '-2', '1,' * 15 + '3.2']:
            with self.assertRaises(ValueError):
                r.custom(text)

    def test_permutation_and_plan(self):
        with self.assertRaises(ValueError):
            r.pool({}, (0, 0, 2, 3))
        with self.assertRaises(ValueError):
            r.totals({}, (4,))

    def test_half_up(self):
        self.assertEqual(r.unit(1, 2), '0.01')
        self.assertEqual(r.unit(101, 2), '0.51')
        self.assertEqual(r.unit(999, 0), '')

    def test_altered_table(self):
        with tempfile.TemporaryDirectory() as td:
            for n in ('patterns.csv', 'ai-repeat-cost.csv', 'check-costs.csv'):
                shutil.copyfile(r.HERE / n, Path(td) / n)
            (Path(td) / 'check-costs.csv').write_text('incomplete\n', encoding='utf-8')
            with self.assertRaises(ValueError):
                r.verify(Path(td))

    def test_altered_patterns(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / 'patterns.csv').write_text('0000\n', encoding='utf-8')
            with self.assertRaises(ValueError):
                r.samples(Path(td))

    def test_own_counts_cli(self):
        run = subprocess.run([sys.executable, '-B', str(r.HERE / 'retry_checks.py'), '--csv',
                              '--counts', '1,0,0,0,0,0,0,0,2,0,0,0,0,0,0,1',
                              '--attempt-cents', '200', '--check-cents', '5'],
                             capture_output=True, check=True, text=True)
        rows = list(csv.DictReader(io.StringIO(run.stdout)))
        self.assertEqual(len(rows), 192)
        self.assertEqual(rows[1]['total_cents'], '1420')
        self.assertEqual(rows[1]['tasks_ever_passed'], '3')

    def test_reject_ambiguous_prices(self):
        run = subprocess.run([sys.executable, '-B', str(r.HERE / 'retry_checks.py'),
                              '--check-cents', '50'], capture_output=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertFalse(run.stdout)


if __name__ == '__main__':
    unittest.main()
