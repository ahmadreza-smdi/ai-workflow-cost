from contextlib import redirect_stdout, redirect_stderr
from decimal import Decimal
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

import check_workbook as app
from replay import HERE, replay, workbook


class ReconcileTest(unittest.TestCase):
    def setUp(self):
        self.data = app.inputs(workbook())
        self.rows = self.data["Attempts"]
        self.log = app.read_log(HERE/"sample.csv")

    def test_exact_input(self):
        result = app.reconcile(self.data, self.log)
        self.assertEqual(result["status"], "log-matched")
        self.assertEqual(result["Manual"]["total"], "24.00")
        self.assertEqual(result["AI"], dict(total="18.40", per_accepted="9.20",
                                           accepted=2, rejected_or_error="2.10"))

    def test_wrong_valid_key(self):
        self.rows["B11"] = "record-3"
        output = app.reconcile(self.data)
        self.assertEqual(output["status"], "rows-only")
        self.assertEqual(output["AI"]["total"], "18.40")
        self.assertEqual(output["AI"]["rejected_or_error"], "8.20")
        with self.assertRaisesRegex(app.Stop, "unexpected Attempts!11, missing CSV#6"):
            app.reconcile(self.data, self.log)

    def test_all_substitutions(self):
        cases = list(replay())
        self.assertEqual(len(cases), 14)
        self.assertEqual([c["cell"] for c in cases if c["rows"] != "stop"], ["B11", "B11"])
        self.assertTrue(all(c["log"] == "stop" for c in cases))

    def test_row_order(self):
        for col in "ABCDEFG":
            a, b = col+"7", col+"13"
            self.rows[a], self.rows[b] = self.rows[b], self.rows[a]
        self.assertEqual(app.reconcile(self.data, self.log)["status"], "log-matched")

    def test_wrong_amount_same_total(self):
        self.rows.update(G11=Decimal(10), G13=Decimal(10))
        self.assertEqual(app.reconcile(self.data)["AI"]["total"], "18.40")
        with self.assertRaisesRegex(app.Stop, "amounts Attempts!11 CSV#6, amounts Attempts!13 CSV#8"):
            app.reconcile(self.data, self.log)

    def test_exact_decimal(self):
        self.rows["D10"] = Decimal("0.10000000000001")
        with self.assertRaisesRegex(app.Stop, "amounts"):
            app.reconcile(self.data, self.log)

    def test_missing_retry(self):
        for col in "ABCDEFG":
            del self.rows[col+"11"]
        self.assertEqual(app.reconcile(self.data)["AI"]["total"], "12.30")
        with self.assertRaisesRegex(app.Stop, "missing CSV#6"):
            app.reconcile(self.data, self.log)

    def test_unmatched_wildcard(self):
        for v in ("record-1*", "record-?", "RECORD-1", "record-1 ", "record-1\t", None):
            self.rows["B11"] = v
            with self.assertRaises(app.Stop):
                app.reconcile(self.data)

    def test_allow_literal_wildcard(self):
        self.data["Results"]["A7"] = "record-1*"
        for i in [7, 10, 11]:
            self.rows["B"+str(i)] = "record-1*"
        self.assertEqual(app.reconcile(self.data)["AI"]["per_accepted"], "9.20")

    def test_distinct_zeros(self):
        self.rows["C11"] = "01"
        self.assertEqual(app.reconcile(self.data)["attempts"], 7)
        self.rows["C11"] = Decimal(1)
        with self.assertRaisesRegex(app.Stop, "duplicate-attempt"):
            app.reconcile(self.data)

    def test_missing_amount(self):
        self.rows["G12"] = None
        with self.assertRaisesRegex(app.Stop, "missing-or-text"):
            app.reconcile(self.data)

    def test_missing_pair(self):
        for col in "ABCDEFG":
            del self.rows[col+"13"]
        with self.assertRaisesRegex(app.Stop, "missing-workflow-result"):
            app.reconcile(self.data)

    def test_empty_batch(self):
        self.data["Results"] = {}
        with self.assertRaisesRegex(app.Stop, "empty-results"):
            app.reconcile(self.data)

    def test_invalid_rate(self):
        self.data["Compare"]["B12"] = "24"
        with self.assertRaisesRegex(app.Stop, "rates"):
            app.reconcile(self.data)

    def test_numeric_zero(self):
        self.data["Compare"]["C12"] = Decimal("0")
        self.assertEqual(app.reconcile(self.data)["AI"]["total"], "0.40")

    def test_open_result(self):
        self.data["Results"]["C9"] = "pending"
        with self.assertRaisesRegex(app.Stop, "open-or-invalid"):
            app.reconcile(self.data)

    def test_duplicate_result(self):
        self.data["Results"]["A8"] = "record-1"
        with self.assertRaisesRegex(app.Stop, "duplicate-result"):
            app.reconcile(self.data)

    def test_none_accepted(self):
        self.data["Results"].update(C7="error", C8="rejected")
        ai = app.reconcile(self.data)["AI"]
        self.assertIsNone(ai["per_accepted"])
        self.assertEqual(ai["rejected_or_error"], "18.40")

    def test_bad_amount(self):
        for a in ("", "NaN", "-1", "1.0 ", "0x1", "1e1000", "1,23"):
            with self.assertRaises(app.Stop):
                app.amount(a, "test")

    def test_overflow(self):
        for sheet, column, numbers in [("Results", "F", [17, 100, 101]),
                                       ("Attempts", "G", [37, 100, 101, 1048576])]:
            for n in numbers:
                # A tiny XML fragment exercises the input reader without saving any workbook.
                xml = f'<worksheet xmlns="{app.NS[1:-1]}"><sheetData><row r="{n}"><c r="{column}{n}"><v>0</v></c></row></sheetData></worksheet>'
                with self.assertRaisesRegex(app.Stop, "overflow "+sheet+"!"+column+str(n)):
                    app.sheet_inputs(ET.fromstring(xml), sheet, [])

    def test_formula_no_cache(self):
        c = ET.fromstring(f'<c xmlns="{app.NS[1:-1]}"><f>1+2</f><v>3</v></c>')
        with self.assertRaisesRegex(app.Stop, "formula-input"):
            app.value(c, [], "G9")

    def test_shared_and_inline(self):
        for s in ['t="s"><v>0</v>', 't="inlineStr"><is><r><t>0</t></r><r><t>1</t></r></is>']:
            c = ET.fromstring(f'<c xmlns="{app.NS[1:-1]}" {s}</c>')
            self.assertEqual(app.value(c, ["01"], "A9"), "01")

    def test_bad_source_log(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"attempts.csv"
            ok = (HERE/"sample.csv").read_text()
            for s in ("", ok.splitlines()[0], ok+ok.splitlines()[1], ok.replace("0.1", "-0.1"),
                      ok.replace("Manual,", "Manual2,"), ok.replace("AI,", "AI,,"),
                      ok.replace("record-1", "  ")):
                path.write_text(s)
                with self.assertRaises(app.Stop):
                    app.read_log(path)

    def test_rounding(self):
        self.assertEqual(app.cents(app.Fraction(1, 200)), "0.01")
        self.assertEqual(app.cents(app.Fraction(299, 300)), "1.00")

    def test_missing_file_no_disclosure(self):
        out = StringIO()
        with redirect_stdout(out), redirect_stderr(out):
            self.assertEqual(app.main(["private-name-does-not-exist.xlsx", "--json"]), 2)
        self.assertNotIn("private", out.getvalue())
        self.assertEqual(set(json.loads(out.getvalue())), {"reason", "status"})

    def test_json(self):
        out = StringIO()
        with redirect_stdout(out):
            self.assertEqual(app.main([str(workbook()), "--json", "--log", str(HERE/"sample.csv")]), 0)
        self.assertNotIn("record-", out.getvalue())
        self.assertEqual(json.loads(out.getvalue())["status"], "log-matched")


if __name__ == "__main__":
    unittest.main()
