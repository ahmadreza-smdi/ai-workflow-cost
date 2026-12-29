"""Recreate the entire hypothetical experiment in memory. No random sampling."""
import csv
from collections import Counter
import io
import itertools
from pathlib import Path

from rollover import compare

ROOT = Path(__file__).parent
TERMS = ("150", "1000", "0.30", "0.20")
EXAMPLES = {"LH" * 6: "alternating", "LLLLLLHHHHHH": "quiet-first",
            "HHHHHHLLLLLL": "busy-first", "LLHH" * 3: "two-by-two"}


def inputs(order):
    """L = 400 initial requests and 100 retries, H = 1200 and 300."""
    return [{"L": ("400", "100"), "H": ("1200", "300")}[c] for c in order]


def table(rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def sweep():
    cases, walkthroughs = [], []
    for high in itertools.combinations(range(12), 6):
        order = "".join("H" if i in high else "L" for i in range(12))
        months = inputs(order)
        old = compare(months, *TERMS)
        new = compare(months, *TERMS, new_first=True)
        cases.append({
            "order": order, "annual_requests": old["requests"],
            "billed_retries": old["retries"],
            "reset_usd": old["monthly_reset"], "metered_usd": old["pay_per_request"],
            "expiring_first_excess": old["overage_requests"],
            "expiring_first_usd": old["one_month_rollover"],
            "fresh_first_excess": new["overage_requests"],
            "fresh_first_usd": new["one_month_rollover"],
        })
        if order in EXAMPLES:
            for bill in (old, new):
                for month in bill["monthly"]:
                    walkthroughs.append({"example": EXAMPLES[order], "order": order,
                                         "priority": bill["priority"], **month})
    counts = [Counter(c[k] for c in cases)
              for k in ("expiring_first_usd", "fresh_first_usd")]
    prices = sorted(set(counts[0]) | set(counts[1]), key=lambda s: int(s.split(".")[0]))
    distribution = [{"annual_usd": price, "expiring_first_orders": counts[0][price],
                     "fresh_first_orders": counts[1][price]} for price in prices]
    return {"orders.csv": table(cases), "distribution.csv": table(distribution),
            "walkthroughs.csv": table(walkthroughs)}


if __name__ == "__main__":
    for name, result in sweep().items():
        if result != (ROOT / name).read_text(encoding="utf-8"):
            raise SystemExit(f"Mismatch in {name}")
    print("All 924 month orders, both spending rules and four walkthroughs match.")
