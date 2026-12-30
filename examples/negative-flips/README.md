# How many correct answers can a better AI model lose?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

On 3,080 English BANKING77 support requests, I switched from a model with 2,446 correct routes to one with 2,461. That gain of 15 hid **110 previously correct answers lost and 125 mistakes fixed**. The negative flip rate was 110 / 3,080, or 3.57% of all cases.

[Try the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/negative-flips-v1.0.0/Samadi-Negative-Flips.html) · [Download code, tables and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/negative-flips-v1.0.0/Samadi-Negative-Flips-1.0.zip) · [Compare ticket volumes](https://a-samadi.com/tools/compare-ai-models/)

## Can you tell from the two scores?

Imagine your team will accept at most 100 new mistakes on these same requests. Which report would settle the decision?

| What the supplier provides | Possible correct answers lost |
| --- | ---: |
| Two correct totals | 0 to 619 |
| Correct totals for each of 77 topics | 57 to 557 |
| Overall totals and 351 changed predictions | 0 to 168 |
| Correct totals and changes for each topic | 59 to 147 |
| Results matched by request | 110 |

Only the last row settles that limit. The ranges cover possible counts on this batch. The table shows alternative reports, so the third row drops the topic breakdown.

## Two questions for the supplier

1. On the same request IDs with one answer key, how many predicted labels changed?
2. Among those changes, how many moved from one wrong label to another?

Here **351** labels changed and **116** stayed wrong. That leaves 235 changes in correctness. Fixes outnumbered losses by 15. Subtract 15 from 235 and divide by two to get 110 losses. Ask for the specific cases to check severity. This shortcut requires one correct label per case.

## When does the gain stop paying?

If a fix is worth 100 points and a loss costs 125, the 125 fixes earn 12,500 and the 110 losses cost 13,750. The net is −1,250 points. At equal values the net is positive. Enter your own assumptions in the downloaded HTML file or use the Python command in the method.

This exploratory model regression test reverses the direction of an earlier comparison of two simple classifiers. The loss limit and prices are fictional. No business outcomes were measured. Prepared with AI assistance, without independent review.

[Method](METHOD.md) · [Topic counts](topics.csv) · [Results](limits.csv) · [Release](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/negative-flips-v1.0.0)

Sources · [BANKING77 · Casanueva et al. (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [Yan et al. (2021)](https://openaccess.thecvf.com/content/CVPR2021/papers/Yan_Positive-Congruent_Training_Towards_Regression-Free_Model_Updates_CVPR_2021_paper.pdf) · [Samadi · 2026](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/misroutes-v1.0.0/examples/misroutes)

Cite · [RIS](citation.ris) · [BibTeX](citation.bib) · [CSL JSON](citation.csl.json) · [CFF](CITATION.cff)
