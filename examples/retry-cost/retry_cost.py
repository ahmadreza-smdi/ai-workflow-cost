"""Replay a capped retry policy from aggregate four-trial patterns. Python 3.10+, offline."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F
import hashlib
import io
import itertools
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
AGENTS = ('claude-3-7-sonnet-20250219', 'gpt-4.1-2025-04-14', 'gpt-4.1-mini-2025-04-14', 'o4-mini-2025-04-16')
ORDERS = list(itertools.permutations(range(4)))


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def number(s, digits):
    need(re.fullmatch(r'[0-9]{1,7}' + (r'(?:\.[0-9]{1,2})?' if digits else ''), s), 'Check number format')
    val = F(s)
    need(val <= 1000000, 'Input limit is one million')
    return val


def checked(price, hourly, seconds):
    return price + seconds * hourly / 3600


def incremental(failed, recovered, attempt, manual):
    need(failed == int(failed) and recovered == int(recovered), "Expected whole task counts")
    need(all(F(x) >= 0 for x in (failed, recovered, attempt, manual)) and recovered <= failed,
         'Check costs and task counts')
    return recovered * manual - failed * attempt


def threshold(failed, attempt, manual):
    """Minimum integer recovery count for strictly positive savings. None if unattainable."""
    need(failed >= 0 and failed == int(failed) and min(attempt, manual) >= 0, 'Check counts and prices')
    if not manual:
        return None
    least = (F(failed)*attempt)//manual + 1
    return least if least <= failed else None


def load():
    table = {a: {} for a in AGENTS}
    with (HERE/'patterns.csv').open(encoding='utf-8', newline='') as stream:
        rows = csv.DictReader(stream)
        need(rows.fieldnames == ['configuration', 'pass_mask', 'tasks'], 'Unexpected columns')
        for r in rows:
            key, mask = r['configuration'], r['pass_mask']
            need(key in table and re.fullmatch('[01]{4}', mask) and mask not in table[key], 'Bad mask or duplicate')
            need(re.fullmatch(r'[0-9]{1,3}', r['tasks']) and None not in r, 'Unexpected count')
            table[key][mask] = int(r['tasks'])
    for counts in table.values():
        need(len(counts) == 16 and sum(counts.values()) == 114, 'Expected 16 patterns and 114 tasks')
    return table


def verify_sources(folder):
    """Optional independent rebuild from the four original files, without writing benchmark content."""
    table, roster = load(), None
    sources = json.loads((HERE/'sources.json').read_text(encoding='utf-8'))
    need(len(sources) == 4, 'Expected four configurations')
    for key, source in zip(AGENTS, sources, strict=True):
        name = source['url'].rsplit('/', 1)[-1]
        need(re.fullmatch('[a-z0-9._-]+', name) and name.startswith(key+'_'), 'Unexpected filename')
        raw = (folder/name).read_bytes()
        need(len(raw) == source['bytes'] and hashlib.sha256(raw).hexdigest() == source['sha256'], 'Wrong archive')
        data = json.loads(raw)
        info = data['info']
        need(info['agent_info']['llm'] == key and info['num_trials'] == 4
             and info['environment_info']['domain_name'] == 'telecom'
             and info['user_info']['llm'] == 'gpt-4.1-2025-04-14', 'Unexpected configuration')
        tasks = {r['id']: r for r in data['tasks']}
        need(len(tasks) == len(data['tasks']) == 114 and roster in (None, tasks), 'Unexpected tasks')
        roster = tasks
        results = {task: {} for task in tasks}
        for row in data['simulations']:
            task, trial, score = row['task_id'], row['trial'], row['reward_info']['reward']
            need(task in tasks and type(trial) is int and trial in range(4) and trial not in results[task],
                 'Check trial keys')
            need(type(score) in (float, int) and score in (0, 1), 'Expected binary score')
            results[task][trial] = str(int(score))
        need(all(len(v) == 4 for v in results.values()), 'Missing trials')
        actual = Counter(''.join(v[i] for i in range(4)) for v in results.values())
        need(actual == Counter(table[key]), 'Pattern counts differ')
    print('Matched 1,824 binary outcomes across 114 simulated tasks in four configurations.')


def replay(counts, order):
    """Every task starts fresh. Stop at the first recorded pass, with a common cap per batch."""
    need(sorted(order) == list(range(4)), 'Invalid order')
    active = counts.copy()
    calls = 0
    yield 0, 0, sum(active.values())
    for cap, index in enumerate(order, 1):
        calls += sum(active.values())
        active = {mask: n for mask, n in active.items() if mask[index] == '0'}
        yield cap, calls, sum(active.values())


def batches(table):
    for agent, counts in table.items():
        for order in ORDERS:
            for cap, calls, left in replay(counts, order):
                yield dict(configuration=agent, order='-'.join(map(str, order)), cap=cap,
                           attempts=calls, tasks_passed=114-left, handoffs=left)


def pair_rows(table):
    for agent, counts in table.items():
        for first, second in itertools.permutations(range(4), 2):
            n = sum(qty for mask, qty in counts.items() if mask[first] == '0')
            k = sum(qty for mask, qty in counts.items() if mask[first] == '0' and mask[second] == '1')
            yield dict(configuration=agent, first=first, second=second, retries=n, recovered=k,
                       savings_cents_0s=800*k-100*n, savings_cents_6s=800*k-102*n)


def summary(rows, attempt, manual):
    """Compare the ratio of sums with the mean batch bill for the same 114 tasks."""
    for agent in AGENTS:
        prev_left, prev_bill = None, None
        for cap in range(5):
            group = [r for r in rows if r['configuration'] == agent and r['cap'] == cap]
            need(len(group) == 24 and len({v['order'] for v in group}) == 24, 'Expected all trial orders')
            calls = F(sum(v['attempts'] for v in group), 24)
            left = F(sum(v['handoffs'] for v in group), 24)
            bill = calls*attempt + left*manual
            extra = prev_left - left if cap else None
            yield dict(configuration=agent, cap=cap, checked_cost=attempt, handoff_price=manual,
                       mean_calls=calls, mean_passes=114-left, mean_handoffs=left, mean_bill=bill,
                       extra_passes=extra, break_even_handoff=prev_left*attempt/extra if extra else None,
                       savings_vs_previous=prev_bill-bill if cap else None)
            prev_left, prev_bill = left, bill


def encode(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode('utf-8')


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--write', action='store_true', help='Regenerate orders.csv, bills.csv and pairs.csv')
    mode.add_argument('--verify-sources', type=Path, help='Directory containing the four original JSON files')
    mode.add_argument('--prices', nargs=4, metavar=('CALL', 'SECONDS', 'HOURLY', 'HANDOFF'))
    mode.add_argument('--batch', nargs=6, metavar=('FAILED', 'RECOVERED', 'CALL', 'SECONDS', 'HOURLY', 'HANDOFF'))
    args = parser.parse_args()
    if args.verify_sources:
        return verify_sources(args.verify_sources)
    if args.prices or args.batch:
        raw = args.prices or args.batch
        price, seconds, hourly, manual = (number(v, i != 1) for i, v in enumerate(raw[-4:]))
        attempt = checked(price, hourly, seconds)
        if args.batch:
            failed, recovered = (number(s, False) for s in raw[:2])
            need(failed > 0, 'At least one failed task required')
            print('Savings on one retry per failed task:', incremental(failed, recovered, attempt, manual))
            print('Minimum recoveries to save:', threshold(failed, attempt, manual) or 'unattainable')
        else:
            print(encode(list(summary(list(batches(load())), attempt, manual))).decode(), end='')
        return
    rows = list(batches(load()))
    results = [v for seconds in (0, 6) for v in summary(rows, checked(F(1), F(12), seconds), F(8))]
    for file, values in [('orders.csv', rows), ('bills.csv', results), ('pairs.csv', list(pair_rows(load())))]:
        path = HERE / file
        if args.write:
            path.write_bytes(encode(values))
        else:
            need(path.read_bytes() == encode(values), 'Mismatch in ' + file)
    print('Verified 480 cap and order combinations, 48 ordered pairs and 40 illustrative batch bills.')


if __name__ == '__main__':
    try:
        run()
    except ValueError as exc:
        raise SystemExit(str(exc))
