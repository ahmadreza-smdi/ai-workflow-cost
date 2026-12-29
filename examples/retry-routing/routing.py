"""Compare four ways to finish a fictional queue. Python 3.10+, standard library only."""
import csv
from fractions import Fraction
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
POLICIES = ('manual', 'all', 'plans', 'photos')


def bills(*, plan_fixes, minutes, plan_minutes, hourly_cents=3000, attempt_cents=80,
          plan_cents=1600, photo_cents=400, routing_cents=2000):
    """Return exact costs in cents for one 25-plan, 50-photo batch with ten fixes.

    minutes and plan_minutes are whole minutes in this replay. The offline HTML
    also accepts hundredths of a minute for exploring a boundary.
    """
    for key, value in list(locals().items()):
        if type(value) is not int or value < 0:
            raise ValueError(f'{key} must be a nonnegative integer')
    if plan_fixes > 10 or plan_minutes > minutes:
        raise ValueError('A part exceeds its total')
    photo_fixes = 10 - plan_fixes
    manual = 25 * plan_cents + 50 * photo_cents
    plan_change = (25 * attempt_cents + Fraction(plan_minutes * hourly_cents, 60)
                   - plan_fixes * plan_cents)
    photo_change = (50 * attempt_cents + Fraction((minutes - plan_minutes) * hourly_cents, 60)
                    - photo_fixes * photo_cents)
    return dict(manual=manual, all=manual + plan_change + photo_change,
                plans=manual + plan_change + routing_cents,
                photos=manual + photo_change + routing_cents)


def winners(costs):
    low = min(costs.values())
    return '+'.join(label for label in POLICIES if costs[label] == low)


def dollars(cents):
    if int(cents) != cents:
        raise ValueError('The published grid uses whole cents')
    sign = '-' if cents < 0 else ''
    amount = abs(int(cents))
    return f'{sign}{amount // 100}.{amount % 100:02d}'


def grid():
    """Split each review budget into all possible whole-minute allocations."""
    with (HERE / 'review-minutes.csv').open(encoding='utf-8', newline='') as fh:
        cases = list(csv.DictReader(fh, strict=True))
    expected = {(k, m) for k in range(11) for m in (0, 30, 32, 33)}
    if len(cases) != 44 or {(int(r['plans']), int(r['minutes'])) for r in cases} != expected:
        raise ValueError('Check the input grid')
    for row in cases:
        k, m = int(row['plans']), int(row['minutes'])
        if (int(row['attempts']), int(row['accepted']), int(row['photos'])) != (75, 10, 10 - k):
            raise ValueError('Check batch counts')
        if (Fraction(row['machine_usd']), Fraction(row['hourly_usd'])) != (60, 30):
            raise ValueError('Check prices')
        for t in range(m + 1):
            costs = bills(plan_fixes=k, minutes=m, plan_minutes=t)
            if costs['all'] != Fraction(row['final_usd']) * 100:
                raise ValueError('All-retry bill differs from source')
            best_full = min(costs['manual'], costs['all'])
            # Remove the $20 test fee before computing the fee at equality.
            fee = best_full - min(costs['plans'], costs['photos']) + 2000
            yield dict(plan_fixes=k, photo_fixes=10-k, review_minutes=m, plan_minutes=t,
                       photo_minutes=m-t, routing_fee_usd='20.00',
                       **{label + '_usd': dollars(amount) for label, amount in costs.items()},
                       best=winners(costs), fee_at_parity_usd=dollars(fee) if fee >= 0 else '',
                       saving_vs_full_options_usd=dollars(best_full - min(costs.values())))


def main():
    rows = list(grid())
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


if __name__ == '__main__':
    main()
