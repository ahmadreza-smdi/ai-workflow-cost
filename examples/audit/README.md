# Can you measure AI errors by reviewing the hardest cases?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 21 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

A support manager has time to check one request in ten. The team sends the model’s closest calls to review and finds a mismatch in **206 of 308 requests (66.9%)**. Should the manager tell the business that two thirds of requests were routed incorrectly?

**No.** In this test, checking all 3,080 requests revealed **619 mismatches (20.1%)**. The team concentrated disagreements in the review queue. It still left **413** outside that queue.

[Download the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/review-audit-v1.0.0/Samadi-Review-Audit.html) · [Get the complete kit](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/review-audit-v1.0.0/Samadi-Review-Audit.zip) · [Reproduce the study](METHOD.md)

## Two jobs for the same 308 checks

One job is to find cases worth correcting. The other is to estimate how often the system disagrees with a reference across the entire batch. Here is what each review plan buys.

| How to choose 308 requests | Mismatches found | Share of reviews with a mismatch | Estimated rate across all requests, 2.5th to 97.5th percentile |
|---|---:|---:|---:|
| 308 smallest gaps between the top two scores | 206 | 66.9% | Unknown from these checks alone |
| 246 smallest gaps and 62 random checks from the rest | 169.1 on average | 54.9% on average | 12.6% to 28.9% |
| 308 at random from the full batch | 61.9 on average | 20.1% on average | 15.9% to 24.4% |

The random rows average over every possible sample under each plan. The last column shows how the estimates vary when the **same fixed batch** is sampled again. The full-batch rate stays at 20.1%. These ranges rely on knowing all the labels. A team looking at one sample cannot read its own uncertainty from this table.

In this example, moving 62 checks out of the priority queue costs about **37 fewer discoveries** on average. In return, every case outside the queue has a chance to be checked. The estimate is still noisy. If a business decision turns on a difference of two percentage points, this split gives little reassurance.

## What to put in the weekly report

Give the two numbers separate lines. For a worked example, assume the 62 extra checks were drawn uniformly at random without replacement from the 2,834 remaining requests.

- **Review workload.** The team found 159 mismatches in 246 priority cases and 8 in the other 62. That makes 167 in 308 checks, or **54.2%**.
- **Batch estimate.** Keep the 159 known mismatches. Apply the rate of 8 in 62 only to the 2,834 remaining cases. The estimate is **17.0%** across all 3,080.

The calculation is `(159 + 2834 × 8 / 62) / 3080`. One extra mismatch in that small random sample moves the estimate by about **1.48 percentage points**. The example uses a fixed subset for illustration. The [full table](distributions.csv) gives every possible count for the random draws.

Before sampling, freeze the batch, priority rule and definition of a mismatch. Review the whole priority group. Randomly select the additional cases from **everyone else**, including easy cases. Finish every selected check. If reviewers chose the extra cases themselves or skipped difficult ones, report what they found and leave the population estimate open. Keep any required safety reviews in place.

## What this test measures

A simple word-count classifier predicted one of 77 intents for each English request in [BANKING77](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data). A mismatch means the prediction differed from the published category. [Ying and Thomas](https://aclanthology.org/2022.insights-1.19/) documented potential problems with these labels. A mismatch alone cannot establish customer harm or a human routing mistake. Equal review counts can also require different amounts of staff time.

The [original data and paper](https://aclanthology.org/2020.nlp4convai-1.5/) are by Iñigo Casanueva, Tadas Temčinas, Daniela Gerz, Matthew Henderson and Ivan Vulić (2020). This secondary analysis tokenized the texts and produced aggregate comparisons under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The kit contains no request text. The new code and guide use the MIT license. Prepared with AI assistance, without independent review or endorsement.

## Cite this study

Samadi, Ahmadreza (2026). [Can you measure AI errors by reviewing the hardest cases?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit) Review audit, version 1.0.0, GitHub.

[BibTeX](citation.bib) · [RIS](citation.ris) · [CSL JSON](citation.csl.json) · [Study design](design.json) · [All 309 plans](plans.csv) · [Results](results.json)
