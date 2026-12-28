from itertools import product
import csv
from pathlib import Path
import tempfile
import unittest

from study import calibrate, accepted, partition, describe, fold
from model import classify, read_fixed
from buyer import compare, load, score

HERE = Path(__file__).resolve().parent


def rows(k):
    with (HERE / "results" / (k+".csv")).open(encoding="utf-8", newline="") as s:
        return list(csv.DictReader(s))


class Boundaries(unittest.TestCase):
    def test_tied_gaps(self):
        self.assertEqual(calibrate([(5, 1), (2, 1), (2, 0)], 100), (5, 1, 1))

    def test_none(self):
        self.assertEqual(calibrate([(2, 1), (2, 0)], 90), (None, 0, 0))
        self.assertFalse(accepted(100, None))

    def test_recovers_later(self):
        self.assertEqual(calibrate([(3, 0), (2, 1), (1, 1)], 60), (1, 3, 2))

    def test_all_candidates_in_small_scenarios(self):
        for size in range(1, 8):
            gaps = [i//2 + 1 for i in range(size)]
            for correct in product([0, 1], repeat=size):
                for goal in (1, 25, 50, 67, 75, 90, 100):
                    candidates = []
                    for v in set(gaps):
                        retained = [q for g, q in zip(gaps, correct) if g >= v]
                        if sum(retained)*100 >= goal*len(retained):
                            candidates.append((v, len(retained), sum(retained)))
                    answer = min(candidates) if candidates else (None, 0, 0)
                    self.assertEqual(calibrate(list(zip(gaps, correct)), goal), answer)

    def test_inclusive(self):
        self.assertTrue(accepted(1, 1))
        self.assertFalse(accepted(.9999, 1))

    def test_untargeted(self):
        self.assertEqual(calibrate([(0, True), (2, False)], 0), (0, 2, 1))

    def test_empty_routing(self):
        r = describe([False, False], [True, False], 90)
        self.assertEqual((r["met"], r["matches_needed"], r["max_gain_per_100"]), ("", 2, "50.0000"))

    def test_improvement_impossible(self):
        self.assertEqual(describe([1, 0], [1, 1], 90)["matches_needed"], "")

    def test_no_handoffs(self):
        self.assertEqual(describe([1, 1], [1, 0], 90)["max_gain_per_100"], "")

    def test_unknown_token_and_alphabetical_tie(self):
        train = [(("dog",), "y"), (("cat",), "x")]
        self.assertEqual(classify(train, [("new",)], True), [("x", 0.0)])

    def test_group_assignment(self):
        self.assertEqual(fold(["a", "small", "test"]), fold(("a", "small", "test")))

    def test_partition(self):
        out = partition([[1, 1, 0, 0], [1, 0, 1, 0]], [[0, 0, 1, 1], [0, 1, 0, 1]])
        for i, col in enumerate(["both_miss", "pairs_match", "words_match", "both_match"]):
            self.assertEqual(out[i][col], 1)

    def test_misalignment(self):
        with self.assertRaises(ValueError):
            partition([[1], [1]], [[0, 1], [1]])

    def test_changed_files(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ("test", "train"):
                (Path(d)/(n+".csv")).write_text("text,category\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_fixed(Path(d))


class Buyer(unittest.TestCase):
    def test_rounded(self):
        self.assertFalse(score(3080, 2267, 2040, 90)["met"])
        self.assertTrue(score(3080, 2267, 2041, 90)["met"])

    def test_zero(self):
        self.assertIsNone(score(10, 0, 0, 90)["met"])

    def test_exact(self):
        self.assertTrue(score(100, 10, 9, 90)["met"])

    def test_invalid(self):
        for row in [(1, 0, 1, 85), (1, 3, 2, 90), (1, 1, -1, 90), (1, 1, 1, 0),
                    (1, 1, 1, 101), (1, 1, 1.0, 90), (0, 0, 0, 90), (1, 1, True, 90)]:
            with self.assertRaises(ValueError):
                score(*row)

    def test_identical_totals(self):
        r = compare(HERE/"roster.csv", HERE/"trial-A.csv", HERE/"trial-B.csv")
        self.assertEqual(r["A"], r["B"])
        self.assertEqual(r["comparison"]["different_handoff_decisions"], 4)
        self.assertEqual(r["comparison"]["both_route"], 4)
        self.assertEqual(r["comparison"]["A_matches_on_shared"], 4)

    def test_bad_rows(self):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d)/"bad.csv"
            for record in ["", "T1,match\nT1,miss", "T1,", "T1", "T1,missing", "t1,match",
                           "=X,match", "T1,match,extra", "T1,match\n\n", ",defer"]:
                file.write_text("case_id,outcome\n"+record, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load(file)

    def test_unknown_missing_same_size(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/"bad.csv"
            s = (HERE/"trial-A.csv").read_text(encoding="utf-8")
            for bad in [s.replace("T10", "T19"), s+"T90,miss\n", s.replace("T10,match\n", "")]:
                f.write_text(bad, encoding="utf-8")
                with self.assertRaises(ValueError):
                    compare(HERE/"roster.csv", f, HERE/"trial-B.csv")

    def test_duplicate_roster(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"roster.csv"
            p.write_text("case_id\nT1\nT1\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load(p, True)


class Saved(unittest.TestCase):
    def test_counts(self):
        self.assertEqual([len(rows(k)) for k in ("policies", "intersection", "categories")], [120, 240, 154])

    def test_totals(self):
        for row in rows("policies"):
            n, a, r, h, m, d = [int(row[k]) for k in
                                 ("total", "routed", "matches", "handed_off", "deferred_matches", "deferred_errors")]
            self.assertEqual(n, a+h)
            self.assertEqual(h, m+d)
            self.assertEqual(a-r, int(row["errors"]))
            if int(row["target"]):
                self.assertEqual(int(row["met"]), score(n, a, r, int(row["target"]))["met"])
                self.assertEqual(row["matches_needed"], str(m+1) if d else "")
                self.assertGreaterEqual(100*int(row["cal_matches"]), int(row["target"])*int(row["cal_routed"]))

    def test_full_batch(self):
        for row in rows("policies"):
            if row["target"] != "0":
                continue
            self.assertEqual(row["routed"], row["total"])
            self.assertEqual(row["handed_off"], "0")
            self.assertEqual(row["met"], "")

    def test_primary(self):
        p = [r for r in rows("policies") if (r["fold"], r["target"], r["subset"]) == ("0", "90", "all")]
        self.assertEqual([(r["matches"], r["routed"], r["met"]) for r in p],
                         [("2040", "2267", "0"), ("2059", "2262", "1")])

    def test_shared_sets(self):
        for p in rows("policies"):
            groups = {r["group"]: r for r in rows("intersection")
                      if all(r[x] == p[x] for x in ("fold", "subset", "target"))}
            self.assertEqual(sum(int(r["n"]) for r in groups.values()), int(p["total"]))
            q = [groups[k] for k in ("both", p["model"]+"_only")]
            self.assertEqual(sum(int(r["n"]) for r in q), int(p["routed"]))
            self.assertEqual(sum(int(r["both_match"])+int(r[p["model"]+"_match"]) for r in q),
                             int(p["matches"]))

    def test_labels(self):
        for model in ["words", "pairs"]:
            group = [r for r in rows("categories") if r["model"] == model]
            self.assertEqual(len(set(r["reference"] for r in group)), 77)
            self.assertTrue(all(int(r["total"]) == 40 for r in group))
            ref = next(r for r in rows("policies") if r["fold"] == "0" and r["model"] == model
                       and r["target"] == "90" and r["subset"] == "all")
            for k in ("matches", "routed", "deferred_errors", "deferred_matches"):
                self.assertEqual(sum(int(r[k]) for r in group), int(ref[k]))


if __name__ == "__main__":
    unittest.main()
