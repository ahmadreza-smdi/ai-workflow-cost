# How to reproduce the review comparison

[Study](README.md) · [Plan before classification](design.json) · [Illustration rule](illustration.json) · [Input versions](sources.json) · [Aggregate results](results.json)

## Use your own counts

Open `index.html` locally and select **My counts**. You can also run the following in this folder with Python 3.10 or later. No package install, API or network is needed for either calculator.

```sh
python3 -B audit.py 3080 308 206 0 0
python3 -B audit.py 3080 246 159 62 8 --random
python3 -B -m unittest -v test_audit
```

Enter five counts in order. Decide on the rule for flagging a case before you look at the results. Count a case at most once.

| Symbol | Meaning | Example |
|---|---|---:|
| N | Number of cases in one fixed batch | 3,080 |
| k | Entire priority group, all checked | 246 |
| t | Flags in that group | 159 |
| s | Additional cases checked outside that group | 62 |
| x | Flags among those additional cases | 8 |

Use `--random` only if the priority group was fixed first, the other cases were selected by simple random sampling from the entire remainder without replacement, and all selected cases were checked. If the team has to review some cases for safety, keep those checks. Count them in the fixed group if they are all reviewed. A changing priority rule or missing reviews can invalidate the estimate. The calculator cannot verify how you sampled.

Python reports fractions. The HTML file shows percentages. Both return the observed rate among checks and the extremes possible across the batch. A complete review returns the actual rate. With no random sample from an unchecked remainder, the tool leaves the point estimate blank or marks it unknown.

## Rebuild the study from the published files

Use the [original banking_data folder](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) or the three exact download URLs in [the input manifest](sources.json). Save `train.csv`, `test.csv` and `categories.json` as unmodified bytes in a folder named `banking_data`. The script checks the SHA-256 digest of each. Choose a new output directory.

```sh
python3 -B reproduce.py banking_data rebuilt
python3 -B -c "from pathlib import Path as P; print([p.name for p in P('rebuilt').iterdir() if p.read_bytes() != P(p.name).read_bytes()])"
```

An empty list means the three rebuilt files match this edition. The package includes only aggregate results. No example requests, individual predictions or row identifiers are required to run the calculator or its tests.

## How cases earned priority

1. Use the published split unchanged. Train on 10,003 English requests. Score 3,080 test requests, 40 per intent. Lowercase the text and retain runs matching `[a-z0-9]+`. Count repeated words.
2. Fit multinomial naive Bayes with equal class priors and add-one smoothing over 2,341 distinct training words. For each of 77 labels, sum the natural logs of `(word count in label + 1) / (all word occurrences in label + vocabulary size)`. Ignore words absent from training.
3. Round scores to ten decimal places and break ties alphabetically. The top score predicts the label. Rank requests by increasing gap between the top two scores, rounded to ten decimals. Resolve equal gaps by the SHA-256 digest of ASCII `audit:` followed by the one-based test row number in decimal without padding. A small gap is a ranking rule, with no calibrated probability attached.
4. Count disagreement with the published label. Keep duplicates. Twenty-five test rows shared a normalized token sequence with training, none with a conflicting training label. The test set had four repeat rows beyond first occurrences. One token sequence within each split had multiple labels. No test row lacked known tokens or had a top-score tie.
5. For each k from 0 to 308, check the first k cases and allocate s = 308 − k reviews to the remainder. The two endpoints and the 246 / 62 split were specified before the first run. The [local plan](design.json) records the design. The first-person note there describes the AI assistant’s prior context. The plan was recorded locally without external preregistration. The extra splits show sensitivity. No optimal split is claimed.

## What is being estimated?

Write R = N − k. We observe t + x flags in k + s reviews. The checked rate is `(t + x) / (k + s)`. With no sampling assumptions the overall rate can be as low as `(t + x) / N` or as high as `(t + x + R − s) / N`. In the priority-only plan this gives **6.69% to 96.69%**. That is all the counts alone guarantee.

If s is positive and the sampling conditions hold, estimate the batch rate by `(t + R × x / s) / N`. Each remaining case has inclusion probability s / R. If M of those R cases have a mismatch, the expected x is s × M / R. Substitution gives `(t + M) / N`, the fixed batch rate. The estimator can be unbiased over repeated draws and still imprecise on a single draw.

Here the benchmark gives us M. Put p = M / R. For R greater than one the sampling variance of the estimated fraction is

```text
(R / N)² × p × (1 − p) × (R − s) / (s × (R − 1)).
```

A census has zero sampling variance. For this batch the standard deviation is 2.17 percentage points under simple random sampling and 4.26 points with 62 random checks. The calculator does not present these as uncertainty estimates for the user's own counts.

The probability of x flags is `choose(M, x) × choose(R − M, s − x) / choose(R, s)`. We sum exact integer weights in ascending order to find the first counts at which cumulative probability reaches 1/40 and 39/40. Discreteness can increase the enclosed mass above 95%.

- [plans.csv](plans.csv) lists every split. Rates and standard deviations are fractions. Empty estimate fields mean that some cases have zero chance of selection. Expected missed counts use the known 619 disagreements.
- [distributions.csv](distributions.csv) gives every possible count for the three featured plans. The last two columns are exact integers. Read them as text if your spreadsheet rounds large numbers. The decimal probability column is approximate.
- [results.json](results.json) also includes fixed illustrations. For those only, sort the remaining rows by a second digest using `draw:` and take the first s. Apply the formula as if these were random draws. The exact distribution above does not depend on these examples.

## Credit and limits

[Efficient Intent Detection with Dual Sentence Encoders](https://aclanthology.org/2020.nlp4convai-1.5/) by Iñigo Casanueva, Tadas Temčinas, Daniela Gerz, Matthew Henderson and Ivan Vulić (2020) describes the source dataset. Credit the [PolyAI dataset](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) when reusing the aggregate tables. The [original license](https://github.com/PolyAI-LDN/task-specific-datasets/blob/57ec275d8078af65b7731c2a98be812d844a6d6b/LICENSE) and [CC BY 4.0 terms](https://creativecommons.org/licenses/by/4.0/) apply to the dataset and derived results. Changes include tokenization, classification, ranking and aggregation. The original software and guide in this kit use the repository's MIT license.

See [Ying and Thomas (2022)](https://aclanthology.org/2022.insights-1.19/) for potential label errors and [Kossen and colleagues (2021)](https://proceedings.mlr.press/v139/kossen21a.html) for the broader problem of selecting cases during model evaluation. This example uses standard classification and stratified sampling. The comparison and calculator were prepared with AI assistance. They do not measure costs per minute, human reviewer accuracy, deployment performance or customer harm. No organization or independent reviewer has endorsed these results.
