# Can an AI result at $7.50 cost more than an $8 manual job?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

Yes. In this fictional example, a team spends $75 retrying 75 failed requests. Ten pass. The cost per recovered request is $7.50, but the team pays $11 more than it would have spent finishing everything by hand.

## Which ten jobs did the AI finish?

Imagine 25 floor plans that cost $16 each to fix and 50 photos that cost $4 each. Doing everything manually costs $600, or $8 per job on average. One retry per request costs $60 for model and tool calls and $15 for 30 minutes of human review at $30 an hour. This includes all 65 failed retries. The original attempt is common to both options and excluded.

| Ten jobs fixed by AI | Manual work avoided | Work left for people | Full bill | Compared with $600 |
| --- | --- | --- | --- | --- |
| 2 plans and 8 photos | $64 | $536 | $611 | $11 more |
| 3 plans and 7 photos | $76 | $524 | $599 | $1 less |

For the first team, the ten fixes replace just $6.40 each on average. For the second, they replace $7.60 each. Swapping one photo for a floor plan changes the value by $12 without changing the success count or the retry fee.

## What should a buyer compare?

Ask the supplier for the IDs and types of the requests that passed. Match each one to the cost you can actually avoid. Add the retry and review bill to the manual work still required. If a specialist must redo an accepted job, do not count that job as a saving.

## Does this happen at other review times?

Across all 44 fictional bills, the cost per recovery stays below $8. The total bill rises in 12 cases, ties in one and falls in 31. Each row below covers eleven mixes of ten fixes, from zero to ten floor plans. These counts describe the selected cases. They cannot estimate how often a business will lose money.

| Review minutes | Dollars per recovery | More expensive | Tied | Cheaper |
| --- | --- | --- | --- | --- |
| 0 | 6.00 | 2 | 0 | 9 |
| 30 | 7.50 | 3 | 0 | 8 |
| 32 | 7.60 | 3 | 1 | 7 |
| 33 | 7.65 | 4 | 0 | 7 |

## Choose the right calculation

- [Which failed tasks should get a second attempt?](../../examples/retry-routing/README.md)
- [Should I subscribe or pay per request?](../../examples/monthly-usage/README.md)
- [What if the two teams leave different tickets unresolved?](../../examples/completion/README.md)
- [Could the same model charge appear twice?](../../otel/README.md)

## Check the arithmetic

[Source bills](../../examples/retry-routing/review-minutes.csv) · [Comparison table](comparison.csv) · [Code](compare_units.py) · [Tests](test_compare_units.py) · [Study and offline calculator](https://a-samadi.com/studies/ai-retry-cost/#routing)

Run these commands from the repository root with Python 3.10 or later. Compare the output with comparison.csv. A positive extra_vs_manual_usd means the retry policy costs more. Cost estimates assume stable prices and the same acceptance rule. Time saved may leave payroll unchanged. Prepared with AI assistance, without independent review.

~~~sh
python3 docs/unit-cost/compare_units.py
python3 -m unittest discover -s docs/unit-cost -v
~~~
