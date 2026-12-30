"""Compare AI evaluation runs by task ID and diagnose a positional join.

Ahmadreza Samadi, December 2026. Standard library only. See README.md.
"""
import argparse
import csv
import hashlib
import io
import itertools
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
LIMIT = 5000
KEY = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}")
DOMAINS = ("retail", "telecom")
AGENTS = ("claude-3-7-sonnet-20250219", "gpt-4.1-2025-04-14",
          "gpt-4.1-mini-2025-04-14", "o4-mini-2025-04-16")
TRIALS = (1, 2, 3, 4)


def check(ok, message):
    if not ok:
        raise ValueError(message)


def cents(n):
    check(re.fullmatch(r"0|[1-9][0-9]{0,6}", str(n)) is not None, "Enter 0 to 9999999 whole cents")
    return int(n)


def parse(text):
    lines = text.removeprefix("\ufeff").replace("\r\n", "\n").removesuffix("\n").split("\n")
    check(lines[0] == "task_id,pass" and 1 <= len(lines) - 1 <= LIMIT, "Check header and row count")
    result = []
    for line in lines[1:]:
        cols = line.split(",")
        check(len(cols) == 2 and KEY.fullmatch(cols[0]) and cols[1] in ("0", "1"), "Check ID and binary score")
        result.append((cols[0], int(cols[1])))
    check(len(dict(result)) == len(result), "Duplicate task ID")
    return result


def compare(first, second, retry=100, handoff=800):
    """first and second are lists of distinct (anonymous ID, integer 0 or 1) pairs."""
    retry, handoff = cents(retry), cents(handoff)
    for trial in (first, second):
        check(1 <= len(trial) <= LIMIT, "Check row count")
        check(all(KEY.fullmatch(k) and type(p) is int and p in (0, 1) for k, p in trial), "Check row")
        check(len(dict(trial)) == len(trial), "Duplicate task ID")
    lookup = dict(second)
    check(dict(first).keys() == lookup.keys(), "Task ID sets differ")
    n = len(first)
    a, b = sum(p for _, p in first), sum(p for _, p in second)
    mismatches = sum(k != h for (k, _), (h, _) in zip(first, second))
    wrong = sum(lookup[k] != p for (k, _), (_, p) in zip(first, second))
    failures = n - a
    direct = failures * handoff
    out = dict(tasks=n, first_pass=a, second_pass=b, displaced=mismatches,
               wrong_score=wrong, retries=failures, retry_cents=retry,
               handoff_cents=handoff, direct_cents=direct)
    for label, scores in (("id", [lookup[k] for k, _ in first]), ("row", [p for _, p in second])):
        fixed = sum(not p and q for (_, p), q in zip(first, scores))
        lost = fixed + a - b
        bill = failures * retry + (failures - fixed) * handoff
        out.update({label + "_fixed": fixed, label + "_lost": lost,
                    label + "_bill_cents": bill, label + "_saving_cents": direct - bill})
    return out


def render(records):
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return buf.getvalue().encode("utf-8")


def rebuild(folder):
    """Keep the original sequence within each trial. Replace exact IDs with domain aliases."""
    groups = {}
    seen = set()
    for r in json.loads((ROOT / "sources.json").read_bytes()):
        d, name = r["domain"], r["name"]
        agent = name.split("_")[0]
        check(d in DOMAINS and agent in AGENTS and (d, agent) not in seen, "Unexpected file")
        check(re.fullmatch(r"[a-z0-9_.-]+\.json", name), "Unexpected filename")
        seen.add((d, agent))
        raw = (folder / name).read_bytes()
        check(len(raw) == r["bytes"] and hashlib.sha256(raw).hexdigest() == r["sha256"], "Input changed")
        obj = json.loads(raw)
        info = obj["info"]
        check(info["environment_info"]["domain_name"] == d and info["agent_info"]["llm"] == agent
              and info["user_info"]["llm"] == AGENTS[1] and info["num_trials"] == 4, "Configuration")
        records = {t["id"]: t for t in obj["tasks"]}
        check(len(records) == len(obj["tasks"]) == 114 and groups.setdefault(d, records) == records, "Roster")
        aliases = {key: d[0].upper() + f"{i:03d}" for i, key in enumerate(sorted(records), 1)}
        by_trial = {i: [] for i in TRIALS}
        for run in obj["simulations"]:
            trial, key, score = run["trial"], run["task_id"], run["reward_info"]["reward"]
            check(type(trial) is int and trial + 1 in TRIALS and key in aliases, "Unknown trial or task")
            check(type(score) in (float, int) and score in (0, 1), "Score")
            by_trial[trial + 1].append((aliases[key], int(score)))
        for trial, pairs in by_trial.items():
            check(len(pairs) == len(dict(pairs)) == 114, "Trial coverage")
            for pos, (k, p) in enumerate(pairs, 1):
                yield dict(domain=d, configuration=agent, trial=trial, position=pos, task_id=k, passed=p)
    check(seen == set(itertools.product(DOMAINS, AGENTS)), "Missing file")


def table(raw, retry=100, handoff=800):
    data = {}
    for r in csv.DictReader(io.StringIO(raw.decode("utf-8"))):
        d, a, t = r["domain"], r["configuration"], int(r["trial"])
        check(d in DOMAINS and a in AGENTS and t in TRIALS, "Unknown group")
        seq = data.setdefault((d, a, t), [])
        check(int(r["position"]) == len(seq) + 1 and r["passed"] in ("0", "1"), "Position or score")
        seq.append((r["task_id"], int(r["passed"])))
    for d, a, t in itertools.product(DOMAINS, AGENTS, TRIALS):
        seq = data.get((d, a, t), [])
        expected = {d[0].upper() + f"{v:03d}" for v in range(1, 115)}
        check(len(seq) == 114 and dict(seq).keys() == expected, "Missing or duplicate archived task")
    for d, a in itertools.product(DOMAINS, AGENTS):
        for i, j in itertools.permutations(TRIALS, 2):
            yield dict(domain=d, configuration=a, first=i, second=j,
                       **compare(data[d, a, i], data[d, a, j], retry, handoff))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--verify", type=Path, help="directory with the eight original JSON files")
    mode.add_argument("--compare", type=Path, nargs=2, metavar=("FIRST", "SECOND"))
    parser.add_argument("--retry-cents", default="100")
    parser.add_argument("--handoff-cents", default="800")
    args = parser.parse_args()
    try:
        retry, handoff = cents(args.retry_cents), cents(args.handoff_cents)
        if args.compare:
            check(all(p.stat().st_size <= 350100 for p in args.compare), "File too large")
            data = [parse(p.read_bytes().decode("utf-8")) for p in args.compare]
            records = [compare(*data, retry, handoff)]
        else:
            raw = (ROOT / "trials.csv").read_bytes()
            if args.verify:
                check(render(list(rebuild(args.verify))) == raw, "Trial files differ")
            records = list(table(raw, retry, handoff))
        sys.stdout.buffer.write(render(records))
    except (ValueError, KeyError, TypeError, OSError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
