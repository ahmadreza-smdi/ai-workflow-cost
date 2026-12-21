"""Replay a second-test decision. Python 3.10+, standard library, no network."""
import argparse
import csv
import hashlib
import io
import itertools
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
TRIALS = range(4)
COLUMNS = ["task", "trial_0", "trial_1", "trial_2", "trial_3"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_cases(stream):
    rows = csv.reader(stream, strict=True)
    require(next(rows, []) == COLUMNS, "Need header " + ",".join(COLUMNS))
    cases = {}
    for line, row in enumerate(rows, 2):
        require(len(row) == 5 and all(x in ("0", "1") for x in row[1:]),
                f"Row {line} needs four binary scores")
        key = row[0].strip()
        require(key and key not in cases, f"Blank or repeated task on row {line}")
        cases[key] = tuple(map(int, row[1:]))
    require(cases, "No cases")
    return list(cases.values())


def percentage(n, d):
    return f"{100 * n / d:.2f}" if d else "NA"


def replay(scores, name="local"):
    """Keep the holdout identical under both rules within each ordered split."""
    require(scores and all(len(row) == 4 and all(type(x) is int and x in (0, 1)
                                                 for x in row) for row in scores),
            "Need four binary results per task")
    splits = []
    for first, second in itertools.permutations(TRIALS, 2):
        left, right = sorted(set(TRIALS) - {first, second})
        a = b = flag_a = flag_b = 0
        for row in scores:
            if row[first]:
                a += 1
                flagged = not (row[left] and row[right])
                flag_a += flagged
                if row[second]:
                    b += 1
                    flag_b += flagged
        splits.append(dict(agent=name, first=first, second=second, holdout_1=left,
                           holdout_2=right, cleared_a=a, flagged_a=flag_a, cleared_b=b,
                           flagged_b=flag_b, flagged_pct_b=percentage(flag_b, b),
                           extra_tests=a, flags_removed=flag_a - flag_b,
                           withheld_both_pass=a - b - (flag_a - flag_b)))

    def total(field):
        return sum(row[field] for row in splits)

    valid = [row for row in splits if row["cleared_b"]]
    rates = [row["flagged_b"] / row["cleared_b"] for row in valid]
    hist = [0] * 5
    for row in scores:
        hist[sum(row)] += 1
    removed = total("flags_removed")
    result = dict(agent=name, tasks=len(scores),
                  **{f"pass_{i}": n for i, n in enumerate(hist)},
                  cleared_a=total("cleared_a"), flagged_a=total("flagged_a"),
                  flagged_pct_a=percentage(total("flagged_a"), total("cleared_a")),
                  cleared_b=total("cleared_b"), flagged_b=total("flagged_b"),
                  flagged_pct_b=percentage(total("flagged_b"), total("cleared_b")),
                  defined_splits=len(valid),
                  min_pct_b=percentage(min(rates), 1) if rates else "NA",
                  max_pct_b=percentage(max(rates), 1) if rates else "NA",
                  extra_tests=total("extra_tests"), flags_removed=removed,
                  withheld_both_pass=total("withheld_both_pass"),
                  tests_per_flag_removed=f"{total('extra_tests') / removed:.2f}" if removed else "NA")
    return result, splits


def parse_archive(data, agent):
    info = data["info"]
    require(info["num_trials"] == 4 and info["environment_info"]["domain_name"] == "telecom"
            and info["agent_info"]["llm"] == agent
            and info["user_info"]["llm"] == "gpt-4.1-2025-04-14", "Configuration mismatch")
    roster = {x["id"]: x for x in data["tasks"]}
    require(len(roster) == len(data["tasks"]) == 114, "Unexpected roster")
    runs = {key: {} for key in roster}
    for run in data["simulations"]:
        key, index = run["task_id"], run["trial"]
        require(key in runs and type(index) is int and index in TRIALS
                and index not in runs[key], "Unknown task or invalid trial")
        require(run["termination_reason"] in {"user_stop", "max_steps"}, "Unexpected stop")
        reward = (run["reward_info"] or {}).get("reward")
        require(type(reward) in (float, int) and reward in (0, 1), "Invalid reward")
        runs[key][index] = int(reward)
    require(all(len(row) == 4 for row in runs.values()), "Missing trial")
    return roster, [tuple(row[t] for t in TRIALS) for row in runs.values()]


def render(rows):
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def verify(directory):
    sources = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
    require(len(sources) == 4, "Expected four files")
    summary, splits, roster = [], [], None
    sensitivity = []
    for item in sources:
        name = item["url"].rsplit("/", 1)[-1]
        require(re.fullmatch(r"[a-z0-9._-]+\.json", name), "Unexpected filename")
        raw = (directory / name).read_bytes()
        require(len(raw) == item["bytes"] and hashlib.sha256(raw).hexdigest() == item["sha256"],
                "Download differs from the pinned input")
        agent = name.split("_")[0]
        data = json.loads(raw)
        tasks, scores = parse_archive(data, agent)
        limited = [r["task_id"] for r in data["simulations"] if r["termination_reason"] == "max_steps"]
        exclude = set(limited)
        reduced = [scores[i] for i, key in enumerate(tasks) if key not in exclude]
        check, _ = replay(reduced, agent)
        sensitivity.append(dict(agent=agent, step_limit_runs=len(limited),
                                excluded_tasks=len(exclude), retained_tasks=len(reduced),
                                cleared_b=check["cleared_b"], flagged_b=check["flagged_b"],
                                flagged_pct_b=check["flagged_pct_b"]))
        require(roster is None or tasks == roster, "Different task definitions")
        roster = tasks
        row, detail = replay(scores, agent)
        summary.append(row)
        splits.extend(detail)
    for filename, rows in (("results.csv", summary), ("splits.csv", splits),
                           ("sensitivity.csv", sensitivity)):
        require((HERE / filename).read_text(encoding="utf-8") == render(rows),
                filename + " did not reproduce")
    print("Verified four sources, four summaries, 48 splits and four sensitivity checks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--cases", type=Path, help="Local CSV with four scored trials per task")
    source.add_argument("--verify", type=Path, help="Folder containing the four original JSON files")
    parser.add_argument("--splits", action="store_true", help="Report each split with --cases")
    args = parser.parse_args()
    try:
        if args.verify:
            if args.splits:
                parser.error("--splits needs --cases")
            verify(args.verify)
        else:
            with args.cases.open(encoding="utf-8-sig", newline="") as stream:
                row, details = replay(read_cases(stream))
            sys.stdout.write(render(details if args.splits else [row]))
    except (OSError, ValueError, csv.Error, KeyError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
