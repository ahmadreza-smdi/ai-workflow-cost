"""Reproduce the published retry comparison with Python 3.10+ and no network."""
import csv
import hashlib
import io
import itertools
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGEST = "81d2fc82767d67ef0471ae7a20eb3076335b6080dc10579f84cdd91fb95a8a8e"


def read_patterns(data):
    data = data.replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("These are not the published pattern counts")
    groups = defaultdict(dict)
    for row in csv.DictReader(io.StringIO(data.decode("utf-8"))):
        groups[row["configuration"]][row["pass_mask"]] = int(row["tasks"])
    return groups


def compare(counts, i, j):
    """Trials i, j screen tasks. Both unused trials check repeatability."""
    if i == j or any(type(t) is not int or t not in range(4) for t in (i, j)):
        raise ValueError("Choose two different trials from 0 to 3")
    if set(counts) != {format(k, "04b") for k in range(16)} or any(
        type(n) is not int or n < 0 for n in counts.values()
    ) or sum(counts.values()) != 114:
        raise ValueError("Expected 16 counts covering 114 tasks")

    def count(predicate):
        return sum(n for m, n in counts.items() if predicate(m))

    def flagged(m):
        return any(m[k] == "0" for k in range(4) if k not in (i, j))

    def recovered(m):
        return m[i] == "0" and m[j] == "1"

    def twice(m):
        return m[i] == m[j] == "1"

    retries = count(lambda m: m[i] == "0")
    new = count(recovered)
    left = retries - new
    saved = 8 * new - retries
    return dict(first=i, second=j, retries=retries, recovered=new,
                recovered_flagged=count(lambda m: recovered(m) and flagged(m)),
                twice=count(twice), twice_flagged=count(lambda m: twice(m) and flagged(m)),
                accepted=114 - left,
                accepted_flagged=count(lambda m: (m[i] == "1" or m[j] == "1") and flagged(m)),
                handoffs=left, baseline=114 + 8 * retries,
                bill=114 + retries + 8 * left, saved=saved)


def calculate():
    groups = read_patterns((HERE / "patterns.csv").read_bytes())
    return [dict(configuration=a, **compare(counts, i, j))
            for a, counts in groups.items() for i, j in itertools.permutations(range(4), 2)]


def encode(rows):
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def summary(rows):
    by_key = {(r["configuration"], r["first"], r["second"]): r for r in rows}
    pairs = [(r, by_key[a, j, i]) for (a, i, j), r in by_key.items() if i < j]
    return dict(orders=len(rows), cheaper=sum(r["saved"] > 0 for r in rows),
                tied=sum(r["saved"] == 0 for r in rows), pairs=len(pairs),
                flips=sum(x["saved"] * y["saved"] < 0 for x, y in pairs),
                higher_flag_share=sum(
                    r["recovered_flagged"] * r["twice"] > r["twice_flagged"] * r["recovered"]
                    for r in rows if r["recovered"] and r["twice"]))


if __name__ == "__main__":
    table = calculate()
    if encode(table) != (HERE / "comparisons.csv").read_text(encoding="utf-8"):
        raise SystemExit("Published table differs from the replay")
    print(summary(table))
