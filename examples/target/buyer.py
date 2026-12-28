"""Compare two complete routing trials locally. No prompts or person-level data needed."""
import argparse
import csv
import json
from pathlib import Path
import re


def load(path, roster=False):
    expected = ["case_id"] if roster else ["case_id", "outcome"]
    cases = {}
    with path.open(encoding="utf-8-sig", newline="") as s:
        rows = csv.reader(s, strict=True)
        if next(rows, []) != expected:
            raise ValueError(f"Expected CSV header {','.join(expected)}")
        for line, row in enumerate(rows, 2):
            if len(row) != len(expected):
                raise ValueError(f"Unexpected number of columns on row {line}")
            key = row[0]
            if not re.fullmatch(r"[A-Z][A-Z0-9_-]{0,39}", key):
                raise ValueError(f"Use anonymous uppercase ASCII case IDs on row {line}")
            if key in cases:
                raise ValueError(f"Repeated case ID on row {line}")
            if not roster and row[1] not in ("match", "miss", "defer"):
                raise ValueError(f"Expected match, miss or defer on row {line}")
            cases[key] = None if roster else row[1]
    if not cases:
        raise ValueError("Empty file")
    return cases


def score(n, routed, good, target):
    if not all(type(v) is int for v in (n, routed, good, target)):
        raise ValueError("Use integer counts and target")
    if n <= 0 or not 0 <= good <= routed <= n or not 1 <= target <= 100:
        raise ValueError("Invalid counts or target")
    return dict(total=n, routed=routed, matches=good, mismatches=routed-good,
                handed_off=n-routed, coverage=routed/n,
                accuracy=good/routed if routed else None,
                matches_needed=(target*routed+99)//100 if routed else None,
                met=100*good >= target*routed if routed else None)


def compare(roster, first, second, target=90):
    expected = set(load(roster, roster=True))
    a, b = load(first), load(second)
    report = {"target_percent": target}
    for key, actual in [("A", a), ("B", b)]:
        if expected != set(actual):
            raise ValueError(f"{key} does not match roster, {len(expected-actual.keys())} missing "
                             f"and {len(actual.keys()-expected)} extra")
        report[key] = score(len(expected), sum(v != "defer" for v in actual.values()),
                            sum(v == "match" for v in actual.values()), target)
    both = [k for k in expected if "defer" not in (a[k], b[k])]
    only_a = sum(a[k] != "defer" and b[k] == "defer" for k in expected)
    only_b = sum(a[k] == "defer" and b[k] != "defer" for k in expected)
    report["comparison"] = dict(
        both_route=len(both), only_A_routes=only_a, only_B_routes=only_b,
        neither_routes=len(expected)-len(both)-only_a-only_b,
        handoff_difference=abs(only_a-only_b), different_handoff_decisions=only_a+only_b,
        A_matches_on_shared=sum(a[k] == "match" for k in both),
        B_matches_on_shared=sum(b[k] == "match" for k in both),
        both_miss_on_shared=sum(a[k] == b[k] == "miss" for k in both))
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("roster", type=Path)
    cli.add_argument("first", type=Path)
    cli.add_argument("second", type=Path)
    cli.add_argument("--target", type=int, default=90)
    args = cli.parse_args()
    try:
        result = compare(args.roster, args.first, args.second, args.target)
    except (OSError, ValueError, csv.Error) as e:
        cli.error(str(e))
    print(json.dumps(result, indent=2, allow_nan=False))
