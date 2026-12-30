# Which support tickets should a person check?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 30 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

**Two review queues with 351 places each had only 179 requests in common.** On 3,080 English BANKING77 test requests, checking model disagreements left 393 of the first classifier’s mismatches outside review. Checking its smallest score gaps left 388. A difference of five hides a much larger change in which requests a person would see.

[Open the offline comparison](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/review-queues-v1.0.0/Samadi-Review-Queues.html) · [Download code and tables](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/review-queues-v1.0.0/Samadi-Review-Queues-1.0.zip) · [Reproduce the counts](METHOD.md)

## How did the queues differ?

A support team uses one classifier to choose a category. A second classifier can challenge that decision. Both models here use naive Bayes. The first counts words. The second counts words and adjacent word pairs.

- **Model disagreement.** Send a request to a person if the two categories differ. This gives 351 requests.
- **Small score gap.** Ignore the second model. Take the same number of requests with the smallest difference between the first model’s best two scores. This uses a completed batch and a ranking signal, without claiming a probability of error.

Score both queues against the same 619 cases where the first model differed from the reference.

| Where did a request go? | Requests | First model mismatches |
|---|---:|---:|
| Both queues | 179 | 128 |
| Only disagreements | 172 | 98 |
| Only small gaps | 172 | 103 |
| Neither queue | 2,557 | 290 |
| Total | 3,080 | 619 |

A reviewer would see 226 mismatches in one queue and 231 in the other. The difference is five. But switching to small gaps would lose sight of 98 mismatches and reveal 103 others. In 58 of the 77 reference categories, the number of checks changes. [Inspect every category](categories.csv).

Take two examples selected after inspecting the table. On 40 requests labeled *card not working*, disagreements sent two requests to review, missing all 17 mismatches. Small gaps sent 12 and found 11 of the 17. On 40 *pending transfer* requests, the disagreement queue included six of 16 mismatches and small gaps included two. The two rules spend the same number of checks across the full batch, with no quota for a particular issue.

## Can both disagreeing models be wrong?

Yes. With 77 possible labels, the two systems can choose different wrong categories. Among the 351 disagreements, only the first model missed in 110, only the second missed in 125 and **both missed in 116**. Another 393 requests had the same wrong prediction. A reference label may itself be debatable.

This changes the calculation in the [binary vendor scorecard](https://github.com/ahmadreza-smdi/ai-decision-check/blob/review-overlap-v1.0.0/vendors/upgrade/README.md). With one correct category per request, add the two models’ mismatch counts, subtract all disagreements, subtract the disagreements where both miss, then divide by two. Here (619 + 634 − 351 − 116) / 2 = 393. The binary shortcut would return 451, overstating the shared misses by 58.

## Would a better second model hide more mistakes?

It did not here. Keep the word model fixed. A character model missed 451 labels compared with 634 for the word-and-pair model. Shared misses fell from 393 to 243. However, the disagreement queue grew from 351 to 451. At that new budget, small gaps left 330 misses outside review, 87 more than disagreements.

| First model | Second model | Checks for each rule | Outside after disagreements | Outside after small gaps |
|---|---|---:|---:|---:|
| Words | Words and pairs | 351 | 393 | 388 |
| Words | Character triples | 451 | 243 | 330 |
| Words and pairs | Words | 351 | 393 | 403 |
| Words and pairs | Character triples | 548 | 198 | 287 |
| Character triples | Words | 451 | 243 | 204 |
| Character triples | Words and pairs | 548 | 198 | 165 |

Compare within a row. The number of checks changes across rows. The order of the two models matters because the first one supplies the score gap. [Machine-readable results and tie bounds](comparisons.csv)

## What should a buyer request?

Ask for the IDs of cases that leave the queue, their independently checked labels and the consequences of an error in each category. A shorter queue can also contain slower cases. Measure actual handling time before treating the number of checks as a cost.

[Try a six-ticket fictional pilot](METHOD.md#pilot) with a roster and a local Python checker. The checker reads labels and scores without request text.

## What was measured?

This follow-up reused a published test set and two earlier classifiers. After removing token sequences seen in training and later copies within the test set, 3,051 requests remained. The queues each held 350 and left 392 versus 387 mismatches outside review. The [plan](PLAN.md) records the primary comparison and prior knowledge. The third classifier and the partner comparison are additional analyses.

These are simulated referrals. A request reaching a person has no measured outcome here. No commercial model, staffing decision, customer harm, money or time saved was tested. The guides translate the same English experiment. Analysis and writing were AI-assisted and have no independent review.

## Cite this work

Samadi, Ahmadreza (2026). *Which support tickets should a person check?* Version 1.0. [Permanent version](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-queues-v1.0.0/examples/disagreement) · [Citation file](CITATION.cff) · [BibTeX](citation.bib). Include the model order, review budget and the fact that mismatches are against supplied labels.

[BANKING77](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) · Casanueva, Temčinas, Gerz, Henderson & Vulić (2020) · [Efficient Intent Detection with Dual Sentence Encoders](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

I tokenized and classified the original files and computed new counts. No request text is included. [Input versions and hashes](sources.json)
