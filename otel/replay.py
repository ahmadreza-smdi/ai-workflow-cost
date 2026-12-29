"""Reproduce the 32 accounting scenarios in the bundled fictional example."""
import csv
import io
import itertools
from decimal import Decimal
from pathlib import Path
import sys

import trace_cost as tc

ROOT = Path(__file__).resolve().parent


def scenarios():
    totals = []
    for plan in ('A', 'B'):
        ledger, report = tc.convert(ROOT / (plan + '.json'), ROOT / (plan + '-attempts.csv'),
                                    ROOT / 'rates.csv')
        with (ROOT / (plan + '-ledger.csv')).open(encoding='utf-8', newline='') as f:
            if list(csv.reader(f)) != [tc.FIELDS, *ledger]:
                raise ValueError('ledger differs from the checked example')
        if report['accepted'] != 3 or report['agent_summaries_excluded'] != (5 if plan == 'A' else 0):
            raise ValueError('expected three accepted quotes and the original summaries')
        totals.append(Decimal(report['total_cost']))
        if plan == 'A':
            charges = [Decimal(r[3]) for r in ledger]
            names = [r[0] + '-' + r[1] for r in ledger]
    a, b = totals
    # In A each summary covers one attempt with a single rate card. Including
    # that layer again duplicates the attempt's entire model charge.
    for flags in itertools.product((0, 1), repeat=len(charges)):
        extra = sum((x for x, flag in zip(charges, flags) if flag), Decimal(0))
        winner = 'tie' if a + extra == b else 'A' if a + extra < b else 'B'
        yield dict(summaries=sum(flags), counted_again=' '.join(k for k, v in zip(names, flags) if v),
                   extra_usd=f'{extra:.3f}', apparent_A_usd=f'{a + extra:.3f}',
                   B_usd=f'{b:.3f}', apparent_lower_cost=winner)


def render():
    stream = io.StringIO()
    rows = list(scenarios())
    writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


if __name__ == '__main__':
    sys.stdout.write(render())
