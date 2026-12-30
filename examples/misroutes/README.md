# When can a more accurate ticket classifier cost more to fix?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

Ask which team spends time correcting the error. In my BANKING77 support ticket routing test, model A missed 619 labels and B missed 634. If an automatic top-up specialist has to fix tickets sent there by mistake at five times the usual cost, B costs one unit less to correct.

[Try the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/misroutes-v1.0.0/Samadi-Routing-Errors.html) · [Download code, tables and tests (ZIP)](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/misroutes-v1.0.0/Samadi-Routing-Errors-1.0.zip) · [Read the method](METHOD.md)

## Why does the cheaper model change?

Select automatic top-up. Charge one unit for an ordinary mistake and five for each mistake in the selected group. Count the extra four units once. These are two alternative ways to assign the cost.

| Which errors cost five units? | Errors A / B | Cost A / B | Cheaper |
| --- | ---: | ---: | --- |
| Tickets about automatic top-up sent elsewhere | 6 / 6 | 643 / 658 | A |
| Other tickets sent to automatic top-up | 8 / 4 | 651 / 650 | B |

The first rule asks what the ticket was about. The second asks where the ticket went. Under that second rule, A costs 619 + 4 × 8 = 651. B costs 634 + 4 × 4 = 650. They tie at 4.75 times the usual cost. Below that price A costs less. Above it B costs less.

## Does that happen for other queues?

I applied the higher charge to one topic at a time. At 5×, the two rules favored opposite models for 10 of 77 topics. At 2× there were no strict reversals and one tie. Removing all eight repeated rows left the 5× count at 10 of 77. These 77 comparisons share the same requests.

Choose **Use my counts** to enter totals for two classifiers on the same tickets. Check one topic. Count tickets that belonged there but went elsewhere, then tickets that went there by mistake. If both teams do work on the same error, measure the two tasks before estimating a combined cost.

[Counts for every topic](topics.csv) · [All 616 comparisons](comparisons.csv) · [Summary](summary.csv) · [What if ticket volumes change?](https://a-samadi.com/tools/compare-ai-models/)

These are English test labels and assumed costs. The two classifiers use words, with adjacent word pairs added in B. No model fees, operating costs or customer outcomes were measured. This exploratory comparison used AI assistance and has no independent review.

[BANKING77 · Casanueva et al. (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Cite this version](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/misroutes-v1.0.0) · [RIS](citation.ris)
