# What does a second test buy for an AI support agent?

**[Ahmadreza Samadi](https://a-samadi.com/about.html) · 21 December 2026**

[Download the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.3.0/Samadi-Retest.zip) · [فارسی](fa.md) · [العربية](ar.md) · [Results](results.csv) · [Method](METHOD.md)

A supplier demonstrates the same support task twice. The agent succeeds both times. How much confidence should a buyer take from that?

In four historical τ²-bench telecom simulations, **20.0% to 41.2% of double passes had at least one failure in the two remaining runs**. Each percentage describes one configuration across repeated choices of which runs to check. The four files cover the same 114 simulated tasks. These percentages say nothing about the frequency of incidents among real customers.

## Follow one decision

Take the archived GPT-4.1 simulation. Start with trial 0, use trial 1 for the retest and reserve trials 2 and 3 to check both rules.

| What the buyer sees | Require one pass | Require two passes |
| --- | ---: | ---: |
| Screening calls | 114 | 156 |
| Tasks cleared | 42 | 30 |
| Cleared tasks that failed at least one check | 17 | 8 |
| Cleared tasks that passed both checks | 25 | 22 |

The second rule used **42 extra calls**. It withheld 12 tasks. Nine failed at least one check, and three passed both. If the team has limited review time, those three matter too. A stricter rule can send more work back to the team.

Ask the supplier for a table like this with your own acceptance criteria. Separate high-consequence tasks, set the review budget and keep two runs aside before looking at results. Record the time and cost of retests and of handling withheld work. Keep mandatory reviews in place.

## Does the choice of runs matter?

Yes. For the same GPT-4.1 file, the share flagged after two passes ranged from **21.43% to 31.25%** across splits. The example above gave 8 of 30, or 26.67%. To avoid relying on that one split, the table below uses every ordered choice of screening runs.

| Archived agent | Flagged after one pass | Flagged after two passes | Two-pass range by split | Extra calls per flag removed |
| --- | ---: | ---: | ---: | ---: |
| Claude 3.7 Sonnet | 255/675 (37.78%) | 164/512 (32.03%) | 21.62–39.58% | 7.42 |
| GPT-4.1 | 168/468 (35.90%) | 90/354 (25.42%) | 21.43–31.25% | 6.00 |
| GPT-4.1 mini | 294/600 (49.00%) | 168/408 (41.18%) | 39.39–42.86% | 4.76 |
| o4-mini | 183/576 (31.77%) | 90/450 (20.00%) | 14.29–26.83% | 6.19 |

**Why do counts exceed 114?** Each task appears in 12 choices of the first and second run. Each choice uses exactly the same two checks for both rules. Divide the total flagged decisions by all cleared decisions under that rule. A flag means one or both checks failed. The decisions overlap. The ranges describe different splits of four runs, with no estimate of statistical confidence.

The retest screened out some flags in every configuration. It also withheld cases that passed both checks. In the GPT-4.1 file, 468 extra tests removed 78 flags and withheld 36 other cases that passed both checks. That gives six calls per flag removed. The figure counts screening effort, with no assumption about prices or incidents prevented.

One configuration had 32 runs that reached their step limit. The [additional check](sensitivity.csv) excluding entire affected tasks lowered its double-pass flag rate from 41.18% to 37.82%. This exclusion changes the task mix. The main table keeps every recorded grade.

## Try it with your own counts

1. [Download the ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/v0.3.0/Samadi-Retest.zip), extract it and open `index.html` in a browser. The calculator works offline. Choosing a source loads an example. Edit the five counts to use your own figures.
2. Run each task four times with the same setup and scoring rule. Count how many tasks passed zero, one, two, three or four times. Include each task once. Resolve missing or unscored runs before using the calculator.
3. For a breakdown by trial, follow the [Python instructions](METHOD.md) with anonymous task keys. The included six-task sample is fictional. Its two flag rates are equal even though the stricter rule removes seven flags across the splits. Look at the counts as well as the percentages.

## Credit and limits

This is a secondary analysis of the June 2025 [τ²-bench archive](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final) by Sierra Research, described by Victor Barres, Honghua Dong, Soham Ray, Xujie Si and Karthik Narasimhan in [their paper](https://arxiv.org/abs/2506.07982). The benchmark authors supplied the simulated conversations and scores. The decision rules, calculations and calculator here are separate work.

The analysis uses historical configurations with a simulated user. It cannot rank current products or certify a deployment. Prepared with AI assistance. No independent review or endorsement is claimed.

**Suggested citation**

Samadi, Ahmadreza (2026). [What does a second test buy for an AI support agent?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) AI workflow cost ledger, version 0.3.0, GitHub.

[RIS](citation.ris) · [BibTeX](citation.bib) · [CSL JSON](citation.csl.json) · [Analysis plan](DESIGN.md) · [48 split results](splits.csv) · [Source checksums](sources.json)
