"""Check an accuracy floor and a handoff limit on the same batch, without rounding."""
import argparse
import csv
from pathlib import Path
import sys

from buyer import compare, score


def assess(total, routed, matches, target, limit):
    """Both rules use counts. A trial routing nothing has no measured accuracy."""
    if type(limit) is not int or limit < 0:
        raise ValueError("The handoff limit must be a nonnegative integer")
    result = score(total, routed, matches, target)
    handoffs = total - routed
    return {
        "requests": total,
        "routed": routed,
        "matches": matches,
        "target_percent": target,
        "minimum_matches": result["matches_needed"],
        "accuracy_met": result["met"],
        "handoffs": handoffs,
        "handoff_limit": limit,
        "over_limit": max(0, handoffs - limit),
        "capacity_met": handoffs <= limit,
        "both_met": None if routed == 0 else result["met"] and handoffs <= limit,
    }


def saved(limit=815, target=90, subset="all"):
    """Read the fixed, already evaluated policies. No training or cutoff selection."""
    path = Path(__file__).parent / "results" / "policies.csv"
    found = {}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["subset"] != subset or int(row["target"]) != target:
                continue
            key = int(row["fold"]), row["model"]
            if key in found:
                raise ValueError("Repeated split and model")
            answer = assess(int(row["total"]), int(row["routed"]), int(row["matches"]), target, limit)
            if answer["handoffs"] != int(row["handed_off"]) or answer["accuracy_met"] != bool(int(row["met"])):
                raise ValueError("Saved counts and flags disagree")
            found[key] = dict(split=key[0] + 1, model=key[1], subset=subset, **answer)
    expected = [(fold, model) for fold in range(5) for model in ("words", "pairs")]
    if set(found) != set(expected):
        raise ValueError("Expected five saved splits for each model and a supported target")
    return [found[key] for key in expected]


def trial(paths, limit, target):
    report = compare(*paths, target=target)
    return [dict(model=k, **assess(report[k]["total"], report[k]["routed"],
                                    report[k]["matches"], target, limit)) for k in ("A", "B")]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=815, help="maximum handoffs per batch")
    parser.add_argument("--target", type=int, default=90, help="whole percent, 1 to 100")
    parser.add_argument("--unseen", action="store_true", help="use the saved non-repeating subset")
    parser.add_argument("--trial", nargs=3, type=Path, metavar=("ROSTER", "A", "B"))
    args = parser.parse_args()
    if args.trial and args.unseen:
        parser.error("--unseen applies only to the saved benchmark")
    if not args.trial and args.target not in (80, 85, 90, 95, 98):
        parser.error("Choose 80, 85, 90, 95 or 98 for the saved benchmark")
    try:
        if args.trial:
            results = trial(args.trial, args.limit, args.target)
        else:
            results = saved(args.limit, args.target, "unseen" if args.unseen else "all")
    except (ValueError, KeyError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(results[0]), lineterminator="\n")
    writer.writeheader()
    for result in results:
        writer.writerow({k: "undefined" if v is None else v for k, v in result.items()})


if __name__ == "__main__":
    main()
