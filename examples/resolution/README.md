# Can one cent change which AI support plan costs less?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md)

**Yes. Two costs per resolved ticket both show $9.33. Only one of the two prices guarantees that B costs less per fix.**

[Offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/resolution-cost-v1.0.0/Samadi-Resolution-Cost.html) · [Code and examples](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/resolution-cost-v1.0.0/Samadi-Resolution-Cost-1.0.zip) · [Cite this version](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/resolution-cost-v1.0.0/Samadi-Resolution-Cost.ris)

Imagine buying support for the same 12 property issues. A charges $56 for the batch. Five fixes have passed a seven-day check and a sixth is waiting. B has eight confirmed fixes and one waiting. If B charges **$74.66**, even its worst outcome costs less per fix than A’s best. At **$74.67**, A can win.

| B batch fee ($) | B best ($/fix) | B worst ($/fix) | Outcomes with B cheaper (of 4) |
|---:|---:|---:|---:|
| 72.00 | 8.00 | 9.00 | 4 |
| 74.66 | 8.30 | 9.33 | 4 |
| 74.67 | 8.30 | 9.33 | 3 |

The difference is easiest to see when A finishes with six confirmed fixes and B with eight. At the lower quote, B costs $9.3325 per fix. A costs exactly $28/3 per fix, a little more. At the higher quote, B costs $9.33375. Compare the fractions before rounding. **B wins three of the four possible outcomes at $74.67. There is no basis here for assigning each outcome a probability.**

## What changed during follow-up?

In the [original study](https://a-samadi.com/studies/ai-cost-per-resolution/), B had finished all checks. Here B fixes T10 at hour 348 instead of 192. That is the only change in [the 24 rows](tickets.csv). Both plans must wait until hour 516 for the last result.

At B’s original $72 fee, either plan can still win after A gets a linked request at hour 408. At hour 480, T08 reopens exactly seven days after the fix. That return counts. B now costs less per qualifying fix whatever happens next. The higher quotes above test how far the price could rise at that point.

## Use it for your own trial

Open the downloaded HTML file. The price buttons reset the whole example. Enter the full fixed price for each plan, verified fixes and fixes awaiting follow-up. Count the same issues once per plan. Include failures, human review and rework in each fee. If the fees change as tickets return, reprice each outcome separately.

For row-level checks, extract the ZIP and run Python 3.10 or later in that folder.

```sh
python3 compare_tickets.py tickets.csv --fee-a 56 --fee-b 74.67 --freeze 360 --at 480 --window 168
python3 -m unittest -v
```

Read the [input rules and exact comparison](METHOD.md) and check [all 12 combinations](scenarios.csv). These are fictional cases. The example measures neither customer satisfaction nor actual supplier performance. Prepared with AI assistance, without independent review.
