# When 90.0% falls short in an AI support trial

**Ahmadreza Samadi · 27 December 2026 · Version 1.0**

[Download the calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/support-target-v1.0.0/Samadi-Support-Target.html) · [Study, tables and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/support-target-v1.0.0/Samadi-Support-Target.zip)

[Open the offline calculator](index.html) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Run the analysis](METHOD.md) · [Source and attribution](sources.json)

An AI supplier reports 90.0% accuracy. Ask for the counts before you accept the result. Across 3,080 English BANKING77 support requests, one word classifier matched 2,040 of the 2,267 labels it acted on. That rounds to 90.0%. The actual fraction is **below 90% by one correct decision** at that volume. It left another 813 requests for a person.

There was no supplier in this experiment. Two simple classifiers assigned categories to English customer questions. A separate set of examples from the training file determined when each classifier should leave a request for review. The calculation uses published labels, which can contain errors. The model never answered a customer.

## Did either system meet the target?

| First split, 90% target | Words | Words and adjacent pairs |
|---|---:|---:|
| Matches while setting the threshold | 1,311 of 1,456 | 1,328 of 1,475 |
| Matches on automatic test decisions | 2,040 of 2,267 | 2,059 of 2,262 |
| Test accuracy among those decisions | 89.9868% | 91.0256% |
| Minimum matches to pass | 2,041 | 2,036 |
| Automatic mismatches | 227 | 203 |
| Handoffs | 813 | 818 |
| Matches if every request had been routed | 2,398 | 2,396 |

[Compare all five training splits](results/policies.csv). The word model reached the 90% target once and the model with pairs did so three times. The five settings use overlapping training data and the same test file. These counts describe sensitivity to the split. They cannot establish the probability of passing another trial.

## Can your team take the cases the AI hands off?

Suppose a team can review **815 of the 3,080 requests**. In the first split, the word model hands off 813. The workload fits, but the model misses 90% accuracy. The second model clears 90% and hands off 818. That leaves **3 requests over the limit**.

Try moving the limit from **817 to 818** in the calculator. The second model now meets both requirements with exactly the same predictions.

Across [all 10 combinations](handoff-limits.csv) of two models and five training splits, 4 meet the accuracy target, 6 stay within the example limit and **none meets both**. Each split uses the same test requests. We chose 815 after seeing the results to show the trade-off. In a real trial, set the limit first and measure staff time separately.

[Repeat the calculation](METHOD.md#check-both-requirements) · [Code](capacity.py)

## Which cases did the AI skip?

The handoff totals differ by just five. But **445 requests change hands** between the two systems. In 225 cases only the word model assigned a category. In 220 only the model with pairs did. Both handed off 593. Linking the same anonymous case IDs matters more than comparing queue lengths.

Both systems acted on the same 2,042 requests. The word model matched 1,915 labels and the model with pairs matched 1,917. On their own automatic decisions the second model had 19 more matches. Only two of that difference come from the shared requests. The other 17 come from comparing 142 matches on its 220 exclusive requests with 125 on the other model’s 225. [Check the four groups](results/intersection.csv).

One category illustrates why that matters. The word model automatically routed just six of the 40 requests labelled `card_acceptance`. Only one matched. The pair model routed ten and matched five. This is a deliberately selected small group. Check [all 77 categories](results/categories.csv) before drawing conclusions.

## Is a handoff better than a wrong answer?

The word model would have matched 358 of the 813 labels it left to people. For the team and model together to beat the model routing everything, the team would need **at least 359 matches on those same 813**. The second model needs 338 on its 818 handoffs. This counts every correct label equally, with one final decision per request. Review time, costs, error severity and human performance are unknown.

To see the trade-off, raise the target to 95% without changing the split. For the word model, handoffs rise from 813 to 1,240. That moves 427 additional requests to a person. Among them are 130 would-be mismatches and 297 would-be matches. Those 427 reviews improve the combined match count only if they produce at least 298 matches, assuming the earlier handoffs have unchanged outcomes.

## How to grade an AI provider

1. Freeze a complete list of trial IDs, the reference decisions, the minimum acceptable coverage and any cases a person must always handle. Choose the decision rule before the trial.
2. Require an outcome for every ID, including an explicit handoff. Verify totals against the roster. A missing row leaves a gap in the evidence.
3. Check the exact fraction among answered cases, the share answered, and the head-to-head result on common cases. Then inspect the two exclusive groups.
4. Ask how staff performed on the deferred cases and how long those took. Without that evidence, a ranking of the complete workflows remains open.

The [local checker](buyer.py) compares two scored files with an original roster. [Instructions and example](METHOD.md#check-a-suppliers-files) cover the cases where identical totals hide different handoffs. Use the calculator for counts alone.

## Credit and limits

The analysis is dated 27 December. The 28 December release adds the handoff-limit example and [the ten results](handoff-limits.csv). The repository’s MIT license covers the code. See [dataset credit and changes](sources.json) and [font licenses](Font-Licences.txt).

Samadi, Ahmadreza (2026). *When 90.0% falls short in an AI support trial*, version 1.0. [BibTeX](citation.bib) · [RIS](citation.ris) · [CSL JSON](citation.csl.json)

The study and calculator were prepared with AI assistance. This is follow-up analysis of a previously examined benchmark with no independent peer review. Dataset credit goes to Casanueva, Temčinas, Gerz, Henderson and Vulić (2020), [Efficient Intent Detection with Dual Sentence Encoders](https://aclanthology.org/2020.nlp4convai-1.5/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The package contains derived counts, code and invented trial files. No customer questions are included.
