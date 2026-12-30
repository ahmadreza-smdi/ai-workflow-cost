"""Reproduce the BANKING77 routing cost sensitivity tables using Python 3.10+."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "paired"))
import reproduce as models

MULTIPLIERS = (2, 5, 10, 20)
RULES = ("reference", "destination")


def compare(first, second):
    return "A" if first < second else ("B" if second < first else "tie")


def bill(total, targeted, multiplier):
    if any(type(x) is not int for x in (total, targeted, multiplier)) or not 0 <= targeted <= total or multiplier < 1:
        raise ValueError("Use whole error counts and a positive integer price")
    return total + targeted * (multiplier - 1)


def tie(a, b, x, y):
    """First multiplier >= 1 that ties the two costs, if any."""
    if x == y:
        return "all" if a == b else "none"
    threshold = 1 + Fraction(b - a, x - y)
    return str(threshold) if threshold >= 1 else "none"


def summarize(tuples, labels, sample):
    if not tuples or len(set(labels)) != len(labels):
        raise ValueError("Expected rows and distinct labels")
    known = set(labels)
    counts = {(model, rule): Counter() for model in "AB" for rule in RULES}
    for ref, a, b in tuples:
        if not {ref, a, b} <= known:
            raise ValueError("Unknown topic")
        for model, guess in (("A", a), ("B", b)):
            if guess != ref:
                counts[model, "reference"][ref] += 1
                counts[model, "destination"][guess] += 1
    ta, tb = (sum(counts[k, "reference"].values()) for k in "AB")
    records, scenarios = [], []
    for label in sorted(labels):
        base = dict(sample=sample, tickets=len(tuples), topic=label, errors_A=ta, errors_B=tb)
        for rule in RULES:
            x, y = counts["A", rule][label], counts["B", rule][label]
            base[rule + "_A"] = x
            base[rule + "_B"] = y
            base[rule + "_tie_at"] = tie(ta, tb, x, y)
        records.append(base)
        for price in MULTIPLIERS:
            item = dict(sample=sample, topic=label, multiplier=price)
            for rule in RULES:
                a = bill(ta, base[rule + "_A"], price)
                b = bill(tb, base[rule + "_B"], price)
                item.update({rule + "_A": a, rule + "_B": b, rule + "_cheaper": compare(a, b)})
            item["opposite"] = int({item["reference_cheaper"], item["destination_cheaper"]} == {"A", "B"})
            scenarios.append(item)
    return records, scenarios


def evaluate(folder):
    train, test = models.inputs(folder)
    labels = sorted({y for _, y in train})
    if (len(train), len(test), len(labels)) != (10003, 3080, 77):
        raise ValueError("Check the fixed split")
    first = models.predict(train, test, False)[0]
    second = models.predict(train, test, True)[0]
    copies = Counter(words for words, _ in test)
    records, scenarios = [], []
    for scope in ("all", "singletons"):
        keep = [(ref, a, b) for (words, ref), a, b in zip(test, first, second, strict=True)
                if scope == "all" or copies[words] == 1]
        r, s = summarize(keep, labels, scope)
        records.extend(r)
        scenarios.extend(s)
    summary = []
    for scope in ("all", "singletons"):
        for price in MULTIPLIERS:
            part = [r for r in scenarios if r["sample"] == scope and r["multiplier"] == price]
            line = dict(sample=scope, multiplier=price)
            for rule in RULES:
                counts = Counter(v[rule + "_cheaper"] for v in part)
                for cost in ("A", "tie", "B"):
                    line[rule + "_" + cost] = counts[cost]
            line["opposite"] = sum(r["opposite"] for r in part)
            summary.append(line)
    return {"topics.csv": records, "comparisons.csv": scenarios, "summary.csv": summary}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="Local folder holding the two original BANKING77 CSVs")
    parser.add_argument("output", type=Path, help="New directory to create")
    args = parser.parse_args()
    outputs = evaluate(args.inputs)
    args.output.mkdir(parents=True, exist_ok=False)
    for name, result in outputs.items():
        with (args.output / name).open("x", encoding="utf-8", newline="") as out:
            writer = csv.DictWriter(out, fieldnames=result[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(result)
        print(name, len(result))


if __name__ == "__main__":
    main()
