"""Recreate the comparison table for six hypothetical completion quotes."""
from pathlib import Path
import csv
import io
import sys

from finish_cost import run

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "paired-ledgers"
PAIRED = OLD / "fictional-manual.csv", OLD / "fictional-ai.csv"
SUPPORT = HERE / "support-a.csv", HERE / "support-b.csv"
NAMES = ["quote4", "tie", "redo", "uncertain", "repair", "return"]


def scenario(name):
    if name not in NAMES:
        raise ValueError("Unknown example")
    files = SUPPORT if name in ("repair", "return") else PAIRED
    return run(*files, HERE / (name + ".csv"), "Fictional review",
               "One accepted result per case under the agreed test", "USD")


def summary():
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["estimate", "cases", "accepted_A", "accepted_B", "spent_A", "spent_B",
                     "A_low", "A_high", "B_low", "B_high", "B_minus_A_low",
                     "B_minus_A_high", "lower_cost"])
    for name in NAMES:
        report = scenario(name)
        plans = [x["summary"] for x in report["recorded"]["workflows"]]
        result = report["conditional_totals"]
        writer.writerow([name, report["recorded"]["shared_results_attempted"],
                         *(x["accepted_results"] for x in plans),
                         *(x["total_cost"] for x in plans),
                         *result["A_finished"], *result["B_finished"],
                         *result["B_minus_A"], result["comparison"]])
    return output.getvalue()


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        if summary() != (HERE / "scenarios.csv").read_text(encoding="utf-8"):
            raise SystemExit("Published table differs from the ledger calculations")
        print("All six comparisons match the published table.")
    elif sys.argv[1:]:
        raise SystemExit("Run replay.py with no arguments or --check")
    else:
        sys.stdout.write(summary())
