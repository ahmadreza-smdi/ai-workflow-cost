# How to compare support handoffs

[Overview](README.md) · [Calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/handoff-audit-v1.0.0/Samadi-Handoff-Audit.html) · [Source experiment](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target)

## Check a trial

Download the ZIP, extract it, and open a terminal in the folder. Python 3.10 or later suffices. No dependencies or network access are required. The HTML file runs separately.

```sh
python3 handoffs.py roster.csv trial-A.csv trial-B.csv reviews.csv
python3 handoffs.py roster.csv trial-A.csv trial-B.csv reviews.csv --errors 1
```

The included eight-case example is fictional. Without a total, B minus A ranges from −2 to 0. A can win or tie. With exactly one review mistake across the four handoffs, the single known mistake already accounts for it. A must win by one.

Use a separate folder for your files. Give only anonymous IDs and outcomes. Run the program on your own machine. Each input must be a comma-separated UTF-8 file with the exact header below.

| File | Header | Rows |
|---|---|---|
| roster.csv | `case_id` | All planned cases, one row per ID |
| trial-A.csv | `case_id,outcome` | All IDs, outcome `match`, `miss` or `defer` |
| trial-B.csv | `case_id,outcome` | Same rule |
| reviews.csv | `case_id,outcome` | Exactly the union of deferred IDs, outcome `match`, `miss` or `unknown` |

IDs begin with an uppercase ASCII letter and contain up to 40 uppercase letters, digits, hyphens or underscores. Do not include an actual name, customer number or message. If there are no handoffs the review file contains just its header. The optional `--errors` argument is an exact count across all distinct handoffs, including known review misses. Omit it if you do not know that count. Never round a percentage into an exact count. The checker cannot establish that the roster, labels, or claims of independent review are genuine.

A positive B-minus-A difference favors B. A negative one favors A. The output declares a winner only when every feasible completion agrees. If neither system can ever lead, the result is a tie. A range spanning zero need not include an attainable tie. With one error and just one exclusive case for each system, the only possible differences from a level start are −1 and +1.

## Reproduce the benchmark

```sh
python3 reproduce.py
python3 -m unittest -v test_handoffs
```

The first command verifies the supplied input bytes and recomputes [comparisons.csv](comparisons.csv). To write a fresh file use `python3 reproduce.py --out copy.csv` with an unused path. [policies.csv](policies.csv) and [intersection.csv](intersection.csv) are unchanged from the [tagged source experiment](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target/results). Its [method](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/METHOD.md) explains how to rerun both classifiers from the original BANKING77 files.

Each row represents one training split (`fold` 0–4 appears as 1–5 in the calculator), test subset and cutoff target. The `all` set has 3,080 requests. The `unseen` set excludes 25 whose normalized text appeared in the training data. A target of zero means route everything. Other targets are 80, 85, 90, 95 and 98 percent. The two classifiers set their cutoffs separately on calibration examples. The targets need not hold on the test requests.

In [intersection.csv](intersection.csv), `words_only` means that A acted automatically, so B handed off. It becomes `b_only` in the output. Similarly `pairs_only` becomes `a_only`. The output columns `met_a` and `met_b` check automatic accuracy against the target using exact counts. They are blank when no target applies. A blank tie or reversal count means that event is unavailable. A perfect-review tie has no initial winner to reverse.

## Why the endpoints are attainable

Start by giving a point to every handoff. Write D for B's score minus A's. Subtract the known misses in B-only handoffs and add those in A-only handoffs. Shared mistakes subtract a point on both sides. Let a, b and s be the numbers of unresolved reviews only A needs, only B needs, and both need. Let e be the remaining number of errors to place.

- Minimum difference = D − min(e, b) + max(0, e − b − s).
- Maximum difference = D + min(e, a) − max(0, e − a − s).

For the minimum, put mistakes into B-only cases first, then shared cases, then A-only cases. A move in the other direction cannot lower the difference. Reverse that order for the maximum. With no fixed error count, use D − b and D + a. These are deterministic endpoints for a fixed set of cases. They are not confidence intervals.

The first possible tie requires as many misses as the initial margin, all on the leader's exclusive handoffs. A reversal requires one more. If that queue is too small, the event cannot occur. For a very large error count the lead can become certain again as both exclusive queues fill.

The example with 25 errors was chosen after seeing the first split. This is exploratory reanalysis of an existing benchmark. All settings are supplied, including controls and cases without a possible reversal. No distribution of human mistakes is assumed.
