"""Replay a selective routing experiment. Python 3.10+ and local inputs only."""
from collections import Counter
import argparse
import csv
import hashlib
from itertools import groupby
from pathlib import Path
from model import read_fixed, classify

MODELS = ("words", "pairs")
TARGETS = (0, 80, 85, 90, 95, 98)
GROUPS = ("both", "words_only", "pairs_only", "neither")


def fold(key):
    return int.from_bytes(hashlib.sha256(" ".join(key).encode("ascii")).digest(), "big") % 5


def rates(matches, n, target):
    return "" if not n or not target else int(matches*100 >= target*n)


def calibrate(scored, target):
    """Input contains (score gap, reference match) for the calibration fold only."""
    if not target:
        return 0.0, len(scored), sum(ok for _, ok in scored)
    best = (None, 0, 0)
    n = good = 0
    for margin, block in groupby(sorted(scored, reverse=True), key=lambda x: x[0]):
        for _, ok in block:
            n += 1
            good += ok
        if good * 100 >= n * target:
            best = (margin, n, good)
    return best


def accepted(margin, cutoff):
    return cutoff is not None and margin >= cutoff


def describe(auto, right, target):
    n = sum(auto)
    a = sum(x and y for x, y in zip(auto, right, strict=True))
    h = len(auto)-n
    kept = sum(right)-a
    missed = h-kept
    # A perfect handoff can at most recover every mismatch on the deferred rows.
    return dict(total=len(auto), routed=n, matches=a, errors=n-a, handed_off=h,
                deferred_matches=kept, deferred_errors=missed,
                met=rates(a, n, target), matches_needed=kept+1 if missed else "",
                max_gain_per_100=f"{100*missed/h:.4f}" if h else "")


def partition(auto, right):
    tally = {k: Counter() for k in GROUPS}
    for a, b, x, y in zip(*auto, *right, strict=True):
        c = tally[GROUPS[2*int(not a)+int(not b)]]
        c[("both_match", "words_match", "pairs_match", "both_miss")[2*int(not x)+int(not y)]] += 1
    return [dict(group=k, n=sum(c.values()), both_match=c["both_match"],
                 words_match=c["words_match"], pairs_match=c["pairs_match"],
                 both_miss=c["both_miss"]) for k, c in tally.items()]


def write(folder, name, rows):
    with (folder / (name+".csv")).open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run(folder, dest):
    train, test = read_fixed(folder)
    trained = {key for key, _ in train}
    labels = sorted({label for _, label in train})
    assert len(labels) == 77 and len(train) == 10003 and len(test) == 3080
    summaries, overlap, category = [], [], []
    for split in range(5):
        study = [row for row in train if fold(row[0]) != split]
        tuning = [row for row in train if fold(row[0]) == split]
        assert not {x for x, _ in study} & {x for x, _ in tuning}
        assert sorted({y for x, y in study}) == labels
        # Freeze every boundary for this fold before looking at test predictions.
        boundaries = {}
        for j in range(2):
            predictions = classify(study, [x for x, y in tuning], j == 1)
            evidence = [(gap, pred == label) for (pred, gap), (_, label) in zip(predictions, tuning, strict=True)]
            for target in TARGETS:
                boundaries[j, target] = calibrate(evidence, target)
        models = [classify(study, [x for x, y in test], j == 1) for j in range(2)]
        for subset in ("all", "unseen"):
            ix = [i for i, (x, y) in enumerate(test) if subset == "all" or x not in trained]
            right = [[pred[i][0] == test[i][1] for i in ix] for pred in models]
            for target in TARGETS:
                base = dict(fold=split, subset=subset, target=target)
                auto = []
                for j, name in enumerate(MODELS):
                    gap, tuned, ok = boundaries[j, target]
                    mask = [accepted(models[j][i][1], gap) for i in ix]
                    auto.append(mask)
                    summaries.append(dict(**base, model=name, fit=len(study), calibration=len(tuning),
                                          cal_routed=tuned, cal_matches=ok,
                                          cutoff="" if gap is None else f"{gap:.10f}",
                                          **describe(mask, right[j], target)))
                    if (split, subset, target) == (0, "all", 90):
                        for label in labels:
                            ids = [i for i in ix if test[i][1] == label]
                            category.append(dict(model=name, reference=label,
                                                 **describe([mask[i] for i in ids], [right[j][i] for i in ids], target)))
                overlap.extend(dict(**base, **row) for row in partition(auto, right))
    dest.mkdir(parents=True, exist_ok=False)
    write(dest, "policies", summaries)
    write(dest, "intersection", overlap)
    write(dest, "categories", category)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("banking", type=Path)
    cli.add_argument("new_results", type=Path)
    args = cli.parse_args()
    run(args.banking, args.new_results)
