"""Compare projected costs to finish the same batch, keeping shared work paired."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from compare_ledgers import compare
from workflow_cost import AMOUNT

SCALE = 10 ** 9
HEADER = ["result_id", "low", "high"]


def units(text):
    """Exact nonnegative amount in billionths, including ledger totals."""
    whole, _, part = text.partition(".")
    return int(whole) * SCALE + int(part.ljust(9, "0"))


def money(value):
    whole, part = divmod(abs(value), SCALE)
    suffix = f"{part:09d}".rstrip("0").ljust(2, "0")
    return ("-" if value < 0 else "") + str(whole) + "." + suffix


def rows(data):
    return csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)


def open_ids(data):
    # The unchanged comparator has already validated terminal acceptance.
    pending = set()
    for row in rows(data):
        key = row["result_id"].strip()
        if row["outcome"].strip() == "accepted":
            pending.discard(key)
        else:
            pending.add(key)
    return pending


def costs(data, required):
    reader = rows(data)
    if reader.fieldnames != HEADER:
        raise ValueError("Expected columns result_id,low,high in that order")
    estimates = {}
    for i, row in enumerate(reader, 1):
        if None in row or None in row.values():
            raise ValueError(f"Estimate {i}: wrong field count")
        key = row["result_id"].strip()
        if key not in required or key in estimates:
            raise ValueError(f"Estimate {i}: unexpected or repeated unfinished ID")
        pair = [row[k].strip() for k in ("low", "high")]
        if not all(AMOUNT.fullmatch(x) for x in pair):
            raise ValueError(f"Estimate {i}: enter two nonnegative amounts, even when zero")
        lo, hi = map(units, pair)
        if lo > hi:
            raise ValueError(f"Estimate {i}: lower bound exceeds upper bound")
        estimates[key] = lo, hi
    if set(estimates) != required:
        raise ValueError("Missing estimate for an unfinished ID")
    return estimates


def classify(lo, hi):
    if lo > 0:
        return "A_lower"
    if hi < 0:
        return "B_lower"
    if lo == hi:
        return "equal"
    if lo == 0:
        return "A_lower_or_equal"
    if hi == 0:
        return "B_lower_or_equal"
    return "either_lower"


def project(a, b, only_a, only_b, common):
    """Amounts are integer billionths. Only A means unfinished in A alone."""
    low = b + only_b[0] - a - only_a[1]
    high = b + only_b[1] - a - only_a[0]
    return {
        "A_finished": [money(a + x + y) for x, y in zip(only_a, common)],
        "B_finished": [money(b + x + y) for x, y in zip(only_b, common)],
        "B_minus_A": [money(low), money(high)],
        "comparison": classify(low, high),
    }


def run(first, second, estimates, task, criterion, currency):
    files = list(map(Path, [first, second, estimates]))
    if any(f.samefile(g) for k, f in enumerate(files) for g in files[k + 1:]):
        raise ValueError("Use three distinct input files")
    a, b, extra = (f.read_bytes() for f in files)
    with tempfile.TemporaryDirectory(prefix="completion-cost-") as directory:
        snapshots = [Path(directory) / n for n in ("A.csv", "B.csv")]
        for f, data in zip(snapshots, (a, b)):
            f.write_bytes(data)
        base = compare(*snapshots, task, criterion, currency, "A", "B")
    left, right = open_ids(a), open_ids(b)
    data = costs(extra, left | right)
    groups = {"A_only": left - right, "B_only": right - left, "both": left & right}
    bounds = {key: [sum(data[k][i] for k in ids) for i in (0, 1)]
              for key, ids in groups.items()}
    spent = [units(w["summary"]["total_cost"]) for w in base["workflows"]]
    return {
        "recorded": base,
        "estimates_sha256": hashlib.sha256(extra).hexdigest(),
        "unfinished": {k: len(v) for k, v in groups.items()},
        "additional_cost": {k: list(map(money, v)) for k, v in bounds.items()},
        "conditional_totals": project(*spent, bounds["A_only"], bounds["B_only"], bounds["both"]),
        "assumptions": "Every case can be finished under the same acceptance rule. "
                       "Each remaining case costs the same after either workflow. "
                       "Bounds vary independently across IDs. Only future costs belong in estimates. "
                       "No measured savings or probabilities.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("first", "second", "estimates"):
        parser.add_argument(name, type=Path)
    for name in ("task", "criterion", "currency"):
        parser.add_argument("--" + name, required=True)
    try:
        result = run(**vars(parser.parse_args()))
    except (ValueError, OSError, csv.Error, RuntimeError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
