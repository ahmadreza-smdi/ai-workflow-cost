# How to compare two AI models on your own ticket mix

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 30 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

**Test both models on the same support tickets. Score each topic separately, then weight those scores by how often the topic comes up in your queue.** Before you switch, ask what would have to change for the other model to win.

[Compare two topics offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/routing-mix-v1.0.0/Samadi-Compare-Two-Models.html) · [Try the BANKING77 calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/routing-mix-v1.0.0/Samadi-Routing-Mix.html) · [Download code, tests and tables](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/routing-mix-v1.0.0/Samadi-Routing-Mix-1.0.zip)

## When can a balanced test lead you astray?

Imagine choosing a classifier for a shop. Both models see the same 200 requests. Model B gets ten more right. Yet sending more delivery questions through the same two models can make A the better choice for routing.

| Fictional example | A correct | B correct | Expected requests |
| --- | ---: | ---: | ---: |
| Delivery | 95 of 100 | 85 of 100 | 800 |
| Returns | 70 of 100 | 90 of 100 | 200 |

On an equal mix, B leads **87.5% to 82.5%**. With the expected volumes, A leads **900 to 860** in weighted matches per 1,000. Each delivery request gives A an advantage of 0.10. Each return gives B an advantage of 0.20. Two deliveries offset one return, so the models tie when **two thirds of requests concern delivery**.

1. Choose your categories and a time window before seeing the scores. Count how often each occurs in your own work.
2. Enter counts in the first calculator. To use more than two categories, edit a copy of [example.csv](example.csv) and run `python3 mix.py example.csv` with Python 3.10 or later. Each row needs both scores on the same test cases and your expected volume. Use totals only.
3. Check a quieter or busier period. If the choice changes, test again on fresh requests. Count the cost of important errors and the time needed to fix them separately.

## How unusual was a reversal in the BANKING77 test?

I compared two simple text classifiers for support ticket routing. A counts individual words. B also counts adjacent word pairs. On 3,080 English requests across 77 categories, A matched 2,461 labels and B matched 2,446. **B trailed by 15.** None of the following comparisons changes a prediction.

| How each topic counts | A | B | Leader |
| --- | ---: | ---: | --- |
| 40 tests per topic | 79.90% | 79.42% | A |
| Weighted by training frequencies | 82.58% | 82.22% | A |
| Four weights deliberately chosen after seeing the scores | 79.59% | 79.62% | B |

Moving 64 of the 3,080 units of weight, or 2.08%, was enough to reverse the ranking in that last row. It was an unusually favorable example. I checked every way to take 32 units from each of two categories and give 32 each to two others. Only **7 of 8,119,650** choices put B ahead. All seven raised the weights for questions about why identity verification is required and what to do when verification fails.

Six margins were 0.2 weighted matches and one was 1. No ties occurred. These are counts of a particular type of change, not the odds of B winning in production. More general changes are possible. In the 77-category calculator, try the deliberately selected transfer at 60 for a tie and 64 for the largest reversal in this exercise.

[All 41 margins](directions.csv) · [Seven reversals](reversals.csv) · [Original counts](weights.csv) · [Ten scenarios](scenarios.csv) · [Counting rules](PLAN.md) · [Rebuild the comparison](METHOD.md)

Each category has only 40 tests. There are repeated questions and some training overlap. Reweighting assumes that performance within each topic stays fixed. The benchmark measures agreement with labels. It cannot establish the value of a deployment, performance in Persian or Arabic, or the quality of a generative assistant.

The first example is fictional. I used the English dataset below to fit both classifiers, aggregate results and test the sensitivity of the comparison. No request text is distributed. Prepared with AI assistance. No independent review.

---

[BANKING77](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) · [Casanueva, Temčinas, Gerz, Henderson & Vulić (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Data sources](inputs.json)

Samadi, Ahmadreza (2026). *How to compare two AI models on your own ticket mix*. Version 1.0.0. [Release](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/routing-mix-v1.0.0) · [BibTeX](citation.bib) · [RIS](citation.ris) · [CSL JSON](citation.csl.json) · [MIT](LICENSE)
