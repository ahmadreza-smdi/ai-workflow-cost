"""Score two review rules on a separate local pilot. Python 3.10+."""
import argparse
import csv
from decimal import Decimal
import json
from pathlib import Path
import re
from compare import summary


def read(path, fields):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != fields.split(","):
            raise ValueError(f"Expected header {fields}.")
        data = {}
        seen = set()
        for row in reader:
            if len(row) != len(fields.split(",")):
                raise ValueError(f"Check the field count at line {reader.line_num}.")
            ident = row[0]
            tokens = row[:-1] if len(row) > 1 else row
            if (ident.lower() in seen or
                    not all(re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,39}", v) for v in tokens)):
                raise ValueError(f"Check codes and duplicate IDs at line {reader.line_num}.")
            seen.add(ident.lower())
            if len(row) > 1:
                if not re.fullmatch(r"[0-9]{1,16}(?:\.[0-9]{1,16})?", row[-1]):
                    raise ValueError(f"Invalid gap at line {reader.line_num}.")
                row[-1] = Decimal(row[-1])
            data[ident] = tuple(row[1:])
    if not data:
        raise ValueError("No data.")
    return data


def run(roster, trial):
    expected = read(roster, "id")
    answers = read(trial, "id,reference,primary,second,gap")
    if answers.keys() != expected.keys():
        raise ValueError("Reconcile all result IDs with the original roster.")
    labels = [v for row in answers.values() for v in row[:3]]
    if len(set(labels)) != len({s.lower() for s in labels}):
        raise ValueError("Use consistent letter case for label codes.")
    order = dict(enumerate(sorted(answers), 1))
    refs, a, b = {}, {}, {}
    for i, ident in order.items():
        key, first, second, gap = answers[ident]
        refs[i] = key
        a[i], b[i] = (first, gap), (second, None)
    stats, diff, close = summary(refs, {"first": a, "second": b},
                                 "first", "second", set(refs), "pilot")
    def names(group):
        return [order[i] for i in sorted(group)]
    misses = {i for i in refs if refs[i] != a[i][0]}
    return dict(counts=stats, both_queues=names(diff & close),
                disagreements_only=names(diff - close), small_gaps_only=names(close - diff),
                same_wrong_label=names(misses - diff), neither_queue_misses=names(misses - diff - close))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster")
    parser.add_argument("trial")
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.roster, args.trial), indent=2))
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
