# How much time can you spend reviewing AI replies?

**Ahmadreza Samadi** · [Worked example in three languages](Samadi-AI-review-time.pdf) · [فارسی](fa.md) · [العربية](ar.md)

A support team has 100 delivery questions. It can send 80 replies. Someone thinks a second review could make eight more usable. How long can the team spend on that review before the cost per usable reply rises?

**In this fictional batch, ten minutes in total.** At 30 dirhams an hour, ten minutes costs five dirhams. The extra eight usable replies would cover exactly five dirhams at the original unit cost.

[Download all three offline calculators and the printable guide](https://github.com/ahmadreza-smdi/ai-workflow-cost/raw/refs/heads/main/examples/AI-review-time.zip). Extract the ZIP and open `review-en.html`, `review-fa.html` or `review-ar.html` in a browser with JavaScript enabled. The files run locally. A saved text report includes your inputs. Keep it out of public repositories.

## Work through one batch

Count one completed request when the reply identifies the right order, gives the confirmed delivery date and can be used by the team. Two drafts for the same request count once. Include the cost of checking rejected drafts and of every retry.

The team spent 50 dirhams on the first pass, including checks. Dividing 50 by 80 gives **0.625 dirhams per accepted result**. If 88 replies ultimately qualify, the team can spend at most 88 × 0.625 = 55 dirhams while holding the unit cost steady.

| Extra review across the batch | Total spend in dirhams | Cost per reply if 88 qualify | Minimum accepted to stay at or below 0.625 |
|---|---:|---:|---:|
| 5 minutes | 52.50 | 0.597 | 84 |
| 10 minutes | 55.00 | 0.625 | 88 |
| 20 minutes | 60.00 | 0.682 | 96 |

The displayed costs per reply are rounded. The last column uses the original unit cost before rounding. With twenty minutes of extra review, even 95 accepted replies would fall short because 60 ÷ 95 exceeds 0.625.

## Change one assumption

If a tool call costs another two dirhams for the batch, subtract it from the five available. The remaining three dirhams cover **six minutes** at 30 dirhams an hour. If eight more replies are unlikely to qualify, try a smaller number and see how the limit changes.

1. Multiply the current cost per accepted result by the number of **additional distinct** results you expect to complete.
2. Subtract all other additional costs once. A negative balance means that even free review time cannot preserve the original unit cost.
3. For a positive hourly rate, multiply the remaining balance by 60 and divide by that rate. The calculator rounds the time limit down to hundredths of a minute. A zero rate leaves time unpriced.
4. After the test, count how many replies actually qualify. Record the cost of all attempts in your [ledger](../../README.md#prepare-your-cli-ledger). A result already accepted stays closed.

With no original acceptances there is no starting unit cost to match. If the original accepted work cost zero, only zero additional spending maintains that unit cost. The calculator holds the batch and approval rule fixed and assumes earlier approvals stand. If you revoke an approval or change the rule, recalculate the original batch. Always retain required reviews.

## Evidence and limits

The [original English batch calculator](https://a-samadi.com/tools/ai-agent-cost-calculator/) provides the fictional starting numbers. This example assumes 100 distinct requests and one potential completed reply per request. The [Persian version](https://a-samadi.com/fa/tools/ai-agent-cost-calculator/) uses a separate example in tomans. The [Arabic guide](https://a-samadi.com/ar/writing/ai-cost-per-verified-result.html) explains the same cost measure. The figures involve no currency conversion.

The arithmetic gives a limit under your assumptions. Only a test can tell you how many replies will qualify. No customer measurements, independent human assessment or company outcomes are claimed. Prepared with AI assistance.

## Suggested credit

Ahmadreza Samadi (2026). *How much time can you spend reviewing AI replies?* [Worked example and offline calculators](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/main/examples/review-time). Include the commit or access date when reusing it.
