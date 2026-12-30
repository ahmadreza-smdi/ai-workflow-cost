"""Verify the guide offline. Pass a local Git checkout with the cited history to check each source."""
import csv
import hashlib
import io
import itertools
import json
from pathlib import Path
import re
import subprocess
import sys
from decimal import Decimal
from collections import Counter

ROOT = Path(__file__).resolve().parent
PROJECT = "https://github.com/ahmadreza-smdi/ai-workflow-cost/"
STEM = "Samadi-AI-Cost-Sources"
GPT = "gpt-4.1-2025-04-14"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def relation(left, right):
    if left["key"] == right["key"]:
        return "same"
    if {left["key"], right["key"]} == {"plan", "rollover"}:
        return "assumptions"
    if left["group"] == right["group"] and left["group"] in {"bank", "tel"}:
        return left["group"]
    return "other"


def check_package():
    if not __debug__:
        raise RuntimeError("Run Python without -O so validation is enabled.")
    verified = set()
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        value, name = line.split("  ")
        assert name == Path(name).name and name not in verified and name != "SHA256SUMS"
        assert digest((ROOT / name).read_bytes()) == value, name
        verified.add(name)
    assert {"README.md", "README.fa.md", "README.ar.md", "sources.json", "verify.py",
            "Samadi-AI-Cost-Guide.html", "pairs.csv", "sources.csv"} <= verified
    data = json.loads((ROOT / "sources.json").read_bytes())
    assert len({r["key"] for r in data}) == len(data) == 20
    assert len({r["citation"]["id"].lower() for r in data}) == 20
    assert Counter(r["group"] for r in data) == dict(bank=6, tel=5, fiction=8, software=1)
    assert all(set(r["text"]) == {"en", "fa", "ar"} for r in data)
    assert all(r["citation"]["author"] == [{"given": "Ahmadreza", "family": "Samadi"}] for r in data)
    assert all(r["citation"]["URL"].startswith(PROJECT) for r in data)
    expected = [(a["key"], b["key"], relation(a, b)) for a, b in itertools.combinations(data, 2)]
    with (ROOT / "pairs.csv").open(encoding="utf-8", newline="") as f:
        assert list(csv.reader(f))[1:] == [list(row) for row in expected]
    assert Counter(x[2] for x in expected) == dict(bank=15, tel=10, assumptions=1, other=164)
    assert {STEM + suffix for suffix in [".ris", ".bib", ".csl.json"]} <= verified
    refs = json.loads((ROOT / (STEM + ".csl.json")).read_bytes())
    assert refs == [x["citation"] for x in data]
    ris = (ROOT / (STEM + ".ris")).read_text(encoding="utf-8").strip().split("\n\n")
    bib = (ROOT / (STEM + ".bib")).read_text(encoding="utf-8").strip().split("\n\n")
    assert len(ris) == len(bib) == len(data)
    for r, entry, block in zip(refs, ris, bib):
        assert entry.endswith("ER  -") and "AU  - Samadi, Ahmadreza" in entry
        assert "ET  - " + r["version"] + "\n" in entry and "TI  - " + r["title"] + "\n" in entry
        assert "{" + r["id"] + "," in block and "Samadi, Ahmadreza" in block
        assert "{" + r["version"] + "}" in block and "{{" + r["title"].replace("%", r"\%") + "}}" in block
        assert r["URL"] in entry and r["URL"] in block
    return data


def check_checkout(data, root):
    def source(row, field):
        prefix = PROJECT + "blob/" + row["ref"] + "/"
        assert row[field].startswith(prefix)
        path = row[field][len(prefix):]
        assert re.fullmatch(r"[a-zA-Z0-9._/-]+", path) and ".." not in path
        assert re.fullmatch("[0-9a-f]{40}", row["commit"])
        return subprocess.check_output(
            ["git", "-C", str(root), "-c", "protocol.allow=never", "cat-file", "blob",
             row["commit"] + ":" + path], timeout=20)

    records = {r["key"]: r for r in data}
    values = {}
    files = {}
    for key, row in records.items():
        raw = source(row, "table")
        assert digest(raw) == row["digest"], key
        assert len(source(row, "guide")) > 200
        if row["proof"]:
            files[key] = source(row, "proof")
        if key == "ledger":
            assert b"None if not accepted" in raw and b"len(accepted)" in raw
        else:
            values[key] = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    test_files = []
    for key in ("audit", "queues", "teams", "mix", "threshold", "handoffs"):
        items = json.loads(files[key])["items"]
        test, = [f for f in items if f["name"] == "test.csv"]
        test_files.append((test["sha256"], test["url"]))
    assert len(set(test_files)) == 1
    assert test_files[0][0] == "d12d6e3bc4c3103966ae786dc435913c0c563dfa328f5a3646d0e62cfeeb474d"
    assert files["retry"] == files["order"] == files["retest"]
    archive = {f["sha256"] for f in json.loads(files["retest"])}
    assert len(archive) == 4
    assert {f["sha256"] for f in json.loads(files["match"]) if f["domain"] == "telecom"} == archive
    pattern = dict(records["order"])
    pattern["proof"] = pattern["proof"].replace("sources.json", "patterns.csv")
    assert files["fourth"] == source(pattern, "proof")
    masks = list(csv.DictReader(io.StringIO(files["fourth"].decode())))
    assert len(masks) == 64
    for name in {r["configuration"] for r in masks}:
        part = [r for r in masks if r["configuration"] == name]
        assert len({r["pass_mask"] for r in part}) == 16
        assert sum(int(r["tasks"]) for r in part) == 114
    subset = {r["pass_mask"]: int(r["tasks"]) for r in masks if r["configuration"] == GPT}
    assert [subset[key] for key in ("1100", "1101", "1110", "1111")] == [1, 3, 4, 22]
    check_counts(values)


def check_counts(rows):
    def take(name, **filters):
        row, = [x for x in rows[name] if all(x[k] == str(v) for k, v in filters.items())]
        return row

    a = take("audit", priority=308)
    assert int(a["priority_flags"]) == 206 and Decimal(a["expected_missed"]) == 413
    b = take("queues", sample="all", primary="words", partner="pairs")
    assert [int(b[k]) for k in ("cases", "checks", "same_queue_ids", "missed_after_disagreement",
                                "missed_after_gap")] == [3080, 351, 179, 393, 388]
    c = take("threshold", fold=0, subset="all", target=90, model="words")
    assert [int(c[k]) for k in ("routed", "matches", "handed_off")] == [2267, 2040, 813]
    assert (2267 * 9 + 9) // 10 == 2041
    h = take("handoffs", fold=0, subset="all", target=90)
    assert [int(h[k]) for k in ("review_cases", "perfect_b_minus_a", "first_possible_reversal")] == [1038, 24, 25]
    assert min(int(h[k]) for k in ("shared", "b_only")) >= 25
    m = rows["mix"]
    assert [sum(int(r[k]) for r in m) for k in ("old_correct", "new_correct", "test", "shift_64")] == [2461, 2446, 3080, 3080]
    assert sum(abs(int(r["shift_64"]) - 40) for r in m) == 128 and all(int(r["test"]) == 40 for r in m)
    assert sum(int(r["shift_64"]) * (int(r["new_correct"]) - int(r["old_correct"])) for r in m) > 0
    t = take("teams", sample="all", multiplier=5)
    assert int(t["opposite"]) == 10 and sum(int(t[k]) for k in ("reference_A", "reference_B", "reference_tie")) == 77
    s = take("retest", agent=GPT, first=0, second=1)
    assert s["cleared_b"] == "30" and s["flagged_b"] == "8"
    f = take("fourth", configuration=GPT, first_run=1, second_run=2, third_run=3, reserved_run=4)
    assert f["passed_first_three"] == "26" and f["failed_last_only"] == "4"
    net = [int(x["savings_cents_0s"]) for x in rows["retry"] if x["configuration"] == GPT]
    assert len(net) == 12 and sum(net) == 1200 and sum(x < 0 for x in net) == 7
    pairs = {(r["configuration"], r["first"], r["second"]): int(r["saved"]) for r in rows["order"]}
    assert len(pairs) == 48 and sum(v * pairs[m, b, a] < 0 for (m, a, b), v in pairs.items()) == 10
    x = take("match", domain="telecom", configuration=GPT, first=1, second=2)
    assert x["id_saving_cents"] == "-1600" and x["row_saving_cents"] == "10400" and x["tasks"] == "114"
    for minutes, price in [(6, "595.00"), (24, "604.00")]:
        r = take("route", plan_fixes=3, photo_fixes=7, review_minutes=30, plan_minutes=minutes)
        assert r["plans_usd"] == price and r["all_usd"] == "599.00"
    for order, bill in [(2, "2.10"), (3, "8.20")]:
        r = take("ids", cell="B11", replacement="record-" + str(order))
        assert r["rejected_or_error"] == bill and r["ai_total"] == "18.40"
    for counts, amount in [(0, "0.50"), (5, "0.68")]:
        r = take("trace", summaries=counts)
        assert Decimal(r["apparent_A_usd"]) / 3 == Decimal(amount) and Decimal(r["B_usd"]) / 3 == Decimal("0.62")
    for n, savings in [(0, "600.00"), (6, "-300.00")]:
        r = take("plan", busy_months=n, quiet_months=n)
        assert r["requests"] == "12000" and r["savings"] == savings
    totals = [Decimal(r["expiring_first_usd"]) for r in rows["rollover"]]
    assert (len(totals), min(totals), max(totals)) == (924, 1800, 2700)
    assert set(int(x["changed"]) for x in rows["invoice"]) == set(range(0, 41, 2))
    r = take("finish", estimate="repair")
    assert [Decimal(r[k]) for k in ("spent_A", "spent_B", "B_minus_A_low", "B_minus_A_high")] == [24, 20, 2, 2]
    for fee, wins in [("74.66", 4), ("74.67", 3)]:
        results = [r["lower"] for r in rows["resolution"] if r["fee_b"] == fee]
        assert len(results) == 4 and results.count("B") == wins


if __name__ == "__main__":
    if len(sys.argv) > 2:
        raise SystemExit("Pass at most one path to an existing checkout.")
    studies = check_package()
    print("Verified package contents, 20 references and 190 comparisons.")
    if len(sys.argv) == 2:
        check_checkout(studies, Path(sys.argv[1]))
        print("Verified source files, shared inputs and selected results in the local repository.")
