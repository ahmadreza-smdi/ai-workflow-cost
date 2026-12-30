"""Rebuild the two aggregate CSVs from the original BANKING77 data."""
import argparse
import csv
import io
import sys
from collections import Counter, defaultdict
from pathlib import Path

from flips import bounds, scenario, score

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'paired'))
from reproduce import inputs, predict  # noqa: E402


def interval(cases, have_changes):
    r = score(cases)
    return bounds(r['cases'], r['old_correct'], r['new_correct'],
                  r['changed'] if have_changes else None)


def calculate(data):
    train, test = inputs(data)
    before, _ = predict(train, test, True)
    after, _ = predict(train, test, False)
    frequency = Counter(seq for seq, _ in test)
    limits, topics = [], []
    for sample in ('all', 'unique_wording'):
        groups = defaultdict(list)
        for (seq, truth), old, new in zip(test, before, after, strict=True):
            if sample == 'all' or frequency[seq] == 1:
                groups[truth].append((truth, old, new))
        batch = sum(groups.values(), [])
        actual = score(batch)
        for topic, cases in sorted(groups.items()):
            r = score(cases)
            full, part = interval(cases, True), interval(cases, False)
            topics.append(dict(sample=sample, topic=topic, **r,
                               totals_min=part['loss_min'], totals_max=part['loss_max'],
                               changes_min=full['loss_min'], changes_max=full['loss_max']))
        for method in ('totals', 'by_topic', 'changes', 'changes_by_topic', 'matched'):
            if method == 'matched':
                b = interval(batch, True)
                for k in ('min', 'max'):
                    b['loss_'+k] = actual['losses']
                    b['fix_'+k] = actual['fixes']
            else:
                parts = groups.values() if 'topic' in method else [batch]
                b = Counter()
                for part in parts:
                    b.update(interval(part, 'changes' in method))
            limits.append(dict(sample=sample, evidence=method, **b, **scenario(b)))
    return {'limits.csv': limits, 'topics.csv': topics}


def serialize(rows):
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode()


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path, help='directory with original train.csv and test.csv')
    p.add_argument('--out', type=Path, help='optional NEW directory, otherwise check included tables')
    args = p.parse_args()
    rebuilt = calculate(args.source)
    if args.out:
        args.out.mkdir(exist_ok=False)
    for name, results in rebuilt.items():
        data = serialize(results)
        if args.out:
            (args.out / name).write_bytes(data)
        elif (ROOT / name).read_bytes().replace(b'\r\n', b'\n') != data:
            raise SystemExit('Mismatch in '+name)
        print(name, len(results), 'rows')
