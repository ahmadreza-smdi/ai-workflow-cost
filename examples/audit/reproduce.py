"""Rebuild the BANKING77 review comparison offline. Requires pinned local inputs."""
import argparse
import csv
import hashlib
import io
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

from audit import audit

HERE = Path(__file__).resolve().parent
BUDGET = 308


def dataset(folder):
    pins = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
    data = {}
    for item in pins["items"]:
        name = item["name"]
        if name in ("train.csv", "test.csv", "categories.json"):
            blob = (folder / name).read_bytes()
            if hashlib.sha256(blob).hexdigest() != item["sha256"]:
                raise ValueError(f"{name} differs from the published input")
            data[name] = blob.decode("utf-8")
    labels = sorted(json.loads(data["categories.json"]))

    def rows(split):
        reader = csv.DictReader(io.StringIO(data[split + ".csv"], newline=""))
        return [(tuple(re.findall("[a-z0-9]+", row["text"].lower())), row["category"])
                for row in reader]
    return labels, rows("train"), rows("test")


def order(prefix, row):
    return hashlib.sha256(f"{prefix}:{row}".encode("ascii")).digest()


def classify(labels, train, test):
    counts = {label: Counter() for label in labels}
    observed = defaultdict(set)
    for words, label in train:
        counts[label].update(words)
        observed[words].add(label)
    vocab = set().union(*counts.values())
    logs = {}
    for label, freq in counts.items():
        total = sum(freq.values()) + len(vocab)
        logs[label] = {word: math.log((freq[word] + 1) / total) for word in vocab}
    ranked = []
    overlap = conflict = ties = unknown = 0
    repeated = Counter()
    seen_labels = defaultdict(set)
    for row, (words, actual) in enumerate(test, 1):
        kept = tuple(w for w in words if w in vocab)
        scores = sorted((-round(math.fsum(logs[c][w] for w in kept), 10), c)
                        for c in labels)
        gap = round(scores[1][0] - scores[0][0], 10)
        ranked.append((gap, order("audit", row), row, int(scores[0][1] != actual)))
        ties += gap == 0
        unknown += not kept
        if words in observed:
            overlap += 1
            conflict += bool(observed[words] - {actual})
        repeated[words] += 1
        seen_labels[words].add(actual)
    ranked.sort()
    details = dict(vocabulary=len(vocab), score_ties_at_top=ties, no_known_tokens=unknown,
                   same_tokens_in_train=overlap, train_overlap_with_other_label=conflict,
                   repeated_test_rows_after_first=len(test) - len(repeated),
                   test_sequences_with_multiple_labels=sum(len(v) > 1 for v in seen_labels.values()),
                   train_sequences_with_multiple_labels=sum(len(v) > 1 for v in observed.values()))
    return [(row, flag) for _, _, row, flag in ranked], details


def distribution(r, bad, s):
    """Integer counts of the possible subsets, including the empty subset."""
    total = math.comb(r, s)
    weights = [(x, math.comb(bad, x) * math.comb(r - bad, s - x))
               for x in range(max(0, s - r + bad), min(bad, s) + 1)]
    if sum(w for _, w in weights) != total:
        raise ArithmeticError("Incomplete probability mass")
    return total, weights


def quantile(total, weights, fortieths):
    cumulative = 0
    for x, weight in weights:
        cumulative += weight
        if 40 * cumulative >= fortieths * total:
            return x
    raise ArithmeticError("Quantile outside support")


def comparison(n, errors, k, t, s, outcomes):
    r = n - k
    p = (errors - t) / r if r else 0
    expected = t + s * p
    denom, weights = distribution(r, errors - t, s)
    lo, hi = [quantile(denom, weights, q) for q in (1, 39)]
    record = dict(priority=k, priority_flags=t, random_reviews=s,
                  expected_found=expected, expected_missed=errors - expected,
                  expected_reviewed_rate=expected / (k + s),
                  found_q025=t + lo, found_q975=t + hi)
    sd = mean = lower = upper = None
    if s or not r:
        variance = p * (1 - p) * (r - s) / (s * (r - 1)) if r > 1 else 0
        sd = math.sqrt(variance) * r / n
        mean = (t + r * p) / n
        lower, upper = [audit(n, k, t, s, x, random_sample=True)["estimated_rate"]
                        for x in (lo, hi)]
    record.update(mean_estimate=mean, estimate_sd=sd, estimate_q025=lower, estimate_q975=upper)
    if outcomes is not None:
        for x, w in weights:
            outcome = audit(n, k, t, s, x, random_sample=True)
            outcomes.append(dict(priority=k, random_reviews=s, random_flags=x,
                                 found=t + x, estimated_rate=outcome["estimated_rate"],
                                 probability=f"{w / denom:.14g}",
                                 subset_count=w, all_subsets=denom))
    return {key: round(v, 12) if isinstance(v, float) else v for key, v in record.items()}


def build(folder):
    labels, train, test = dataset(folder)
    ranked, diagnostics = classify(labels, train, test)
    n = len(ranked)
    errors = sum(flag for row, flag in ranked)
    report = dict(train=len(train), labels=len(labels), n=n, mismatches=errors,
                  rate=errors / n, budget=BUDGET, diagnostics=diagnostics,
                  comparisons=[], illustrations=[])
    plans, outcomes = [], []
    t = 0
    for k in range(BUDGET + 1):
        s = BUDGET - k
        featured = k in (0, 246, 308)
        plan = comparison(n, errors, k, t, s, outcomes if featured else None)
        plans.append(plan)
        if featured:
            report["comparisons"].append(plan)
            subset = sorted(ranked[k:], key=lambda x: order("draw", x[0]))[:s]
            x = sum(flag for row, flag in subset)
            report["illustrations"].append(dict(priority=k, priority_flags=t, other=s,
                                                 other_flags=x, **audit(n, k, t, s, x, random_sample=True)))
        t += ranked[k][1]
    return report, plans, outcomes


def save(folder, target):
    report, plans, outcomes = build(folder)
    target.mkdir(parents=True, exist_ok=False)
    for name, rows in (("plans", plans), ("distributions", outcomes)):
        with (target / (name + ".csv")).open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    (target / "results.json").write_text(json.dumps(report, indent=2) + "\n",
                                         encoding="utf-8", newline="\n")
    print("Wrote the aggregate report and two tables.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", type=Path, help="Local BANKING77 banking_data folder")
    cli.add_argument("target", type=Path, help="A new folder to create for results")
    args = cli.parse_args()
    save(args.folder, args.target)
