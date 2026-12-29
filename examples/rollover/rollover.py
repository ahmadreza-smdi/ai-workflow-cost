"""Compare monthly AI API charges with one extra month to spend unused units.

Python 3.10+, standard library only. Together with usage.py and months.csv:
    python3 rollover.py months.csv 150 1000 0.30 0.20

Enter the monthly fee, fresh allowance, overage price and pay-as-you-go
price in one currency. No opening credits, borrowing or residual value.
Spend old units first by default. With --new-first use fresh units first.
Only unused NEW units can move forward.
"""
import argparse
import csv
import json
from pathlib import Path

from usage import amount, estimate, number, read_months


def compare(months, fee, quota, extra, metered, *, new_first=False):
    baseline = estimate(months, fee, quota, extra, metered)
    fixed, units = number(fee, True), number(quota)
    price, rate = number(extra, True), number(metered, True)
    schedule = []
    carry = 0
    for row in baseline["monthly"]:
        calls = row["requests"]
        if new_first:
            used_new = min(units, calls)
            used_old = min(carry, calls - used_new)
        else:
            used_old = min(carry, calls)
            used_new = min(units, calls - used_old)
        excess = calls - used_old - used_new
        schedule.append({
            "month": row["month"], "requests": calls,
            "opening": carry, "used_old": used_old,
            "expired": carry - used_old, "used_new": used_new,
            "closing": units - used_new, "excess": excess,
            "bill": amount(fixed + price * excess),
        })
        carry = units - used_new
    over = sum(r["excess"] for r in schedule)
    charge = 12 * fixed + over * price
    usage = baseline["requests"] * rate
    return {
        "priority": "fresh" if new_first else "expiring",
        "requests": baseline["requests"], "retries": baseline["retries"],
        "overage_requests": over, "unspent_at_end": carry,
        "expired_during_year": sum(r["expired"] for r in schedule),
        "monthly_reset": baseline["subscription"],
        "one_month_rollover": amount(charge),
        "pay_per_request": baseline["metered"],
        "saved_vs_reset": amount((baseline["excess"] - over) * price),
        "saved_vs_pay_per_request": amount(usage - charge),
        "lower_bill": "tie" if charge == usage else (
            "rollover" if charge < usage else "pay_per_request"),
        "monthly": schedule,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    for name in ("fee", "quota", "extra", "metered"):
        parser.add_argument(name)
    parser.add_argument("--new-first", action="store_true",
                        help="Use fresh units before last month's units")
    args = parser.parse_args()
    try:
        result = compare(read_months(args.csv_path), args.fee, args.quota,
                         args.extra, args.metered, new_first=args.new_first)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
