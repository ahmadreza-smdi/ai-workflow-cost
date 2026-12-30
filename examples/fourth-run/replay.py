"""After three passes, what did the remaining run show?

Ahmadreza Samadi, December 2026. Exploratory analysis of archived tau2-bench
telecom scores. See README.md for sources and interpretation. Python 3.10+.
"""
import csv
import hashlib
import io
import itertools
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
DIGEST = "81d2fc82767d67ef0471ae7a20eb3076335b6080dc10579f84cdd91fb95a8a8e"
CONFIGS = ("claude-3-7-sonnet-20250219", "gpt-4.1-2025-04-14",
           "gpt-4.1-mini-2025-04-14", "o4-mini-2025-04-16")


def dataset(raw):
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError("Check the original patterns.csv. Leading zeros matter.")
    data = {k: {} for k in CONFIGS}
    for model, mask, n in list(csv.reader(io.StringIO(raw.decode("utf-8"))))[1:]:
        if model not in data or mask in data[model] or int(n) < 0:
            raise ValueError("Unexpected model, pattern or count")
        data[model][mask] = int(n)
    expected = {"".join(bits) for bits in itertools.product("01", repeat=4)}
    for counts in data.values():
        if set(counts) != expected or sum(counts.values()) != 114:
            raise ValueError("Expected 16 counts covering 114 tasks")
    return data


def compare(model, counts):
    # The first two runs are a pair. Reversing them cannot change who passes both.
    for a, b in itertools.combinations(range(4), 2):
        c, d = [k for k in range(4) if k not in (a, b)]
        for third, last in ((c, d), (d, c)):
            group = {"00": 0, "01": 0, "10": 0, "11": 0}
            for mask, n in counts.items():
                if mask[a] == mask[b] == "1":
                    group[mask[third] + mask[last]] += n
            passed_two = sum(group.values())
            passed_three = group["11"] + group["10"]
            late = group["10"]
            yield dict(configuration=model, first_run=a + 1, second_run=b + 1,
                       third_run=third + 1, reserved_run=last + 1,
                       passed_first_two=passed_two,
                       failed_both_remaining=group["00"],
                       failed_third_only=group["01"], failed_last_only=late,
                       passed_all_four=group["11"], passed_first_three=passed_three,
                       failed_last_pct_of_three_passes=(
                           f"{100 * late / passed_three:.2f}" if passed_three else "NA"))


def render():
    data = dataset((ROOT / "patterns.csv").read_bytes())
    rows = [r for model, counts in data.items() for r in compare(model, counts)]
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


if __name__ == "__main__":
    sys.stdout.buffer.write(render())
