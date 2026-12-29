# How the two bills and the two checks are calculated

[Read the comparison](README.md) · [Pick a reference](Sources.md) · [Every ordered pair](comparisons.csv) · [Source checksums](sources.json)

Ahmadreza Samadi · 29 December 2026 · Exploratory secondary analysis

## Reproduce the comparison offline

Extract the ZIP and open Samadi-Retry-Evidence.html locally. The prices and the order only affect your view. To check the published table, open a terminal in the extracted folder with Python 3.10 or later.

```sh
python3 -B replay.py
python3 -B -m unittest -v test_replay
```

The first command verifies the input digest, recalculates the 48 rows and compares them with comparisons.csv. No installation or network connection is required. The HTML reader embeds the 48 rows. It accepts prices in cents up to $10,000 per attempt or handoff. The Python table uses the original prices throughout.

## What counts as a task?

The four files in [sources.json](sources.json) come from [Sierra Research’s τ²-bench archive](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final). Please cite [Barres and colleagues](https://arxiv.org/abs/2506.07982) for the simulations. These are the same inputs as the [earlier retest](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) and [retry cost](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/retry-cost-v1.0.0/examples/retry-cost) analyses.

There are 114 common telecom tasks, four agent configurations and four recorded runs per task and configuration. One score of 1 counts as a pass. The 1,824 recorded scores are repeated measures. No new model calls were made. To check the input counts against the original data, use the [source verification instructions](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/METHOD.md) and compare [patterns.csv](patterns.csv) with the [tagged counts](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/patterns.csv). The raw simulation logs are excluded.

Each four-character mask records runs 0, 1, 2 and 3 from left to right. Preserve leading zeros. For example, 0101 fails on run 0, passes on run 1 and fails one of the two remaining checks. For the order 0 then 1 this is a recovery. Reverse the order and the first attempt passes, so the operational plan has no reason to retry it. We still have a second result in the archive for analysis.

## Which bill is lower?

Let **c** be the assigned cost of one checked attempt and **h** the cost of completing one task manually. Apply the same two prices to both orders. The fixed example sets c to $1 and h to $8. All prices are illustrative.

- **retries** counts initial failures. **recovered** counts those that pass on the second run. **handoffs** counts tasks failing both. **accepted** counts each task passing either run once.
- **baseline** = 114 × c + retries × h. Every initial failure goes straight to a person.
- **bill** = (114 + retries) × c + handoffs × h.
- **saved** = baseline − bill = recovered × h − retries × c. A negative value means extra spend. A strict sign change counts as a reversal. Zero is a tie.
- Swapping two runs leaves the union of passing tasks unchanged. Each additional initial failure adds c to the retry bill and h to the immediate handoff bill. At these prices the saving therefore changes by $7 per extra initial failure, although the retry bill itself rises by $1.

| Configuration | Orders saving money | Ties | Orders costing more | Pairs reversing sign |
|---|---:|---:|---:|---:|
| Claude 3.7 Sonnet | 11 | 1 | 0 | 0 |
| GPT-4.1 | 5 | 0 | 7 | 5 |
| GPT-4.1 mini | 12 | 0 | 0 | 0 |
| o4-mini | 8 | 0 | 4 | 0 |

For GPT-4.1 the five reversing pairs are 0/1, 0/2, 0/3, 1/2 and 2/3. The way the 0/1 example was selected matters. It uses the same opening pair as the earlier retest explanation. The idea to compare reversals came after looking at the results. The table shows every pair, including those with no reversal.

## Which successful tasks failed another check?

A flag means that at least one of the two unused runs failed. **recovered_flagged** counts flags among tasks passing only the second of the chosen runs. **twice_flagged** counts flags among the **twice** group passing both. **accepted_flagged** covers the entire union, including tasks passing only the first run. For GPT-4.1 in order 0 then 1 this last count is 5 + 8 + 9 = 22 of 49.

Compare recovered_flagged / recovered with twice_flagged / twice within each ordered pair. Both groups are nonempty in the archived data. The former fraction exceeds the latter in 48 of 48 comparisons. This is a description of selected groups. The task mix can differ by difficulty. The same scores recur across pairs. The 48 comparisons cannot be treated as independent replications or used as a future failure probability.

## Scope and related work

The retry here is a replay of a separate recorded run. No agent saw feedback from the earlier attempt. The unused checks cost nothing in this accounting because they are historical scores used only for analysis. A live evaluation must budget for its own checks. Only repeat tasks where the first attempt cannot have left an unsafe partial action. Manual completion is assumed certain and costs the same for every task. For varying handoff prices, see [the separate worked example](https://a-samadi.com/studies/ai-retry-cost/).

[Yao and colleagues](https://arxiv.org/abs/2406.12045) discuss repeated success in agent evaluation. [Wei-Jung Huang](https://arxiv.org/abs/2611.29133) studies the cost of repeated attempts. Here the question is what happens to the reported saving when the first run changes the immediate handoff bill. Neither work is a review of this analysis.

## Using the reference files

The three files beginning with Samadi-AI-Cost-References contain the same nine records. Files beginning with citation cover this comparison only. The bibliographic exports give the year. For the routing study the report is dated 27 December and the software release is dated 28 December. Its report calls the version 1.0 and the release tag ends in v1.0.0. The source guide preserves both. The SHA-256 field in [sources.csv](sources.csv) covers the evidence file in the corresponding tagged repository. The MIT licence covers the original code here. The underlying data and papers retain their own terms.
