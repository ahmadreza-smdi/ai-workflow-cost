"""Reproduce the BANKING77 comparison from two local CSVs. Python 3.10+."""
import argparse
import csv
import hashlib
import io
import json
import math
import re
from collections import Counter
from pathlib import Path
from switch import compare

HERE = Path(__file__).resolve().parent
KINDS = ("both_right", "gain", "loss", "different_both_wrong", "same_both_wrong")


def inputs(folder):
    spec = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
    data = {}
    for item in spec["items"]:
        name = item["name"]
        raw = (folder / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != item["sha256"]:
            raise ValueError(f"{name} does not match the fixed version")
        rows = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline=""))
        data[name] = [(tuple(re.findall("[a-z0-9]+", row["text"].lower())), row["category"])
                      for row in rows]
    return data["train.csv"], data["test.csv"]


def features(tokens, pairs):
    return tokens + tuple(zip(tokens, tokens[1:])) if pairs else tokens


def predict(train, test, pairs):
    counts = {k: Counter() for k in sorted({k for _, k in train})}
    for words, label in train:
        counts[label].update(features(words, pairs))
    vocab = set().union(*counts.values())
    norms = {k: len(vocab)+sum(c.values()) for k, c in counts.items()}
    predictions = []
    ties = 0
    for words, _ in test:
        row = tuple(w for w in features(words, pairs) if w in vocab)
        scores = sorted((-round(math.fsum(math.log((c[w]+1)/norms[k]) for w in row), 10), k)
                        for k, c in counts.items())
        predictions.append(scores[0][1])
        ties += scores[0][0] == scores[1][0]
    return predictions, dict(vocabulary=len(vocab), top_ties=ties)


def kind(reference, a, b):
    if a == b:
        return "both_right" if a == reference else "same_both_wrong"
    if a == reference:
        return "loss"
    return "gain" if b == reference else "different_both_wrong"


def aggregate(kinds):
    c = Counter(kinds)
    d = {k: c[k] for k in KINDS}
    d.update(rows=sum(c.values()), old_correct=c["both_right"]+c["loss"],
             new_correct=c["both_right"]+c["gain"],
             net=c["gain"]-c["loss"],
             changed=c["gain"]+c["loss"]+c["different_both_wrong"])
    return d


def draws(n, gains, losses, k):
    """Uniform sample without replacement. Integer counts, rounding only at export."""
    if not (0 <= k <= n and min(gains, losses, n-gains-losses) >= 0):
        raise ValueError("Invalid sample")
    zeros = n-gains-losses
    # Draws of each of the three outcomes. Exact count of unordered subsets.
    z = [math.comb(zeros, i) for i in range(k+1)]
    l = [math.comb(losses, i) for i in range(min(losses, k)+1)]
    dist = Counter()
    for i in range(min(gains, k)+1):
        a = math.comb(gains, i)
        for j in range(max(0, k-i-zeros), min(losses, k-i)+1):
            dist[i-j] += a*l[j]*z[k-i-j]
    denom = math.comb(n, k)
    if sum(dist.values()) != denom:
        raise ArithmeticError("Incomplete enumeration")
    return dist, denom


def review(d, changed_only):
    n = d["changed"] if changed_only else d["rows"]
    k = min(n, 308)
    dist, total = draws(n, d["gain"], d["loss"], k)
    mass = Counter()
    for diff, count in dist.items():
        mass["higher" if diff > 0 else "lower" if diff < 0 else "tie"] += count
    side = "higher" if d["net"] > 0 else "lower" if d["net"] < 0 else "tie"
    same = mass[side]
    output = dict(population=n, checks=k,
                  mean_changes_checked=(k if changed_only else k*d["changed"]/n),
                  higher=mass["higher"]/total, tie=mass["tie"]/total,
                  lower=mass["lower"]/total, correct_direction=same/total,
                  exact_correct=str(same), exact_denominator=str(total))
    return output, dist


def build(folder):
    train, test = inputs(folder)
    old, meta0 = predict(train, test, False)
    new, meta1 = predict(train, test, True)
    familiar = {t for t, _ in train}
    groups = {c: [] for c in sorted({c for _, c in test})}
    all_cases, clean = [], []
    for (tokens, label), a, b in zip(test, old, new, strict=True):
        outcome = kind(label, a, b)
        all_cases.append(outcome)
        groups[label].append(outcome)
        if tokens not in familiar:
            clean.append(outcome)
    labels = [dict(reference=c, **aggregate(xs)) for c, xs in groups.items()]
    d = aggregate(all_cases)
    check = compare(d["rows"], d["changed"], d["changed"], d["gain"], d["loss"])
    stats = dict(train=len(train), labels=len(groups), baseline=meta0,
                 candidate=meta1, all=d, without_train_overlap=aggregate(clean),
                 reference_labels=dict(improve=sum(x["net"] > 0 for x in labels),
                                       equal=sum(x["net"] == 0 for x in labels),
                                       decline=sum(x["net"] < 0 for x in labels)),
                 switch=check, review={})
    distributions = []
    for method, flag in [("whole", False), ("changed", True)]:
        summary, dist = review(d, flag)
        stats["review"][method] = summary
        distributions.extend(dict(method=method, sample_net=i, subsets=dist[i])
                             for i in sorted(dist))
    changes = [x for x in all_cases if x in ('gain','loss','different_both_wrong')]
    history = []
    g = l = 0
    for i in range(len(changes)+1):
        if i:
            g += int(changes[i-1] == "gain")
            l += int(changes[i-1] == "loss")
        history.append(compare(len(test),len(changes),i,g,l))
    first = next(i for i,s in enumerate(history) if s["direction"] != "unresolved")
    selected = sorted({0,100,200,308,first,len(changes)})
    # Exploratory checks added after reading the primary result.
    repetitions = Counter(t for t, _ in test)
    refs = {t: set() for t in repetitions}
    for t, y in test:
        refs[t].add(y)
    sensitivity = dict(
        repeated_sequences=aggregate(q for q,(t,_) in zip(all_cases,test) if repetitions[t]==1),
        conflicting_sequences=aggregate(q for q,(t,_) in zip(all_cases,test) if len(refs[t])==1),
        stress=[dict(reassigned=i, largest_net=d["net"]+2*i, gains=d["gain"]+i,
                     losses=d["loss"]-i) for i in range(1+min(8,d["loss"]))])
    return stats, labels, distributions, [history[i] for i in selected], sensitivity


def save(folder, target):
    stats, labels, distributions, stages, sensitivity = build(folder)
    target.mkdir(parents=True, exist_ok=True)
    (target/"sensitivity.json").write_text(json.dumps(sensitivity, indent=2)+"\n", encoding="utf-8")
    (target/"checkpoints.json").write_text(json.dumps(stages, indent=2)+"\n", encoding="utf-8")
    (target/"results.json").write_text(json.dumps(stats, indent=2)+"\n", encoding="utf-8")
    for filename, rows in [("by-label.csv", labels), ("subsets.csv", distributions)]:
        with (target/filename).open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    print(json.dumps(stats["all"], indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    save(args.data, args.output)
