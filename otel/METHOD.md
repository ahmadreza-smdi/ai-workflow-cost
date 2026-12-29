# From an OpenTelemetry trace to an attempt ledger

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [Worked example](README.md) · [Download](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/otel-v1.0.0/Samadi-OpenTelemetry-Cost-1.0.zip)

This local adapter prices a narrow set of text inference calls. It reads OTLP/JSON from a file, checks it against your attempt list and writes the [AI workflow cost ledger](A-ledger.csv) format. Use a small, complete, private export. Keep credentials, prompts, personal information and unneeded attributes out of any shared copy. The converter reads files into memory. It sends nothing over the network.

## Input contract

Use one `ExportTraceServiceRequest` with `resourceSpans → scopeSpans → spans`, or a file ending in `.jsonl` with one complete request per line. A trace may span several requests. Use the [OTLP JSON encoding](https://opentelemetry.io/docs/specs/otlp/#json-protobuf-encoding), including hex IDs, numeric span kinds and lower camel case field names. Integer usage attributes must use `intValue`. Both decimal strings and JSON integers are accepted for that value. These files are distinct from binary OTLP, SDK console output and a JSON array of spans.

Provide exactly the following header order in each CSV. Save as UTF-8. Use opaque IDs that start with an ASCII letter or digit and contain up to 64 letters, digits, dots, underscores or hyphens.

- [Attempts](A-attempts.csv) — `result_id,attempt_id,trace_id,expected_calls,outcome,tool_cost,review_cost,other_cost`. One trace per attempt. Use the same result ID across retries and list attempts in execution order. Count model calls separately from the export. Outcomes are `accepted`, `rejected` and `error`. After acceptance close that result. Charge every attempt. Use explicit zeros only for known zero costs.
- [Rates](rates.csv) — `provider,model,currency,input_per_million,cached_per_million,output_per_million`. One row per provider and response model. Choose one three-letter uppercase currency for all amounts. Each rate is per million tokens, with up to three decimal places. Other costs allow nine places. Use plain nonnegative decimals with up to twelve integer digits.

For a new ledger, replace the example filenames and choose a new output name.

```sh
python3 -B trace_cost.py export.json attempts.csv prices.csv --ledger my-ledger.csv
```

## What is counted?

- One complete rooted trace per attempt. Extra traces, missing calls compared with the manifest, duplicate spans, dropped span attributes, missing parents and cycles stop conversion. The converter uses the manifest for acceptance. A span status cannot tell you whether the quote passed review.
- Use one instrumented client layer with one span per billable model call. Supported `gen_ai.operation.name` values are `chat`, `generate_content` and `text_completion`. Inference spans must have kind 3 (CLIENT), a matching `gen_ai.provider.name` and `gen_ai.response.model`, plus `gen_ai.usage.input_tokens` and `gen_ai.usage.output_tokens`. Tool spans without usage may use `execute_tool`. Ordinary spans can connect the tree.
- An optional root `invoke_agent` may report input and output totals. If present, both must agree with the calls. A reported cache total must agree too. Nested inference calls and nested agents are outside this adapter. See [OpenTelemetry’s guidance on aggregating token usage](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md#how-to-aggregate-token-usage).
- Use a text-only rate card with cached input included in total input. If cache reads have a different price, `gen_ai.usage.cache_read.input_tokens` must be explicit, including a verified zero. For equal input prices an absent breakdown is acceptable when no parent cache total needs reconciliation. See the [inference span conventions](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.client.inference.md). Other usage fields are rejected, including cache writes and separately reported audio, image or reasoning counts.

The adapter intentionally requires some optional telemetry fields to reduce ambiguity. It checks the fields it uses. It is not a full OTLP validator. Conventions evolve. Confirm your instrumentation’s operation names, token meanings and pricing rules before using this adapter.

## Arithmetic and limits

For each call, subtract cached tokens from input tokens. Price the remainder at the ordinary input rate, cached tokens at their own rate, and output tokens at the output rate. Divide the sum by one million. The [example prices](rates.csv) are invented. For A, 30,000 ordinary input tokens at $10, 30,000 cached at $2 and 6,000 output at $30 per million give $0.54 in model cost. Add $0.06 for tools and $0.90 for review. Divide by the three accepted quotes.

The program uses integer billionths of a currency unit. It rounds the unit cost half up at nine decimal places. With no accepted results the value is `null`. The [32-row reproduction](replay.py) compares unrounded batch totals because the accepted counts are equal.

Each input file is limited to 64 MiB. Use trusted, small exports with at most 100,000 attempts. At least one priced call is required per attempt. Reconcile invoices separately. A sampled or incomplete export, two instrumentation layers reporting the same request under different IDs, an incorrect manifest, an unreported charge or a bad grade can still distort the answer. Credits, batch discounts, variable pricing, multiple agents per trace, requests that never reached inference and provider-specific charges need separate accounting. The examples test arithmetic and data handling. They do not measure supplier performance.

[Versioned release](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/otel-v1.0.0) · [Test cases](test_trace_cost.py) · [Machine-readable citation](CITATION.cff)
