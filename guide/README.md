# Which AI cost studies use the same test data?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

**Six analyses reuse the same 3,080 BANKING77 requests. Five more draw on the same 114 simulated telecom tasks for the examples here. Count each set once when reporting how many cases support a conclusion.**

[Compare any two findings offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Guide.html) · [AI agent cost calculator](https://a-samadi.com/tools/ai-agent-cost-calculator/)

## Where the last four failures were counted

Of the 30 GPT-4.1 tasks that passed twice, four failed on run three. Among the 26 still passing, four failed on run four. Those last four are already in the eight. Adding them again would double count them.

[Do two passes rule out another failure?](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv) · [What did a fourth test catch?](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/fourth-run.csv)

For all 20 references, import one format. The files cover 18 entries from 17 tagged releases and two entries pinned to a commit.

[RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.ris) · [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.bib) · [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.csl.json) · [ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Guide-1.0.zip) · [CSV](sources.csv) · [JSON](sources.json)

## Original benchmarks

[BANKING77 · Casanueva et al. (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [τ²-bench · Barres et al. (2025)](https://arxiv.org/abs/2506.07982)

Only the displayed examples are grouped here. The original authors supplied the benchmarks. Samadi prepared these analyses with AI assistance. No independent review or company performance is implied.

## BANKING77 · 3,080 English test requests

Shared test file. Both use the same 3,080 English requests. The subsets, models or costs may differ. Cite both analyses and credit the data once.

### Can 308 difficult tickets tell us the overall error rate?

The 308 closest calls contained 206 label mismatches. Across all 3,080 requests there were 619. The queue was selected for difficulty.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/plans.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/sources.json)

Samadi, Ahmadreza (2026). [Can you measure AI errors by reviewing the hardest cases?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit) · GitHub · `review-audit-v1.0.0`

### Do two review queues catch the same mistakes?

Two queues of 351 requests had just 179 in common. Reviewing model disagreements left 393 mismatches outside the queue. Reviewing narrow score gaps left 388.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/comparisons.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/sources.json)

Samadi, Ahmadreza (2026). [Which support tickets should a person check?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-queues-v1.0.0/examples/disagreement) · GitHub · `review-queues-v1.0.0`

### Does a displayed 90.0% pass a 90% target?

The word model matched 2,040 of 2,267 routed cases in the first split. A strict pass needed 2,041. The other 813 requests went to review.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/results/policies.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/sources.json)

Samadi, Ahmadreza (2026). [When 90.0% falls short in an AI support trial](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target) · GitHub · `support-target-v1.0.0`

### Could reviewer mistakes change which system wins?

With 25 simulated mistakes among 1,038 requests referred by at least one system, B can finish 24 correct decisions ahead or one behind. No reviewer was timed or tested.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/comparisons.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/sources.json)

Samadi, Ahmadreza (2026). [Human-in-the-loop AI evaluation for support handoffs](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/handoff-audit-v1.0.0) · GitHub · `handoff-audit-v1.0.0`

### Can changing the topic mix reverse the choice?

A matched 2,461 labels and B matched 2,446. Moving 64 of 3,080 units of weight to favor B reversed the ranking. The weights were chosen after seeing the scores.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/scenarios.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/inputs.json)

Samadi, Ahmadreza (2026). [How to compare two AI models on your own ticket mix](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/routing-mix-v1.0.0/examples/mix) · GitHub · `routing-mix-v1.0.0`

### Which team pays for a routing error?

At five times the usual correction cost for one topic, charging the intended team or the receiving team changed the cheaper model for 10 of 77 topics. The costs are hypothetical.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/summary.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/inputs.json)

Samadi, Ahmadreza (2026). [Which support team pays for an AI routing error?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/misroutes-v1.0.0) · GitHub · `misroutes-v1.0.0`

## Telecom · 114 simulated tasks

Shared simulations. These examples reuse the same pool of 114 tasks. The selected runs can differ. The task ID study also covers a separate retail example.

### Do two passes rule out another failure?

GPT-4.1 passed the first two runs on 30 tasks. Eight failed on at least one of the two remaining runs.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/sources.json)

Samadi, Ahmadreza (2026). [What does a second test buy for an AI support agent?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) · GitHub · `v0.3.0`

### What did a fourth test catch?

Of 26 tasks that GPT-4.1 passed three times in a row, four failed on the reserved fourth run. These 26 are part of the 30 that passed twice.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/fourth-run.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/patterns.csv)

Samadi, Ahmadreza (2026). [Can an AI support agent pass three times and fail on the fourth test?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run) · GitHub · `fc66d74a407a`

### Does a positive average mean most retries pay?

At $1 per attempt and $8 per handoff, the mean saving across 12 ordered GPT-4.1 trial pairs was $1 per batch. Seven batches cost more with a retry.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/pairs.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/sources.json)

Samadi, Ahmadreza (2026). [AI agent retry cost calculator · When does a second attempt pay?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0) · GitHub · `retry-cost-v1.0.0`

### Does it matter which run goes first?

At $1 per attempt and $8 per handoff, reversing trial order changed a saving into a loss or vice versa in 5 of 24 pairs.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/comparisons.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/sources.json)

Samadi, Ahmadreza (2026). [Can an AI retry save money while the total bill rises?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-evidence-v1.0.0) · GitHub · `retry-evidence-v1.0.0`

### Could row order create a false saving?

In the first two GPT-4.1 telecom trials, matching by task ID showed a $16 loss. Matching by row suggested a $104 saving. This finding excludes the separate retail example.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/comparisons.csv) · [Inputs](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/sources.json)

Samadi, Ahmadreza (2026). [Did AI retries save money? Match the task IDs first](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-pairs-v1.0.0) · GitHub · `retry-pairs-v1.0.0`

## Fictional examples · illustrative costs

### Which failed requests should we retry?

Retrying only floor plans costs $595 with six minutes of review for plans, versus $599 to retry everything. At 24 minutes, plans alone cost $604. Total review time stays at 30 minutes.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing/routing.csv)

Samadi, Ahmadreza (2026). [Should an AI agent retry only some failed requests?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing) · GitHub · `fc66d74a407a`

### Can a retry go to the wrong order without changing the total?

Moving one $6.10 attempt raised the rejected order’s share from $2.10 to $8.20. Both totals were $18.40. Check the original log.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-reconciliation-v1.0.0/examples/retry-reconciliation/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-reconciliation-v1.0.0/examples/retry-reconciliation/observations.csv)

Samadi, Ahmadreza (2026). [Which order was charged for an AI retry? Fourteen checks on a fictional workbook](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/retry-reconciliation-v1.0.0/examples/retry-reconciliation) · GitHub · `retry-reconciliation-v1.0.0`

### Did we count both the calls and the agent summary?

Counting usage once cuts A from $0.68 to $0.50 per accepted quote. B stays at $0.62. Each plan has three accepted quotes.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/otel-v1.0.0/otel/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/otel-v1.0.0/otel/scenarios.csv)

Samadi, Ahmadreza (2026). [OpenTelemetry cost per accepted AI task](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/otel-v1.0.0) · GitHub · `otel-v1.0.0`

### Does average API usage hide a monthly reset?

With 12,000 requests a year, steady demand saves $600 on the subscription. Six busy and six quiet months cost $300 more than metered use when credits expire monthly.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/monthly-usage-v1.0.0/examples/monthly-usage/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/monthly-usage-v1.0.0/examples/monthly-usage/scenarios.csv)

Samadi, Ahmadreza (2026). [AI API subscription vs pay as you go: the cost of monthly resets](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/monthly-usage-v1.0.0) · GitHub · `monthly-usage-v1.0.0`

### Does one extra month of credit solve the problem?

For the same six high and six low months, the annual bill ranges from $1,800 to $2,700 over 924 orders when older credits are used first.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/rollover-v1.0.0/examples/rollover/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/rollover-v1.0.0/examples/rollover/orders.csv)

Samadi, Ahmadreza (2026). [AI API credit rollover and annual cost](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/rollover-v1.0.0) · GitHub · `rollover-v1.0.0`

### Did both suppliers accept the same invoices?

Each accepted 80 out of 100. From zero to 40 invoices could change status. Compare invoice IDs.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/all-splits.csv)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0) · GitHub · `v0.2.0`

### Which plan costs less to finish the work?

In the repair scenario A has spent $24 and B $20. Accounting for unfinished cases makes A $2 cheaper at either bound of the shared repair cost.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/scenarios.csv)

Samadi, Ahmadreza (2026). [AI workflow cost calculator for unfinished cases](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0) · GitHub · `completion-cost-v1.0.0`

### Can a cent change the cheaper quote?

After seven days of follow-up, B wins all four possible outcomes at $74.66 but only three at $74.67. Both quotes can display $9.33 per resolution.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/scenarios.csv)

Samadi, Ahmadreza (2026). [AI support cost per resolved ticket with follow-up pending](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0) · GitHub · `resolution-cost-v1.0.0`

## Software · counting rule

### How much does one accepted AI result cost?

Divide the full cost of all attempts, including review and failures, by the number of distinct accepted results. With zero accepted results the ratio is undefined.

[Study](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/README.md) · [Evidence](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/workflow_cost.py)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.3.0) · GitHub · `v0.3.0`
