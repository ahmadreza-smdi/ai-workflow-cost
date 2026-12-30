# Which AI model wins when the mix changes?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · Model switch audit, mix analysis · Version 1.0 · 22 December 2026

[Download the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/routing-mix-v1.0.0/Samadi-Routing-Mix.html) · [All four-category moves](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

Ask a supplier to score both systems on the same requests and show how often each kind occurs in your queue. **Which errors get more weight when the mix changes?** Here, moving 10.10% of the weight leaves the old model ahead. Moving just 2.08% in a deliberately chosen direction puts the new one ahead by a single weighted match.

| How each category counts | Old | New | New minus old, percentage points |
| --- | ---: | ---: | ---: |
| 40 per category | 79.90% | 79.42% | −0.487 |
| In proportion to the training counts | 82.58% | 82.22% | −0.361 |
| Four categories changed after seeing the scores | 79.59% | 79.62% | +0.032 |

The calculator works offline. Start at equal weights. Move the slider to 60 for a tie and 64 to see the reversal. The slider always starts from the original mix. Open the full list to type your own counts for the 77 benchmark categories. The presets keep a copy of your last edit in memory until you close or reload the page. Only follow source links if you want to go online.

## A worked example

The old classifier counts words. The new classifier also counts pairs of adjacent words. Each model predicts one of 77 categories for each of 3,080 English BANKING77 requests. The scores count agreement with the published label. The new classifier fixed 110 errors and lost 125 correct answers. Both agreed on the same wrong label 393 times. The original counts are 2,461 and 2,446 correct. All comparisons below keep the predictions fixed.

1. In each of `compromised_card` and `transfer_timing` the new model loses 5 correct matches out of 40. Reduce each weight from 40 to 8.
2. In each of `unable_to_verify_identity` and `why_verify_identity` it gains 5 out of 40. Increase each weight from 40 to 72. The remaining 73 weights stay at 40.
3. Each unit transferred changes the margin by 5/40 + 5/40 = 1/4. At 64 units the margin becomes −15 + 64/4 = +1. These are weights. No requests were relabeled.

No two categories have a larger spread in the difference between models. Any transfer of `k` units can improve the margin by at most `k/4`. The same four categories can achieve this up to 80 units. So 60 units is the smallest transfer that can tie, and 61 is the smallest whole-unit transfer that can reverse the order. These are best cases for the new model.

Constrain every weight to 36–44 with a fixed total of 3,080. Even the most favorable mix for the new model leaves it 2.1 weighted matches behind. Widen the range to 35–45 and the best margin becomes +1.125. To maximize the margin, give each category its lower bound and allocate the remaining weight to the largest differences first, respecting each upper bound. Moving any available unit from a smaller to a larger difference can only help. Reverse the order to minimize. This argument also covers fractional allocations.

## Check your own numbers

The [input table](weights.csv) has one row per category. Use a separate copy for your test. Keep matching reference labels and the same judged requests for both models. Use unique names, positive test counts, correct counts from zero to the test count and at least one positive target weight. Enter integers. Leave private records out. For a new category without test examples, collect evidence before scoring it.

With Python 3.10 or later, run these commands in the extracted folder. The scripts use the standard library. The radius bounds always use the original test counts as centers and hold their sum fixed. The weighted score uses the final column.

```sh
python3 mix.py weights.csv --radius 4
python3 mix.py weights.csv --radius 5
python3 build.py rebuilt
python3 -m unittest -v test_mix.py
```

Each weighted score is the sum of `weight × correct / tested`. Divide by total weight for accuracy. Share moved is half the sum of absolute differences between normalized category shares. The training mix uses **10,003 training category counts as weights** with test accuracies only. The [ten scenarios](scenarios.csv) give the weights. The [results](results.json) retain exact score fractions. Differences use unrounded scores.

For a full rebuild, supply unchanged `train.csv` and `test.csv` from the [fixed source](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) in a local directory. Run `python3 verify.py /path/to/banking_data`. It checks [file fingerprints](inputs.json), fits both classifiers from the [earlier comparison](paired/design.json), checks the entire category table and recomputes all scenarios. Raw requests are excluded.

## Limits and credit

This is a post hoc sensitivity exercise. The stress mix deliberately favors the challenger. It assumes each category retains its measured accuracy as frequencies change. Forty examples per category leave uncertainty, and labels can be disputed. The test includes repeated texts and 25 test rows with token sequences seen in training. These results cannot predict workload, error severity, business value or customer outcomes. Validate on a separate representative sample before changing a system.

- **Original work.** Iñigo Casanueva, Tadas Temčinas, Daniela Gerz, Matthew Henderson and Ivan Vulić (2020). [Efficient Intent Detection with Dual Sentence Encoders](https://aclanthology.org/2020.nlp4convai-1.5/). BANKING77 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The English texts were tokenized, classified and aggregated. This analysis reweights the resulting counts.
- **Earlier word model.** [Review sampling study](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit). The model comparison adds word pairs. The authors of the dataset did not evaluate these two models here.
- **Cite this analysis.** [Current version and citation formats](README.md). Code and documentation under [MIT](LICENSE). Prepared with AI assistance, without independent review.

## Count every two-down, two-up move

The 22 December study above identified a favorable move. On 30 December I enumerated all moves of exactly the same shape. Read the [counting rules](PLAN.md) before interpreting the result. The ordered pair of groups matters. Order inside either group does not. Choose two of 77 categories and two of the remaining 75. That is 2,926 × 2,775 = 8,119,650 allocations, each with weights 8, 8, 72, 72 on the chosen categories and 40 elsewhere.

From this directory, using Python 3.10 or later and new output directories, run

```sh
python3 moves.py new-counts
python3 -m unittest -v test_mix test_moves
python3 mix.py example.csv
```

The [enumerator](moves.py) uses the **test** counts, ignoring the target_weight column in weights.csv. [All margins](directions.csv) group allocations by D, the sum of the two gains in label matches for the categories raised minus the analogous sum for those lowered. The margin in weighted matches is −15 + 0.8D. There are six directions with D = 19 and one with D = 20. The [seven rows](reversals.csv) give their names. The [second calculation](test_moves.py) groups categories by score difference and counts all selections within groups using combinations. The tests compare the entire distribution and recompute each reversal using the original weights.

A in the guides corresponds to old in the files. B corresponds to new. The two-topic example is fictional. Its equal-share view gives each type 50% regardless of test size. The command-line observed result instead weights each type by its test size. Those answers coincide for example.csv because both test sizes are 100. The weighted view in both tools uses the target volumes. Fractions of a match are weighted scores, never individual tickets.

The 77-category reader contains the original worked example. It does not enumerate alternative directions. Both HTML files run locally without installing packages. Neither needs ticket text. The guide and credit links open online.
