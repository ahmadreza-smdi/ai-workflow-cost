# How to reproduce the comparison

Ahmadreza Samadi · 30 December 2026 · [Read the example](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

## Run offline

Download the study ZIP. Extract the folder. Open Samadi-AI-Retry-Checks.html in a modern browser to vary the prices, model and order. The three-language HTML file contains the counts and calculates locally. It makes no requests. Its links take you online when opened.

For the reproducibility checks, run these commands inside the folder with Python 3.10 or later. No packages are needed.

```sh
python3 retry_checks.py
python3 -m unittest -v test_retry_checks
python3 retry_checks.py --csv --attempt-cents 100 --check-cents 7
```

The first command verifies both CSVs against the aggregate counts. The last prints policy comparisons using 7 cents per immediate check. The tables on disk stay unchanged.

## Try your own data

Use tasks with four scored attempts at the same acceptance criterion. You need all four scores even when the first passes. Logs from an early-stopping system are incomplete for this comparison. Do not code missing attempts as failures. Keep all identifiers private.

Count how many tasks fall in each of the following patterns in this order. The first digit is the first attempt. A 1 is a pass and a 0 is a failure. Preserve leading zeros when importing patterns into a spreadsheet.

```text
0000 0001 0010 0011 0100 0101 0110 0111
1000 1001 1010 1011 1100 1101 1110 1111
```

This fictional batch has four tasks. One always fails, two pass only once on the first attempt and one always passes. With a $2 attempt and a 5-cent immediate check on the first attempt, three tasks stop early. Seven attempts and four checks cost $14.20. One task is still unresolved.

```sh
python3 retry_checks.py --csv --attempt-cents 200 --check-cents 5 --counts 1,0,0,0,0,0,0,0,2,0,0,0,0,0,0,1
```

Provide 16 nonnegative integer counts totaling 1 to 1,000,000. Prices use whole US cents. Attempts cost 1 to 1,000,000 cents and checks 0 to 1,000,000. With your counts the CLI returns 192 rows. Evaluate on new cases before changing a workflow.

## What was measured?

Barres, Dong, Ray, Si and Narasimhan introduced [τ²-bench](https://arxiv.org/abs/2506.07982). The [archived simulation files](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/sources.json) cover 114 common telecom tasks and four recorded trials per configuration. Reward 1 counts as a pass. These are repeated measurements on the same tasks. The four configurations have 1,824 outcomes in all.

[The 64 aggregate pattern counts](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/patterns.csv) are reproduced here in patterns.csv. See the [earlier extraction method](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/METHOD.md). Columns in each mask represent archived trials 0 through 3. We label them 1 through 4 in the output. No new model calls were made.

[ai-repeat-cost.csv](ai-repeat-cost.csv) reproduces the [website table](https://a-samadi.com/tools/ai-repeat-cost.csv). Across four configurations and 24 orders, compare a $1 charge for all attempts against stopping at the first pass with free checks. The cost per successful attempt uses all passes as its denominator. The cost per successful task uses each task with a pass exactly once.

[check-costs.csv](check-costs.csv) expands each order into eight choices of when to pay for a fast verdict. Costs are $1 per attempt and $0.10 per immediate check. The CSV columns use cents except for the field starting with usd_. Prices are illustrative. A negative saving means extra cost.

- Each choice is a fixed subset of the first three positions. For example, after_1_3 checks after position 1 and, if still running, position 3. The same chosen order applies to every task.
- The attempt price includes a later review of each output. Pay separately for the current verdict at a chosen position, including a failed check. An unchecked result is only seen at the end. A confirmed pass prevents later attempts. No immediate verdict is needed after the fourth attempt.
- A task counts once if any generated output passes. A skipped suffix always follows an observed pass. Therefore all eight choices cover the same successful tasks. The costs exclude delayed work, downstream effects and finishing the unsuccessful tasks.
- Multiply the number of attempts by their unit cost, add the immediate checks times their fee and divide by successful tasks. Blank means no task passed. Per-task amounts round half up to cents. All minimum comparisons use integer totals. Every tied minimum receives a 1.
- With a $1 attempt in the featured order, 65 third checks eliminate five fourth attempts. The break-even fee in cents is 500 divided by 65. At a $1.30 attempt and 10-cent fee, the two strategies tie exactly.

The replay assumes a perfect early signal, stable scores and unchanged prices. It cannot model a retry that learns from earlier results, changes external state or repeats irreversible operations. Never replay customer transactions to collect these data. The 24 orders are a sensitivity analysis chosen after seeing the scores. They are neither independent trials nor an estimate of future savings.

## Attribution

Cite Ahmadreza Samadi for the comparison and Barres et al. for the simulations. Import one citation format from the folder. The license covers Samadi’s code and analysis. The original research and source data retain their own attribution and terms. AI-assisted preparation, no independent review.
