# Reproduce the review queues

[Study](README.md) · [Plan and earlier observations](PLAN.md) · [Python code](compare.py) · [Tests](test_compare.py)

## Pilot

Run with Python 3.10 or later in the extracted ZIP. The [roster](roster.csv) and [trial](trial.csv) are fictional. No network or third-party packages are needed.

~~~sh
python3 -B pilot.py roster.csv trial.csv
python3 -B test_compare.py
~~~

P1 is a delivery request. The first model calls it a return and the partner calls it a payment. Both are wrong. P4 is a return. Both call it a delivery. Disagreements catch P1, small gaps catch P4, both queues include P2. Each rule refers three of six cases.

Use two UTF-8 CSV files. Keep the headers and column order exactly as shown in the examples. Get the independent roster of anonymous IDs from the original pilot plan. In the trial use one row per ID with one verified reference category, the primary and partner predictions, and the difference between the best two primary scores. Larger scores must rank higher. Use only a single consistent label vocabulary. Codes start with an English letter, followed by up to 39 English letters, digits, underscores or hyphens. Keep case consistent. Use nonnegative decimal gaps with up to 16 digits on each side of the decimal point. No scientific notation, names, message text, account details or additional columns.

Address missing grades, ties for a label, abstentions and timeouts before using this format. Supply only completed decisions. The program checks file alignment and basic syntax. It cannot verify reference quality, recover cases absent from both files or confirm that scores and labels were computed correctly. Ties at the review boundary can produce different totals. Compare the minimum and maximum. The printed IDs are local. Handle the output as carefully as the input.

## Benchmark

Use the two original files at the revision in [sources.json](sources.json). Place train.csv and test.csv without changing line endings in a local directory, for example a subfolder named banking_data. Run the following command from the folder containing compare.py.

~~~sh
python3 -B compare.py banking_data
~~~

The script verifies the two input hashes and rebuilds both result tables in memory. To write a separate copy, append --out new-results with a directory that does not exist yet. The code never fetches the data. The [data source](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) contains the English files.

All 10,003 training rows fit each multinomial naive Bayes classifier. No test categories determine features, queue size or rank order. See [the plan](PLAN.md) for tokenization, smoothing, rounding and tie rules. A score gap measures how far apart the best two log scores are within the first model. Differences are meaningful as an ordering for that classifier. The three models use different feature spaces.

For a pair, the first model assigns the category. Its mismatch count is the reference for both rules. Take all disagreements and the same number of smallest first-model gaps. For ties use the one-based test row number in the specified digest. In the pilot sort the anonymous IDs in ASCII order first, then number them from one. The bounds assign as many or as few mismatches as possible to the selected part of the tie. Each benchmark comparison has a single case at its cutoff.

In comparisons.csv, same_queue_ids counts requests selected by both rules. The four caught columns partition first-model mismatches. Caught means selected for review. The column extra_missed_by_disagreement is the number left out by disagreements minus the number left out by small gaps. Positive means fewer left out by small gaps. A negative value favors disagreement for this objective. The distinct row removes test rows with token sequences in training and keeps only the first remaining copy of each test sequence. Counts by reference category use the original primary queues across the whole batch. No separate budget was set for each category.

These examples do not identify a universally preferred sampling policy. The same test labels were examined previously. No independent validation set or adjudication was used. The earlier [sampling exercise](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit) asked how well a targeted sample estimated the overall mismatch rate. This comparison asks which mismatches reach either of two same-sized queues.

[BANKING77](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) · Casanueva, Temčinas, Gerz, Henderson & Vulić (2020) · [Efficient Intent Detection with Dual Sentence Encoders](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Code in this folder uses the accompanying MIT license. The dataset has its own license. The derived tables are shared with attribution under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please cite the benchmark creators as well as this analysis.
