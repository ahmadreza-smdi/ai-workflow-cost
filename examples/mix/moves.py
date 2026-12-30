"""Enumerate the two-down, two-up sensitivity check. Python 3.10+."""
from collections import Counter
import csv
from itertools import combinations
from math import comb
from pathlib import Path
import sys

from mix import read, validate

BASE = Path(__file__).resolve().parent


def count_moves(data):
    validate(data)
    if len(data) < 4 or any(n != 40 for _, n, *_ in data):
        raise ValueError("This design requires 40 tests in each of at least four categories.")
    labels = [r[0] for r in data]
    delta = [b - a for _, _, a, b, _ in data]
    start = sum(delta)
    pairs = [(i, j, delta[i] + delta[j]) for i, j in combinations(range(len(data)), 2)]
    histogram = Counter()
    wins = []
    for i, j, lower in pairs:
        for k, l, higher in pairs:
            if k in (i, j) or l in (i, j):
                continue
            d = higher - lower
            histogram[d] += 1
            if 5 * start + 4 * d > 0:
                wins.append((labels[i], labels[j], labels[k], labels[l], d))
    size = comb(len(data), 2) * comb(len(data) - 2, 2)
    if histogram.total() != size:
        raise ArithmeticError("Incomplete enumeration")
    return start, histogram, wins


def tables(data):
    start, counts, wins = count_moves(data)
    directions = [("D", "new_minus_old_weighted_matches", "winner", "direction_count")]
    for d, n in sorted(counts.items()):
        fifths = 5 * start + 4 * d
        winner = "new" if fifths > 0 else "old" if fifths < 0 else "tie"
        directions.append((d, f"{fifths / 5:.1f}", winner, n))
    return {"directions.csv": directions,
            "reversals.csv": [("reduce_1", "reduce_2", "raise_1", "raise_2", "D"), *wins]}


def main(destination):
    results = tables(read(BASE / "weights.csv"))
    destination.mkdir(parents=True, exist_ok=True)
    for name in results:
        if (destination / name).exists():
            raise FileExistsError("Use a new folder to keep prior results.")
    for name, rows in results.items():
        with (destination / name).open("x", encoding="utf-8", newline="") as stream:
            csv.writer(stream, lineterminator="\n").writerows(rows)
        print(name, len(rows) - 1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 moves.py NEW_FOLDER")
    main(Path(sys.argv[1]))
