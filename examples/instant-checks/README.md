# When should you check an AI result before paying for another attempt?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/instant-checks-v1.0.0) · [فارسی](README.fa.md) · [العربية](README.ar.md)

**An extra check can save five AI attempts and still cost $1.50 more.** In Ahmadreza Samadi’s replay of 114 simulated telecom tasks, checking the third attempt cost $6.50 and avoided $5 of work. The prices are hypothetical.

[Try the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/instant-checks-v1.0.0/Samadi-AI-Retry-Checks.html) · [Study and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/instant-checks-v1.0.0/Samadi-AI-Retry-Checks-1.0.zip) · [All 768 choices](check-costs.csv)

## What happens at ten cents per check?

Suppose each attempt costs $1 including eventual review. Pay another $0.10 to get the verdict on the current attempt immediately. If it passes, stop. A single correct result per task is enough.

| Check immediately after | Attempts | Fast checks | Total | Per successful task |
|---|---:|---:|---:|---:|
| None | 456 | 0 | $456.00 | $8.00 |
| Attempt 1 | 330 | 114 | $341.40 | $5.99 |
| Attempts 1 and 2 | 316 | 186 | **$334.60** | **$5.87** |
| Attempts 1, 2 and 3 | 311 | 251 | $336.10 | $5.90 |

This is GPT-4.1 (2025-04-14) in recorded order. All eight choices cover the same 57 successful tasks. The cost of finishing the other 57 is excluded. The [four-run example](https://a-samadi.com/tools/#cost-per-task) shows why 156 successful attempts count as 57 completed tasks.

Of 114 tasks, 42 pass on the first attempt and seven more on the second. There are 65 left. An immediate check on attempt three stops five. **Divide the $5 avoided by 65 checks.** Below about 7.69 cents per check, adding the third check saves money relative to checking twice. At exactly 7 cents it saves $0.45. At 8 cents it costs $0.20 extra.

## Does changing the order change the answer?

Yes. At ten cents, checking after 1 and 2 was cheapest in 22 of 24 orders. Try **2 → 4 → 1 → 3** or **4 → 2 → 1 → 3**. Checking after 1, 2 and 3 costs $344.90 and is cheapest in those two orders. The positions describe when to check in the selected order. The 24 orders reuse the same scores and carry no assigned probabilities.

Download the HTML and open it locally. Try a 50-cent check. In recorded order, a single check after the first attempt now wins at $387. For your own complete four-run counts, use the [Python instructions](METHOD.md).

## Scope and credit

This retrospective comparison assumes perfect immediate checks, stable scores and a final verdict for each generated output. It does not measure customer savings. If repeatability is the question, keep all four trials. Prepared with AI assistance, without independent review.

Samadi, Ahmadreza (2026). *When should you check an AI result before paying for another attempt?* Version 1.0.0. [RIS](citation.ris) · [BibTeX](citation.bib) · [CSL JSON](citation.csl.json)

Credit Barres et al. for the [original τ²-bench simulations](https://arxiv.org/abs/2506.07982). [Pass patterns](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/patterns.csv) · [Source hashes](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/sources.json) · [Rebuild the 96 website rows](ai-repeat-cost.csv) · [Method](METHOD.md)
