# Which AI cost study should I cite?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](Sources.fa.md) · [العربية](Sources.ar.md) · [CSV](sources.csv)

Choose one of the nine records below. The three downloads contain the same nine references. Import one format. The two ledger releases have the same title, so keep the version when citing the invoice example.

[RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.ris) · [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.bib) · [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.csl.json) · [ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-Retry-Evidence-1.0.zip)

**Three analyses share the same 114 simulated telecom tasks.** The replay, retry calculator and retest study all reuse four files from [Barres and colleagues](https://arxiv.org/abs/2506.07982). Their 1,824 scores cover four configurations and four runs per task. Count the tasks once.

**Two studies use the same 3,080 English BANKING77 test requests.** The sampling and routing questions differ. Credit [Casanueva and colleagues](https://aclanthology.org/2020.nlp4convai-1.5/) for the data, available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The studies classify requests and report aggregate counts. Neither pair of analyses establishes independent replication.

## What changes if we swap the two runs?

Reversing the trials flips the saving in 5 of 24 pairs at $1 per attempt and $8 per handoff. The accepted set stays fixed. Post hoc replay of simulated telecom tasks.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/comparisons.csv)

Samadi, Ahmadreza (2026). [Can an AI retry save money while the total bill rises?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-evidence-v1.0.0). GitHub · `retry-evidence-v1.0.0`

## How many successful retries pay for the extra calls?

In the GPT-4.1 replay the mean saving is $1 per batch. Seven of the twelve orders cost more. One retry with illustrative prices.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/pairs.csv)

Samadi, Ahmadreza (2026). [AI agent retry cost calculator · When does a second attempt pay?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0). GitHub · `retry-cost-v1.0.0`

## Can a task pass twice and still fail another check?

On GPT-4.1, 30 tasks passed trials 0 and 1. Eight failed at least one of the two remaining checks. The same four runs also power the retry estimates.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv)

Samadi, Ahmadreza (2026). [What does a second test buy for an AI support agent?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest). GitHub · `v0.3.0`

## Does the hardest queue measure the error rate?

The 308 closest calls contained 206 label mismatches. The full set had 619 among 3,080. A deliberately selected queue overstates disagreement here.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/plans.csv)

Samadi, Ahmadreza (2026). [Can you measure AI errors by reviewing the hardest cases?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit). GitHub · `review-audit-v1.0.0`

## Did the trial meet a 90% target?

The first word model matched 2,040 of 2,267 routed cases. One more match was needed even though the display read 90.0%. The target applies to routed cases. The other 813 go to review.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/results/policies.csv)

Samadi, Ahmadreza (2026). [When 90.0% falls short in an AI support trial](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target). GitHub · `support-target-v1.0.0`

## Which plan costs less to finish the same work?

In the repair scenario A has spent $24 and B $20. A finishes $2 cheaper after accounting for the remaining work. Four fictional cases. The shared outstanding case costs the same under both plans.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/scenarios.csv)

Samadi, Ahmadreza (2026). [AI workflow cost calculator for unfinished cases](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0). GitHub · `completion-cost-v1.0.0`

## Can a one-cent change affect the decision?

Plan B wins all four follow-up outcomes at $74.66. At $74.67 it wins three. Both quotes can display $9.33 per fix. Twelve fictional issues with a seven-day check.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/scenarios.csv)

Samadi, Ahmadreza (2026). [AI support cost per resolved ticket with follow-up pending](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0). GitHub · `resolution-cost-v1.0.0`

## Did both suppliers pass the same invoices?

Each accepts 80 of 100. Between zero and 40 invoices can change status. Fictional invoices. This cites the 0.2.0 software release containing the example.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/README.md) · [Check the numbers](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/all-splits.csv)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0). GitHub · `v0.2.0`

## What counts toward cost per accepted result?

Add the assigned cost of every attempt, including failures and review. Divide by the number of distinct accepted results. Software reference. With zero accepted results the ratio is undefined.

[Read](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/README.md) · [Python](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/workflow_cost.py)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.3.0). GitHub · `v0.3.0`
