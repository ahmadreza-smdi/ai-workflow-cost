"""How many of the same cases passed both workflows? Offline tool by Ahmadreza Samadi."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import sys

from compare_ledgers import compare


def bounds(population, accepted_a, accepted_b):
    """Return all feasible overlap and disagreement counts for a fixed set of cases."""
    if any(type(x) is not int for x in (population, accepted_a, accepted_b)):
        raise ValueError("Counts must be whole numbers")
    if population < 1 or not (0 <= accepted_a <= population and 0 <= accepted_b <= population):
        raise ValueError("Use a positive population and accepted counts from zero to the population")
    total = accepted_a + accepted_b
    low, high = max(0, total - population), min(accepted_a, accepted_b)
    return {
        "schema_version": 1,
        "mode": "counts",
        "cases": population,
        "accepted_a": accepted_a,
        "accepted_b": accepted_b,
        "both_min": low,
        "both_max": high,
        "changed_min": total - 2 * high,
        "changed_max": total - 2 * low,
        "changed_step": 2,
        "feasible_tables": high - low + 1,
        "scope": "Possible counts for the same cases under one fixed rule. No pairing observed.",
    }


def _accepted(path, report):
    # Reuse the published validator without changing its CLI, output or older kits.
    # Parse only the exact bytes that passed validation, even if a file is being edited.
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != report["input_sha256"]:
        raise ValueError("A ledger changed during comparison. Retry with fixed files.")
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    return {r["result_id"].strip() for r in reader if r["outcome"].strip() == "accepted"}


def paired(left, right, task, criterion, currency):
    """Validate matched ledgers, then count each result ID once, including retries."""
    report = compare(left, right, task, criterion, currency, "A", "B")
    a, b = report["workflows"]
    ids_a, ids_b = _accepted(left, a), _accepted(right, b)
    n = report["shared_results_attempted"]
    result = bounds(n, len(ids_a), len(ids_b))
    result.update({
        "mode": "ledgers",
        "both": len(ids_a & ids_b),
        "only_a": len(ids_a - ids_b),
        "only_b": len(ids_b - ids_a),
        "neither": n - len(ids_a | ids_b),
        "changed": len(ids_a ^ ids_b),
        "currency_label": currency,
        "scope": ("Caller-recorded acceptance on matching result IDs. Verify the cases, period, "
                  "acceptance rule and cost allocation. No independent correctness check."),
    })
    for name, row in (("a", a), ("b", b)):
        summary = row["summary"]
        if result["accepted_" + name] != summary["accepted_results"]:
            raise ValueError("Inconsistent acceptance counts")
        result["costs_" + name] = {
            k: summary[k] for k in ("attempts", "total_cost", "cost_per_accepted_result",
                                    "cost_per_accepted_result_exact_fraction")
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    counts = modes.add_parser("counts", help="Feasible range when only totals are available")
    for key in ("population", "accepted_a", "accepted_b"):
        counts.add_argument(key, type=int)
    ledgers = modes.add_parser("ledgers", help="Observed pairing from two validated local CSV files")
    ledgers.add_argument("a")
    ledgers.add_argument("b")
    ledgers.add_argument("--task", required=True)
    ledgers.add_argument("--criterion", required=True)
    ledgers.add_argument("--currency", required=True)
    args = parser.parse_args()
    try:
        if args.mode == "counts":
            data = bounds(args.population, args.accepted_a, args.accepted_b)
        else:
            data = paired(args.a, args.b, args.task, args.criterion, args.currency)
        output = json.dumps(data, indent=2, allow_nan=False)
    except OSError:
        print("Cannot read the two ledger files. Check paths and permissions.", file=sys.stderr)
        return 2
    except (ValueError, csv.Error) as error:
        print(str(error), file=sys.stderr)
        return 2
    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
