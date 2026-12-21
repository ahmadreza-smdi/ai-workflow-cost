"""Run in this directory with python3 -B -m unittest -v test_retest."""
import csv
import io
import itertools
from pathlib import Path
import unittest

import retest as rt


class ReplayTests(unittest.TestCase):
    def test_all_sixteen_binary_patterns(self):
        # Independent counts per task for each possible number of passes.
        contributions = [(0, 0, 0, 0, 0, 0), (3, 3, 0, 0, 3, 0),
                         (6, 6, 2, 2, 4, 0), (9, 6, 6, 6, 0, 3), (12, 0, 12, 0, 0, 0)]
        columns = ("cleared_a", "flagged_a", "cleared_b", "flagged_b",
                   "flags_removed", "withheld_both_pass")
        for pattern in itertools.product((0, 1), repeat=4):
            with self.subTest(pattern=pattern):
                result, rows = rt.replay([pattern])
                self.assertEqual(tuple(result[k] for k in columns), contributions[sum(pattern)])
                self.assertEqual(len({(r["first"], r["second"]) for r in rows}), 12)
                for r in rows:
                    self.assertEqual({r[k] for k in ("first", "second", "holdout_1", "holdout_2")},
                                     set(range(4)))

    def test_missing_and_duplicate_keys(self):
        header = ",".join(rt.COLUMNS) + "\n"
        for text in ("", " ,1,0,1,1", "a,1,0,1,0\n a,0,0,1,1", "t,1,0,0", "t,0,0,0,1,1",
                     "t,1,,1,0", "t,0,1,2,1", "t,1,1,0.0,1"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                rt.read_cases(io.StringIO(header + text))

    def test_wrong_header(self):
        with self.assertRaises(ValueError):
            rt.read_cases(io.StringIO("name,1,2,3,4\na,0,1,0,1"))

    def test_no_clearance_or_no_flags_removed(self):
        row, _ = rt.replay([[0, 0, 0, 0]])
        self.assertEqual((row["defined_splits"], row["flagged_pct_a"], row["min_pct_b"]),
                         (0, "NA", "NA"))
        for pattern in [[1, 1, 1, 0], [1, 1, 1, 1]]:
            self.assertEqual(rt.replay([pattern])[0]["tests_per_flag_removed"], "NA")

    def test_same_rate_different_counts(self):
        with (rt.HERE / "sample.csv").open(newline="", encoding="utf-8") as f:
            row, splits = rt.replay(rt.read_cases(f))
        self.assertEqual(row["flagged_pct_a"], "53.85")
        self.assertEqual(row["flagged_pct_b"], "53.85")
        self.assertEqual((row["extra_tests"], row["flags_removed"], row["withheld_both_pass"]),
                         (39, 7, 6))

    def test_invalid_archive_row(self):
        info = dict(num_trials=4, environment_info=dict(domain_name="telecom"),
                    agent_info=dict(llm="x"), user_info=dict(llm="gpt-4.1-2025-04-14"))
        runs = [dict(task_id=i, trial=j, reward_info={"reward": 1.0}, termination_reason="user_stop")
                for i in range(114) for j in range(4)]
        data = dict(info=info, tasks=[{"id": i} for i in range(114)], simulations=runs)
        self.assertEqual(len(rt.parse_archive(data, "x")[1]), 114)
        for change in (dict(trial=0), dict(trial=4), dict(task_id=114),
                       dict(termination_reason="error"), dict(reward_info=None),
                       dict(reward_info={"reward": True}), dict(reward_info={"reward": 0.5})):
            with self.subTest(change=change), self.assertRaises(ValueError):
                rt.parse_archive(dict(data, simulations=runs[:-1] + [dict(runs[-1], **change)]), "x")
        with self.assertRaises(ValueError):
            rt.parse_archive(dict(data, simulations=runs[:-1]), "x")

    def test_reconstruct_published_totals(self):
        def read(name):
            with (Path(__file__).parent / name).open(encoding="utf-8", newline="") as stream:
                return list(csv.DictReader(stream))

        summary, details = read("results.csv"), read("splits.csv")
        self.assertEqual((len(summary), len(details)), (4, 48))
        for row in summary:
            hist = [int(row[f"pass_{i}"]) for i in range(5)]
            self.assertEqual(sum(hist), 114)
            # Any trial order gives the same totals. Per-split rates vary with order.
            patterns = [[int(j < i) for j in range(4)] for i, n in enumerate(hist) for _ in range(n)]
            replay, _ = rt.replay(patterns, row["agent"])
            selected = [s for s in details if s["agent"] == row["agent"]]
            self.assertEqual(len(selected), 12)
            for k, v in replay.items():
                if k not in ("min_pct_b", "max_pct_b", "defined_splits"):
                    self.assertEqual(str(v), row[k])
            for k in ("cleared_a", "flagged_a", "cleared_b", "flagged_b",
                      "flags_removed", "withheld_both_pass", "extra_tests"):
                self.assertEqual(sum(int(s[k]) for s in selected), int(row[k]))
            rates = [float(s["flagged_pct_b"]) for s in selected]
            self.assertEqual((min(rates), max(rates)), (float(row["min_pct_b"]), float(row["max_pct_b"])))


if __name__ == "__main__":
    unittest.main()
