"""Reproduce the BANKING77 comparisons from the two fixed CSV files. Python 3.10+."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import itertools
import json
import math
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
MODELS = ("words", "pairs", "chars")


def read(folder):
    splits = {}
    for spec in json.loads((HERE / "sources.json").read_bytes())["items"]:
        name = spec["name"]
        if name not in ("train.csv", "test.csv"):
            raise ValueError("Unexpected filename")
        data = (Path(folder) / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != spec["sha256"]:
            raise ValueError(f"{name} must match the pinned source.")
        reader = csv.DictReader(io.StringIO(data.decode("utf-8"), newline=""))
        splits[name] = [(tuple(re.findall("[a-z0-9]+", r["text"].lower())), r["category"]) for r in reader]
    train, test = splits["train.csv"], splits["test.csv"]
    if len(train) != 10003 or len(test) != 3080:
        raise ValueError("Check input row counts.")
    return train, test


def features(tokens, model):
    if model == "words":
        return tokens
    if model == "pairs":
        return tokens + tuple(zip(tokens, tokens[1:]))
    if model == "chars":
        text = " " + " ".join(tokens) + " "
        return tuple(text[i:i+3] for i in range(len(text)-2))
    raise ValueError("Unknown model.")


def classify(train, tokens, model):
    counts = defaultdict(Counter)
    for words, label in train:
        counts[label].update(features(words, model))
    vocab = set().union(*(c.keys() for c in counts.values()))
    scores = {}
    for label, totals in counts.items():
        denominator = sum(totals.values()) + len(vocab)
        scores[label] = ({w: math.log((n+1)/denominator) for w, n in totals.items()},
                         math.log(1/denominator))
    result = {}
    for i, words in enumerate(tokens, 1):
        kept = tuple(w for w in features(words, model) if w in vocab)
        ranks = sorted((-round(math.fsum(table.get(w, other) for w in kept), 10), label)
                       for label, (table, other) in scores.items())
        result[i] = (ranks[0][1], round(ranks[1][0] - ranks[0][0], 10))
    return result


def tie(i):
    return hashlib.sha256(f"audit:{i}".encode("ascii")).digest()


def choose(first, ids, n):
    if n < 0 or n > len(ids):
        raise ValueError("Invalid budget.")
    ordered = sorted(ids, key=lambda i: (first[i][1], tie(i), i))
    return set(ordered[:n])


def summary(keys, predictions, primary, partner, ids, group):
    a, b = predictions[primary], predictions[partner]
    disagreements = {i for i in ids if a[i][0] != b[i][0]}
    n = len(disagreements)
    gaps = choose(a, ids, n)
    err = {i for i in ids if a[i][0] != keys[i]}
    err2 = {i for i in ids if b[i][0] != keys[i]}
    both_wrong = err & err2
    caught = len(err & gaps)
    low = high = caught
    boundary_size = taken = 0
    if n:
        cut = max(a[i][1] for i in gaps)
        tied = {i for i in ids if a[i][1] == cut}
        taken = len(tied & gaps)
        boundary_size = len(tied)
        below = len(err & (gaps - tied))
        low = below + max(0, taken - len(tied - err))
        high = below + min(taken, len(tied & err))
    row = dict(sample=group, primary=primary, partner=partner, cases=len(ids),
               primary_misses=len(err), partner_misses=len(err2), checks=n,
               primary_only_wrong=len(err - err2), partner_only_wrong=len(err2 - err),
               different_wrong_labels=len(both_wrong & disagreements),
               same_wrong_label=len(both_wrong - disagreements),
               same_correct=len(ids - (err | err2)), same_queue_ids=len(gaps & disagreements),
               only_disagreement_caught=len(err & (disagreements - gaps)),
               only_gap_caught=len(err & (gaps - disagreements)),
               caught_by_both=len(err & gaps & disagreements),
               caught_by_neither=len(err - gaps - disagreements),
               missed_after_disagreement=len(err - disagreements), missed_after_gap=len(err - gaps),
               extra_missed_by_disagreement=len(err - disagreements) - len(err - gaps),
               boundary_cases=boundary_size, boundary_checked=taken,
               min_missed_after_gap=len(err)-high, max_missed_after_gap=len(err)-low)
    return row, disagreements, gaps


def analysis(train, test):
    tokens = [w for w, _ in test]
    keys = dict(enumerate((k for _, k in test), 1))
    predictions = {model: classify(train, tokens, model) for model in MODELS}
    ids = set(keys)
    seen = {w for w, _ in train}
    distinct = set()
    for i, seq in enumerate(tokens, 1):
        if seq not in seen:
            distinct.add(i)
            seen.add(seq)
    comparisons, categories = [], []
    for a, b in itertools.permutations(MODELS, 2):
        row, queue, gaps = summary(keys, predictions, a, b, ids, "all")
        comparisons.append(row)
        if (a, b) == ("words", "pairs"):
            bad = {i for i in ids if predictions[a][i][0] != keys[i]}
            for label in sorted(set(keys.values())):
                subset = {i for i in ids if keys[i] == label}
                categories.append(dict(reference=label, cases=len(subset), primary_misses=len(bad & subset),
                                       disagreement_checks=len(queue & subset), gap_checks=len(gaps & subset),
                                       missed_after_disagreement=len((bad - queue) & subset),
                                       missed_after_gap=len((bad - gaps) & subset)))
    comparisons.append(summary(keys, predictions, "words", "pairs", distinct, "distinct")[0])
    return {"comparisons.csv": comparisons, "categories.csv": categories}


def encode(rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Local folder holding the original train.csv and test.csv")
    parser.add_argument("--out", type=Path, help="Write both tables to a new directory instead of verifying")
    args = parser.parse_args()
    outputs = analysis(*read(args.folder))
    if args.out:
        args.out.mkdir()
    for name, rows in outputs.items():
        text = encode(rows)
        if args.out:
            (args.out / name).write_bytes(text.encode("utf-8"))
        elif (HERE / name).read_text(encoding="utf-8") != text:
            raise SystemExit(f"Results differ in {name}")
        print(f"{name} · {len(rows)} rows")


if __name__ == "__main__":
    main()
