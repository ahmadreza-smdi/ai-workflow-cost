"""AI API usage comparison for twelve billing periods. Python 3.10+.

Run python3 usage.py months.csv 150 1000 0.30 0.20
The four prices and quantities are monthly fee, monthly quota, price
per excess request and metered price. One currency, no rollover.
"""
import argparse
import csv
import json
from pathlib import Path
import re

SCALE = 1_000_000
LIMIT = 1_000_000_000


def number(raw, money=False):
    """Parse plain numbers in Western, Arabic or Persian digits."""
    if not isinstance(raw, str):
        raise ValueError("Provide plain text numbers")
    s = raw.strip().translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫", "01234567890123456789."))
    pattern = r"[0-9]{1,10}(?:\.[0-9]{1,6})?" if money else r"[0-9]{1,10}"
    if not re.fullmatch(pattern, s):
        raise ValueError("Use a nonnegative amount or whole count, without separators")
    major, _, minor = s.partition(".")
    value = int(major) * SCALE + int(minor.ljust(6, "0"))
    if value > LIMIT * SCALE:
        raise ValueError("Input exceeds one billion")
    return value if money else value // SCALE


def amount(micro):
    sign = "-" if micro < 0 else ""
    whole, units = divmod(abs(micro), SCALE)
    return sign + str(whole) + "." + f"{units:06d}"[:2] + f"{units:06d}"[2:].rstrip("0")


def estimate(months, fee, quota, extra, metered):
    """Use a list of twelve (first requests, billed retries) text pairs."""
    if not isinstance(months, (list, tuple)) or len(months) != 12:
        raise ValueError("Expected twelve months")
    fixed, cap = number(fee, True), number(quota)
    overage, rate = number(extra, True), number(metered, True)
    bills = []
    for i, row in enumerate(months, 1):
        if not isinstance(row, (list, tuple)) or len(row) != 2:
            raise ValueError(f"Month {i} needs two counts")
        first, retries = map(number, row)
        count = first + retries
        excess = max(0, count - cap)
        bills.append(dict(month=i, first=first, retries=retries, requests=count,
                          unused=max(0, cap-count), excess=excess,
                          subscription=amount(fixed + overage * excess),
                          metered=amount(rate * count)))
    total = sum(r["requests"] for r in bills)
    excess = sum(r["excess"] for r in bills)
    floor = max(0, total - 12 * cap)
    ceiling = max(0, total - cap)
    access = 12 * fixed
    plan, usage = access + excess * overage, total * rate
    best, worst = access + floor * overage, access + ceiling * overage
    # Maximum feasible annual excess with a subscription no more expensive.
    if best > usage:
        limit = None
    elif worst <= usage:
        limit = ceiling
    else:
        limit = (usage - access) // overage
    return dict(requests=total, retries=sum(r["retries"] for r in bills),
                unused=sum(r["unused"] for r in bills), excess=excess,
                metered=amount(usage), subscription=amount(plan), savings=amount(usage-plan),
                reset_premium=amount(plan-best), minimum=amount(best), maximum=amount(worst),
                min_excess=floor, max_excess=ceiling, affordable_excess=limit,
                outcome="tie" if usage == plan else "subscription" if plan < usage else "metered",
                monthly=bills)


def read_months(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream, strict=True))
    if len(rows) != 13 or rows[0] != ["month", "first", "retries"]:
        raise ValueError("Use the twelve-row months.csv template")
    for i, row in enumerate(rows[1:], 1):
        if len(row) != 3 or row[0] != str(i):
            raise ValueError("Keep all months in order, 1 through 12")
    return [row[1:] for row in rows[1:]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    for name in ("fee", "quota", "extra", "metered"):
        parser.add_argument(name)
    args = parser.parse_args()
    try:
        result = estimate(read_months(args.csv_path), args.fee, args.quota, args.extra, args.metered)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
