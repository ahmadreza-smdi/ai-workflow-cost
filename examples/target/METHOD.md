# How to reproduce the support trial

[Findings](README.md) · [Analysis plan](PLAN.md) · [Input versions and hashes](sources.json)

## Check a supplier’s files

Open `index.html` in a browser. The example uses calibration group 1, saved as fold 0 in the CSV files. Change the group, the target or the set of test requests. The last panel checks totals independently of those settings. To check a 90% requirement, compare 100 times the correct count with 90 times the answered count. Rounding is for display only. Zero answers means there is no accuracy to report.

For a file comparison, use Python 3.10 or later in the extracted folder. The code only uses the standard library. Run the included fictional example.

```sh
python3 buyer.py roster.csv trial-A.csv trial-B.csv --target 90
```

Each file has five matches, one miss and two handoffs among eight IDs. Four IDs are routed by only one system. The order differs in the second file. Both have four correct decisions on the four cases they both route. Both miss the 90% requirement on their own decisions. The checker returns counts, ratios from 0 to 1, and the target as an integer percentage. If a system routes nothing, its accuracy, minimum and pass status are null.

Use an independent, complete UTF-8 roster with just the header `case_id`. Each results file must have the header `case_id,outcome`. Give every test case a unique anonymous ID starting with an uppercase ASCII letter, then letters in uppercase, digits, underscores or hyphens, at most 40 characters in all. Keep the same IDs in both results. Remove names and request text upstream. Use `match` for a decision matching a separately checked reference, `miss` for a mismatch, and `defer` for a recorded handoff. Never turn a missing decision into a handoff by default. Keep timeouts and ungraded cases separate and reconcile them before using this three-outcome format.

The checker rejects missing, additional and repeated IDs. It cannot verify reference quality or whether the roster itself is complete. It computes no hypothetical result on deferred requests. That requires an additional prediction for each handoff, which the benchmark supplies internally. Review each category and any cases carrying greater consequences separately.

## Check both requirements

The 815-handoff example is a follow-up calculation on the saved results. The original plan and the trained models are unchanged. No team reported this limit. It falls between the two first-split handoff counts. Use an operational limit known in advance for your own trial.

For each batch count all assigned requests, all automatic decisions and the automatic decisions matching a checked reference. Let these counts be N, A and M. Compare the integers directly. At 90% accuracy and a maximum of 815 handoffs the two conditions are **100 × M ≥ 90 × A** and **N − A ≤ 815**. With no automatic decisions, automatic accuracy and the combined verdict are undefined.

Run these commands from the extracted folder with Python 3.10 or later. The first reproduces [the ten rows](handoff-limits.csv). The next two change only the handoff limit. The final command runs the eight-case fictional example. Each system routes six requests, gets five right and defers two, so each meets the illustrative 80% target and two-handoff limit.

~~~sh
python3 capacity.py
python3 capacity.py --limit 817
python3 capacity.py --limit 818
python3 capacity.py --trial roster.csv trial-A.csv trial-B.csv --target 80 --limit 2
~~~

For the saved results, choose 80, 85, 90, 95 or 98 with `--target`. Each setting uses the corresponding previously calibrated cutoff. Add `--unseen` to exclude 25 requests whose normalized text appeared in training. In the calculator, the lower panel checks a separate set of totals. The trial command accepts an integer percentage from 1 through 100. It checks recorded decisions as supplied. Neither the command nor the browser determines whether the reference labels are right.

These counts describe one batch. They say nothing about queues at a particular hour, review duration, human accuracy, mandatory escalation rules or what will happen on a new set of requests.

## Reproduce the benchmark

Supply the two exact local CSV files described in [sources.json](sources.json) in a directory called `banking`. Keep the output directory new. No program fetches data. These commands exercise the tests and compare every generated table to the accompanying results.

```sh
python3 -m unittest -v test_study
python3 study.py banking replay
python3 -c "from pathlib import Path as P; assert all((P('replay')/p.name).read_bytes()==p.read_bytes() for p in P('results').glob('*.csv'))"
```

The implementation groups identical sequences of lowercase ASCII word and digit tokens before assigning training folds. SHA-256 of the space-joined tokens, interpreted as a big-endian unsigned integer modulo five, gives a stable group. For the main comparison 8,051 examples fit the model and 1,952 set its cutoff. The validation labels have no role in fitting model weights. Training on fewer rows changes the model, so comparisons to prior full-training counts would mix two effects.

A multinomial naïve Bayes classifier counts words, with adjacent word pairs as separate additional features in the second model. It uses equal priors, unit smoothing and the training vocabulary. Unknown features contribute nothing. Scores are sums of natural logs rounded to ten decimals, with alphabetic ties. The gap between the two best scores is rounded to ten decimals. The scores are specific to each model. They do not measure a probability of success.

On the calibration rows, order all predictions by decreasing gap and evaluate every complete group of equal gaps. Pick the most cases meeting the target exactly or exceeding it. Do not stop at the first failing prefix. If no group qualifies, defer all. Otherwise accept every test prediction whose gap equals or exceeds the lowest accepted calibration gap. Keep the fitted classifiers fixed. The target 0 in the files directs the model to route everything. The test labels are used for scoring after threshold selection. A blank met field means no target or no routed cases. Excluding the 25 normalized test sequences seen in the training file leaves 3,055 test rows with the same cutoffs.

## Read the columns

- **policies.csv** contains five folds, two evaluation sets, two models and six settings. `matches` and `errors` divide the routed cases. `deferred_matches` and `deferred_errors` count what the model would have done on the withheld requests. `matches_needed` is the minimum reviewer matches among those handoffs to strictly beat automatic routing of every case. It is blank when improvement is impossible. `max_gain_per_100` is 100 times deferred errors divided by handoffs. It assumes every reviewed decision matches the reference and is undefined without handoffs.
- **intersection.csv** groups each setting into cases both models route, only one routes or neither routes. Each group has four disjoint outcomes using the underlying predictions, even on requests that would be deferred. For the shared automatic cases, add `both_match` to each system’s exclusive matches. On the other groups distinguish which model actually assigned a category.
- **categories.csv** breaks the main 90% setting down by published test label. The overall target was set across all categories, never tuned for a single category. Every label has 40 examples. A small routed subset makes category rates unstable.

The category example, the rounding illustration and the additional 90% to 95% comparison were selected after examining the tables. The different thresholds for the same fitted model are nested in that example. The main 90% comparison was chosen in advance of this calculation, on previously used data. It is neither an externally registered experiment nor an evaluation of current commercial products.
