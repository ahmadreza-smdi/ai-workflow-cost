# Is it cheaper to retry an AI agent or hand the task to a person?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [Download the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-cost-v1.0.0/Samadi-AI-Retry-Cost.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

**Count how many failed tasks a second attempt fixes.** If 75 tasks fail and you spend $1 retrying each one, the extra bill is $75. Each accepted retry avoids an $8 handoff. Fix nine and you spend $3 more. Fix ten and you save $5.

## How many retries have to work?

Open the downloaded HTML file in a browser. Choose **9 recovered**, then **10 recovered**. Enter the cost of one attempt including tools, review time, hourly pay and the cost of finishing a task by hand. Use one currency throughout. Nothing needs to be uploaded.

> Savings = accepted retries × handoff cost − failed tasks × cost of a checked retry.

The calculator shows the first whole number of recoveries that saves money. A tie gives no saving. Count each task once and include every eligible failure, even if its second attempt also failed. Keep the same acceptance rule. The comparison assumes one retry per failed task and human completion of every remaining task.

## How can a retry save money on average and still cost more in seven of twelve comparisons?

I replayed 114 simulated telecom tasks from the archived GPT-4.1 runs of [τ²-bench](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final). The four recorded trials give twelve ways to select a first and second attempt in order. I kept each task with its own scores. The dollars below are illustrative.

| Trial order | Retried | Recovered | Extra spend | Handoffs avoided, in dollars | Result for 114 tasks |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 then 1 | 72 | 7 | $72 | $56 | $16 extra |
| 3 then 0 | 77 | 13 | $77 | $104 | $27 saved |
| Mean of all 12 | 75 | 9.5 | $75 | $76 | $1 saved |

With an $8 handoff and a $1 attempt, the mean bill fell from **$714 to $713**. Five pairs saved money and seven cost more. The two individual rows show the extremes. The fractional count is an average. [Inspect all 12 pairs and the other configurations](pairs.csv).

**Four seconds is the break-even point** for the mean in this example. At $12 an hour, four seconds on each of 75 extra attempts uses the entire $1 saving. Charge six seconds of checking on every attempt and the mean rises from $716.28 with one attempt to $716.78 with a retry. The price of checking the first attempt enters both bills and cancels in the comparison. These times test a price assumption. Actual review time was never measured.

## How much did a second attempt save across four configurations?

Each row reuses the same 114 telecom tasks with a $1 call, no extra review charge and an $8 handoff. The mean includes losses. The archive used different configurations. Charging the same price helps isolate the effect of the recorded outcomes. It cannot tell us which product to buy.

| Configuration | Mean extra passes | Pairs saving money (of 12) | Mean saving ($) |
| --- | ---: | ---: | ---: |
| claude-3-7-sonnet-20250219 | 13.58 | 11 | 50.92 |
| gpt-4.1-2025-04-14 | 9.50 | 5 | 1.00 |
| gpt-4.1-mini-2025-04-14 | 16.00 | 12 | 64.00 |
| o4-mini-2025-04-16 | 10.50 | 8 | 18.00 |

## Which success rate goes into a budget?

The first attempts passed 39 of 114 tasks on average. Applying that rate to the 75 failures would suggest about 26 recoveries. Across the ordered pairs, just 114 of 900 retry opportunities passed, or 12.67%. That gives 9.5 recoveries per batch. **Measure the retry rate on the failures you would actually retry.**

A useful pilot records the initial verdict, the second verdict, checking time and the cost of completing each outstanding task. If a repeat could post the same payment twice, change user data or leave unfinished work behind, first establish a safe reset and include the cost of cleanup. The replay assumes a fresh start and a correct verdict after each attempt.

These are reused simulation scores from separate runs. The twelve pairs overlap. They cannot establish production savings or a probability of success. I chose the example after inspecting the results. Prepared with AI assistance, without independent review.
## What if handoffs have different prices?

Suppose a second attempt costs $1 for each of 75 failures and fixes ten. Restoring a missing photo would have cost a person $4 per request. Correcting a floor plan would have cost $16. Fix two plans and eight photos and you spend $11 extra. Fix three plans and seven photos and you save $1. The success count stays the same.

[Check all eleven combinations and try the two-price calculator](https://a-samadi.com/studies/ai-retry-cost/). This separate example uses fictional requests and prices.

[Method, four configurations and data sources](METHOD.md) · [Full package](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-cost-v1.0.0/Samadi-AI-Retry-Cost.zip) · [Cite this software](citation.ris) · [Release](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0)
