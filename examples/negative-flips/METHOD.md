# How to count negative flips when you have only a scorecard

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [Study](README.md) · [Initial plan](DESIGN.md) · [Calculator code](flips.py)

A negative flip is a correct prediction that becomes incorrect after an update. [Yan et al. (CVPR 2021)](https://openaccess.thecvf.com/content/CVPR2021/papers/Yan_Positive-Congruent_Training_Towards_Regression-Free_Model_Updates_CVPR_2021_paper.pdf) discuss negative flips and their rate. Here I ask what a buyer could infer from progressively more information in a model comparison. This is an exploratory calculation on previously examined data. I make no priority claim.

## Ask for two numbers beyond the correct totals

Use one answer key and the same N distinct case IDs. Each case must have exactly one correct label and one predicted label per model. Compare label IDs, after checking the vocabulary is the same. A wording change alone means nothing. Count abstentions only if they were defined in advance as labels with an unambiguous score. Multiple acceptable answers, different test sets, partial credit or a change to the rubric invalidate this calculation.

Let A and B be **counts** correct before and after the update. These variables are separate from the classifier names below. Set G = B − A. Let D be the number of cases with different predictions and W the number of those changes where both predictions were wrong. Identical wrong predictions never enter W.

| Outcome | Cases | Change in score |
| --- | ---: | ---: |
| Correct twice | A − L | 0 |
| Correct to wrong | L | −L |
| Wrong to correct | L + G | L + G |
| Wrong twice, different predictions | W | 0 |
| Wrong twice, same prediction | N − B − L − W | 0 |

Subtract W from D to get the cases where correctness changed. Subtract G and divide by two to recover L. This extra two-count shortcut is a follow-up to the [plan](DESIGN.md). A supplier who can send the matched loss count directly can skip the shortcut. Neither approach discloses which cases regressed or their severity.

## How wide is the range if the supplier withholds a count?

With only the two scores, the possible losses run from max(0, −G) to min(A, N − B). When D is available, also require

    L ≥ D + A − N
    L ≤ floor((D − G) / 2)

The first inequality leaves room for unchanged correct predictions among the N − D unchanged labels. The second keeps W = D − G − 2L nonnegative. Every integer between these limits is feasible if at least three labels can be predicted on every case. To see why, put that L into the table. All five counts are nonnegative and sum to N. Assign a correct label, one wrong alternative and a second wrong alternative to construct the five outcomes. If D is missing, choose W = 0 for this construction. With exactly two possible labels, W must be zero. If D is known, reject a fractional L. Other requirements such as quotas by predicted label could narrow these bounds. No independence assumption is needed.

For disjoint topics, compute each topic's limits and sum the lower and upper endpoints separately. This allows different predictions across cases. No assumption that the trained models can realize every arrangement is implied. The intervals describe what is consistent with the supplied counts, without probabilities or confidence levels.

## What changes a decision?

In the sample G = 15. Each fix is worth 100 illustrative points and each loss costs 125. The value in points is 100 × (L + 15) − 125 × L = 1,500 − 25L. At 60 losses it reaches zero. Even the topic limits of 59 to 147 permit a gain of 25 or a deficit of 2,175. The matched value is −1,250. At 100 points for both, every feasible table instead gives +1,500. The example uses 100 points per unit from the plan.

The separate loss allowance is inclusive. A maximum of 100 lost correct answers is a fictional policy, not a recommended threshold. A single high-impact failure could warrant review. Pricing only the transitions ignores common mistakes, changed destinations of wrong answers, retraining and operating costs.

## Reproduce the study

I evaluated the two English support classifiers from the [previous routing study](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/misroutes-v1.0.0/examples/misroutes) on the same public BANKING77 test file. The starting classifier is the prior **model B** (single tokens plus adjacent token pairs). The alternative is the prior **model A** (single tokens). I chose this direction after seeing the totals, to illustrate a higher score. Neither is a commercial chatbot. These are the same requests used in earlier analyses, not fresh evidence from new customers.

The [pinned sources](paired/sources.json) include both data URLs and SHA-256 values. Place unmodified train.csv and test.csv together in a folder outside the kit. Python 3.10 or later needs no extra packages. The study reads local files only.

    python3 -m unittest -v test_flips
    python3 study.py /path/to/banking_data
    python3 study.py /path/to/banking_data --out new_tables
    python3 flips.py counts 3080 2446 2461 --changed 351 --changed-wrong 116
    python3 flips.py match before.csv after.csv

Use `--binary` for exactly two possible labels. Use `--allowance`, `--fix` and `--loss` for whole counts or points. The fictional CSV pair deliberately changes row order. Match by ID, never by position. The example has one loss, two fixes and one wrong answer changing to another wrong answer. Each file needs the exact header `id,truth,prediction`. Use anonymous IDs made of ASCII letters, digits, dot, underscore or hyphen. The checker rejects repeated or unmatched IDs and different reference labels. It cannot verify that an ID still denotes the same task.

[study.py](study.py) reuses the [earlier classifier](paired/reproduce.py) with uniform priors, add-one smoothing and deterministic tie handling. The 10,003 training rows stay fixed. Group by reference label. The sensitivity check drops **all** test rows whose lowercased sequence of ASCII words and numbers repeats within the test file. It leaves 3,072 rows. The number of fixes and losses stays unchanged. Test entries may have ambiguous reference labels and the sample does not reflect any particular business mix.

[limits.csv](limits.csv) records five information sets for each sample. [topics.csv](topics.csv) shows 77 reference topics twice, including each actual count. The two samples overlap. For the rate, divide losses by the number of cases, not by changed predictions. Rates in the reader are rounded to two decimal places. Only raw counts determine the verdict.

## Credit and reuse

Cite Ahmadreza Samadi for this example and calculator, and [Casanueva, Temčinas, Gerz, Henderson and Vulić (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) for BANKING77. [Dataset source](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The derived counts reflect tokenization, classification and grouping. Original query text is excluded. The code is under [MIT](LICENSE). Prepared with AI assistance. No independent review.
