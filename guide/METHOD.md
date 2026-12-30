# How to check these 20 references

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

Use the comparison to answer a narrow question. When two reports support your decision, did both draw on the same pool of cases? The guide covers 20 selected results and software references in this project as of 30 December 2026. A row is a source you can cite. It does not imply a separate experiment.

## Follow one claim

1. Open Samadi-AI-Cost-Guide.html in a browser. Choose two questions. The same selections survive a language change. Evidence links need a connection. Comparing and exporting a reference work offline.
2. Start with the two-pass and three-pass questions. Read the GPT-4.1 row with runs 0 and 1 in [splits.csv](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv). The next table [numbers the runs from 1 to 4](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/fourth-run.csv). Keep the recorded order.
3. In the [four-bit patterns](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/patterns.csv), 1100 accounts for one task, 1101 for three, 1110 for four and 1111 for 22. All 30 passed twice. Eight failed later. Only the four in 1110 are new failures after three passes. The later failures are a subset of the eight.
4. Save the reference on each card in one format. Credit the original benchmark too. Quoting the result requires the selection rule, the order and the denominator.

## How pairs are classified

[All 190 unordered pairs](pairs.csv) cover 20 × 19 ÷ 2 combinations. A different order gives the same classification. Selecting the same item twice is handled separately.

* **bank** covers 15 pairs of analyses drawing on one English BANKING77 test file. Six study manifests identify the same file. Each classifier, weight, review rule or subset can differ. The 3,080 requests remain one test pool. The label is the reference for comparison. [Casanueva, Temčinas, Gerz, Henderson and Vulić (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The studies classify requests, count disagreements and model review and cost decisions. This guide summarizes derived counts.
* **tel** covers ten pairs from five analyses of simulated telecom tasks by [Barres and colleagues (2025)](https://arxiv.org/abs/2506.07982). Three manifests identify the same four input files. The fourth-run analysis reuses the saved patterns from the retry analysis. The task ID analysis includes the same four telecom files plus retail files. Only its telecom example is grouped here. The underlying pool has 114 tasks. No new model runs were made.
* **assumptions** connects the subscription and rollover exercises. Both use a hypothetical workload of six busy months and six quiet months. The rule for unused credit changes.
* **other** covers 164 pairs without a shared benchmark identified here. A shared assumption, software dependency or other relationship can still exist. Independent replication requires separate evidence.

## Offline verification

With Python 3.10 or later, from this folder run

    python3 -B verify.py

This checks the supplied package against its file list, the pairs and the three reference formats. It does not authenticate the publisher. For the source checks, use a local checkout of ai-workflow-cost containing the cited commits and their files. From this folder, run

    python3 -B verify.py /path/to/ai-workflow-cost

This also reads the original Git objects locally and checks the evidence files, benchmark manifest matches and selected figures. A checkout without the older commits can run only the first check. The program does not fetch files, reclassify requests or test any human reviewers. The [English CSV](sources.csv) and [three-language JSON](sources.json) give the pinned commits and evidence checksums. The ledger entries have the same title and different versions. Keep version 0.2.0 for the invoice example and 0.3.0 for the ledger rule.

The first nine records from the [previous collection](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/sources.csv) retain their citation keys. The new guide arranges entries by question. Two untagged examples use a fixed commit. AI assisted with preparation and translation. No independent review, company return or general model ranking is claimed.
