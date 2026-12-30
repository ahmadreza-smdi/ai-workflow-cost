# AI workflow cost ledger

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [AI agent retry cost calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-cost-v1.0.0/Samadi-AI-Retry-Cost.html) · [فارسی](examples/retry-cost/README.fa.md) · [العربية](examples/retry-cost/README.ar.md)

**[Which AI cost studies use the same test data?](guide/README.md)** I checked 20 references in this project. Six analyses use the same 3,080 BANKING77 requests. Five use the same 114 simulated telecom tasks for the examples shown. In the GPT-4.1 replay, four failures after three passes were already among eight failures after two passes. Counting both would turn eight into twelve.

[Compare two findings offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Guide.html) · [راهنمای ۲۰ منبع و داده‌های مشترک](guide/README.fa.md) · [دليل ٢٠ مرجعًا والبيانات المشتركة](guide/README.ar.md)

**[Can a row mismatch turn an AI retry loss into a saving?](examples/retry-pairs/README.md)** In two simulated telecom trials, the same 114 tasks appeared in a different order. I found 7 recoveries by task ID and 22 by row. At illustrative prices that changes $16 extra to $104 of apparent savings. [Compare your own CSV files offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-pairs-v1.0.0/Samadi-Retry-Pairs.html) · [فارسی](examples/retry-pairs/README.fa.md) · [العربية](examples/retry-pairs/README.ar.md)

**[Can an AI retry go to the wrong order without changing the total?](examples/retry-reconciliation/README.md)** In a fictional Excel workbook, moving a $6.10 retry left cost per accepted result at $9.20. The amount attributed to the rejected order rose from $2.10 to $8.20. [Check your workbook against a separate log offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-reconciliation-v1.0.0/Samadi-Retry-Reconciliation-1.0.zip) with Python 3.10+. [تطبیق هزینه‌ها در اکسل](examples/retry-reconciliation/README.fa.md) · [فحص تكلفة المحاولات في إكسل](examples/retry-reconciliation/README.ar.md)

**[Can a $7.50 AI result cost more than an $8 manual job?](docs/unit-cost/README.md)** Yes. In a fictional batch, two teams each spend $75 on retries and recover ten requests. One pays $11 more than manual completion. The other saves $1.

[محاسبه هزینه هوش مصنوعی برای هر نتیجه](docs/unit-cost/README.fa.md) · [حاسبة تكلفة الذكاء الاصطناعي وطريقة المقارنة](docs/unit-cost/README.ar.md)

**[Can an AI retry save money while the total bill rises?](references/README.md)** In a replay of 114 simulated tasks, the same 49 passed in either order. One order cost $16 extra. The other saved $19 but had the higher bill. [Compare your prices offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-Retry-Evidence.html) · [Find the right study to cite](references/Sources.md) · [فارسی](references/README.fa.md) · [العربية](references/README.ar.md)

**[Which failures should an AI agent retry?](examples/retry-routing/README.md)** In a fictional batch, retrying just the floor plans costs $595 or $604 depending on how much review time they use. Retrying everything costs $599 in both cases. [Try the offline calculator](https://raw.githubusercontent.com/ahmadreza-smdi/ai-workflow-cost/main/examples/retry-routing/Samadi-Retry-Routing-1.0.zip) · [فارسی](examples/retry-routing/README.fa.md) · [العربية](examples/retry-routing/README.ar.md)

Track AI cost per accepted result, including retries, human review and the work left after a failed attempt. Use the ledger for recorded costs and the separate calculator for projected costs.

An offline, dependency-free Python CLI accompanying [AI cost per verified result](https://a-samadi.com/writing/ai-cost-per-verified-result.html).

Count what the whole attempt costs, then divide by distinct results accepted under a stated criterion. Retries and failed attempts still cost money. This utility totals your ledger; it does not decide whether a result is correct.

## AI API subscription vs pay as you go

**Can the same 12,000 requests cost $900 more on the same plan?** Yes, if the monthly allowance expires. In this fictional example, steady usage costs $1,800 on a subscription. Six busy months and six quiet months cost $2,700. Paying per request costs $2,400 either way. The choice changes even though the annual total and the number of billed retries stay the same.

[Download the offline AI API cost calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/monthly-usage-v1.0.0/Samadi-AI-Monthly-Usage.html) · [Check the break-even point](examples/monthly-usage/README.md) · [فارسی](examples/monthly-usage/README.fa.md) · [العربية](examples/monthly-usage/README.ar.md)

### What if unused API credits roll over?

[The same 12,000 requests can cost $1,800 or $2,700](examples/rollover/README.md) with one extra month to spend unused units. In this fictional plan, ask which credits expire first and which the vendor spends first. In a cycle of two quiet months followed by two busy months, repeated three times, spending fresh credits first adds $450 a year.

[Check all 924 orders](examples/rollover/orders.csv) · [Run the offline comparison](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/rollover-v1.0.0/Samadi-API-Rollover-1.0.zip) · [فارسی](examples/rollover/README.fa.md) · [العربية](examples/rollover/README.ar.md)

**Is rollover worth $20 a month?** For the cycle above, compare the offer with the cheaper alternative. At $0.20 per request, that costs $2,400 a year. Including the $240 annual add-on, the subscription costs $2,040 if expiring credits go first and $2,490 if fresh credits go first. The same offer saves $360 or costs $90 extra.

The decision changes in **352 of the 924 possible orders** of six months at 500 requests and six at 1,500. The example is fictional. We don’t know how often each pattern occurs in practice.

[Compare a rollover quote](https://a-samadi.com/tools/ai-api-cost-calculator/#inputs) · [فارسی](https://a-samadi.com/fa/tools/ai-api-cost-calculator/#inputs) · [العربية](https://a-samadi.com/ar/tools/ai-api-cost-calculator/#inputs) · [Monthly price limits for every order](https://a-samadi.com/tools/ai-api-cost-calculator/rollover-fees.csv)

If credits expire at the end of each month, [calculate the highest monthly fee that matches or beats paying per request](https://a-samadi.com/tools/ai-api-cost-calculator/) · [فارسی](https://a-samadi.com/fa/tools/ai-api-cost-calculator/) · [العربية](https://a-samadi.com/ar/tools/ai-api-cost-calculator/)

## Can OpenTelemetry count the same LLM cost twice?

In a fictional quote review, **Plan A costs $0.50 per accepted task**. Adding the agent summaries to the model calls again makes it look like $0.68. Plan B stays at $0.62. [Try the five checkboxes offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/otel-v1.0.0/Samadi-Trace-Cost.html) or [check the 32 combinations](otel/scenarios.csv).

[Calculate cost per successful task from OpenTelemetry traces](otel/README.md) with the offline Python tool. It reads OTLP JSON, prices `gen_ai.usage.input_tokens` and output tokens, and combines retries and human review with your own acceptance records. [Input rules](otel/METHOD.md) · [فارسی](otel/README.fa.md) · [العربية](otel/README.ar.md)

**Still checking the report?** Confirming the 18-cent duplicate means A can tie B at worst. One more confirmed duplicate makes A cheaper in this example. [Compare your own totals and accepted task counts offline](https://a-samadi.com/tools/ai-duplicate-charges/#calculator) · [فارسی](https://a-samadi.com/fa/tools/ai-duplicate-charges/#calculator) · [العربية](https://a-samadi.com/ar/tools/ai-duplicate-charges/#calculator)

## When should you check an AI result before paying for another attempt?

At $1 per attempt and 10 cents per immediate check, a third check on 65 simulated tasks prevented five more attempts. **It cost $6.50 to avoid $5.** [Ahmadreza Samadi’s comparison](examples/instant-checks/README.md) shows when that decision reverses and how to calculate cost per successful AI task with your own four-run counts.

[Change the prices offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/instant-checks-v1.0.0/Samadi-AI-Retry-Checks.html) · [بررسی فوری نتیجهٔ هوش مصنوعی](examples/instant-checks/README.fa.md) · [الفحص الفوري لنتيجة الذكاء الاصطناعي](examples/instant-checks/README.ar.md)

## Should an AI agent retry a failed task or hand it to a person?

In a replay of 114 simulated telecom tasks, one retry saved $1 on average across the batch. It cost more in seven of twelve trial pairs. At the example prices, four seconds of checking per additional attempt used up the mean saving.

[See which failures a retry fixed](examples/retry-cost/README.md) · [Download the data, calculator and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-cost-v1.0.0/Samadi-AI-Retry-Cost.zip)

If handoffs have different prices, [check which ten successful retries save money](https://a-samadi.com/studies/ai-retry-cost/).

## Can a one-cent change affect the cost per resolved ticket?

**Both plans can show $9.33 per fix.** In this fictional trial, A has five confirmed fixes and B has eight. Each has one left to check. At $74.66 for the batch, B costs less per fix in all four outcomes. At $74.67, A can win. [Trace the seven-day follow-up](https://a-samadi.com/studies/ai-cost-per-resolution/).

[Download the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/resolution-cost-v1.0.0/Samadi-Resolution-Cost.html) · [Check the numbers](examples/resolution/README.md) · [فارسی](examples/resolution/README.fa.md) · [العربية](examples/resolution/README.ar.md)

## What does it cost to finish the last case?

**In this fictional test, two support teams each resolve two of four tickets.** A spends $24 and B spends $20. The repair left in B’s queue costs $8. The return left in A’s costs $2. Add the same address check to both and A finishes for $2 less. [Check the six examples](examples/completion/README.md) · [فارسی](examples/completion/README.fa.md) · [العربية](examples/completion/README.ar.md)

[Download the offline completion cost calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/completion-cost-v1.0.0/Samadi-Completion-Cost.html) · [Get the input files, code and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/completion-cost-v1.0.0/Samadi-Completion-Cost-1.0.zip)

For a quick estimate of what you have already spent, use the AI agent cost calculator in [English](https://a-samadi.com/tools/ai-agent-cost-calculator/) or [Persian](https://a-samadi.com/fa/tools/ai-agent-cost-calculator/). The [Arabic calculator](https://a-samadi.com/ar/tools/compare-ai-offers/) compares two offers. Count failed attempts and human review before adding any future costs.

## How do you compare two AI models on support tickets?

**[How many correct answers can a better AI model lose?](examples/negative-flips/README.md)** In my BANKING77 model comparison, the candidate got 15 more requests right overall. It fixed 125 mistakes and lost 110 previously correct answers. These losses are called negative flips. I used the same requests as the routing study below, with the switch reversed. [Calculate the negative flip rate offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/negative-flips-v1.0.0/Samadi-Negative-Flips.html) · [خطاهای تازهٔ مدل](examples/negative-flips/README.fa.md) · [أخطاء النموذج الجديدة](examples/negative-flips/README.ar.md)

**[Which team pays for a misrouted ticket?](examples/misroutes/README.md)** In a BANKING77 support ticket routing test, A made 15 fewer errors overall. At five times the usual correction cost for one topic, the cheaper model depended on who fixed the error in 10 of 77 comparisons. The prices are hypothetical. [Try the misclassification cost calculator offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/misroutes-v1.0.0/Samadi-Routing-Errors.html) · [فارسی](examples/misroutes/README.fa.md) · [العربية](examples/misroutes/README.ar.md)

In a fictional test, one model wins with equal numbers of delivery and return requests. The other wins when four out of five are about delivery. [Try your own mix offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/routing-mix-v1.0.0/Samadi-Compare-Two-Models.html) · [BANKING77 model comparison](examples/mix/README.md)

[مقایسه دو مدل هوش مصنوعی برای پشتیبانی مشتری](examples/mix/README.fa.md) · [مقارنة نموذجين من نماذج الذكاء الاصطناعي لتصنيف تذاكر الدعم](examples/mix/README.ar.md)

## Which support tickets should a person check?

**Two queues of 351 requests had just 179 in common.** In a BANKING77 support ticket routing test, I compared model disagreement with a form of uncertainty sampling. Sending disagreements for human review left 393 first-model mismatches with the reference labels outside the queue. Checking the smallest score gaps left 388. With a different second classifier, the direction reversed.

[Compare model disagreement with a small score gap](examples/disagreement/README.md) · [Try all six comparisons offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/review-queues-v1.0.0/Samadi-Review-Queues.html) · [فارسی](examples/disagreement/README.fa.md) · [العربية](examples/disagreement/README.ar.md)

## Can human review reverse an AI evaluation?

**The same 25 reviewer mistakes can leave B ahead by 24 correct decisions or A ahead by one.** Two routing models would send 1,038 distinct BANKING77 requests for human review. Moving the errors between shared and exclusive handoffs changes the result. The human decisions are simulated. No staff were tested.

[Human-in-the-loop AI evaluation for support handoffs](examples/handoffs/README.md) · [Try the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/handoff-audit-v1.0.0/Samadi-Handoff-Audit.html) · [Check your own trial](examples/handoffs/METHOD.md) · [فارسی](examples/handoffs/README.fa.md) · [العربية](examples/handoffs/README.ar.md)

## Does 90.0% accuracy pass an AI support trial?

**2,040 correct decisions out of 2,267 round to 90.0%. A strict 90% target requires 2,041.** In this BANKING77 simulation the model handed 813 other requests to people. A second model met the target but needed 818 handoffs. Could your team review that many?

[Check the counts offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/support-target-v1.0.0/Samadi-Support-Target.html) · [Study and ten comparisons](examples/target/README.md) · [فارسی](examples/target/README.fa.md) · [العربية](examples/target/README.ar.md)

## Can you measure AI errors by reviewing the hardest cases?

The 308 closest calls contained **206 mismatches (66.9%)**. Across all 3,080 English BANKING77 requests the same model disagreed with the reference labels **20.1%** of the time. [Compare the three review plans](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit) and see what changes when 62 checks go to a random sample.

[Offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/review-audit-v1.0.0/Samadi-Review-Audit.html) · [Code, tables and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/review-audit-v1.0.0/Samadi-Review-Audit.zip) · [فارسی](examples/audit/README.fa.md) · [العربية](examples/audit/README.ar.md)

## How reliable is an AI support agent after two successful tests?

In one historical τ²-bench telecom example, **8 of 30 tasks that passed twice failed at least one of two further checks**. Retesting used 42 additional calls and withheld three tasks that passed both checks. The [full comparison](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) covers four configurations, the same 114 simulated tasks and every choice of screening runs.

Try the retest calculator in your browser. The counts stay on your device. [English](https://a-samadi.com/tools/ai-support-retest/) · [فارسی](https://a-samadi.com/fa/tools/ai-support-retest/) · [العربية](https://a-samadi.com/ar/tools/ai-support-retest/)

[Download the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.3.0/Samadi-Retest.zip) · [See the calculations](examples/retest/METHOD.md) · [فارسی](examples/retest/fa.md) · [العربية](examples/retest/ar.md)

## Can an AI support agent pass three tests and still fail the fourth?

In the same simulated telecom tasks, GPT-4.1 passed three times on 26 of 114 tasks. **Four of those 26 failed the reserved test.** [Swap the last two checks](examples/fourth-run/) to see why the fraction changes. [Inspect all 48 comparisons](examples/fourth-run/fourth-run.csv) or try the [offline reader](examples/fourth-run/Fourth.html) with your own anonymous task IDs. This is a reanalysis of archived scores. It cannot predict customer error rates.

## Two AI workflows accept 80 invoices each. Are they the same 80?

For the same 100 invoices, two workflows can each spend $50, accept 80 and cost **$0.625 per accepted result**. Yet they can disagree on **as many as 40 invoices**. Before switching, ask which invoices pass only your current process and what a delay on those would cost.

[Download the interactive example](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.2.0/Samadi-Acceptance-Overlap.html) · [Data, code and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.2.0/Samadi-Acceptance-Overlap.zip) · [English](examples/overlap/) · [فارسی](examples/overlap/fa.md) · [العربية](examples/overlap/ar.md)

Open the HTML file locally to explore all 21 possible count tables. The figures are fictional. To check other totals, run `python3 -B accepted_overlap.py counts 100 80 80` with the case count followed by the two acceptance counts. To measure actual differences, [compare two local ledgers by result ID](examples/overlap/). The tool reports the recorded decisions. A reviewer still needs to check which decisions were right.

## How much time can a second review take?

A team can send 80 of 100 AI replies. If another eight qualify after a second review, how long can that review take before the cost per usable reply rises? In this fictional example, **ten minutes across the whole batch**. With two dirhams of additional tool costs, the limit falls to six minutes.

[Work through the calculation](examples/review-time/) · [فارسی](examples/review-time/fa.md) · [العربية](examples/review-time/ar.md) · [Printable guide](examples/review-time/Samadi-AI-review-time.pdf) · [Download the offline calculators](https://github.com/ahmadreza-smdi/ai-workflow-cost/raw/refs/heads/main/examples/AI-review-time.zip)

The calculators test assumptions before an experiment. The ledger records what happened. Keep the acceptance rule fixed and retain required reviews.

## Try the fictional example

Python 3.10 or newer; no install, account, API key or network connection required.

```sh
python3 workflow_cost.py examples/fictional-attempts.csv --task "Fictional property-record review" --criterion "Fictional reviewer accepts supported identity and dated evidence" --currency USD
python3 -B -m unittest discover -s tests -v
```

The invented fixture has **3 attempts across 2 results, 1 accepted result and 0.85 total cost** in the selected currency label. The cost per accepted result is 0.85. These are teaching numbers, not Appraiva measurements, customer results or a model benchmark.

If your own ledger is rejected, use the [input-error guide](docs/input-errors.md) to reconcile missing costs, duplicated attempts, attempts recorded after acceptance and unmatched result IDs in the optional comparison. A valid run with no accepted results is a separate condition; it is not a zero-cost result.

For a repository test that reports different bytes in an extracted example and its source, use the [download-comparison guide](docs/download-integrity.md). It separates an archive/source mismatch from a rejected ledger or a failed accounting calculation.

## Plan a manual-versus-AI experiment without Python

> [!WARNING]
> **Check the result ID before counting a retry.** In a recalculation of the fictional v0.1.1 example, the workbook accepted `record-1*` when only `record-1` matched the pattern. The $5 charge raised cost per accepted result from $9.20 to $11.70 while the status stayed “Ready”. Entries beyond the 10 result rows or 30 attempt rows can also go uncounted. [Check your rows locally](examples/workbook-check.html) or [follow the manual check](docs/workbook-start.md#check-a-retry). On GitHub, download the raw HTML file and open it locally.

[Download the AI workflow experiment workbook](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.1.1/AI-Workflow-Experiment.xlsx) or open its [versioned source file](examples/AI-Workflow-Experiment.xlsx).

This companion adds a paired-results worksheet and a full attempt ledger. Define one task, batch, period, currency and acceptance rule, then record each workflow's final outcome for each result. Include every retry and failed attempt. Editable labor minutes and hourly rates produce labor costs; model, tool and other non-labor costs are separate inputs. Do not enter the same labor cost again under other costs.

The three sheets are `Compare`, `Results` and `Attempts`. Amber cells are inputs; white numeric cells contain formulas. The template holds **10 paired results and 30 attempts**. Replace all fictional rows for a real experiment and stay within the labelled ranges. Save a local copy rather than adding private records to the public repository.

Use the [workbook starting guide](docs/workbook-start.md) for exact input-cell ranges, the three-sheet workflow and the fictional cost-per-accepted-result comparison. It also distinguishes the workbook layout from the CLI CSV contract.

The worked example is entirely fictional. Manual review costs 24 currency units for three accepted results, or 8 each. The AI workflow costs 18.40 for two accepted results and one rejected result, or 9.20 per accepted result. The AI batch is cheaper in total but has fewer accepted results. These are arithmetic teaching examples, not measured productivity, company performance or a recommendation to choose either workflow.

Read accepted share and pending outcomes beside cost. Labor effort and elapsed time have separate fields. The sum of per-result elapsed times is **not** calendar duration for a parallel batch. Results marked pending have unknown final elapsed time. The worksheet checks for missing costs, invalid numbers and ID conflicts. A “Ready” status can miss the cases described above. Explicit zero stays zero; zero accepted results give undefined unit cost (`n.a.`). "Recorded batch complete" checks recorded inputs only; it does not certify experimental fairness or output correctness.

The original release passed 20 synthetic checks before the additional cases above were tested, and the three sheets were visually reviewed. Exported formula definitions and cached values were inspected. Excel desktop and Google Sheets native recalculation were not tested. The workbook has no macros or external-workbook links. It is developed with AI assistance and covered by this repository's MIT licence. The CLI interface is unchanged in v0.1.1.

## Work through three counting cases

[Download the standalone worked-example ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.1.2/AI-Cost-Worked-Examples.zip), or browse the [example source folder](examples/worked-cases/). Unzip it, open `index.html` for the walkthrough and run this command from that folder:

```sh
python3 -B verify_examples.py
```

The three fictional cases distinguish failed/retried attempt costs, zero accepted results and explicitly known zero costs. Four attempts costing 1.60 currency units with two accepted results give 0.80 per accepted result. Spending 1.00 with none accepted gives an undefined unit cost (`null`), while zero recorded cost with one accepted result gives zero. A missing-cost negative control is rejected rather than treated as zero.

These separate fixtures are arithmetic examples, not a controlled comparison of workflows, models or company performance. The package includes the unchanged CLI, three CSVs, expected summaries, the walkthrough, a replay script and MIT licence. Python 3.10 or newer; no dependencies, account or network required. v0.1.2 adds documentation and examples; the CLI and existing workbook are unchanged.

## Zero, undefined and unknown

<picture>
  <source media="(max-width: 650px)" srcset="docs/cost-states-mobile.svg">
  <img src="docs/cost-states.svg" alt="Three fictional cases: explicit zero costs with one accepted result give zero unit cost; one currency unit with no accepted results gives undefined unit cost; a missing required cost is an input error.">
</picture>

The diagram separates the existing known-zero case, no-accepted-results case and missing-cost negative control. It does not compare real workflows or independently verify the caller’s costs or acceptance labels.

## Start with your own records

Copy [the blank CSV header](templates/attempt-ledger.csv) to a private working folder and complete [the experiment notes](templates/experiment-notes.txt) before recording attempts. The CSV contains no sample rows or default costs. An empty file is intentionally rejected; it is not a zero-cost experiment.

Define the intended user, destination, supported action and acceptance evidence with neutral labels in your private notes. If your criterion requires successful use at that destination, generation or delivery alone does not meet it. Include checking and rework attempts and their costs under the same result ID before marking it accepted; an accepted attempt closes that result. These prompts help you state your rule. Neither the notes nor the CLI verify destination use or the evidence behind your acceptance label.

Read the [filled fictional notes](examples/fictional-experiment-notes.txt) beside the original three-attempt CSV to see how those prompts can be completed. The supplied outcomes and 0.85 total cost are teaching inputs; no reviewer assessment, output check or destination test is supplied.

Add one row for every attempt using the field rules below. Keep the same result ID across retries, record all known cost categories and enter zero only when it is known to be zero. Resolve unknown costs and pending decisions under your documented cutoff before a final run. Do not overwrite the fictional fixtures or commit private records to this repository.

Run from this repository folder after filling the CSV. Replace both quoted labels and the currency label with your own experiment definitions:

```sh
python3 workflow_cost.py /path/to/private/attempt-ledger.csv --task "Your task and batch" --criterion "Your explicit acceptance criterion" --currency USD
```

For comparisons, use a separate ledger per workflow with the same population, period, currency, acceptance rule and cost allocation. The notes help document choices; neither they nor the CLI certify a fair comparison, a correct result or complete cost recording. If you prefer a spreadsheet, use the workbook above and replace its fictional rows instead.

## Compare two ledgers for the same recorded results

The optional `compare_ledgers.py` companion runs the unchanged validator on two separate CSVs and requires exactly the same result IDs. It prints both summaries together, including every retry, total spend, accepted results and unit cost. It selects no winner. Educational, not financial advice. Python 3.10 or newer; no dependencies or network required.

```sh
python3 compare_ledgers.py examples/paired-ledgers/fictional-manual.csv examples/paired-ledgers/fictional-ai.csv --task "Fictional paired review" --criterion "Fictional evidence rule" --currency USD
```

These **fictional** ledgers give Manual 24 / 3 = 8.00 and AI 18.40 / 2 = 9.20 per accepted result. Lower total spend can accompany higher unit cost when fewer results are accepted. This mirrors the workbook's teaching arithmetic; it is not a workbook export, benchmark or company measurement.

For private use, replace the two CSV paths and experiment labels; optionally set `--left-label` and `--right-label`. Inputs are read once each, then validated from temporary local snapshots, which are removed on exit. Input files stay unchanged; JSON goes to stdout and errors to stderr. The report includes input hashes, not file paths or result IDs. Task, criterion and workflow labels are included: keep those labels free of private details before sharing any report. Temporary storage and reports are ordinary local files, not encrypted storage or secure deletion.

The caller must use the same actual task, period, population, acceptance rule, currency and cost allocation. Shared IDs alone do not establish those facts. Mismatched IDs or either invalid ledger cause exit 2 with no partial report. Unknown costs remain errors; no accepted results remains `null`, distinct from explicit zero unit cost. Pending is not a CLI outcome: reconcile the same documented cutoff for both workflows instead of silently dropping unmatched results. Keep private records and reports out of the public repository.

Prefer a download? [Get the offline paired-ledger kit](examples/AI-Cost-Paired-Ledgers.zip), extract the entire ZIP and open `index.html`. It contains the two existing CLIs, two fictional CSVs, 13 comparison checks and the MIT licence. Python 3.10 or newer must already be available. This is a main-branch companion, separate from the v0.1.2 worked-example ZIP; it is not a new tagged release.

Maintainers can rebuild this kit with `python3 -B examples/paired-ledgers/build_package.py`. Its seven allowlisted text files use UTF-8 and LF line endings. Tests compare logical file contents rather than requiring identical compression bytes across systems.

### Six-card visual reading guide

[Open the six-page visual guide](docs/ai-cost-reading-guide/AI-Cost-Per-Accepted-Result.pdf) or [read the text notes and source links](docs/ai-cost-reading-guide/reading-notes.txt). The fictional teaching comparison shows Manual 24 / 3 = 8.00 and AI 18.40 / 2 = 9.20 per accepted result. Read both total spend and accepted counts; a smaller total bill can have a higher unit cost. Educational, not financial advice. Prepared with AI assistance; no actual workflow experiment, company performance or ROI is claimed. These reading materials accompany the existing tool, rather than a new utility or tagged release.

<img src="docs/ai-cost-reading-guide/cover.png" width="360" alt="Fictional teaching comparison titled A smaller bill. A higher unit cost. Manual total cost is 24.00 units, with 3 accepted results and 8.00 per accepted result. AI total cost is 18.40, with 2 accepted results and 9.20 per accepted result. Lower total cost does not by itself imply lower unit cost.">

## Prepare your CLI ledger

One row per attempt, in execution order within each result. Exact unique headers, in any order:

```text
result_id,attempt_id,outcome,model_cost,tool_cost,review_cost,other_cost
```

- `result_id`: one intended deliverable; keep it stable across retries. A repeated document or candidate must not become a new accepted result merely because it was retried.
- `attempt_id`: unique within its result. Different results may reuse an attempt label.
- `outcome`: `accepted`, `rejected` or `error`. An accepted row closes that result; later attempts for it are rejected as ambiguous input. Split genuinely different deliverables into different result IDs.
- All four cost columns are mandatory. Enter an explicit zero when a category is known to be zero; missing values cause failure. Use nonnegative plain decimals with at most 12 integer and 9 fractional digits. No exponent notation, thousands separators, currency symbols, NaN, infinity, rebates or negative costs. Allocate credits separately before preparing a consistent ledger.
- Price review time yourself using a stated rate and time basis; the utility invents neither wages nor effort. Put other consistently allocated experiment costs in `other_cost`. Do not count the same provider charge, tool bill or review allocation in two rows/categories.

Only combine one currency and one task/acceptance criterion in a run. `--currency` is a three-uppercase-letter **label**, not ISO validation or exchange-rate conversion. The CSV has no currency column; the caller must enforce this input contract. Use separate ledgers for workflows you want to compare. Include their failed and rejected attempts consistently and use the same population, period, acceptance rule and cost categories.

## Interpret the JSON

The numerator sums all four cost categories across every attempt. The denominator counts distinct accepted result IDs. If none is accepted, `cost_per_accepted_result` and its exact fraction are JSON `null`; total spend and zero accepted outputs remain visible. This differs from an explicitly zero-cost accepted result, whose unit cost is zero.

Amounts are decimal strings, not binary floats. Displayed unit cost rounds half up to nine decimal places; the exact numerator and denominator are also retained. Maximum 100,000 attempts per file. Empty ledgers, duplicate headers/attempts, malformed rows, unknown costs and attempts after acceptance fail with exit code 2 and no partial JSON. Successful summaries exit 0, including a run with zero accepted outputs. Usage errors go to stderr. Input bytes are not changed and output goes only to stdout/stderr.

## Limits

Acceptance is a caller-supplied label, not independent verification. This tool does not calculate precision, recall, time to decision, completeness of your cost allocation or product usefulness. Read those measures alongside cost. It cannot establish return on investment, actual property value, a company outcome or which model to buy. Pending decisions must be resolved or excluded under an explicitly documented cutoff before a final run; arbitrary exclusion can bias the comparison. No telemetry or automatic uploads.

Developed with AI assistance and synthetic CLI tests. No performed customer evaluation or independent review is claimed. Original utility code, documentation and fictional fixtures are [MIT licensed](LICENSE); this does not relicense the personal website or its other assets.

## Software metadata and attribution

[codemeta.json](codemeta.json) describes this repository and identifies Ahmadreza Samadi as its author, with the personal biography as an identity link. Version 0.3.0 includes the telecom retest study and the earlier invoice comparison. For version-specific credit, use the CITATION.cff from the revision you actually used.

## More public tools by [Ahmadreza Samadi](https://a-samadi.com/about.html)

- **Read fixed metro rent-burden data:** [metro-rent-burden](https://github.com/ahmadreza-smdi/metro-rent-burden) looks up stored ACS 2024 rows. It does not provide current asking rents or an investment ranking.

- **Inspect video publication dates:** [video-date-lint](https://github.com/ahmadreza-smdi/video-date-lint) checks dates and consistency in local video metadata. It does not certify actual publication, indexing or copyright clearance.

Read each project's input rules and limits before use. Running one tool does not verify another tool's inputs or results.

## How to cite

[Find the exact evidence and cite one of 20 records](guide/README.md) · [RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.ris) · [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.bib) · [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.csl.json)

Earlier collection · [Choose a source by business question](references/Sources.md) · [راهنمای ارجاع](references/Sources.fa.md) · [دليل المراجع](references/Sources.ar.md)

The earlier collection has nine of the 20 records. To avoid duplicates, import just one collection in a single format. Its original files are [RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.ris), [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.bib) or [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.csl.json). The guide identifies studies that use the same test cases.

For the software, cite Samadi, Ahmadreza (2026). [AI workflow cost ledger, version 0.3.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.3.0). GitHub.

For the support study, cite Samadi, Ahmadreza (2026). [What does a second test buy for an AI support agent?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) AI workflow cost ledger, version 0.3.0. [RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.3.0/Samadi-Retest.ris) · [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.3.0/Samadi-Retest.bib) · [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.3.0/Samadi-Retest.csl.json)

The study reuses historical simulations by [Barres and colleagues](https://arxiv.org/abs/2506.07982). Credit the benchmark separately when discussing the source data.

For the invoice example, cite Samadi, Ahmadreza (2026). [AI workflow cost ledger, version 0.2.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0). GitHub.

By [Ahmadreza Samadi](https://a-samadi.com/about.html). Cite the specific release or exact commit used: Samadi, Ahmadreza. “AI workflow cost ledger.” GitHub, `ahmadreza-smdi/ai-workflow-cost`, version/commit, accessed YYYY-MM-DD. Use the repository’s `CITATION.cff` where applicable. A citation identifies the artifact; it does not establish independent review, source verification or use in a company.
