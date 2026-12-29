"""Independent checks for one-month API credit rollover."""
import csv
from decimal import Decimal
from functools import lru_cache
import itertools
from pathlib import Path
import tempfile
import unittest

from reproduce import EXAMPLES, ROOT, TERMS, inputs, sweep
from rollover import compare, read_months


@lru_cache(None)
def minimum_extra(pattern, credits=0):
    """Minimize overage in 500-call blocks by trying all feasible allocations."""
    if not pattern:
        return 0
    due = 3 if pattern[0] == "H" else 1
    return min(due - old - new + minimum_extra(pattern[1:], 2 - new)
               for old in range(min(credits, due) + 1)
               for new in range(min(2, due - old) + 1))


class RolloverTests(unittest.TestCase):
    def bill(self, pattern, fresh=False):
        return compare(inputs(pattern), *TERMS, new_first=fresh)

    def test_orders_complete(self):
        with (ROOT / "orders.csv").open(encoding="utf-8") as stream:
            orders = [r["order"] for r in csv.DictReader(stream)]
        all_orders = {"".join(s) for s in itertools.product("HL", repeat=12)
                      if s.count("L") == 6}
        self.assertEqual(len(orders), 924)
        self.assertEqual(set(orders), all_orders)

    def test_all_orders_independent(self):
        changed, strict, differences = 0, 0, []
        with (ROOT / "orders.csv").open(encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                pattern = row["order"]
                # If fresh units go first, only L immediately followed by H
                # can pay for an extra 500 calls, once per LH transition.
                new = 6 - pattern.count("LH")
                old = minimum_extra(pattern)
                self.assertEqual(Decimal(row["reset_usd"]), 2700)
                self.assertEqual(Decimal(row["metered_usd"]), 2400)
                for key, packs in [("expiring", old), ("fresh", new)]:
                    self.assertEqual(int(row[key + "_first_excess"]), 500 * packs)
                    self.assertEqual(Decimal(row[key + "_first_usd"]), 1800 + 150 * packs)
                self.assertLessEqual(old, new)
                differences.append((new - old) * 150)
                changed += (old < 4 <= new) or (old == 4 < new)
                strict += old < 4 < new
        self.assertEqual((changed, strict), (205, 0))
        self.assertEqual((min(differences), max(differences)), (0, 450))
        self.assertEqual(differences.count(0), 233)

    def test_monthly_accounting(self):
        for pattern in EXAMPLES:
            for fresh in (True, False):
                data = self.bill(pattern, fresh)
                bank = 0
                for m in data["monthly"]:
                    self.assertEqual(m["opening"], bank)
                    self.assertEqual(m["expired"] + m["used_old"], bank)
                    self.assertEqual(m["used_new"] + m["closing"], 1000)
                    self.assertEqual(m["used_old"] + m["used_new"] + m["excess"],
                                     m["requests"])
                    bank = m["closing"]
                self.assertEqual(data["unspent_at_end"], bank)
                self.assertEqual(sum(Decimal(r["bill"]) for r in data["monthly"]),
                                 Decimal(data["one_month_rollover"]))

    def test_alternating(self):
        result = self.bill("LH" * 6)
        self.assertEqual(result["saved_vs_reset"], "900.00")
        self.assertEqual(result["overage_requests"], 0)

    def test_last_credit_has_no_cash_value(self):
        result = self.bill("H" * 6 + "L" * 6)
        self.assertEqual(result["one_month_rollover"], "2700.00")
        self.assertEqual(result["unspent_at_end"], 1000)
        self.assertEqual(result["expired_during_year"], 2000)

    def test_tie(self):
        self.assertEqual(self.bill("L" * 6 + "H" * 6)["lower_bill"], "tie")
        self.assertEqual(self.bill("L" * 6 + "H" * 6, True)["lower_bill"], "pay_per_request")

    def test_four_month_cycle(self):
        for fresh, price in [(False, "1800.00"), (True, "2250.00")]:
            self.assertEqual(self.bill("LLHH" * 3, fresh)["one_month_rollover"], price)

    def test_no_demand(self):
        result = compare([("0", "0")] * 12, *TERMS)
        self.assertEqual(result["expired_during_year"], 11000)
        self.assertEqual(result["saved_vs_pay_per_request"], "-1800.00")

    def test_no_quota_or_charges(self):
        result = compare([("1", "3")] * 12, "0", "0", "0", "0")
        self.assertEqual((result["overage_requests"], result["lower_bill"]), (48, "tie"))

    def test_arabic_persian_numbers(self):
        self.assertEqual(compare([("١", "۲")] * 12, "۰", "۲", "٠٫٠٠٠٠٠١", "0")[
            "one_month_rollover"], "0.000012")

    def test_invalid_months(self):
        for months in [[], [("1", "1")] * 11, [("1", "0")] * 13, [("0",)] * 12]:
            with self.assertRaises(ValueError):
                compare(months, *TERMS)

    def test_invalid_quantities(self):
        for value in ["-3", "2.5", "1e2", "1,000", "1000000001", ""]:
            with self.assertRaises(ValueError):
                compare([(value, "0")] * 12, *TERMS)

    def test_invalid_prices(self):
        for value in ["NaN", "1.0000001", "inf", "-0.01"]:
            with self.assertRaises(ValueError):
                compare(inputs("LH" * 6), value, *TERMS[1:])

    def test_ordered_template(self):
        self.assertEqual(read_months(ROOT / "months.csv"),
                         [list(m) for m in inputs("LH" * 6)])
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.csv"
            p.write_text("month,first,retries\n" + "1,0,0\n" * 12, encoding="utf-8")
            with self.assertRaises(ValueError):
                read_months(p)

    def test_every_table(self):
        for name, rebuilt in sweep().items():
            self.assertEqual((ROOT / name).read_text(encoding="utf-8"), rebuilt)


if __name__ == "__main__":
    unittest.main()
