# Replaying the cost of a second attempt

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 29 December 2026 · [Worked example](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

## Data and scope

The historical scores come from [Sierra Research’s τ²-bench archive](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final). See the [benchmark paper by Barres and colleagues](https://arxiv.org/abs/2506.07982). The four files in [sources.json](sources.json) identify the exact revision, byte sizes and SHA-256 digests. One file uses the ‘base’ label and three use ‘default’. All have a simulated GPT-4.1 user, four trials and the same 114 telecom tasks. The agent names in the table identify archived configurations. Each configuration supplies 456 binary scores.

For each task, read its reward in trial order 0, 1, 2, 3. A score of 1 counts as a pass. Group equal sequences within each file. For example, 0101 means that trials 1 and 3 passed. Read the mask column in [patterns.csv](patterns.csv) as four characters, preserving leading zeros. The 64 counts include empty groups. No prompts, conversations, identifiers for individual tasks or agent traces are distributed here.

The [earlier retest study](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) asked whether passing a second screen helps confirm an initial pass. This analysis follows tasks that **failed** their first attempt. It uses no new model calls. The rules, cost calculations and software are my secondary analysis. The MIT license covers the original software. The upstream authors retain their rights in the original benchmark.

## Related work and a different pricing assumption

Wei-Jung Huang’s preprint [The Retry Tax](https://arxiv.org/abs/2611.29133) studies repeated attempts on the same task and distinguishes the cost per completion from the cost of each additional completion. Like that work, this example reorders previously recorded trials. Here I use simulated telecom outcomes and compare the extra spend with a fixed price for human completion.

When the price varies by task, the savings formula becomes the sum of the human charges avoided on recovered tasks minus the total cost of retries and checks. The [two-price example](https://a-samadi.com/studies/ai-retry-cost/) holds the number of successes constant to show why the result can change sign. It uses fictional prices and cases.

## What changes between options?

Fix one order of the four trials for the whole batch. Work through that order without replacement. For a cap of two, attempt every task once and retry every initial failure once. Stop a task on its first pass. Send the remaining tasks to a person at a fixed completion price. At cap zero all 114 tasks go straight to a person. Each attempt includes the agent, tools and a check, whether or not it passes.

For N failed tasks, K newly accepted results, C per checked attempt and H per human completion, the initial attempt has already been paid for. The two remaining bills are N × H and N × C + (N − K) × H. Subtraction gives **K × H − N × C** in savings. With a positive H, the first whole count that saves money is floor(N × C ÷ H) + 1. If this exceeds N or H is zero, a strict saving is impossible. A fixed price per handoff assumes that every avoided handoff frees that much value. For a salaried team it might free time without reducing cash expenditure.

## How to read the files

- [orders.csv](orders.csv) has 480 rows, covering four configurations, 24 trial orders and five caps (0–4). A cap of two means at most two attempts in total. Orders such as 0-1-2-3 share their first two trials with 0-1-3-2. Each distinct ordered pair occurs twice.
- [pairs.csv](pairs.csv) has 48 rows, one per configuration and ordered pair. Savings are in cents for one retry versus immediate handoff after a failure, at zero and six billed review seconds per attempt. A negative value is an additional expense.
- [bills.csv](bills.csv) gives mean batch totals over the 24 orders. Fractions are exact. A checked attempt costs 1 or 51/50 currency units. Both use a handoff cost of 8. The extra passes and savings compare adjacent caps. The break-even handoff price divides the mean spend on extra attempts by the mean number of extra passes. A blank marks an undefined comparison.
- [index.html](index.html) keeps your batch separate from the archived GPT-4.1 comparison. Your prices affect both. Your task counts affect only your batch. The reader uses integer arithmetic before rounding monetary amounts for display. It accepts English, Persian and Arabic numerals. Use a period or Arabic decimal separator, without thousands separators.

Across the twelve GPT-4.1 pairs, 900 retry opportunities yielded 114 passes. With a $1 attempt and no separately billed review, the mean handoff price that breaks even is 900/114 dollars, about $7.89. This is a ratio of totals. The $8 illustration exposes how little room that leaves for checking. Every additional second at $12 per hour adds $0.25 to the mean spend on 75 retries.

## Reproduce the comparison offline

Extract the [ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-cost-v1.0.0/Samadi-AI-Retry-Cost.zip) and open a terminal in its directory. Python 3.10 or later needs only the standard library. The following commands check the three calculated CSVs, verify the tables in all three guides, run the tests and price a new scenario.

```sh
python3 retry_cost.py --check
python3 report.py check
python3 -m unittest -v
python3 retry_cost.py --batch 75 10 1 6 12 8
python3 retry_cost.py --prices 1 6 12 8
```

The batch arguments are failures, recoveries, attempt price before checking, seconds per check, hourly cost and handoff price. Here the saving is 7/2, or $3.50. The last four inputs alone price every cap. Use ASCII digits and a period in the terminal. Counts and seconds are whole numbers. Prices accept at most two decimals. The upper limit for each field is one million.

Run `python3 report.py en`, `fa` or `ar` to print the corresponding comparison table. The optional `python3 retry_cost.py --write` replaces orders.csv, pairs.csv and bills.csv beside the script. It leaves the input counts alone. For an independent check of those counts, obtain the four JSON files listed in sources.json under their original names. Run `python3 retry_cost.py --verify-sources /path/to/files`. This checks the pinned bytes, task roster and all 1,824 outcomes against the aggregate counts. No command here downloads data.

## What this leaves out

The replay treats each trial as a possible fresh attempt. These runs were recorded separately. They do not measure an agent learning from a previous failure, a customer waiting or a payment being issued twice. The replay assumes perfect detection, a safe reset, reliable human completion and uniform prices. It omits delay, downstream loss, setup costs and any effect of the first attempt on the second. Four trials on the same simulated tasks provide overlapping comparisons. There is no assumption of independent retries or inference about future customers. The highlighted case was selected after inspection. AI assisted with preparation and translation. No independent review or endorsement is claimed.

Samadi, Ahmadreza (2026). [AI agent retry cost calculator · When does a second attempt pay?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0) Version 1.0.0. [RIS](citation.ris) · [CFF](CITATION.cff)
