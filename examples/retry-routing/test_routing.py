"""Reproduce the example from item counts and check the published rows."""
from collections import defaultdict
import csv
from fractions import Fraction
from itertools import product
import unittest

import routing as app


class Routing(unittest.TestCase):
    def bill(self, t):
        return app.bills(plan_fixes=3, minutes=30, plan_minutes=t)

    def test_examples(self):
        self.assertEqual(self.bill(6), dict(manual=60000, all=59900, plans=59500, photos=64400))
        self.assertEqual(self.bill(24), dict(manual=60000, all=59900, plans=60400, photos=63500))

    def test_switch(self):
        self.assertEqual([app.winners(self.bill(t)) for t in (13, 14, 15)],
                         ['plans', 'all+plans', 'all'])

    def test_all_tie(self):
        costs = app.bills(plan_fixes=10, minutes=0, plan_minutes=0, hourly_cents=0,
                          plan_cents=0, photo_cents=0, attempt_cents=0, routing_cents=0)
        self.assertEqual(app.winners(costs), 'manual+all+plans+photos')

    def test_each_policy_can_win(self):
        observed = set()
        for fixes, fee, charge in product((0, 3, 10), (0, 2000, 8000), (0, 80, 2000)):
            v = app.bills(plan_fixes=fixes, minutes=30, plan_minutes=10,
                          routing_cents=fee, attempt_cents=charge)
            observed.add(app.winners(v))
        self.assertTrue(set(app.POLICIES) <= observed)

    def test_fractional_cent(self):
        c = app.bills(plan_fixes=3, minutes=1, plan_minutes=1, hourly_cents=1)
        self.assertEqual(c['plans'], 59200 + Fraction(1, 60))
        with self.assertRaises(ValueError):
            app.dollars(c['plans'])

    def test_reject_bad_inputs(self):
        base = dict(plan_fixes=3, minutes=30, plan_minutes=12)
        for key in (*base, 'hourly_cents', 'routing_cents', 'plan_cents', 'photo_cents', 'attempt_cents'):
            for bad in (-1, 0.1, '2', True):
                with self.assertRaises(ValueError):
                    app.bills(**(base | {key: bad}))
        for invalid in [dict(plan_fixes=11), dict(plan_minutes=31)]:
            with self.assertRaises(ValueError):
                app.bills(**(base | invalid))

    def test_never_charge_routing_to_full_options(self):
        for fee in [0, 1, 2000, 10**8]:
            v = app.bills(plan_fixes=3, minutes=30, plan_minutes=15, routing_cents=fee)
            self.assertEqual((v['manual'], v['all']), (60000, 59900))

    def test_grid_matches_published_csv(self):
        with (app.HERE / 'routing.csv').open(encoding='utf-8', newline='') as f:
            saved = list(csv.DictReader(f, strict=True))
        self.assertEqual(len(saved), 1089)
        self.assertEqual(saved, [{k: str(v) for k, v in x.items()} for x in app.grid()])

    def test_direct_costs_and_parity(self):
        for row in app.grid():
            k, t, m = (row[key] for key in ('plan_fixes', 'plan_minutes', 'review_minutes'))
            # Charge each remaining manual job, the selected pool of retries and its checks.
            manual = 25 * 16 + 50 * 4
            plans = 16 * (25 - k) + 4 * 50 + 20 + Fraction(t, 2)
            photos = 16 * 25 + 4 * (40 + k) + 40 + Fraction(m - t, 2)
            all_in = 16 * (25 - k) + 4 * (40 + k) + 60 + Fraction(m, 2)
            for name, value in zip(app.POLICIES, (manual, all_in, plans + 20, photos + 20)):
                self.assertEqual(Fraction(row[name+'_usd']), value)
            limit = min(manual, all_in) - min(plans, photos)
            if limit < 0:
                self.assertEqual(row['fee_at_parity_usd'], '')
            else:
                self.assertEqual(Fraction(row['fee_at_parity_usd']), limit)

    def test_hidden_time_changes_the_choice(self):
        by_batch = defaultdict(list)
        for r in app.grid():
            by_batch[r['plan_fixes'], r['review_minutes']].append(set(r['best'].split('+')))
        self.assertEqual(len(by_batch), 44)
        changed = {k for k, v in by_batch.items() if not set.intersection(*v)}
        ties = {k for k, v in by_batch.items() if any(s != v[0] for s in v)} - changed
        self.assertEqual(changed, set(product((3, 4), (30, 32, 33))))
        self.assertEqual(ties, {(5, m) for m in (30, 32, 33)})


if __name__ == '__main__':
    unittest.main()
