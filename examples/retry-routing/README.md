# Should an AI agent retry only some failed requests?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

In this fictional batch the agent fixes 3 of 25 floor plans (12%) and 7 of 50 photos (14%). Correcting a plan by hand costs $16, compared with $4 for a photo. Trying the group with the lower success rate can cost less.

**[Download the offline comparison and tests](https://raw.githubusercontent.com/ahmadreza-smdi/ai-workflow-cost/main/examples/retry-routing/Samadi-Retry-Routing-1.0.zip)** · [CSV](routing.csv) · [Python](routing.py)

Extract the ZIP and open English.html. The three buttons restore the example. All counts and costs are fictional. Prepared with AI assistance, without independent review.

All 75 retries cost $60 before review. Staff spend 30 minutes at $30 an hour checking the results. Including staff who finish the remaining work, retrying everything costs $599. Sending everything to staff costs $600.

Suppose selecting a single group costs $20 per batch. If six minutes of review went to plans, retrying plans alone costs $595. At 14 minutes it ties the $599 bill. At 24 minutes it costs $604. The same ten successes and 30 minutes of total review support different decisions.

## How much can we pay to select the requests?

Subtract the cost of the cheaper single group before the selection fee from the cheaper of retrying everything and retrying nothing. With six minutes on plans the most you can pay to tie is $24. At 24 minutes the limit is $15. Ask for review time by type of work, including failed attempts.

## What can a total hide?

The 44 original bills allow 1,089 ways to split review time in whole minutes between plans and photos. In six of the 44 bills, no one policy is cheapest across every split. In three more, an extra policy can tie while one stays cheapest. These are possible cases, not estimates of how often this happens.

Before the next batch, use groups you can identify before retrying. Check on a separate batch that keeping one group does not change its outcomes or review time. Include any fixed overhead that will remain. Do not retry an action that could repeat a charge or booking.

[Trace the original 44 bills](https://a-samadi.com/studies/ai-retry-cost/#review) · [CSV](review-minutes.csv) · [Method](METHOD.md)

Reproduce with Python 3.10 or later. Compare the output with routing.csv by field. The standard library is sufficient.

~~~sh
python3 routing.py > replay.csv
python3 -m unittest -v
~~~

Ahmadreza Samadi (2026). *Which failed requests should an AI agent retry?* Version 1.0. [Source](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/main/examples/retry-routing)
