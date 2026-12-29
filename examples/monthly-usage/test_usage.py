from itertools import product
from pathlib import Path
import tempfile
import unittest

from usage import amount, estimate, number, read_months

ROOT = Path(__file__).parent
TERMS = ("150", "1000", "0.30", "0.20")


class Usage(unittest.TestCase):
    def calculate(self, counts, terms=TERMS):
        return estimate([(str(n), "0") for n in counts], *terms)

    def test_examples(self):
        for name, result, savings, extra in [
                ("even", "subscription", "600.00", 0),
                ("months", "metered", "-300.00", 3000),
                ("tie", "tie", "0.00", 2000)]:
            data = estimate(read_months(ROOT / (name+".csv")), *TERMS)
            self.assertEqual((data["requests"], data["retries"]), (12000, 2400))
            self.assertEqual(data["affordable_excess"], 2000)
            self.assertEqual((data["outcome"], data["savings"], data["excess"]), (result, savings, extra))
            self.assertEqual(data["unused"], extra)
            self.assertEqual(data["reset_premium"], amount(300000*extra))

    def test_months_must_balance(self):
        for trial in product([0, 3, 5, 6], repeat=4):
            d = self.calculate(trial*3, ("0.31", "5", "0.27", "0.16"))
            self.assertEqual(sum(number(x["subscription"], True) for x in d["monthly"]),
                             number(d["subscription"], True))
            self.assertEqual(d["unused"] - d["excess"], 60 - d["requests"])
            self.assertEqual(number(d["reset_premium"], True), min(d["unused"], d["excess"])*270000)

    def test_boundary(self):
        for n, result in [(1999, "subscription"), (2000, "tie"), (2001, "metered")]:
            # Move n calls out of three months into one, keeping other months below quota.
            counts = [1000+n] + [1000-n//3, 1000-n//3, 1000-(n-2*(n//3))] + [1000]*8
            result_row = self.calculate(counts)
            self.assertEqual(result_row["outcome"], result)
            self.assertEqual(result_row["excess"], n)

    def test_no_exact_tie(self):
        d = self.calculate([1]*12, ("0", "1", "0.07", "0.02"))
        self.assertEqual(d["affordable_excess"], 3)
        self.assertEqual(d["max_excess"], 11)

    def test_empty_year(self):
        d = self.calculate([0]*12)
        self.assertIsNone(d["affordable_excess"])
        self.assertEqual(d["subscription"], "1800.00")
        self.assertEqual(d["savings"], "-1800.00")

    def test_identical_zero_fee(self):
        d = self.calculate([0]*12, ("0", "0", "0", "0"))
        self.assertEqual((d["outcome"], d["affordable_excess"]), ("tie", 0))

    def test_flat_rate(self):
        d = self.calculate([5]*12, ("1", "3", "0", "0.4"))
        self.assertEqual(d["affordable_excess"], d["max_excess"])
        self.assertEqual(d["minimum"], d["maximum"])

    def test_forced_excess(self):
        d = self.calculate([15]*12, ("0", "2", "0.5", "0.1"))
        self.assertIsNone(d["affordable_excess"])
        self.assertEqual((d["min_excess"], d["reset_premium"]), (156, "0.00"))

    def test_micro_price(self):
        d = self.calculate([0]*11+[1], ("0", "0", "0.000002", "0.000001"))
        self.assertEqual(d["savings"], "-0.000001")
        self.assertEqual(d["outcome"], "metered")

    def test_translations(self):
        self.assertEqual(number(" ۱۲۳٫۴ ", True), number("١٢٣.٤٠", True))
        self.assertEqual(number("۹۹"), 99)

    def test_large(self):
        n = "1000000000"
        d = estimate([(n, n)]*12, "0", "0", n, n)
        self.assertEqual(d["metered"], "24000000000000000000.00")
        self.assertEqual(d["outcome"], "tie")

    def test_reject_amount(self):
        for text in [None, 42, False, "", " ", "10,000", ".5", "1e2", "-0", "1.", "2.0000001",
                     "1000000000.1", "inf", "NaN", "4%", "1/2", "۴٬۵", "+3", "1 0"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                number(text, True)

    def test_reject_count(self):
        for text in ["1.0", "1.5", "-1", "1,000", "1000000001", "", None, True]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                number(text)

    def test_invalid_months(self):
        for rows in [None, [], [("2", "1")]*11, [("2", "1")]*13, ["42"]*12, [("0",)]*12]:
            with self.assertRaises(ValueError):
                estimate(rows, *TERMS)

    def test_csv_errors(self):
        raw = (ROOT / "months.csv").read_text()
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)/"test.csv"
            for bad in [raw.replace("month,", "period,"), raw.replace("\n1,", "\n2,"),
                        raw + "13,2,1\n", raw.replace("\n6,", "\n6,4,")]:
                p.write_text(bad)
                with self.assertRaises(ValueError):
                    read_months(p)


if __name__ == "__main__":
    unittest.main()
