# Can an AI retry save money while the total bill rises?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-evidence-v1.0.0) · [فارسی](README.fa.md) · [العربية](README.ar.md)

[Try both orders offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-Retry-Evidence.html) · [CSV](comparisons.csv) · [Find a study to cite](Sources.md) · [ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-Retry-Evidence-1.0.zip)

**A $19 saving can come with a $711 bill. A $16 loss can come with a smaller $706 bill.** Ask what each team would have spent without a retry.

Take 114 simulated telecom tasks from the archived GPT-4.1 runs. Suppose a checked AI attempt costs $1. Sending an unresolved task to a person costs $8. Try once, repeat only the failures, then hand off whatever remains. Now swap which recorded run comes first.

| Bill for the same 114 tasks | Run 0 first | Run 1 first |
|---|---:|---:|
| Unresolved after one attempt | 72 | 77 |
| Human handoff immediately after failure | $690 | $730 |
| Failures fixed on retry | 7 | 12 |
| Human handoffs after one retry | 65 | 65 |
| Bill with one retry | $706 | $711 |
| Change against that order’s immediate handoff | $16 extra | $19 saved |

Both orders pass the **same 49 tasks**. The second order pays for five more attempts. Its reference bill, however, includes five more $8 handoffs. A $40 difference in the starting point turns a $5 increase in spend into a $35 improvement in reported savings.

**A question for a supplier** — What did each plan cost for exactly the same work, and what would you have paid to finish it without the retry? Keep the first failures, retry outcomes and human costs by task ID. In a real pilot, agree on the fallback before testing.

## Can you trust a successful retry?

Keep runs 2 and 3 out of the decision. In order 0 then 1, **5 of the 7 recovered tasks** failed at least one of those checks. Among the 30 tasks that passed both initial runs, 8 failed a check. An individual failure on one run does not invalidate a pass on another. It can help a team decide what to test again.

Across four configurations and six pairs each, reversing the runs changed a saving into extra cost or vice versa in **5 of 24 pairs**, all for GPT-4.1. One other pair moved between a saving and a tie. The recovered group had a higher share of failed checks in all 48 ordered comparisons. Harder tasks can be more likely to enter that group in the first place.

These are overlapping views of the same simulated tasks. The comparison was chosen after examining the scores. It cannot establish that retries cause failures, predict a live saving or show an agent learning from a mistake. The illustration assumes retries are safe and that people can finish the outstanding work.

Open the HTML download locally to reverse a pair or change prices. The CSV keeps the original $1 and $8 assumptions.

[Method and assumptions in English](METHOD.md) · [Python](replay.py) · [Simulation source](https://arxiv.org/abs/2506.07982) · [RIS](citation.ris) · [BibTeX](citation.bib) · [CSL JSON](citation.csl.json)
