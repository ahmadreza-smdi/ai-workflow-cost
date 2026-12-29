"""Rebuild comparisons.csv from two pinned tables in the preceding study."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
from handoffs import Trial

ROOT = Path(__file__).resolve().parent
SOURCES = {
    "policies.csv": "6f4ad69f0276c0aab14107e7be03d3fdff17327a5ef57080199dc49d48d9b0b9",
    "intersection.csv": "64bdadfa1ff48856726038109ca2703b46f34104dc05ec719a323eadb85bb367",
}


def source(filename, column):
    raw = (ROOT / filename).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCES[filename]:
        raise ValueError(f"Expected the exact published bytes of {filename}")
    matrix = {}
    for row in csv.DictReader(io.StringIO(raw.decode("utf8"))):
        key = (int(row["fold"]), row["subset"], int(row["target"]), row[column])
        if key in matrix:
            raise ValueError("Duplicate input")
        matrix[key] = row
    return matrix


def study():
    policies = source("policies.csv", "model")
    intersections = source("intersection.csv", "group")
    if len(policies) != 120 or len(intersections) != 240:
        raise ValueError("Unexpected coverage")
    for key in sorted({k[:3] for k in policies}):
        fold, subset, target = key
        a, b = [policies[key + (model,)] for model in ("words", "pairs")]
        total = int(a["total"])
        routed_a, routed_b = int(a["routed"]), int(b["routed"])
        common = int(intersections[key + ("neither",)]["n"])
        # The input names the model that ROUTED, not the one that handed off.
        a_only = int(intersections[key + ("pairs_only",)]["n"])
        b_only = int(intersections[key + ("words_only",)]["n"])
        trial = Trial(total, int(a["matches"]), int(b["matches"]), a_only, b_only, common)
        if not (int(b["total"]) == total == int(intersections[key + ("both",)]["n"]) + trial.union
                and total - routed_a == a_only + common == int(a["handed_off"])
                and total - routed_b == b_only + common == int(b["handed_off"])):
            raise ValueError("Input rosters do not reconcile")
        met = [(int(100 * int(q["matches"]) >= target * int(q["routed"]))
                if target and int(q["routed"]) else "") for q in (a, b)]
        if [str(v) for v in met] != [q["met"] for q in (a, b)] and target:
            raise ValueError("Check automatic accuracy gates")
        pa, pb = trial.perfect
        gap = pb - pa
        # First total error counts at which a tie or strict reversal is attainable.
        room = b_only if gap > 0 else a_only
        tie = abs(gap) if abs(gap) <= room else ""
        reverse = abs(gap) + 1 if 0 < abs(gap) < room else ""
        yield dict(fold=fold, subset=subset, target=target, **vars(trial),
                   met_a=met[0], met_b=met[1], review_cases=trial.union, perfect_a=pa, perfect_b=pb,
                   perfect_b_minus_a=gap, first_possible_tie=tie,
                   first_possible_reversal=reverse)


def render():
    rows = list(study())
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write a new CSV instead of checking the saved file")
    args = parser.parse_args()
    if args.out:
        with args.out.open("xb") as f:
            f.write(render())
    elif render() != (ROOT / "comparisons.csv").read_bytes():
        raise SystemExit("Results differ")
    else:
        print("Verified 60 comparisons")
