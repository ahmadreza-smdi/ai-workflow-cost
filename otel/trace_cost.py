"""Convert a small, complete OTLP/JSON export into an attempt ledger. Python 3.10+."""
import argparse
import csv
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

FIELDS = 'result_id attempt_id outcome model_cost tool_cost review_cost other_cost'.split()
ATTEMPTS = 'result_id attempt_id trace_id expected_calls outcome tool_cost review_cost other_cost'.split()
RATES = 'provider model currency input_per_million cached_per_million output_per_million'.split()
U = 'gen_ai.usage.'
INPUT, OUTPUT, CACHE = [U + k for k in ('input_tokens', 'output_tokens', 'cache_read.input_tokens')]
OPERATIONS = ('chat', 'generate_content', 'text_completion')
LIMIT = 64 * 1024 * 1024
SCALE = 10**9


def check(ok, why):
    if not ok:
        raise ValueError(why)


def read(path):
    with Path(path).open('rb') as f:
        b = f.read(LIMIT + 1)
    check(0 < len(b) <= LIMIT, 'empty input or file exceeds 64 MiB')
    return b.decode('utf-8-sig')


def table(path, fields):
    reader = csv.reader(io.StringIO(read(path), newline=""), strict=True)
    check(next(reader, None) == fields, 'expected CSV header ' + ','.join(fields))
    for line, row in enumerate(reader, 2):
        check(len(row) == len(fields) and all(v and v == v.strip() for v in row),
              f'missing, extra or padded CSV field on line {line}')
        yield dict(zip(fields, row))


def count(value):
    check(type(value) in (str, int) and re.fullmatch(r'0|[1-9][0-9]{0,18}', str(value))
          and int(value) < 2**63, 'expected a nonnegative int64')
    return int(value)


def scaled(value, places):
    check(re.fullmatch(r'(?:0|[1-9][0-9]{0,11})(?:\.[0-9]{1,' + str(places) + '})?', value),
          f'expected a nonnegative amount with at most {places} decimal places')
    left, _, right = value.partition('.')
    return int(left + right.ljust(places, '0'))


def amount(units):
    return f'{units // SCALE}.{units % SCALE:09d}'


def unique(items):
    result = {}
    for key, value in items:
        check(key not in result, 'duplicate JSON key')
        result[key] = value
    return result


def vector(d, key, required=True):
    check(isinstance(d, dict), 'expected an object')
    seq = d.get(key, [])
    check(isinstance(seq, list) and (seq or not required)
          and all(isinstance(x, dict) for x in seq), 'invalid or missing ' + key)
    return seq


def ident(value, width):
    check(isinstance(value, str) and len(value) == width
          and re.fullmatch('[a-fA-F0-9]+', value) and int(value, 16), 'invalid trace or span ID')
    return value.lower()


def attributes(span):
    attrs = {}
    seen = set()
    for entry in vector(span, 'attributes', False):
        name = entry.get('key')
        check(isinstance(name, str) and name and name not in seen, 'invalid or duplicate attribute')
        seen.add(name)
        if name.startswith(U):
            check(name in (INPUT, OUTPUT, CACHE), 'unsupported usage field, check the pricing scope')
            value = entry.get('value')
            check(isinstance(value, dict) and list(value) == ['intValue'], 'usage must be an intValue')
            attrs[name] = count(value['intValue'])
        elif name in ('gen_ai.operation.name', 'gen_ai.provider.name', 'gen_ai.response.model'):
            value = entry.get('value')
            check(isinstance(value, dict) and list(value) == ['stringValue']
                  and isinstance(value['stringValue'], str) and value['stringValue'].strip(),
                  'invalid operation, provider or model attribute')
            attrs[name] = value['stringValue']
    return attrs


def invalid_number(_):
    raise ValueError('invalid JSON number')


def traces(path):
    text = read(path)
    lines = text.splitlines() if Path(path).suffix.lower() == '.jsonl' else [text]
    data = defaultdict(dict)
    for line in lines:
        doc = json.loads(line, object_pairs_hook=unique, parse_constant=invalid_number)
        for group in vector(doc, 'resourceSpans'):
            for scope in vector(group, 'scopeSpans'):
                for span in vector(scope, 'spans'):
                    tid = ident(span.get('traceId'), 32)
                    sid = ident(span.get('spanId'), 16)
                    check(sid not in data[tid], 'duplicate span in a trace')
                    check(count(span.get('droppedAttributesCount', 0)) == 0, 'dropped span attributes')
                    parent = span.get('parentSpanId', '')
                    data[tid][sid] = (ident(parent, 16) if parent != '' else '',
                                      span.get('kind'), attributes(span))
    check(data, 'no spans')
    return data


def tariff(path):
    prices = {}
    currencies = set()
    for row in table(path, RATES):
        key = row['provider'], row['model']
        check(key not in prices, 'duplicate provider and model')
        check(re.fullmatch('[A-Z]{3}', row['currency']), 'expected a three-letter currency')
        currencies.add(row['currency'])
        # One thousandth of a unit per million tokens is one billionth per token.
        prices[key] = tuple(scaled(row[k], 3) for k in RATES[3:])
    check(len(currencies) == 1, 'provide a single currency for the batch')
    return prices, currencies.pop()


def price(spans, prices, expected):
    roots = [s for s, (parent, _, _) in spans.items() if not parent]
    check(len(roots) == 1, 'expected one root span per trace')
    children = defaultdict(list)
    for sid, (parent, _, _) in spans.items():
        check(not parent or parent in spans, 'missing parent span')
        children[parent].append(sid)
    pending = [(roots[0], False)]
    seen = 0
    totals = Counter()
    summary = None
    while pending:
        sid, inside_call = pending.pop()
        seen += 1
        parent, kind, a = spans[sid]
        op = a.get('gen_ai.operation.name')
        usage = any(k in a for k in (INPUT, OUTPUT, CACHE))
        if op in OPERATIONS:
            check(not inside_call, 'nested inference spans need reconciliation')
            check(type(kind) is int and kind == 3, 'expected an inference CLIENT span')
            key = a.get('gen_ai.provider.name'), a.get('gen_ai.response.model')
            check(key in prices, 'no rate for provider and response model')
            full, cached, output = prices[key]
            check(INPUT in a and OUTPUT in a, 'missing input or output count')
            check(CACHE in a or full == cached, 'supply a verified cache count, including zero')
            hits = a.get(CACHE, 0)
            check(hits <= a[INPUT], 'cached inputs exceed total inputs')
            cost = (a[INPUT] - hits) * full + hits * cached + a[OUTPUT] * output
            totals.update(calls=1, inputs=a[INPUT], outputs=a[OUTPUT], model=cost)
            inside_call = True
        elif op == 'invoke_agent':
            check(not parent, 'only a single root agent is supported')
            if usage:
                check(INPUT in a and OUTPUT in a, 'partial agent summary')
                summary = a
        else:
            check(op in (None, 'execute_tool') and not usage, 'unrecognized operation or usage')
            check('gen_ai.response.model' not in a, 'model without inference operation')
        pending.extend((child, inside_call) for child in children[sid])
    check(seen == len(spans), 'unreachable spans or parent cycle')
    check(expected > 0 and totals['calls'] == expected, 'expected call count differs')
    if summary is not None:
        check((summary[INPUT], summary[OUTPUT]) == (totals['inputs'], totals['outputs']),
              'agent totals differ from call totals')
        if CACHE in summary:
            check(all(CACHE in a for _, _, a in spans.values()
                      if a.get('gen_ai.operation.name') in OPERATIONS)
                  and summary[CACHE] == sum(a.get(CACHE, 0) for _, _, a in spans.values()
                                             if a.get('gen_ai.operation.name') in OPERATIONS),
                  'cannot reconcile cached tokens in agent summary')
        totals['agent_summaries_excluded'] += 1
    check(totals['model'] < 10**12 * SCALE, 'attempt cost exceeds ledger range')
    return totals


def convert(export, attempts, rates):
    data = traces(export)
    prices, currency = tariff(rates)
    ledger, seen, accepted, results = [], set(), set(), set()
    sums = Counter()
    for i, row in enumerate(table(attempts, ATTEMPTS), 1):
        check(i <= 100000, 'too many attempts')
        task, step, outcome = row['result_id'], row['attempt_id'], row['outcome']
        for token in (task, step):
            check(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,63}', token), 'use short opaque task IDs')
        check((task, step) not in seen and task not in accepted, 'duplicate or post-acceptance attempt')
        seen.add((task, step))
        results.add(task)
        check(outcome in ('accepted', 'rejected', 'error'), 'invalid outcome')
        if outcome == 'accepted':
            accepted.add(task)
        trace = ident(row['trace_id'], 32)
        check(trace in data, 'missing or reused trace')
        values = price(data.pop(trace), prices, count(row['expected_calls']))
        sums.update(values)
        overhead = [scaled(row[f], 9) for f in FIELDS[4:]]
        sums['overhead'] += sum(overhead)
        ledger.append([task, step, outcome, amount(values['model']), *map(amount, overhead)])
    check(not data, 'unmapped trace')
    total = sums['model'] + sums['overhead']
    n = len(accepted)
    return ledger, dict(currency=currency, attempts=len(ledger), results=len(results),
                        accepted=n, calls=sums['calls'], input_tokens=sums['inputs'],
                        output_tokens=sums['outputs'], model_cost=amount(sums['model']),
                        agent_summaries_excluded=sums['agent_summaries_excluded'],
                        total_cost=amount(total),
                        cost_per_accepted_result=amount((2 * total + n) // (2 * n)) if n else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('export', 'attempts', 'rates'):
        parser.add_argument(field, type=Path)
    parser.add_argument('--ledger', type=Path, help='write a new CSV, refusing to overwrite')
    args = parser.parse_args()
    try:
        ledger, report = convert(args.export, args.attempts, args.rates)
        if args.ledger:
            with args.ledger.open('x', newline='', encoding='utf-8') as f:
                csv.writer(f, lineterminator='\n').writerows([FIELDS, *ledger])
    except json.JSONDecodeError as exc:
        print(f'Invalid JSON at line {exc.lineno}, column {exc.colno}', file=sys.stderr)
        return 2
    except (OSError, UnicodeError, csv.Error, RecursionError):
        print('Cannot read input or create a new ledger. Check paths and UTF-8 data.', file=sys.stderr)
        return 2
    except ValueError as exc:
        print('Check input:', exc, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
