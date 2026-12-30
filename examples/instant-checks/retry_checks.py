"""Replay immediate checks on four archived attempts. Python 3.10+, standard library.

Run without arguments to verify both published tables. With --csv print eight
policies per order at your prices. --counts accepts 16 aggregate counts ordered
by the binary outcome of attempts 1 to 4, from 0000 through 1111.
"""
import argparse
import csv
from collections import Counter
import hashlib
from io import StringIO
from itertools import permutations
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PATTERNS = "81d2fc82767d67ef0471ae7a20eb3076335b6080dc10579f84cdd91fb95a8a8e"
ORDER = tuple(permutations(range(4)))
PLANS = ((), (1,), (2,), (3,), (1, 2), (1, 3), (2, 3), (1, 2, 3))
MASKS = tuple(f"{i:04b}" for i in range(16))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def amount(text, low=0):
    require(isinstance(text, str) and re.fullmatch(r"[0-9]{1,7}", text)
            and low <= int(text) <= 1_000_000, f"Use an integer from {low} to 1000000")
    return int(text)


def custom(text):
    counts = [amount(x.strip()) for x in text.split(",")]
    require(len(counts) == 16 and 0 < sum(counts) <= 1_000_000,
            "Give all 16 counts, totaling 1 to 1000000 tasks")
    return {"custom": dict(zip(MASKS, counts))}


def samples(folder=HERE):
    # Reading text makes line endings irrelevant after checkout on Windows.
    text = (folder / "patterns.csv").read_text(encoding="utf-8")
    require(hashlib.sha256(text.encode()).hexdigest() == PATTERNS, "Changed simulation data")
    groups = {}
    for model, mask, n in list(csv.reader(StringIO(text)))[1:]:
        data = groups.setdefault(model, {})
        require(mask not in data, "Duplicate mask")
        data[mask] = amount(n)
    require(len(groups) == 4 and all(sorted(d) == list(MASKS) and sum(d.values()) == 114
                                     for d in groups.values()), "Missing patterns")
    return groups


def unit(total_cents, denominator):
    if not denominator:
        return ""
    cents = (2 * total_cents + denominator) // (2 * denominator)
    return f"{cents // 100}.{cents % 100:02d}"


def pool(data, order):
    """Align the bit strings to the chosen order. Orders use zero-based indices here."""
    require(tuple(order) in ORDER, "Expected one permutation of four runs")
    require(set(data) == set(MASKS) and all(type(n) is int and n >= 0 for n in data.values())
            and 0 < sum(data.values()) <= 1_000_000, "Invalid task counts")
    return {"".join(s[i] for i in order): n for s, n in data.items()}


def totals(data, plan):
    """Only inspect the current attempt immediately at the selected positions."""
    require(plan in PLANS, "Use a subset of positions 1, 2 and 3")
    charged = checks = 0
    for bits, n in data.items():
        for position, passed in enumerate(bits, 1):
            charged += n
            if position in plan:
                checks += n
                if passed == "1":
                    break
    return charged, checks


def calculate(groups, run_cents=100, check_cents=10):
    require(type(run_cents) is int and type(check_cents) is int
            and 1 <= run_cents <= 1_000_000 and 0 <= check_cents <= 1_000_000, "Invalid prices")
    repeats, plans = [], []
    for model, counts in sorted(groups.items()):
        for order in ORDER:
            v = pool(counts, order)
            tasks = sum(v.values())
            solved = tasks - v["0000"]
            passes = sum(s.count("1") * n for s, n in v.items())
            first = Counter()
            for s, n in v.items():
                first[1 + s.find("1")] += n
            raw = 4 * tasks
            stop, _ = totals(v, PLANS[-1])
            base = dict(configuration=model, run_order="-".join(str(i + 1) for i in order), tasks=tasks)
            # The website's table always uses one dollar per run and free immediate checks.
            repeats.append(dict(**base, unit_cost_usd=1, all_runs=raw, successful_runs=passes,
                                tasks_ever_passed=solved, tasks_never_passed=tasks - solved,
                                **{f"first_pass_step{j}": first[j] for j in range(1, 5)},
                                all_runs_usd_per_successful_run=unit(100 * raw, passes),
                                all_runs_usd_per_task_ever_passed=unit(100 * raw, solved),
                                stop_at_first_pass_runs=stop,
                                stop_at_first_pass_usd_per_task_ever_passed=unit(100 * stop, solved)))
            comparison = []
            for plan in PLANS:
                runs, checks = totals(v, plan)
                total = runs * run_cents + checks * check_cents
                name = "after_" + "_".join(map(str, plan)) if plan else "none"
                comparison.append(dict(**base, instant_checks=name, attempt_cents=run_cents,
                                       check_cents=check_cents, tasks_ever_passed=solved,
                                       tasks_never_passed=tasks - solved, paid_attempts=runs,
                                       paid_checks=checks, total_cents=total,
                                       saved_vs_none_cents=raw * run_cents - total,
                                       usd_per_task_ever_passed=unit(total, solved)))
            best = min(r["total_cents"] for r in comparison)
            for row in comparison:
                row["lowest_cost"] = int(row["total_cents"] == best)
            plans.extend(comparison)
    return repeats, plans


def encode(rows):
    out = StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def verify(folder=HERE):
    repeats, plans = calculate(samples(folder))
    for name, result in [("ai-repeat-cost.csv", repeats), ("check-costs.csv", plans)]:
        require((folder / name).read_text(encoding="utf-8") == encode(result),
                f"{name} differs from the computed table")
    return f"Verified {len(repeats)} order comparisons and {len(plans)} policy rows."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="Write policy rows to standard output")
    parser.add_argument("--attempt-cents", default="100")
    parser.add_argument("--check-cents", default="10")
    parser.add_argument("--counts", help="16 comma-separated task counts in 0000 to 1111 order")
    args = parser.parse_args()
    try:
        if not args.csv:
            if len(sys.argv) > 1:
                parser.error("Use --csv to calculate at your prices or with your counts")
            print(verify())
        else:
            data = samples() if args.counts is None else custom(args.counts)
            _, result = calculate(data, amount(args.attempt_cents, 1), amount(args.check_cents))
            sys.stdout.write(encode(result))
    except (OSError, ValueError, csv.Error) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
