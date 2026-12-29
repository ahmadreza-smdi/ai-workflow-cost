"""Run with python3 -B -m unittest -v test_trace_cost in this folder."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import replay
import trace_cost as tc


ROOT = Path(__file__).resolve().parent


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


class Counts(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.export = self.root / 'test.json'
        self.attempts = self.root / 'test.csv'
        self.rates = self.root / 'prices.csv'
        self.ledger = self.root / 'results.csv'
        self.doc = json.loads(read('A.json'))
        self.spans = self.doc['resourceSpans'][0]['scopeSpans'][0]['spans']
        self.first = self.spans[1]
        self.a = read('A-attempts.csv')
        self.p = read('rates.csv')

    def save(self):
        self.export.write_text(json.dumps(self.doc), encoding='utf-8')
        self.attempts.write_text(self.a, encoding='utf-8')
        self.rates.write_text(self.p, encoding='utf-8')

    def run_tool(self):
        self.save()
        return tc.convert(self.export, self.attempts, self.rates)[1]

    def attr(self, key, index=1):
        return next(v for v in self.spans[index]['attributes'] if v['key'] == key)

    def cli(self):
        return subprocess.run([sys.executable, '-B', str(ROOT / 'trace_cost.py'), str(self.export),
                               str(self.attempts), str(self.rates), '--ledger', str(self.ledger)],
                              capture_output=True, check=False)

    def test_examples(self):
        for plan, expected in [('A', ('0.540000000', '0.500000000', 6, 5)),
                               ('B', ('0.900000000', '0.620000000', 5, 0))]:
            ledger, r = tc.convert(ROOT / (plan+'.json'), ROOT / (plan+'-attempts.csv'), ROOT / 'rates.csv')
            self.assertEqual((r['model_cost'], r['cost_per_accepted_result'], r['calls'],
                              r['agent_summaries_excluded']), expected)
            self.assertEqual((r['attempts'], r['results'], r['accepted']), (5, 4, 3))
            self.assertEqual([tc.FIELDS, *ledger], list(csv.reader(read(plan+'-ledger.csv').splitlines())))

    def test_subsets(self):
        self.assertEqual(replay.render(), read('scenarios.csv'))
        rows = list(replay.scenarios())
        self.assertEqual(len(set(r['counted_again'] for r in rows)), 32)
        self.assertEqual(Counter(r['apparent_lower_cost'] for r in rows), dict(A=22, tie=3, B=7))

    def test_zero_success(self):
        self.a = self.a.replace('accepted', 'rejected')
        self.assertIsNone(self.run_tool()['cost_per_accepted_result'])

    def test_all_zero(self):
        self.a = self.a.splitlines()[0] + '\n' + '\n'.join(
            ','.join(r.split(',')[:5]) + ',0,0,0' for r in self.a.splitlines()[1:])
        self.p = self.p.replace(',10,2,30', ',0,0,0')
        self.assertEqual(self.run_tool()['cost_per_accepted_result'], '0.000000000')

    def test_integer_tokens_and_unordered_spans(self):
        self.attr(tc.INPUT)['value']['intValue'] = 8000
        self.spans.reverse()
        self.assertEqual(self.run_tool()['cost_per_accepted_result'], '0.500000000')

    def test_unknown_attributes_not_charged(self):
        self.first['attributes'].append(dict(key='unrelated', value=dict(stringValue='demo')))
        self.assertEqual(self.run_tool()['total_cost'], '1.500000000')

    def test_ledger_creation_and_no_overwrite(self):
        self.save()
        out = self.cli()
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout)['accepted'], 3)
        self.assertEqual(self.ledger.read_text(encoding='utf-8'), read('A-ledger.csv'))
        self.ledger.write_text('leave this intact', encoding='utf-8')
        self.assertEqual(self.cli().returncode, 2)
        self.assertEqual(self.ledger.read_text(encoding='utf-8'), 'leave this intact')

    def test_jsonl_split(self):
        spans = self.spans[:]
        self.save()
        lines = []
        for v in spans:
            self.spans[:] = [v]
            lines.append(json.dumps(self.doc))
        self.export = self.export.with_suffix('.jsonl')
        self.export.write_text('\n'.join(lines), encoding='utf-8')
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['total_cost'], '1.500000000')

    def test_bad_json(self):
        self.save()
        for text in ['{"resourceSpans":null,"resourceSpans":[]}', '{', '[]', '{}', 'NaN']:
            with self.subTest(text=text):
                self.export.write_text(text, encoding='utf-8')
                self.assertEqual(self.cli().returncode, 2)
                self.assertFalse(self.ledger.exists())

    def test_no_sensitive_values_in_error(self):
        self.attr('gen_ai.response.model')['value']['stringValue'] = 'SENSITIVE123'
        self.save()
        result = self.cli()
        self.assertEqual(result.returncode, 2)
        self.assertNotIn(b'SENSITIVE123', result.stderr + result.stdout)
        self.assertFalse(self.ledger.exists())

    def test_bad_inputs(self):
        for key in (tc.INPUT, tc.OUTPUT, tc.CACHE):
            for bad in (True, -3, 0.123, '0.1', '03', 'NaN', ' 0', str(2**63)):
                with self.subTest(key=key, bad=bad):
                    self.attr(key)['value']['intValue'] = bad
                    with self.assertRaises(ValueError):
                        self.run_tool()
                    self.attr(key)['value']['intValue'] = str({tc.INPUT:8000, tc.OUTPUT:800, tc.CACHE:4000}[key])

    def test_same_price_cache_omitted(self):
        for s in self.spans:
            s['attributes'] = [v for v in s['attributes'] if v['key'] != tc.CACHE]
        self.p = self.p.replace(',10,2,30', ',10,10,30')
        self.assertEqual(self.run_tool()['total_cost'], '1.740000000')

    def test_nano_precision(self):
        self.p = self.p.replace(',10,2,30', ',0.001,0.001,0.001')
        self.assertEqual(self.run_tool()['model_cost'], '0.000066000')

    def test_missing_totals_allowed(self):
        for i in [0, 3, 5, 7, 9]:
            self.spans[i]['attributes'] = [v for v in self.spans[i]['attributes'] if not v['key'].startswith(tc.U)]
        self.assertEqual(self.run_tool()['agent_summaries_excluded'], 0)
        self.assertEqual(self.run_tool()['model_cost'], '0.540000000')

    def test_trace_case_insensitive(self):
        self.first['traceId'] = self.first['traceId'].upper()
        self.assertEqual(self.run_tool()['calls'], 6)

    def test_half_up(self):
        self.a = self.a.replace('0.12,0', '0.12,0.000000001', 1)
        self.a = self.a.replace('accepted', 'error', 1)
        self.assertEqual(self.run_tool()['cost_per_accepted_result'], '0.750000001')


def reject(name, modify):
    def test(self):
        modify(self)
        with self.assertRaises(ValueError):
            self.run_tool()
    setattr(Counts, 'test_reject_' + name, test)


reject('duplicate_span', lambda x: x.spans.append(x.first))
reject('missing_call', lambda x: x.spans.pop(1))
reject('orphan', lambda x: x.first.update(parentSpanId='1'*16))
reject('cycle', lambda x: x.first.update(parentSpanId=x.first['spanId']))
reject('nested_inference', lambda x: x.first.update(parentSpanId=x.spans[2]['spanId']))
reject('two_roots', lambda x: x.first.pop('parentSpanId'))
reject('invalid_kind', lambda x: x.first.update(kind=2))
reject('zero_id', lambda x: x.first.update(spanId='0'*16))
reject('dropped', lambda x: x.first.update(droppedAttributesCount=1))
reject('extra_usage', lambda x: x.first['attributes'].append(dict(key=tc.U+'cache_write.input_tokens', value=dict(intValue='3'))))
reject('bad_usage', lambda x: x.attr(tc.INPUT)['value'].update(extra='1'))
reject('usage_twice', lambda x: x.first['attributes'].append(x.attr(tc.INPUT)))
reject('missing_output', lambda x: x.first['attributes'].remove(x.attr(tc.OUTPUT)))
reject('unverified_cache', lambda x: x.first['attributes'].remove(x.attr(tc.CACHE)))
reject('excess_cache', lambda x: x.attr(tc.CACHE)['value'].update(intValue=9000))
reject('agent_cache', lambda x: x.attr(tc.CACHE, 0)['value'].update(intValue=9000))
reject('agent_usage', lambda x: x.attr(tc.INPUT, 0)['value'].update(intValue=3))
reject('partial_summary', lambda x: x.spans[0]['attributes'].remove(x.attr(tc.OUTPUT, 0)))
reject('unknown_model', lambda x: x.attr('gen_ai.response.model')['value'].update(stringValue='other'))
reject('unknown_operation', lambda x: x.attr('gen_ai.operation.name')['value'].update(stringValue='batch'))
reject('mixed_currency', lambda x: setattr(x, 'p', x.p + 'test,other,AED,1,1,1\n'))
reject('repeated_price', lambda x: setattr(x, 'p', x.p + x.p.splitlines()[1]))
reject('excess_precision', lambda x: setattr(x, 'p', x.p.replace('10,', '10.1234,')))
reject('negative_price', lambda x: setattr(x, 'p', x.p.replace('10,', '-10,')))
reject('zero_attempts', lambda x: setattr(x, 'a', x.a.splitlines()[0]))
reject('missing_manifest_row', lambda x: setattr(x, 'a', '\n'.join(x.a.splitlines()[:-1])))
reject('reused_trace', lambda x: setattr(x, 'a', x.a.replace('a'*30+'02', 'a'*30+'01')))
reject('incorrect_call_count', lambda x: setattr(x, 'a', x.a.replace(',2,accepted', ',1,accepted')))
reject('ambiguous_retry', lambda x: setattr(x, 'a', x.a.replace('rejected', 'accepted')))
reject('duplicate_attempt', lambda x: setattr(x, 'a', x.a.replace('retry', 'first')))
reject('ungraded', lambda x: setattr(x, 'a', x.a.replace('accepted', 'pending')))
reject('split_cost', lambda x: setattr(x, 'a', x.a.replace('0.012', '"0.0\n12"', 1)))
reject('model_without_operation', lambda x: x.first['attributes'].remove(x.attr('gen_ai.operation.name')))
reject('formula', lambda x: setattr(x, 'a', x.a.replace('Q1', '=Q1')))
reject('missing_tool_cost', lambda x: setattr(x, 'a', x.a.replace(',0.012,', ',,')))
reject('unknown_amount', lambda x: setattr(x, 'a', x.a.replace(',0.012,', ',1e-2,')))

if __name__ == '__main__':
    unittest.main()
