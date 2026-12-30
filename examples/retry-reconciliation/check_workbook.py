"""Reconcile an AI Workflow Experiment copy with a separate log. Ahmadreza Samadi, MIT."""
import argparse
import csv
import io
import json
import re
import sys
import zipfile
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
import xml.etree.ElementTree as ET

VERSION = "1.0.0"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
FLOWS = ("Manual", "AI")
FIELDS = "workflow,result_id,attempt_id,model_cost,tool_cost,other_cost,labor_min".split(",")
HEADINGS = {
    "Compare": (11, ["Manual", "AI"]),
    "Results": (6, ["Result ID", "Manual outcome", "AI outcome", "Manual elapsed min", "AI elapsed min"]),
    "Attempts": (6, ["Workflow", "Result ID", "Attempt ID", "Model cost", "Tool cost", "Other cost", "Labor min"]),
}


class Stop(ValueError):
    """Report a fixed reason and location only. Never echo a cell or a file name."""


def need(ok, message):
    if not ok:
        raise Stop(message)


def xml(z, name):
    raw = z.read(name)
    need(b"<!DOCTYPE" not in raw and b"<!ENTITY" not in raw and b"\x00" not in raw, "unsupported-xml")
    return ET.fromstring(raw.decode("utf-8-sig"))


def strings(node):
    # Rich text may have multiple runs. Do not include phonetic annotations.
    return "".join(t.text or "" for child in node
                   for t in ([child] if child.tag == NS+"t" else
                             child.findall(NS+"t") if child.tag == NS+"r" else []))


def value(c, shared, where):
    need(c.find(NS+"f") is None, "formula-input "+where)
    kind = c.get("t", "n")
    v = c.findtext(NS+"v")
    if kind == "inlineStr":
        return strings(c.find(NS+"is")) or None
    if v is None or v == "":
        return None
    if kind == "s":
        need(v.isascii() and v.isdigit() and int(v) < len(shared), "shared-string "+where)
        return shared[int(v)] or None
    if kind == "str":
        return v
    need(kind == "n", "unsupported-input "+where)
    return amount(v, where)


def amount(v, where):
    if isinstance(v, Decimal):
        return v
    need(isinstance(v, str) and re.fullmatch(r"[0-9]{1,24}(?:\.[0-9]{1,24})?(?:[eE][+-]?[0-9]{1,2})?", v),
         "missing-or-invalid-number "+where)
    number = Decimal(v)
    need(number == 0 or -18 <= number.adjusted() <= 15, "amount-out-of-range "+where)
    return number


def sheet_inputs(root, sheet, shared):
    head, labels = HEADINGS[sheet]
    cells, seen = {}, set()
    rows = root.findall(NS+"sheetData/"+NS+"row")
    need(root.tag == NS+"worksheet" and len(root.findall(NS+"sheetData")) == 1, "unsupported-sheet")
    for row in rows:
        number = int(row.attrib["r"])
        need(1 <= number <= 1048576 and number not in seen, "row-coordinate "+sheet)
        seen.add(number)
        columns = set()
        for cell in row.findall(NS+"c"):
            address = cell.attrib["r"]
            m = re.fullmatch(r"([A-Z]{1,3})([1-9][0-9]{0,6})", address)
            need(m and int(m[2]) == number and m[1] not in columns, "cell-coordinate "+sheet)
            col = m[1]
            columns.add(col)
            if sheet == "Compare":
                if address not in ("B11", "C11", "B12", "C12"):
                    continue
            elif number < head or len(col) > 1 or col not in ("ABCDEF" if sheet == "Results" else "ABCDEFG"):
                continue
            where = sheet+"!"+address
            v = value(cell, shared, where)
            if v is not None:
                if sheet != "Compare":
                    need(number <= (16 if sheet == "Results" else 36), "overflow "+where)
                cells[address] = v
    first = ord("B" if sheet == "Compare" else "A")
    need([cells.get(chr(first+i)+str(head)) for i in range(len(labels))] == labels, "layout "+sheet)
    return cells


def inputs(path):
    need(path.is_file() and path.stat().st_size <= 4*1024*1024, "workbook-size-or-path")
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        need(len(names) <= 120 and len(names) == len(set(names))
             and sum(e.file_size for e in z.infolist()) <= 16*1024*1024, "workbook-size-or-layout")
        need(not any(n.lower().endswith("vbaproject.bin") for n in names), "macros-unsupported")
        wb = xml(z, "xl/workbook.xml")
        rel = xml(z, "xl/_rels/workbook.xml.rels")
        refs = {r.attrib["Id"]: r for r in rel}
        sheets = wb.findall(NS+"sheets/"+NS+"sheet")
        need(len(refs) == len(rel) and len(sheets) == 3 and
             {s.get("name") for s in sheets} == set(HEADINGS), "sheet-layout")
        shared = []
        if "xl/sharedStrings.xml" in names:
            shared = [strings(i) for i in xml(z, "xl/sharedStrings.xml").findall(NS+"si")]
        output = {}
        for sheet in sheets:
            name = sheet.attrib["name"]
            ref = refs[sheet.attrib[REL+"id"]]
            target = ref.attrib["Target"]
            need(ref.get("TargetMode", "Internal") == "Internal" and
                 ref.get("Type", "").endswith("/worksheet") and
                 re.fullmatch(r"(?:/xl/)?worksheets/sheet[0-9]+\.xml", target), "sheet-target")
            target = target[1:] if target.startswith("/") else "xl/"+target
            output[name] = sheet_inputs(xml(z, target), name, shared)
        return output


def identifier(v, where):
    if isinstance(v, Decimal):
        need(v == int(v) and v < 10**15, "use-text-id "+where)
        v = str(int(v))
    need(isinstance(v, str) and 0 < len(v) <= 200 and v == v.strip() and v.isprintable(),
         "missing-or-ambiguous-id "+where)
    return v


def attempt(row, where, source=False):
    flow, rid, aid, *money = row
    need(flow in FLOWS, "workflow "+where)
    key = (flow, identifier(rid, where), identifier(aid, where))
    if not source:
        need(all(isinstance(x, Decimal) for x in money), "missing-or-text-number "+where)
    return key, tuple(amount(v, where) for v in money)


def read_log(path):
    need(path.is_file() and path.stat().st_size <= 128*1024, "log-size-or-path")
    rows = csv.reader(io.StringIO(path.read_text(encoding="utf-8-sig"), newline=""), strict=True)
    need(next(rows, None) == FIELDS, "log-header")
    result = {}
    for i, row in enumerate(rows, 2):
        where = "CSV#"+str(i)
        need(len(row) == len(FIELDS) and i <= 31, "log-fields-or-capacity "+where)
        key, costs = attempt(row, where, True)
        need(key not in result, "duplicate-in-log "+where)
        result[key] = (costs, i)
    need(result, "empty-log")
    return result


def cents(x):
    # Round only final displays, to the nearest cent with ties rounded up.
    whole, rest = divmod(x.numerator*100, x.denominator)
    whole += 2*rest >= x.denominator
    return f"{whole//100}.{whole%100:02d}"


def reconcile(data, expected=None):
    rates, results, ledger = data["Compare"], data["Results"], data["Attempts"]
    rates = {flow: rates.get(col+"12") for col, flow in zip("BC", FLOWS)}
    need(all(isinstance(v, Decimal) for v in rates.values()), "rates Compare!B12:C12")
    outcomes = {}
    for i in range(7, 17):
        rid, manual, ai, m, a, note = (results.get(c+str(i)) for c in "ABCDEF")
        if all(v is None for v in (rid, manual, ai, m, a, note)):
            continue
        where = "Results!"+str(i)
        rid = identifier(rid, where)
        need(rid not in outcomes, "duplicate-result "+where)
        need(all(s in ("accepted", "rejected", "error") for s in (manual, ai)), "open-or-invalid-outcome "+where)
        need(isinstance(m, Decimal) and isinstance(a, Decimal), "elapsed-minutes "+where)
        outcomes[rid] = dict(zip(FLOWS, (manual, ai)))
    need(outcomes, "empty-results")
    actual = {}
    for i in range(7, 37):
        row = [ledger.get(c+str(i)) for c in "ABCDEFG"]
        if all(v is None for v in row):
            continue
        where = "Attempts!"+str(i)
        key, costs = attempt(row, where)
        need(key[1] in outcomes, "unknown-result "+where)
        need(key not in actual, "duplicate-attempt "+where)
        actual[key] = (costs, i)
    need({k[:2] for k in actual} == {(f, r) for f in FLOWS for r in outcomes}, "missing-workflow-result")
    if expected is not None:
        issues = []
        for key, (costs, i) in actual.items():
            if key not in expected:
                issues.append("unexpected Attempts!"+str(i))
            elif costs != expected[key][0]:
                issues.append(f"amounts Attempts!{i} CSV#{expected[key][1]}")
        for key, (_, j) in expected.items():
            if key not in actual:
                issues.append("missing CSV#"+str(j))
        need(not issues, ", ".join(issues))
    response = {"status": "log-matched" if expected is not None else "rows-only",
                "results": len(outcomes), "attempts": len(actual)}
    for flow in FLOWS:
        total = other = Fraction(0)
        accepted = sum(row[flow] == "accepted" for row in outcomes.values())
        for (f, rid, _), (costs, _) in actual.items():
            if flow != f:
                continue
            model, tool, extra, labor = map(Fraction, costs)
            price = model + tool + extra + labor * Fraction(rates[f])/60
            total += price
            if outcomes[rid][flow] != "accepted":
                other += price
        response[flow] = dict(accepted=accepted, total=cents(total),
                              per_accepted=cents(total/accepted) if accepted else None,
                              rejected_or_error=cents(other))
    return response


def main(args=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path, help="Local copy of AI-Workflow-Experiment.xlsx")
    parser.add_argument("--log", type=Path, help="Independent seven-column UTF-8 CSV attempt log")
    parser.add_argument("--json", action="store_true", help="Machine-readable output")
    options = parser.parse_args(args)
    try:
        log = read_log(options.log) if options.log else None
        result = reconcile(inputs(options.workbook), log)
    except Stop as exc:
        result = {"status": "stop", "reason": str(exc)}
    except Exception:
        result = {"status": "stop", "reason": "unreadable-or-unsupported-input"}
    if options.json:
        print(json.dumps(result, sort_keys=True))
    elif result["status"] == "stop":
        print("STOP", result["reason"])
    else:
        print(result["status"], "-", result["results"], "results,", result["attempts"], "attempts")
        if log is None:
            print("No comparison with a source log. A different valid result ID can pass.")
        else:
            print("Attempt keys and amounts match the supplied log. Verify rates and outcomes separately.")
        for flow in FLOWS:
            s = result[flow]
            print(flow, "| accepted", s["accepted"], "| recorded", s["total"],
                  "| per accepted", s["per_accepted"] or "n/a", "| rejected or error", s["rejected_or_error"])
    return 2 if result["status"] == "stop" else 0


if __name__ == "__main__":
    sys.exit(main())
