from collections import Counter
import csv
from fractions import Fraction as F
import math
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import retry_cost as c


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.counts = c.load()
        cls.rows = list(c.batches(cls.counts))

    def test_histograms(self):
        expected = [[34,17,10,24,29], [57,14,9,12,22], [36,18,18,22,20], [46,15,12,11,30]]
        for masks, hist in zip(self.counts.values(), expected, strict=True):
            self.assertEqual([sum(n for k,n in masks.items() if k.count('1') == s)
                              for s in range(5)], hist)

    def test_finite_draw(self):
        for key,masks in self.counts.items():
            for cap in range(5):
                group = [r for r in self.rows if r['configuration'] == key and r['cap'] == cap]
                self.assertEqual(len(group), 24)
                numerator = sum(n*math.comb(k.count('0'), cap) for k,n in masks.items())
                self.assertEqual(F(sum(r['handoffs'] for r in group),24), F(numerator,math.comb(4,cap)))

    def test_pairs(self):
        with (c.HERE/'pairs.csv').open(encoding='utf-8') as stream:
            pairs = list(csv.DictReader(stream))
        self.assertEqual(len(pairs),48)
        for p in pairs:
            ordered = [v for v in self.rows if v['configuration'] == p['configuration'] and
                       v['order'].startswith(p['first']+'-'+p['second']+'-') and v['cap'] == 2]
            self.assertEqual(len(ordered),2)
            n,k = int(p['retries']),int(p['recovered'])
            for row in ordered:
                self.assertEqual(row['attempts'],114+n)
                self.assertEqual(row['handoffs'],n-k)
            for s in (0,6):
                a = c.checked(F(1),F(12),s)
                self.assertEqual(c.incremental(n,k,a,8)*100,int(p[f'savings_cents_{s}s']))

    def test_sensitivity(self):
        records = [r for r in self.rows if r['configuration']==c.AGENTS[1]]
        for v in (100,102):
            a = [r['attempts']*v + 800*r['handoffs'] for r in records if r['cap']==1]
            b = [r['attempts']*v + 800*r['handoffs'] for r in records if r['cap']==2]
            diff = [x-y for x,y in zip(a,b,strict=True)]
            self.assertEqual(sum(d>0 for d in diff),10)
            self.assertEqual(sum(d<0 for d in diff),14)
            self.assertEqual(sum(diff)//24,100 if v==100 else -50)

    def test_means(self):
        for cost,expected in [(F(1),[714,713]),(F(102,100),[F('716.28'), F('716.78')])]:
            result = [r for r in c.summary(self.rows,cost,F(8)) if r['configuration']==c.AGENTS[1]]
            self.assertEqual([r['mean_bill'] for r in result[1:3]],expected)
            self.assertEqual(result[2]['extra_passes'],F(19,2))
            self.assertEqual(result[2]['break_even_handoff'],cost*F(150,19))

    def test_zero_cases(self):
        self.assertEqual(list(c.replay({'0000':1},(0,1,2,3)))[-1], (4,4,1))
        self.assertEqual(list(c.replay({'1111':1},(0,1,2,3)))[-1], (4,1,0))
        self.assertEqual(list(c.replay({'0101':2},(0,1,2,3)))[-1], (4,4,0))

    def test_threshold(self):
        for n in range(1,11):
            for attempt in range(7):
                for price in range(9):
                    direct = next((k for k in range(n+1) if n*attempt < k*price),None)
                    self.assertEqual(c.threshold(n,attempt,price),direct)
        self.assertEqual(c.threshold(75,F('1.02'),8),10)
        self.assertEqual(c.threshold(8,1,8),2)

    def test_bad_values(self):
        for v in ('1,2','1e2','-1','1.000','inf','0.','1000001','', ' 9'):
            with self.assertRaises(ValueError):
                c.number(v,True)
        with self.assertRaises(ValueError):
            c.incremental(7,8,1,2)
        with self.assertRaises(ValueError):
            list(c.replay({'0000':1},(1,1,2,3)))

    def test_non_integer_counts(self):
        with self.assertRaises(ValueError):
            c.number('1.5',False)

    def test_damaged_patterns(self):
        text = (c.HERE/'patterns.csv').read_text(encoding='utf-8')
        for s in [text.replace(',0000,34',',0000,35'),text.replace(',0001,',',0000,'),
                  text.replace(',0001,',',000x,'),text.split('\n',2)[-1]]:
            with tempfile.TemporaryDirectory() as d,patch.object(c,'HERE',Path(d)):
                (Path(d)/'patterns.csv').write_text(s,encoding='utf-8')
                with self.assertRaises(ValueError):
                    c.load()

    def test_regenerate_pairs(self):
        self.assertEqual(c.encode(list(c.pair_rows(self.counts))), (c.HERE/'pairs.csv').read_bytes())

    def test_break_even(self):
        a = c.checked(F(1), F(12), 4)
        self.assertEqual(114*8, 900*a)
        self.assertEqual(c.incremental(75, 9, a, 8), -4)
        for n,k in [(F(5,2),1), (12,F(5,2))]:
            with self.assertRaises(ValueError):
                c.incremental(n,k,a,8)

    def test_examples(self):
        self.assertEqual(c.incremental(75,9,F(1),8),-3)
        self.assertEqual(c.incremental(75,10,F(1),8),5)
        self.assertEqual(c.incremental(75,10,F('1.02'),8),F('3.50'))

    def test_generated_tables(self):
        self.assertEqual(c.encode(self.rows),(c.HERE/'orders.csv').read_bytes())
        costs = [v for seconds in (0,6) for v in c.summary(self.rows,c.checked(F(1),F(12),seconds),F(8))]
        self.assertEqual(c.encode(costs),(c.HERE/'bills.csv').read_bytes())


if __name__ == '__main__':
    unittest.main()
