# Which AI workflow costs less once every case is finished?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

**A has spent $24. B has spent $20. Both have resolved two of the same four support requests. A can still finish the batch for $2 less.** Ask which two requests are waiting in each queue.

[Offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/completion-cost-v1.0.0/Samadi-Completion-Cost.html) · [Complete ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/completion-cost-v1.0.0/Samadi-Completion-Cost-1.0.zip) · [Download a citation](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/completion-cost-v1.0.0/Samadi-Completion-Cost.ris)

[What if a resolved ticket comes back?](../resolution/README.md)

## The missing detail in cost per resolved ticket

In this fictional support trial, A has spent $12 per resolved ticket and B has spent $10. Both teams finished the receipt request. A also handled the repair. B also handled the return. Both still need to check the address.

- Only A still needs the return. It costs another $2.
- Only B still needs the repair. It costs another $8.
- Either team would need the same address check. It costs $3 to $9.

A reaches $26 before the address check. B reaches $28. Add the same amount to each. Even though A’s final range of $29 to $35 overlaps B’s $31 to $37, **B always costs $2 more under these assumptions**. Comparing $35 with $31 would price the same check at $9 for A and $3 for B.

Swap the repair and return prices without changing the original results. B now costs $10 less. The number of cases each team passed could never tell you which quote to accept.

### Six fictional estimates in USD

| Additional work | Total A | Total B | B minus A |
|---|---:|---:|---:|
| [Last case for 4](quote4.csv) | 24.00 | 22.40 | -1.60 |
| [Break even](tie.csv) | 24.00 | 24.00 | 0.00 |
| [Redo for 8](redo.csv) | 24.00 | 26.40 | 2.40 |
| [Quote from 4 to 8](uncertain.csv) | 24.00 | 22.40 … 26.40 | -1.60 … 2.40 |
| [Costly repair](repair.csv) | 29.00 … 35.00 | 31.00 … 37.00 | 2.00 |
| [Costly return](return.csv) | 35.00 … 41.00 | 25.00 … 31.00 | -10.00 |

## What is the break-even cost of a human handoff?

In the earlier three-case example, manual review A spent $24 and accepted all three. AI workflow B spent $18.40 and accepted two. The error on case C already cost $6. Keep it in the ledger. To tie A, completing C can cost another **$5.60**. If it takes a full $8 redo, B ends at $26.40. A quote between $4 and $8 leaves the decision open.

Use the amount spent so far from the [AI agent cost calculator](https://a-samadi.com/tools/ai-agent-cost-calculator/). Enter total spend in the first two fields, including every attempt and required human check. In each remaining group, enter the low and high **total** extra costs. Leave out work already paid for. Enter zero only for an empty group or a known zero cost.

## Test your own cases

Keep the same IDs, acceptance rule, time period and currency. Count every outstanding case once. Include all remaining retries, handoffs and checks needed to finish. Use the same estimate for a shared ID only if both paths really leave identical work. If the context passed to a reviewer differs, this comparison may fail. Cost cannot settle a choice that fails a quality or safety requirement.

From the extracted folder or repository root, run the following with Python 3.10 or later. Each unfinished ID needs one row in the estimate file, with an extra low and high amount. A common ID gets one row. The program uses temporary local copies. Keep private data and output out of public repositories.

```sh
python3 -B examples/completion/replay.py --check
python3 -B examples/completion/finish_cost.py examples/completion/support-a.csv examples/completion/support-b.csv examples/completion/repair.csv --task "Support" --criterion "All requests resolved" --currency USD
```

The comparison assumes every case can be finished, costs add across cases and separate case prices can reach their bounds independently. The six scenarios are invented. They measure no customer outcomes, staff time, probability or savings. AI helped prepare the code and text. No independent reviewer has verified them.

[Inputs and method](METHOD.md) · [CSV](scenarios.csv) · [Reference](CITATION.cff) · [1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0)
