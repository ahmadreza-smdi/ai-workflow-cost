"""Replay a fixed, fictional retry study with Python 3.10+ and the standard library."""
import csv
from decimal import Decimal
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'examples' / 'retry-routing' / 'review-minutes.csv'
COLUMNS = ('plans', 'photos', 'attempts', 'accepted', 'machine_usd', 'minutes',
           'hourly_usd', 'review_usd', 'retry_usd', 'unit_usd', 'avoided_usd',
           'final_usd', 'saved_usd')
DURATIONS = (0, 30, 32, 33)


def money(cents):
    return f'{Decimal(cents) / 100:.2f}'


def compare(k, minutes):
    """k floor plans and 10 - k photos succeed. All arithmetic here is in cents."""
    if type(k) is not int or not 0 <= k <= 10:
        raise ValueError('Expected 0 to 10 accepted floor plans')
    if type(minutes) is not int or minutes not in DURATIONS:
        raise ValueError('Use one of the four published review times')
    photos = 10 - k
    manual = 25 * 1600 + 50 * 400
    review = minutes * 3000 // 60
    retries = 75 * 80 + review
    remaining = (25 - k) * 1600 + (50 - photos) * 400
    avoided = manual - remaining
    final = retries + remaining
    delta = final - manual
    # Compare ratios exactly. Every unit in this example is a whole number of cents.
    assert retries % 10 == manual % 75 == avoided % 10 == 0
    assert delta == retries - avoided
    return dict(minutes=minutes, plan_fixes=k, photo_fixes=photos,
                manual_all_usd=money(manual), manual_per_request_usd=money(manual // 75),
                retry_spend_usd=money(retries), per_recovered_usd=money(retries // 10),
                avoided_usd=money(avoided), avoided_per_recovery_usd=money(avoided // 10),
                remaining_usd=money(remaining), total_usd=money(final),
                extra_vs_manual_usd=money(delta),
                cheaper_per_unit=retries * 75 < manual * 10,
                total_vs_manual='more' if delta > 0 else 'less' if delta < 0 else 'tie')


def replay(source=SOURCE):
    with source.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != COLUMNS:
            raise ValueError('Unexpected columns')
        records = list(reader)
    cases = {}
    for raw in records:
        if None in raw or None in raw.values():
            raise ValueError('Row has missing or extra cells')
        k, m = int(raw['plans']), int(raw['minutes'])
        item = compare(k, m)
        if (m, k) in cases:
            raise ValueError('Repeated case')
        expected = [k, 10 - k, 75, 10, 60, m, 30, Decimal(m) / 2,
                    item['retry_spend_usd'], item['per_recovered_usd'], item['avoided_usd'],
                    item['total_usd'], -Decimal(item['extra_vs_manual_usd'])]
        if any(Decimal(value) != Decimal(want) for value, want in zip(raw.values(), expected, strict=True)):
            raise ValueError(f'Check original bill for {k} plans and {m} minutes')
        cases[m, k] = item
    if len(cases) != len(DURATIONS) * 11:
        raise ValueError('Incomplete set of cases')
    return [cases[index] for index in sorted(cases)]


def emit(stream):
    cases = replay()
    writer = csv.DictWriter(stream, fieldnames=cases[0].keys(), lineterminator='\n')
    writer.writeheader()
    writer.writerows(cases)


if __name__ == '__main__':
    emit(sys.stdout)
