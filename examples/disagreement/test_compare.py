"""Counts, tie ranges and reconciliation. Run beside compare.py and pilot.py."""
import csv
from itertools import product, permutations, combinations
from pathlib import Path
import tempfile
import unittest
import compare as q
import pilot

BASE = Path(__file__).resolve().parent


def read(name):
    with (BASE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


class Check(unittest.TestCase):
    def test_features(self):
        w = ("pay", "me")
        self.assertEqual(q.features(w, "pairs"), ("pay", "me", ("pay", "me")))
        self.assertEqual(q.features(w, "chars"), (" pa", "pay", "ay ", "y m", " me", "me "))
        self.assertEqual(q.features((), "chars"), ())
        with self.assertRaises(ValueError):
            q.features(w, "pair")

    def test_tied_labels(self):
        tr = [(("ab",), "x"), (("bc",), "a")]
        r = q.classify(tr, [("z",), ("bc",), ("ab",)], "words")
        self.assertEqual(r[1], ("a", 0))
        self.assertEqual(r[2][0], "a")
        self.assertEqual(r[3][0], "x")

    def test_partitions(self):
        rows = read("comparisons.csv")
        self.assertEqual(len(rows), 7)
        self.assertEqual({(r["primary"], r["partner"]) for r in rows[:-1]}, set(permutations(q.MODELS, 2)))
        for raw in rows:
            r = {k: int(v) for k, v in raw.items() if k not in ("sample", "primary", "partner")}
            self.assertEqual(r["cases"], r["checks"] + r["same_wrong_label"] + r["same_correct"])
            self.assertEqual(r["checks"], r["primary_only_wrong"] + r["partner_only_wrong"] + r["different_wrong_labels"])
            self.assertEqual(r["same_wrong_label"], r["missed_after_disagreement"])
            self.assertEqual(r["primary_misses"] + r["partner_misses"],
                             r["checks"] + r["different_wrong_labels"] + 2 * r["same_wrong_label"])
            self.assertEqual(r["extra_missed_by_disagreement"], r["only_gap_caught"] - r["only_disagreement_caught"])
            self.assertEqual(r["primary_misses"], sum(r[k] for k in (
                "only_disagreement_caught", "only_gap_caught", "caught_by_both", "caught_by_neither")))
            self.assertEqual(r["min_missed_after_gap"], r["max_missed_after_gap"])
            self.assertEqual(r["missed_after_gap"], r["max_missed_after_gap"])
            self.assertEqual(r["missed_after_gap"], r["only_disagreement_caught"] + r["caught_by_neither"])

    def test_totals(self):
        primary = read("comparisons.csv")[0]
        categories = read("categories.csv")
        self.assertEqual(len(categories), 77)
        self.assertEqual(len({r["reference"] for r in categories}), 77)
        for col in categories[0]:
            if col == "reference":
                continue
            total = sum(int(r[col]) for r in categories)
            self.assertEqual(total, int(primary["checks" if col.endswith("_checks") else col]))
        self.assertEqual({r["cases"] for r in categories}, {"40"})
        self.assertEqual(primary["primary_misses"], "619")
        self.assertEqual(primary["partner_misses"], "634")

    def test_every_tied_boundary(self):
        ids = {1, 2, 3, 4}
        keys = dict.fromkeys(ids, "a")
        for gaps in product((0, 1), repeat=4):
            for labels in product(("a", "b"), repeat=4):
                first = dict(enumerate(zip(labels, gaps), 1))
                for n in range(5):
                    second = {i: (first[i][0] if i > n else "c", 1) for i in ids}
                    row, d, g = q.summary(keys, {"x": first, "y": second}, "x", "y", ids, "toy")
                    self.assertEqual(len(g), len(d))
                    valid = [subset for subset in combinations(ids, n)
                             if all(first[i][1] <= first[j][1] for i in subset for j in ids - set(subset))]
                    answers = [sum(first[i][0] != "a" for i in ids - set(pick)) for pick in valid]
                    self.assertEqual((row["min_missed_after_gap"], row["max_missed_after_gap"]),
                                     (min(answers), max(answers)))

    def test_bad_budget(self):
        with self.assertRaises(ValueError):
            q.choose({}, set(), -1)

    def test_demo(self):
        r = pilot.run(BASE / "roster.csv", BASE / "trial.csv")
        self.assertEqual(r["same_wrong_label"], ["P4"])
        self.assertEqual(r["both_queues"], ["P2"])
        self.assertEqual(r["small_gaps_only"], ["P4", "P6"])
        self.assertEqual(r["disagreements_only"], ["P1", "P3"])
        self.assertEqual(r["counts"]["different_wrong_labels"], 1)

    def test_reorder(self):
        a = (BASE / "trial.csv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.csv"
            p.write_text("\n".join([a[0]] + a[:0:-1]) + "\n")
            self.assertEqual(pilot.run(BASE / "roster.csv", p),
                             pilot.run(BASE / "roster.csv", BASE / "trial.csv"))

    def test_bad_input(self):
        base = (BASE / "trial.csv").read_text()
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.csv"
            for bad in ["", "id\n", base.split("P4")[0], base.replace("P2", "P3"),
                        base.replace("P2", "p3"), base.replace("P3", "P66"),
                        base.replace("P3", "=P3"), base.replace("payment", "Payment", 1),
                        base.replace("return", "", 1), base + "\n", base.replace("P2,", ""),
                        *[base.replace("1.4", s) for s in ["-3", "nan", "Inf", "1e3", "1.", "12 34", "0.1.1", ""]]]:
                p.write_text(bad)
                with self.assertRaises(ValueError):
                    pilot.run(BASE / "roster.csv", p)

    def test_sources(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ("train.csv", "test.csv"):
                (Path(d) / n).write_bytes(b"modified")
            with self.assertRaisesRegex(ValueError, "must match"):
                q.read(d)


if __name__ == "__main__":
    unittest.main()
