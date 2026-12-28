# Counting the cost of unfinished work

[English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Ahmadreza Samadi](https://a-samadi.com/about.html)

All records here are fictional. They demonstrate accounting under stated assumptions. They do not measure staffing, model performance, observed savings or a return on investment.

## Start with the same cases

The [manual](../paired-ledgers/fictional-manual.csv) and [AI](../paired-ledgers/fictional-ai.csv) ledgers are unchanged from the earlier example. Only case C remains open, so the [first quote](quote4.csv) contains one estimate. Try the [tie](tie.csv), [full redo](redo.csv) and [uncertain quote](uncertain.csv).

The support examples use [A](support-a.csv) and [B](support-b.csv). Each file has four attempted cases. Every A attempt cost 1 for the model and 5 for review. Every B attempt cost 1 and 4 respectively.

| Case | A | B | Additional cost if repair is dearer | If return is dearer |
|---|---|---|---:|---:|
| receipt | Accepted | Accepted | None | None |
| return | Rejected | Accepted | 2 | 8 |
| repair | Accepted | Rejected | 8 | 2 |
| address | Rejected | Rejected | Same 3 to 9 for either team | Same 3 to 9 for either team |

The [first quote](repair.csv) and [second quote](return.csv) keep the same amount for the address check. Only the assignment of the other two prices changes.

## Reproduce the results

Use Python 3.10 or later. Run from the repository root or the folder containing the extracted workflow_cost.py. No installation or network connection is required. The HTML file runs independently in a browser with JavaScript enabled.

```sh
python3 -B examples/completion/replay.py --check
python3 -B -m unittest discover -s examples/completion -v
python3 -B examples/completion/finish_cost.py examples/paired-ledgers/fictional-manual.csv examples/paired-ledgers/fictional-ai.csv examples/completion/tie.csv --task "Paired review" --criterion "One accepted result per case" --currency USD
```

[replay.py](replay.py) generates [six rows](scenarios.csv) from the ledger files and estimates. Without the check flag it prints the table. [finish_cost.py](finish_cost.py) calls the repository’s [original comparator](../../compare_ledgers.py) on local copies of the input bytes. Its [ledger validator](../../workflow_cost.py) charges all attempts. A case stays open until one accepted result ends its history. [Tests](test_finish_cost.py) enumerate 1,944 small combinations of recorded costs and ranges, comparing each calculation against possible whole-unit prices.

## Enter your own estimates

1. Use distinct ledger files with the same attempted IDs. Ensure both represent the same requirement. Add missing cases to both records before comparison. A case absent from both is invisible here.
2. Create a UTF-8 CSV with the exact header `result_id,low,high`. List every ID unfinished in at least one ledger once. Use a header alone when nothing remains. Keep case and internal spaces consistent. Outer whitespace is stripped.
3. Enter total future costs per case. Include any further calls, repeated work, escalation time, review and other required work. Exclude costs already charged. Use nonnegative plain decimals with up to 12 whole digits and nine decimal places. A known zero is valid. Missing costs invalidate the calculation. Use equal bounds for a fixed quote.
4. Keep inputs and output private. The CLI uses temporary files and reports user-supplied descriptions, hashes and totals. No service is contacted. The HTML reader works with group totals entered manually. It cannot verify the ledger IDs or the completeness of your inputs.
5. The comparison requires one common price per shared case. If the plans leave different amounts of work on that case, stop and price those differences separately. Also check quality, deadlines, dependencies and capacity before making a decision.

## Why the shared amount cancels

Write a and b for recorded spending, x for the additional cost unique to A, y for the additional cost unique to B and z for the same work in both. The projected totals are a + x + z and b + y + z. Their difference, B minus A, is b − a + y − x. A positive value means A is cheaper.

For the smallest difference use the smallest y and the largest x. For the largest difference use the largest y and the smallest x. The limits are attainable if separate case prices can take their endpoint values together. Linked prices, bulk discounts or a shared capacity limit can make a bound unattainable. Reusing the same z is essential. Subtracting the endpoints of the two totals separately would allow the same case to have two prices.

The output keeps recorded results separate from projections. All projected costs assume every case eventually meets the original rule. The bounds carry no probability. An unresolved quality issue can invalidate either option regardless of price.
