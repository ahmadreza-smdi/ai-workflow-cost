"""Compare cost per resolved ticket with pending checks on either side. Python 3.10+."""
import argparse
import csv
import json
import re
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

FIELDS = ["issue_id", "plan", "fixed_hour", "first_repeat_hour", "repeat_type"]
MAX_COUNT = 1_000_000
MAX_CENTS = 100_000_000
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫", "01234567890123456789.")


def money(text):
    value = text.strip().translate(DIGITS)
    if not re.fullmatch(r"[0-9]{1,7}(?:\.[0-9]{1,2})?", value):
        raise ValueError("Use a nonnegative amount with at most two decimal places.")
    whole, _, part = value.partition(".")
    cents = int(whole) * 100 + int(part.ljust(2, "0"))
    if cents > MAX_CENTS:
        raise ValueError("Each fixed batch fee must be at most 1000000.00.")
    return cents


def fmt(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def unit(fee, count):
    if not count:
        return None
    return {"exact": str(Fraction(fee, 100 * count)),
            "display": fmt((fee * 2 + count) // (2 * count))}


@dataclass(frozen=True)
class Plan:
    fee: int
    clear: int
    pending: int

    def __post_init__(self):
        if any(type(n) is not int or n < 0 for n in (self.fee, self.clear, self.pending)):
            raise ValueError("Use whole nonnegative counts and integer cents.")
        if self.fee > MAX_CENTS or self.possible > MAX_COUNT:
            raise ValueError("Maximum fee 1000000.00 and maximum issue count 1000000.")

    @property
    def possible(self):
        return self.clear + self.pending

    def summary(self, other):
        # For a strict win in every outcome, fee * other.possible < other.fee * clear.
        cap = None
        if self.clear and other.clear and other.fee:
            cap = (other.fee * self.clear - 1) // other.possible
        return dict(batch_fee=fmt(self.fee), clear=self.clear, pending=self.pending,
                    possible=self.possible, best=unit(self.fee, self.possible),
                    worst=unit(self.fee, self.clear),
                    highest_fee_for_strict_win=fmt(cap) if cap is not None else None)


def compare(a, b):
    # Signed cross-products compare exact ratios before any display rounding.
    if not (a.clear and b.clear):
        decision = "zero_possible"
    else:
        low = a.fee * b.clear - b.fee * a.possible
        high = a.fee * b.possible - b.fee * a.clear
        if high < 0:
            decision = "A"
        elif low > 0:
            decision = "B"
        elif low == high == 0:
            decision = "tie"
        elif high == 0:
            decision = "A_or_tie"
        elif low == 0:
            decision = "B_or_tie"
        else:
            decision = "either"
    return dict(decision=decision, A=a.summary(b), B=b.summary(a))


def hour(text):
    if not re.fullmatch(r"[0-9]{1,9}", text):
        raise ValueError("Times must be nonnegative whole elapsed hours up to 999999999.")
    return int(text)


def snapshot(file, freeze, observed, window):
    if (not all(type(n) is int for n in (freeze, observed, window))
            or not 0 <= freeze <= observed <= 999999999 or not 1 <= window <= 999999999):
        raise ValueError("Check the freeze hour, observation hour and positive window.")
    seen = {p: set() for p in "AB"}
    data = {p: dict(clear=0, pending=0, no_fix=0, linked=0, reopened=0) for p in "AB"}
    with file.open(encoding="utf-8-sig", newline="") as src:
        items = csv.reader(src, strict=True)
        if next(items, None) != FIELDS:
            raise ValueError("Use the five columns in tickets.csv in the original order.")
        for row in items:
            try:
                issue, p, fixed, repeat, kind = row
                if p not in seen or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", issue):
                    raise ValueError
                if issue in seen[p] or len(seen[p]) >= MAX_COUNT:
                    raise ValueError
                seen[p].add(issue)
                if not fixed:
                    if repeat or kind:
                        raise ValueError
                    label = "no_fix"
                else:
                    start = hour(fixed)
                    if start > freeze:
                        raise ValueError
                    label = "clear" if observed >= start + window else "pending"
                    if repeat:
                        end = hour(repeat)
                        if end <= start or kind not in ("linked", "reopened"):
                            raise ValueError
                        if end <= min(start + window, observed):
                            label = kind
                    elif kind:
                        raise ValueError
                data[p][label] += 1
            except ValueError:
                raise ValueError(f"Check IDs, column count, hours and return type at line {items.line_num}.") from None
    if not seen["A"] or seen["A"] != seen["B"]:
        raise ValueError("Give each plan exactly one row per issue in the same nonempty batch.")
    return data


def evaluate(file, price_a, price_b, freeze, observed, window):
    data = snapshot(file, freeze, observed, window)
    plans = [Plan(money(price), data[p]["clear"], data[p]["pending"])
             for p, price in (("A", price_a), ("B", price_b))]
    return dict(freeze=freeze, observed=observed, window=window, counts=data, **compare(*plans))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--fee-a", required=True, help="Fixed fee for the complete batch in A")
    parser.add_argument("--fee-b", required=True, help="Same currency, with two decimal places at most")
    parser.add_argument("--freeze", type=int, required=True, help="Last hour eligible fixes may enter")
    parser.add_argument("--at", type=int, required=True, help="Hour through which return data are complete")
    parser.add_argument("--window", type=int, required=True, help="Hours of follow-up including the end point")
    args = parser.parse_args()
    try:
        result = evaluate(args.file, args.fee_a, args.fee_b, args.freeze, args.at, args.window)
    except (csv.Error, ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
