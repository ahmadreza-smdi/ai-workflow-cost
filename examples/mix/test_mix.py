from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import tempfile
import unittest

from mix import estimate, read, within
from build import HERE, run


class Tests(unittest.TestCase):
    def test_denominators(self):
        d = estimate([("x", 3, 2, 1, 6), ("y", 4, 0, 1, 8)])
        self.assertEqual((d["old_score"], d["new_score"], d["higher"]), ("4","4","tie"))

    def test_zero_weight(self):
        self.assertEqual(estimate([("x",1,0,1,0), ("y",2,2,1,1)])["margin"], "-1/2")

    def test_reject(self):
        for bad in [[], [("a", 3, 2, 3, 0)], [("a", 0, 0, 0, 2)],
                    [("a", 3, 2, 4, 3)], [("", 1, 1, 1, 1)], [(" a", 1, 0, 0, 2)],
                    [("x", 3, 0, 0, -1)], [("x", 3, 1, 2, True)], [("a", 1, 0, 1, 1)] * 2]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                estimate(bad)

    def test_malformed_file(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "rows.csv"
            header = "category,tested,old_correct,new_correct,target_weight\n"
            for record in ["x,4,1", "x,4,1,1,-1", "x,4,1,1,2.1", "x,2,1,1,3,5"]:
                p.write_text(header + record, encoding="utf-8")
                with self.assertRaises(ValueError):
                    read(p)
            p.write_text("A,B,C,D,E\nx,3,0,0,1", encoding="utf-8")
            with self.assertRaises(ValueError):
                read(p)

    def test_all_small_mixes(self):
        rows = [("x", 1, 1, 0, 10), ("y", 4, 2, 3, 1), ("z", 3, 1, 1, 0), ("w", 2, 1, 2, 1)]
        for radius in range(6):
            vals = []
            for a,b,c,d in product(*(range(max(0,n-radius), n+radius+1) for _,n,*_ in rows)):
                if a+b+c+d == 10:
                    vals.append(-a+F(b,4)+F(d,2))
            for side, best in [(True, max(vals)), (False, min(vals))]:
                q = within(rows,radius,side)
                self.assertTrue(all(abs(r[1]-r[4]) <= radius for r in q))
                self.assertEqual(estimate(q)["total_weight"], 10)
                self.assertEqual(F(estimate(q)["margin"]), best)

    def test_bad_radius(self):
        for r in [-1, 0.5, False]:
            with self.assertRaises(ValueError):
                within([("x", 1, 1, 1, 1)], r)

    def test_against_file(self):
        with tempfile.TemporaryDirectory() as d:
            values = run(Path(d))
            self.assertEqual(values, json.loads((HERE/"results.json").read_text(encoding="utf-8")))
            self.assertEqual(len(values), 10)
            self.assertEqual([values[k]["margin"] for k in
                              ["test","shift_40","shift_60","shift_61","shift_64",
                               "radius_4_min","radius_4_max","radius_5_min","radius_5_max"]],
                             ["-15","-5","0","1/4","1","-279/10","-21/10","-249/8","9/8"])
            self.assertAlmostEqual(values["training_mix"]["share_moved_percent"], 101000/10003)
            self.assertEqual(values["training_mix"]["higher"], "old")


if __name__ == "__main__":
    unittest.main()
