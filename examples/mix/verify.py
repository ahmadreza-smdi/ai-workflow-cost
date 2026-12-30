"""Reproduce the category comparison from local copies of the original data."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from build import run
from mix import read

HERE = Path(__file__).resolve().parent


def check(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError("Digest mismatch for " + path.name)


def verify(data):
    spec = json.loads((HERE / "inputs.json").read_text(encoding="utf-8"))
    for item in spec["items"]:
        check(data / item["name"], item["sha256"])
    with (data / "train.csv").open(encoding="utf-8", newline="") as f:
        counts = Counter(row["category"] for row in csv.DictReader(f))
    check(HERE / "weights.csv", spec["weight_table_sha256"])
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        subprocess.run([sys.executable, "-B", str(HERE / "paired/reproduce.py"),
                        str(data.resolve()), str(work)], check=True, cwd=work)
        check(work / "by-label.csv", spec["paired_by_label_sha256"])
        with (work / "by-label.csv").open(encoding="utf-8", newline="") as f:
            expected = [(r["reference"], int(r["rows"]), int(r["old_correct"]),
                         int(r["new_correct"]), counts[r["reference"]])
                        for r in csv.DictReader(f)]
        if set(counts) != {r[0] for r in expected} or expected != read(HERE / "weights.csv"):
            raise ValueError("Category counts disagree")
        out = work / "mix"
        results = run(out)
        for key in ["results.json", "scenarios.csv"]:
            if (out / key).read_text(encoding="utf-8") != (HERE / key).read_text(encoding="utf-8"):
                raise ValueError("Rebuild disagrees for " + key)
        print(f"Verified {sum(counts.values())} train rows, {sum(x[1] for x in expected)} test rows, "
              f"{len(expected)} categories and {len(results)} scenarios.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 verify.py /path/to/banking_data")
    verify(Path(sys.argv[1]))
