"""Bounds on correct-to-wrong predictions on the same single-label cases."""
import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path


def bounds(n, old, new, changed=None, *, binary=False, changed_wrong=None):
    """Return all feasible loss counts as one closed integer interval."""
    data = (n, old, new) if changed is None else (n, old, new, changed)
    if any(type(x) is not int for x in data) or type(binary) is not bool:
        raise ValueError("Use whole case counts and a binary flag.")
    if n <= 0 or any(x < 0 or x > n for x in data[1:]):
        raise ValueError("Check batch size and counts.")
    delta = new - old
    if changed_wrong is not None:
        if (type(changed_wrong) is not int or changed is None or
                not 0 <= changed_wrong <= changed or (binary and changed_wrong)):
            raise ValueError("Check wrong-to-other-wrong changes and total changes.")
    low, high = max(0, -delta), min(old, n-new)
    if changed is not None:
        low = max(low, changed + old - n)
        high = min(high, (changed - delta) // 2)
        if binary or changed_wrong is not None:
            twice = changed - (changed_wrong or 0) - delta
            low = max(low, (twice + 1) // 2)
            high = min(high, twice // 2)
    if low > high:
        raise ValueError("No matching table. Check changed labels and label count.")
    return dict(cases=n, old_correct=old, new_correct=new,
                loss_min=low, loss_max=high, fix_min=low+delta, fix_max=high+delta)


def scenario(row, fix=100, loss=125, allowance=100):
    """Integer units. Both extremes include the matching number of fixes."""
    if any(type(x) is not int or x < 0 for x in (fix, loss, allowance)):
        raise ValueError("Use nonnegative integer values and a whole allowance.")
    values = [row['fix_'+k]*fix - row['loss_'+k]*loss for k in ('min', 'max')]
    status = ('within' if row['loss_max'] <= allowance else
              'over' if row['loss_min'] > allowance else 'unresolved')
    return dict(value_min=min(values), value_max=max(values), allowance_status=status)


def score(pairs):
    """Rows are triples of a single agreed label and two predicted labels."""
    c = Counter()
    for truth, old, new in pairs:
        if any(not isinstance(v, str) or not v.strip() or v != v.strip()
               for v in (truth, old, new)):
            raise ValueError("Use nonblank labels with no outer whitespace.")
        c['cases'] += 1
        c['old_correct'] += old == truth
        c['new_correct'] += new == truth
        c['changed'] += new != old
        c['losses'] += old == truth != new
        c['fixes'] += old != truth == new
        c['wrong_to_other_wrong'] += len({old, new, truth}) == 3
    if not c['cases']:
        raise ValueError("Empty comparison.")
    return dict(c)


def compare_files(before, after):
    """Align predictions by case ID, guarding against omissions and rubric drift."""
    def read(path):
        result = {}
        with Path(path).open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.reader(stream, strict=True)
            if next(rows, []) != ['id', 'truth', 'prediction']:
                raise ValueError("Expected id,truth,prediction")
            for row in rows:
                if len(row) != 3 or not re.fullmatch(r"[A-Za-z0-9._-]{1,100}", row[0]):
                    raise ValueError("Invalid row or case ID.")
                key, actual, label = row
                if key in result:
                    raise ValueError("Duplicate case ID.")
                result[key] = (actual, label)
        return result

    a, b = read(before), read(after)
    if a.keys() != b.keys():
        raise ValueError("The case IDs differ.")
    if any(a[k][0] != b[k][0] for k in a):
        raise ValueError("Reference labels differ.")
    return score((a[k][0], a[k][1], b[k][1]) for k in a)


def cli():
    p = argparse.ArgumentParser(description=__doc__)
    modes = p.add_subparsers(dest='mode', required=True)
    s = modes.add_parser("counts")
    for field in ('cases', 'old', 'new'):
        s.add_argument(field, type=int)
    s.add_argument('--changed', type=int)
    s.add_argument('--changed-wrong', type=int, help='label changed but still wrong')
    s.add_argument('--binary', action='store_true')
    t = modes.add_parser('match')
    t.add_argument('before')
    t.add_argument('after')
    for parser in (s, t):
        parser.add_argument('--fix', type=int, default=100, help='units per fix')
        parser.add_argument('--loss', type=int, default=125, help='units per loss')
        parser.add_argument('--allowance', type=int, default=100)
    a = p.parse_args()
    try:
        if a.mode == 'counts':
            r = bounds(a.cases, a.old, a.new, a.changed, binary=a.binary,
                       changed_wrong=a.changed_wrong)
        else:
            r = compare_files(a.before, a.after)
            for k in ('min', 'max'):
                r['loss_'+k], r['fix_'+k] = r['losses'], r['fixes']
        out = scenario(r, a.fix, a.loss, a.allowance)
        print(json.dumps(dict(**r, **out, fix_value=a.fix, loss_cost=a.loss,
                              loss_allowance=a.allowance), indent=2))
    except (ValueError, OSError, csv.Error) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    cli()
