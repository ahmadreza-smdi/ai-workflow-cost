# Can human review reverse an AI evaluation?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 29 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

**Yes. With the same 25 simulated reviewer mistakes on the same 1,038 requests, system B can finish 24 correct decisions ahead or one behind.** A pooled reviewer score hides which system needed help on each case.

[Download the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/handoff-audit-v1.0.0/Samadi-Handoff-Audit.html) · [Study, data and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/handoff-audit-v1.0.0/Samadi-Handoff-Audit-1.0.zip) · [Check your own trial](METHOD.md) · [All 60 comparisons](comparisons.csv)

## Which AI handoffs decide the result?

A and B classify the same 3,080 English BANKING77 support requests. A uses individual words. B also uses adjacent word pairs. Each system either picks a category or hands the request to a person. We score an exact reference-label match as one point and count one final decision per request.

| Who asks for help? | Requests | If a shared reviewer makes one mistake |
|---|---:|---|
| A only | 220 | A loses one point |
| Both | 593 | Both lose one point |
| B only | 225 | B loses one point |
| Neither | 2,042 | The models already made both decisions |

A sends 813 cases to people. B sends 818. The queues differ by just five in length, but **445 cases switch between a person and a model**. Those are the cases to check when comparing the two scores. Review the shared cases too if you need an absolute quality score.

## Move the mistakes without changing the reviewer score

Suppose a reviewer sees each distinct handoff exactly once, without the model output. Use that same review for both systems on a shared request. With perfect reviews A would finish with 2,040 + 813 = 2,853 matches and B with 2,059 + 818 = 2,877.

| Where all 25 mistakes land | A matches | B matches | Result |
|---|---:|---:|---|
| Only B asked for help | 2,853 | 2,852 | A by 1 |
| Both asked for help | 2,828 | 2,852 | B by 24 |
| Only A asked for help | 2,828 | 2,877 | B by 49 |

Every row gives the reviewer 1,013 matches out of 1,038. These are deliberately constructed alternatives. We do not know which requests real reviewers would miss. With up to 23 mistakes B must still lead in this comparison. With 24 it can tie. With 25 the lead can reverse.

## Would both systems qualify?

**Check the buying rule first.** If the contract requires at least 90% accuracy on automatic decisions, A fails this first example. Its 2,040 matches in 2,267 decisions round to 90.0%, one match short. B passes with 2,059 in 2,262. A higher combined score cannot waive a separate requirement.

Select **split 4, all requests, 90%** in the calculator. Both systems qualify. A matches 2,039 of 2,237 automatic decisions. B matches 2,011 of 2,223. With perfect reviews A leads by 14. With 15 mistakes on shared requests it keeps that lead. With the same 15 on A-only handoffs B leads by one.

Across five training splits, two overlapping evaluation sets and five nonzero accuracy targets, both models met their target in 17 of 50 settings. In each of those 17, there is some fixed number of review errors for which either system can lead, depending on placement. The first possible reversal takes 2 to 27 errors across those settings. These are related sensitivity checks on reused data. They give no estimate of the chance that a deployment would change rank.

## Ask a supplier for four files

1. Freeze a roster of anonymous case IDs, scoring rules and mandatory checks before the trial.
2. Get one report per system. Every ID needs a match, a miss or an explicit handoff.
3. Get a single independent review outcome for each case that either system handed off. Mark pending cases as unknown.
4. [Run the local check](METHOD.md#check-a-trial) to see whether missing reviews could change the decision. If the two teams see different prompts, suggestions, urgency or workload, collect separate outcomes. This shared-review comparison would be inappropriate.

The worked example measures agreement with reference labels. Real deployments also involve reviewer time, different error costs, imperfect labels and interactions between people and models. No human performance, cost savings or customer outcomes were measured.

## Source and citation

[Original routing study](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target) · [Inputs and changes](sources.json) · [How to reproduce](METHOD.md) · [BibTeX](citation.bib) · [RIS](citation.ris)

Samadi, Ahmadreza (2026). *Human-in-the-loop AI evaluation for support handoffs*. Version 1.0, [public release](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/handoff-audit-v1.0.0). Analysis, code and translations prepared with AI assistance. No independent peer review.

The MIT license covers the new code. The bundled fonts use the SIL Open Font License. The [BANKING77 data](https://aclanthology.org/2020.nlp4convai-1.5/) are due to Casanueva, Temčinas, Gerz, Henderson and Vulić (2020), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original messages are excluded. This follow-up compares two fixed policies using aggregate counts. For background on learning when to send a decision to a person, see [Mozannar and colleagues (2023)](https://proceedings.mlr.press/v206/mozannar23a.html). Their paper does not evaluate these results.
