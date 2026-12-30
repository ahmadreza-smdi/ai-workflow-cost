# Which order was charged for an AI retry?

Ahmadreza Samadi · 30 December 2026 · [Author and work](https://a-samadi.com/about.html) · [Study files](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/retry-reconciliation-v1.0.0/examples/retry-reconciliation)

## Reconstruct the comparison

The input is the fictional [v0.1.1 workbook](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.1.1/examples/AI-Workflow-Experiment.xlsx). The ZIP includes that same file. Its SHA-256 is `bfd9f5a97e3a32d41fbf0e5cc290be3db6e281afb21a68b24b8b78a803cbf1ed`. The original file can count a mistyped wildcard and miss attempts after row 36. Never use its Ready label as evidence of reconciliation.

The first two AI results were accepted, the third rejected. Labor costs $24 per hour. For the third order, five minutes cost $2.00 and the model cost $0.10. The extra attempt for the first order used 15 minutes plus $0.10. Change only the order assigned to that attempt. The $6.10 moves between orders without changing the amount spent or the two accepted results.

1. Begin each trial with a fresh copy. The attempt rows are 7 through 13. For each row, change column B to each of the other two IDs from Results column A, rows 7 through 9. Leave all other cells unchanged.
2. Recalculate and read Compare cells B14, C14, C16, C20, C21 and B26. For the original observations, Artifact Tool recalculated the workbook in memory. The two status cells agreed in all 14 cases. Twelve trials gave Fix inputs. Both changes in row 11 gave Ready, with two accepted AI results and $18.40 of AI cost. Native Excel and Google Sheets were not tested.
3. [observations.csv](observations.csv) contains the recorded AI input status and the independently computed row and log checks. Blanks indicate withheld amounts. The rejected-or-error subtotal is computed by the Python tool from the destination order’s outcome. It is not a field in the workbook. All amounts in the file are in dollars.
4. Run `python3 -B replay.py` from the extracted download. The script changes the in-memory input map, reconciles each trial and compares it with the saved observations. It never writes to the workbook or evaluates its formulas. Run `python3 -B -m unittest -v` in the same folder for additional checks.

The other six attempts all use attempt ID 1. Moving any of them to another order duplicates an existing key for that workflow. Row 11 has attempt ID 2, which no other order has. That is why both changes to that row can look internally consistent. The demonstration log is a snapshot of the original inputs taken before the substitutions. It is a known answer for the example. It is **not independent evidence** of a real transaction. In live use, a log generated from the same mistaken workbook would repeat the mistake.

## Data contract

Use trusted copies of the original three English tabs, original column positions and literal input values. The reader accepts standard UTF-8 OOXML worksheet parts with shared, inline or direct strings. It reads Compare B12 and C12, Results A through F from row 7, and Attempts A through G from row 7. It examines stored input cells even when hidden or after row 100. Anything entered outside those columns is outside the check. Maximums are 10 results, 30 attempts, 4 MiB compressed, 16 MiB uncompressed, 120 ZIP entries and a 128 KiB source CSV. Some spreadsheet writers change sheet layout or data types. Unsupported structures can stop the check. Do not feed untrusted downloads to this tool.

Use the same workflow labels, currency and period in the two sources. The UTF-8 CSV has the following columns in order.

- `workflow` must be Manual or AI. The two result outcomes must be accepted, rejected or error with numeric elapsed minutes. An unresolved batch is withheld.
- `result_id` and `attempt_id` are literal case-sensitive strings of up to 200 printable characters without surrounding whitespace. Asterisks have no special meaning. Use text for leading zeroes. Plain whole numeric IDs under 15 digits are read as integers. Formatting applied to numbers is ignored. A key combines the workflow and both IDs.
- `model_cost`, `tool_cost`, `other_cost` and `labor_min` must be nonnegative and explicit. Use a decimal point. No currency symbols or thousands separators. No formulas in the input cells. The reader uses saved numeric values, including any rounding already introduced by the spreadsheet. Nonzero values must be at least 1e-18 and below 1e16. CSV values must match the saved amounts exactly.

## Read the output

A supplied log must contain each attempt key exactly once. Order does not matter. Unexpected entries report workbook rows. Missing entries report CSV records including the header. Check each amount and labor minutes individually. A different rate or result status can still change costs even when all attempt records match.

Full cost adds the three non-labor amounts to minutes times hourly rate divided by 60 across every attempt, including failures. Divide by the count of accepted results for the same workflow, or return null if none was accepted. The rejected-or-error subtotal includes every attempt for results with those final outcomes. Arithmetic uses exact fractions of the saved decimal inputs. Only the displayed amounts are rounded to two decimals, with half cents rounded up.

Add `--json` for machine-readable output. Exit 2 with status stop means totals are withheld. Exit 0 without a log indicates only an internal row check. The tool does not verify acceptance decisions, formula integrity, elapsed-time accuracy, rates, attempts omitted by both sources, or the independence of the log. It emits aggregate amounts and row locations. Keep the output private if those figures are sensitive.

The sample, code and notes were prepared with AI assistance. This is a deliberately constructed audit of one workbook. No real orders or customer data were used.
