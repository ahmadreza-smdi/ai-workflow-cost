# How much is one month of AI API credit rollover worth?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

**Six busy months and six quiet months can cost $1,800 or $2,700 on the same subscription.** Both teams make 12,000 requests. The team that alternates quiet and busy months uses the previous month’s balance. The team that starts with six busy months pays for extra calls before it has any balance to spend.

[Download the calculator, figures and data](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/rollover-v1.0.0/Samadi-API-Rollover-1.0.zip) · [See the monthly bills](walkthroughs.csv) · [Cite this version](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/rollover-v1.0.0)

![Four fictional demand patterns. Using the older credits first costs $1,800 for alternating months, $2,400 for a quiet start, $2,700 for a busy start and $1,800 for repeating two quiet then two busy months.](api-rollover-en.svg)

## Ask which credits the provider uses first

The fictional plan costs $150 a month for 1,000 calls, then $0.30 per extra call. Each allowance lasts through the end of the following month. There is no opening credit, borrowing or cash refund. Paying $0.20 per call without a subscription costs $2,400 a year in every example. A quiet month has 500 calls, a busy one 1,500. Both totals include billed retries.

| Order over twelve months | Expiring credits first | Fresh credits first |
|---|---:|---:|
| Alternate quiet then busy | $1,800 | $1,800 |
| Six quiet then six busy | $2,400 | $2,550 |
| Six busy then six quiet | $2,700 | $2,700 |
| Two quiet then two busy, repeated three times | $1,800 | $2,250 |

**Trace the last row.** After month one, 500 credits remain. In month two, using those 500 first leaves all 1,000 new credits for month three. Using new credits first lets the old 500 expire. By month four, the second rule leaves 500 extra calls to pay for. That costs $150 per cycle, or $450 over the three cycles.

## What changes across all 924 orders?

The two rules give different annual bills in 691 of the 924 arrangements. Compare each bill with $2,400. Spending fresh credits first turns 180 subscription wins into ties and 25 ties into losses. No subscription goes directly from cheaper to more expensive in this set. These are counts of constructed schedules. We have no estimate of how often real teams follow them.

[All 924 orders](orders.csv) · [Counts by price](distribution.csv) · [Assumptions and independent calculation checks](METHOD.md)

## Check a quote offline

1. Unzip the download. Replace the counts in [months.csv](months.csv) with twelve months of initial calls and billed retries. Keep them separate. Enter each billable request once.
2. With Python 3.10 or later, run the two commands in that folder. The numbers are monthly fee, monthly quota, price per extra call and pay-per-request price, all in one currency.
3. Compare the annual totals and the monthly balances against the contract. The first command consumes expiring credits first. The second spends new credits first.

~~~sh
python3 rollover.py months.csv 150 1000 0.30 0.20
python3 rollover.py months.csv 150 1000 0.30 0.20 --new-first
~~~

For credits that expire every month, try the [monthly subscription fee calculator](https://a-samadi.com/tools/ai-api-cost-calculator/). It uses the same prices without rollover. Neither comparison models token pricing, taxes, tiered discounts or a cash value for the closing balance.

Prepared with AI assistance, without independent review. This is a hypothetical calculation. [Figure](api-rollover-en.svg) · [BibTeX](citation.bib) · [RIS](citation.ris) · [Source and version](CITATION.cff) · [License](LICENSE)
