# Did the AI retry really save money?

**A $16 loss looked like a $104 saving when I paired two sets of AI scores by row.** The number of passes in each file stayed the same. In the first two archived GPT-4.1 telecom trials, none of the 114 tasks occupied the same position in both lists.

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 30 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

[Offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-pairs-v1.0.0/Samadi-Retry-Pairs.html) · [All files](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-pairs-v1.0.0/Samadi-Retry-Pairs-1.0.zip) · [96 comparisons](comparisons.csv) · [Method and code](METHOD.md)

## Why the bill changed

I used two existing runs of the same simulated tasks as a hypothetical first attempt and retry. The first file had 42 passes, the second 37. The buyer needs a different number. **How many of the 72 failures in the first file passed the next time?**

With an illustrative $1 per retry and $8 per human handoff, sending the 72 failures straight to people costs $576. Retry every failure once. Pay a person to finish the rest.

| How I paired the trials | Recovered | Left for people | Total | Compared with $576 |
| --- | ---: | ---: | ---: | ---: |
| Exact task ID | 7 | 65 | $592 | $16 extra |
| Row position, deliberately wrong | 22 | 50 | $472 | $104 saved |

Matching by position assigns 40 tasks the wrong second score. Fifteen extra apparent recoveries each remove an $8 handoff from the estimate. That accounts for the entire $120 gap. In the retail example the first two trials shared just three positions. Matching the IDs gives 10 recoveries versus 21 by row.

## Check two exports

Open the calculator locally, choose **My anonymous data** and replace both examples. Use a temporary code for each task and carry that same code into both files. Preserve leading zeros. Compare the roster with the original plan. A supplier who renumbers both exports from 1 can defeat a simple ID check.

Try [first.csv](first.csv) and [second.csv](second.csv). These are the same four fictional outcomes in a new order. At the example prices, pairing by row turns zero recoveries into two. With your own data, a mismatch or duplicate stops the calculation.

## Can this go the other way?

Yes. Across 96 ordered comparisons, the row method overstated savings in 90, understated them in 4 and tied the correct figure in 2. In 11 it turned an extra cost into a saving. In one more it turned a tie into a saving. In the Claude 3.7 Sonnet telecom example, trials 3 and 4, matching by ID gives $72 saved and matching by row gives $48.

The 96 comparisons reuse the same 228 simulated tasks across four configurations and 12 choices of run order per domain. They are dependent. This test deliberately introduces an analyst error and cannot tell us how often it happens in practice. The archived trials were separate runs. *Retry* describes a hypothetical decision with fixed costs and no extra review fee. No live customers, vendor error or observed spending.

## Credit

Exploratory analysis by Ahmadreza Samadi with AI assistance, no independent review. This analysis uses [τ²-bench by Victor Barres and colleagues](https://arxiv.org/abs/2506.07982). The original benchmark did not report the erroneous bills. Cite both the [new comparison](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-pairs-v1.0.0) and the benchmark. [RIS](citation.ris) · [BibTeX](citation.bib) · [Metadata](CITATION.cff) · [What if two handoffs have different costs?](https://a-samadi.com/studies/ai-retry-cost/)
