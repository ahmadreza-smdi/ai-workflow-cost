# AI API credit rollover and annual cost

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

## Decision

Ask the supplier for a sample bill with **two quiet months followed by two busy months**. Ask how long each grant lasts, which balance the vendor consumes first, how retries count and what happens to closing credits. Check the bill against your own demand in its original order. A yearly total cannot answer those questions.

This is a fictional example prepared with AI assistance, without independent review. There is no customer usage or vendor evidence. It extends the [monthly reset example](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/monthly-usage-v1.0.0). The input reader, reset comparison and alternating example in `usage.py` and `months.csv` are unchanged from that version.

## Assumptions

Each year has six quiet months (400 initial calls and 100 billed retries) and six busy months (1,200 initial and 300 retries). All 12,000 calls, including the 2,400 retries, are billable once. Each month adds 1,000 units. The plan charges $150 for that grant and $0.30 per uncovered call. Pay as you go charges $0.20 per call. Costs in the CSV files are USD.

* Reset every month. All 924 orders cost $2,700 on the subscription. Each of six busy months has 500 excess calls. The alternative always costs $2,400.
* One extra month. A unit granted in month 1 may pay for a call in month 1 or 2. At the end of month 2, any month 1 balance expires. Unused month 2 units can pay for calls in month 3. No unit survives two transfers. The opening balance is zero. Month 12 can leave a balance, reported separately with no cash value in this comparison.
* Expiring first. Spend last month's balance before drawing on this month's grant. Fresh first reverses that priority. Neither rule permits borrowing or charging cash when an eligible unit is available.

The checked programs use integers scaled to millionths for money. The monthly fee, overage price and alternative rate accept up to six decimal places. Each input must be between zero and one billion, with no thousands separators. This is per-request pricing with no other fees, minimums, taxes, token prices, tier changes or invoice rounding. It assumes the same work in all arrangements. The comparison does not imply a way to move customer demand.

## Trace the $450 gap

In [walkthroughs.csv](walkthroughs.csv), filter `example` to `two-by-two`. Each month the remaining old balance expires. Only unused new credits carry into the next month. The first four months look like this.

| Month | Requests | Closing units, expiring first | Closing units, fresh first | Overage calls, expiring first | Overage calls, fresh first |
|---|---:|---:|---:|---:|---:|
| 1 | 500 | 500 | 500 | 0 | 0 |
| 2 | 500 | 1,000 | 500 | 0 | 0 |
| 3 | 1,500 | 500 | 0 | 0 | 0 |
| 4 | 1,500 | 0 | 0 | 0 | 500 |

The second rule adds $150 in month four. Each rule ends the fourth month at zero. Repeating the cycle three times adds $450. This is the largest difference across all 924 arrangements under these assumptions. It occurs in exactly one.

## Count the outcomes

There are 12 choose 6 ways to place the busy months. We enumerate each arrangement once. Month 1 and month 12 are separate boundaries, so a rotation can change the bill. Counts describe the constructed set and give no probabilities for real teams.

| Annual subscription against $2,400 | Expiring first | Fresh first |
|---|---:|---:|
| Less | 842 | 662 |
| Equal | 70 | 225 |
| More | 12 | 37 |

Bills change in 691 arrangements. Only 205 change category. Of those, 180 move from less to equal and 25 from equal to more. None move from less to more. See [every order](orders.csv) and [totals by price](distribution.csv). In the order codes, L represents the low month and H the high month. The leftmost character is month 1. The figures read from right to left in Arabic and Persian.

## Reproduce the results

Use Python 3.10 or later in the extracted folder. The scripts use only the standard library and read local files. The first two commands compare regenerated files with the supplied tables and charts. The optional `--write` flag on `figures.py` replaces its three SVGs.

```sh
python3 reproduce.py
python3 figures.py
python3 -m unittest -v
python3 rollover.py months.csv 150 1000 0.30 0.20
python3 rollover.py months.csv 150 1000 0.30 0.20 --new-first
```

The tests use two additional calculations. For expiring credits first, a dynamic program tries all feasible allocations of 500-call blocks from both balances and minimizes total extra blocks. Spending the expiring unit first cannot hurt a future month because the old unit cannot reach it. For fresh credits first, each adjacent low-to-high transition covers exactly 500 extra requests. The annual number of paid excess blocks is therefore six minus the number of such transitions. Both calculations are specific to these low and high months. They check all enumerated results. These are software checks by the authoring process, with no external review.

## Credit and reuse

Cite Ahmadreza Samadi, *AI API credit rollover and annual cost*, version 1.0.0, 2026. Use the [versioned study](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/rollover-v1.0.0), [BibTeX](citation.bib), [RIS](citation.ris) or [CFF](CITATION.cff). Keep the example's fictional status and billing assumptions with any figure. The accompanying [MIT license](LICENSE) includes the copyright and permission notice.
