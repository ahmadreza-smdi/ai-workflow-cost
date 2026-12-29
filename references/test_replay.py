import unittest

import replay


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.rows = replay.calculate()
        self.index = {(r["configuration"], r["first"], r["second"]): r for r in self.rows}
        self.key = "gpt-4.1-2025-04-14"
        self.data = (replay.HERE / "patterns.csv").read_bytes()
        self.cases = replay.read_patterns(self.data)[self.key]

    def test_summary(self):
        self.assertEqual(len(self.index), 48)
        self.assertEqual(replay.summary(self.rows), dict(orders=48, cheaper=36, tied=1,
                                                       pairs=24, flips=5, higher_flag_share=48))

    def test_example(self):
        a, b = [self.index[self.key, i, 1 - i] for i in (0, 1)]
        self.assertEqual((a["retries"], a["recovered"], a["twice"], a["accepted"]), (72, 7, 30, 49))
        self.assertEqual((a["recovered_flagged"], a["twice_flagged"], a["accepted_flagged"]), (5, 8, 22))
        self.assertEqual((a["baseline"], a["bill"], a["saved"]), (690, 706, -16))
        self.assertEqual((b["baseline"], b["bill"], b["saved"]), (730, 711, 19))

    def test_reverse(self):
        for (agent, i, j), a in self.index.items():
            b = self.index[agent, j, i]
            for field in ("accepted", "handoffs", "twice", "twice_flagged", "accepted_flagged"):
                self.assertEqual(a[field], b[field])
            self.assertEqual(a["bill"] - b["bill"], a["retries"] - b["retries"])
            self.assertEqual(a["accepted"], a["twice"] + a["recovered"] + b["recovered"])
            self.assertEqual(a["accepted_flagged"], a["twice_flagged"] +
                             a["recovered_flagged"] + b["recovered_flagged"])

    def test_costs(self):
        for r in self.rows:
            self.assertEqual(r["saved"], r["baseline"] - r["bill"])
            self.assertEqual(r["accepted"] + r["handoffs"], 114)
            self.assertEqual(r["bill"], 114 + r["retries"] + 8 * r["handoffs"])
            self.assertTrue(r["recovered"] and r["twice"])

    def test_boundaries(self):
        counts = dict.fromkeys(self.cases, 0)
        for mask, saved in [("0000", -114), ("1111", 0), ("0100", 798)]:
            row = replay.compare({**counts, mask: 114}, 0, 1)
            self.assertEqual(row["saved"], saved)

    def test_invalid(self):
        for i, j in [(0, 0), (-1, 3), (0, 4), (True, 0), ("0", 1)]:
            self.assertRaises(ValueError, replay.compare, self.cases, i, j)
        for counts in [{}, {**self.cases, "1111": -1}, dict.fromkeys(self.cases, 0)]:
            self.assertRaises(ValueError, replay.compare, counts, 0, 1)
        self.assertRaises(ValueError, replay.read_patterns, self.data + b"1")
        self.assertEqual(replay.read_patterns(self.data.replace(b"\n", b"\r\n"))[self.key],
                         self.cases)

    def test_csv(self):
        self.assertEqual(replay.encode(self.rows),
                         (replay.HERE / "comparisons.csv").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
