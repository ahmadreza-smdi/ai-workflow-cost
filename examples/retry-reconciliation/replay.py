"""Reproduce the 14 wrong-result checks on the unchanged fictional inputs."""
import copy
import csv
import hashlib
from pathlib import Path
import sys

from check_workbook import Stop, inputs, read_log, reconcile

HERE = Path(__file__).resolve().parent
BOOK = "AI-Workflow-Experiment.xlsx"
DIGEST = "bfd9f5a97e3a32d41fbf0e5cc290be3db6e281afb21a68b24b8b78a803cbf1ed"


def workbook():
    p = HERE/BOOK
    if not p.is_file():
        p = HERE.parent/BOOK
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != DIGEST:
        raise SystemExit("Use the unchanged fictional workbook included in the download.")
    return p


def check(rows, log=None):
    try:
        return reconcile(rows, log)
    except Stop:
        return {"status": "stop"}


def replay():
    data = inputs(workbook())
    log = read_log(HERE/"sample.csv")
    if reconcile(data, log)["AI"]["rejected_or_error"] != "2.10":
        raise SystemExit("Sample or log changed.")
    for i in range(7, 14):
        cell = "B"+str(i)
        old = data["Attempts"][cell]
        for j in range(7, 10):
            new = data["Results"]["A"+str(j)]
            if old == new:
                continue
            changed = copy.deepcopy(data)
            changed["Attempts"][cell] = new
            alone = check(changed)
            paired = check(changed, log)
            ai = alone.get("AI", {})
            yield dict(cell=cell, original=old, replacement=new, rows=alone["status"],
                       log=paired["status"], ai_total=ai.get("total", ""),
                       per_accepted=ai.get("per_accepted", ""),
                       rejected_or_error=ai.get("rejected_or_error", ""))


def main():
    computed = list(replay())
    with (HERE/"observations.csv").open(newline="", encoding="utf-8") as f:
        observed = list(csv.DictReader(f))
    if len(computed) != len(observed) or len(computed) != 14:
        raise SystemExit("Unexpected number of substitutions.")
    for row, obs in zip(computed, observed):
        if any(obs[k] != v for k, v in row.items()):
            raise SystemExit("Saved results disagree with the replay.")
        status = "Ready" if row["rows"] == "rows-only" else "Fix inputs"
        if obs["workbook_status"] != status:
            raise SystemExit("Recorded status differs from the row check.")
    print("14 substitutions checked. Comparison with saved workbook observations only.")
    print("Rows alone stopped", sum(r["rows"] == "stop" for r in computed))
    print("With source log stopped", sum(r["log"] == "stop" for r in computed))
    print("The replay reads the sample. It does not evaluate workbook formulas.")


if __name__ == "__main__":
    main()
