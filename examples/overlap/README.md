# Two workflows accept 80 invoices each. Are they the same 80?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](fa.md) · [العربية](ar.md) · [Download the interactive example](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.2.0/Samadi-Acceptance-Overlap.html)

The question I would put to a supplier is **“Which invoices does our current process accept that your offer would send back?”** A price and two acceptance rates leave that question open.

## A decision that costs the same either way

A team tests two ways of routing the **same 100 fictional invoices**. A route passes when a reviewer accepts it without corrections. A costs $0.20 for the model plus $0.30 for review per invoice. B costs $0.10 plus $0.40. Each invoice gets one attempt and there are no other costs in this example. Both spend $50, accept 80 and cost **$0.625 per accepted result**.

| What happens to each invoice? | Same 80 | Different 80 |
| --- | ---: | ---: |
| Accepted by both | 80 | 60 |
| Accepted only by A, the current process | 0 | 20 |
| Accepted only by B, the offer | 0 | 20 |
| Accepted by neither | 20 | 0 |
| **Decisions that differ** | **0** | **40** |

In the second comparison, invoice I001 passes only A. Invoice I081 passes only B. The second invoice does little to help if the first is due today. Pair the IDs and inspect the deadline, consequences and review time of each disputed case before deciding. Each side can be wrong.

Open `index.html` locally and move the slider. Every step trades one invoice for another. [All 21 possible count tables](all-splits.csv) are included. Each table may correspond to many assignments of individual invoices.

## Reproduce both comparisons

Use Python 3.10 or later from the repository root or the extracted [offline kit](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.2.0/Samadi-Acceptance-Overlap.zip). The HTML example runs by itself, without Python. Its links to the author, guide and repository need a connection.

```sh
python3 -B accepted_overlap.py counts 100 80 80
python3 -B accepted_overlap.py ledgers examples/overlap/current.csv examples/overlap/switched.csv --task "Invoice routing" --criterion "Reviewer accepts the route without corrections" --currency USD
```

1. The first command uses counts alone. For N cases with A and B acceptances, the number accepted by both lies between `max(0, A + B − N)` and `min(A, B)`. The union cannot exceed N, and the shared set cannot exceed either total. If S pass both, the number that differ is `(A − S) + (B − S)`. Here that gives **0, 2, …, 40**. These are possibilities. The totals give no probabilities.
2. The second command compares [current.csv](current.csv) with [switched.csv](switched.csv). It reports 60 shared, 20 unique to each and 0 accepted by neither. Replace `switched.csv` with [same.csv](same.csv) for 80 shared, 0 unique and 20 accepted by neither.
3. For a new trial, keep one final decision per invoice under the same rule, period and currency. Record all attempts in order using the CSV headers shown. Include explicit costs for retries and failures. The unit cost is undefined if none pass. The tool rejects unequal sets of IDs and counts an ID accepted if it has an accepted attempt. An error without a later acceptance counts as unaccepted. Resolve pending decisions first.

Keep real ledgers private and use local, pseudonymous IDs. The output shows group counts and costs. Look up individual cases only in your own records. The software cannot tell whether an ID represents the same work, a label is correct or costs are complete.

## Citation

Samadi, Ahmadreza (2026). [AI workflow cost ledger, v0.2.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0), invoice routing example. MIT licence. Developed with AI assistance using fictional data. No vendor test, customer result or independent review is claimed.

[Buyer’s guide to business AI](https://a-samadi.com/studies/business-ai/) · [Calculate AI cost per accepted result](https://a-samadi.com/tools/ai-agent-cost-calculator/)
