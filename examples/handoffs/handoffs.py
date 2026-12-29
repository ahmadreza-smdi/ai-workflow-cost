"""Score one fixed review per deferred case. Positive differences favor B.

Run locally with Python 3.10 or later. No packages, network or credentials needed.
"""
import argparse
import csv
from dataclasses import dataclass
import json
from pathlib import Path
import re


def count(value, upper=None):
    if type(value) is not int or value < 0 or (upper is not None and value > upper):
        raise ValueError("Check counts and available cases")
    return value


def bounds(a_only, b_only, shared, errors=None):
    """Minimum and maximum additions to B minus A from unknown review errors.

    a_only means only A hands off, NOT only A decides automatically.
    errors is the EXACT number of errors across these distinct unresolved cases.
    When absent, any number from zero to the combined capacity is possible.
    """
    for cap in (a_only, b_only, shared):
        count(cap)
    if errors is None:
        return -b_only, a_only
    count(errors, a_only + b_only + shared)
    return (max(0, errors - b_only - shared) - min(errors, b_only),
            min(errors, a_only) - max(0, errors - a_only - shared))


def verdict(lo, hi):
    if lo > 0:
        return "B"
    if hi < 0:
        return "A"
    return "tie" if lo == hi else "unresolved"


@dataclass(frozen=True)
class Trial:
    total: int
    auto_match_a: int
    auto_match_b: int
    a_only: int
    b_only: int
    shared: int

    def __post_init__(self):
        if not count(self.total):
            raise ValueError("No cases")
        for v in (self.a_only, self.b_only, self.shared):
            count(v)
        count(self.union, self.total)
        count(self.auto_match_a, self.total - self.a_only - self.shared)
        count(self.auto_match_b, self.total - self.b_only - self.shared)

    @property
    def union(self):
        return self.a_only + self.b_only + self.shared

    @property
    def perfect(self):
        return (self.auto_match_a + self.a_only + self.shared,
                self.auto_match_b + self.b_only + self.shared)

    def allocate(self, errors_a, errors_b, errors_shared):
        """One possible placement. Return final matches in each workflow."""
        for n, cap in zip((errors_a, errors_b, errors_shared), (self.a_only, self.b_only, self.shared)):
            count(n, cap)
        a, b = self.perfect
        return a - errors_a - errors_shared, b - errors_b - errors_shared

    def report(self, errors=None, observed=None):
        """Use known outcomes, then bound the rest. errors includes known misses."""
        if observed is None:
            observed = ((0, 0), (0, 0), (0, 0))
        if len(observed) != 3:
            raise ValueError("Expected A only, B only and shared handoffs")
        remaining, misses = [], []
        for (ok, miss), cap in zip(observed, (self.a_only, self.b_only, self.shared)):
            remaining.append(cap - count(count(ok) + count(miss), cap))
            misses.append(miss)
        needed = None if errors is None else count(errors, self.union) - sum(misses)
        lo, hi = bounds(*remaining, needed)
        a, b = self.allocate(*misses)
        lo += b - a
        hi += b - a
        return dict(total_cases=self.total, review_cases=self.union,
                    handoffs_a_only=self.a_only, handoffs_b_only=self.b_only,
                    handoffs_both=self.shared, observed_misses=sum(misses),
                    unknown_reviews=sum(remaining), total_errors_assumed=errors,
                    min_b_minus_a=lo, max_b_minus_a=hi,
                    more_final_matches=verdict(lo, hi))


def load(path, outcomes=None):
    cases = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = ["case_id"] if outcomes is None else ["case_id", "outcome"]
        if next(reader, []) != header:
            raise ValueError("Expected CSV header " + ",".join(header))
        for line, row in enumerate(reader, 2):
            if len(row) != len(header) or not re.fullmatch(r"[A-Z][A-Z0-9_-]{0,39}", row[0]):
                raise ValueError(f"Check columns and anonymous case ID on row {line}")
            if row[0] in cases:
                raise ValueError(f"Duplicate ID on row {line}")
            if outcomes is not None and row[1] not in outcomes:
                raise ValueError(f"Check outcome on row {line}")
            cases[row[0]] = None if outcomes is None else row[1]
    return cases


def score(roster, system_a, system_b, reviews, errors=None):
    ids = set(load(roster))
    valid = {"match", "miss", "defer"}
    a, b = load(system_a, valid), load(system_b, valid)
    if set(a) != ids or set(b) != ids:
        raise ValueError("Both system reports must match the roster")
    qa, qb = ({i for i in ids if m[i] == "defer"} for m in (a, b))
    review = load(reviews, {"match", "miss", "unknown"})
    if set(review) != qa | qb:
        raise ValueError("Report each distinct handoff once. Use unknown for an unscored review.")
    groups = (qa - qb, qb - qa, qa & qb)
    trial = Trial(len(ids), *[sum(v == "match" for v in system.values()) for system in (a, b)],
                  *map(len, groups))
    observed = [tuple(sum(review[i] == v for i in group) for v in ("match", "miss"))
                for group in groups]
    return trial.report(errors, observed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("roster", "system_a", "system_b", "reviews"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--errors", type=int, help="exact total review misses, including known ones")
    args = parser.parse_args()
    try:
        result = score(**vars(args))
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
