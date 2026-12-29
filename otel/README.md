# OpenTelemetry LLM cost per task · Which AI plan costs less per accepted quote?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · OpenTelemetry · [فارسی](README.fa.md) · [العربية](README.ar.md)

**A supplier quotes $0.68 per accepted task for A and $0.62 for B. Look at which rows they added.** Plan A reports the same model usage on individual calls and on the agent that made them. Counting the calls once brings A down to **$0.50**. B stays at **$0.62**. The plans, traces and prices in this example are fictional.

[Try the five checkboxes offline](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/otel-v1.0.0/Samadi-Trace-Cost.html) · [Download code, traces and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/otel-v1.0.0/Samadi-OpenTelemetry-Cost-1.0.zip) · [Version 1.0.0](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/otel-v1.0.0)

## What belongs on the bill?

A team asks each AI assistant for four draft quotes. Q2 fails review, then passes on the second attempt. Q4 never passes. All model calls have an OK status. Only Q1, Q2 and Q3 produce accepted work.

| Same requests, same three accepted quotes | A | B |
|---|---:|---:|
| Attempts including the retry | 5 | 5 |
| Model calls | 6 | 5 |
| Model cost | $0.54 | $0.90 |
| Tools and human review | $0.96 | $0.96 |
| Whole batch | $1.50 | $1.86 |
| Cost per accepted quote | **$0.50** | **$0.62** |

In [Plan A](A.json), the first quote takes two calls costing $0.072 and $0.108. Their agent span reports the same combined usage, worth $0.18 at the example rates. Counting the summary too would charge $0.36. [Plan B](B.json) has no agent usage totals.

**Three repeated charges can reverse the decision.** Add Q1 ($0.18), the Q2 retry ($0.103) and Q3 ($0.09) again. The extra $0.373 exceeds A’s $0.36 advantage by $0.013. Replace Q3 with the rejected Q2 attempt ($0.077) and the plans tie.

The [32 possible selections](scenarios.csv) include 22 with A appearing cheaper, seven with B appearing cheaper and three ties. Only the row without duplicate charges is correct. The count describes this constructed example. It cannot tell you the probability of an error in a live system.

## Run the OpenTelemetry cost calculator

Unzip the [complete kit](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/otel-v1.0.0/Samadi-OpenTelemetry-Cost-1.0.zip) and open a terminal in that folder, or work in the repository’s `otel/` directory. Python 3.10 or later is sufficient. The example runs offline and needs no API key.

```sh
python3 -B trace_cost.py A.json A-attempts.csv rates.csv --ledger my-ledger.csv
python3 -B trace_cost.py B.json B-attempts.csv rates.csv
python3 -B replay.py
python3 -B -m unittest -v test_trace_cost
```

The first command reports the cost per accepted result and writes a new [attempt ledger](A-ledger.csv). The second prints the report for B. Existing files are never overwritten. The last two commands reproduce the 32 rows and run the tests.

## How to measure cost per successful task

1. **List the work first.** Give each requested result a stable ID. A retry gets a new attempt ID. Record the outcome after review, including failures.
2. **Trace the calls.** Join each row to one complete trace. Compare with a separately recorded call count. Check that usage is present even on expensive failed attempts.
3. **Choose the billing layer.** This tool counts supported model client calls. It checks matching agent totals and skips them. Supply the actual rate card and explicit tool, review and other costs. See the [OTLP JSON input rules](METHOD.md).
4. **Compare like with like.** Check the same requests, accepted IDs and acceptance rule for both suppliers. A cost per task alone cannot settle questions of quality, review time or coverage.

[Attempt records for A](A-attempts.csv) · [Attempt records for B](B-attempts.csv) · [Rates](rates.csv) · [Ledger for B](B-ledger.csv) · [Calculator source](trace_cost.py) · [Reproduction script](replay.py)

[Ahmadreza Samadi’s cost method](https://a-samadi.com/writing/ai-cost-per-verified-result.html) · [How to cite this example](CITATION.cff) · [MIT license](LICENSE)

AI-assisted example and software. No customer data, provider invoice, live collector or independent human review was used.
