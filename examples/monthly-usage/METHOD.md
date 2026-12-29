# How to compare the two API bills

Ahmadreza Samadi · 29 December 2026 · Version 1.0.0

This is an original arithmetic example with invented demand and quotes. AI assisted in development and translation. No provider, customer or independent reviewer supplied these figures.

## Check the invoice terms first

Use twelve consecutive billing months. The subscription lasts the whole year, including idle months. A fresh quota applies each month. Unused units expire. Extra requests have one price. The other offer has no fixed fee. Both charge for the same set of requests. The examples treat retries as billable and count them separately from initial requests.

Count each billed request once. If a volume export already contains retries, use the combined count as the first column and enter zero for retries. The retry subtotal then carries no information. A monthly aggregate cannot link a retry to an earlier request or tell you whether it produced a successful result.

Use the same currency and billing unit. Exclude taxes, discounts and per-invoice rounding. The example assumes no concurrency limits or penalties for peaks. If the quota is shared across services, allocate it once. These equations do not cover token pricing, rolling balances, per-seat billing, cancellation, vendor-specific retry exemptions or differing quality and staff costs.

## Calculation

Let F be the recurring monthly fee, Q the included requests per month, O the subscription overage rate and P the pay-as-you-go rate. For each month m, N[m] is the sum of initial requests and billed retries. Use nonnegative whole counts.

~~~text
Annual requests    T = sum N[m]
Annual excess      E = sum max(0, N[m] - Q)
Unused allowance   U = sum max(0, Q - N[m])
Subscription bill  S = 12 F + O E
Metered bill       M = P T
Savings              = M - S
~~~

Positive savings favor the subscription. For each month the difference between unused units and excess units equals Q minus requests. Adding those differences gives U - E = 12 Q - T.

If the same allowance could be pooled for a full year, the excess would be max(0, T - 12 Q). The cost of monthly resets is the difference between S and the pooled bill. The identity above reduces this to O multiplied by the smaller of E and U. Only an unused unit matched by a request above quota elsewhere can reduce this bill. Pooling is a hypothetical benchmark. An actual annual contract may have a different fee.

## Which excess counts fit the budget?

Hold T constant. The smallest possible excess is max(0, T - 12 Q), achieved by spreading requests across the months. With no operational capacity limits the largest is max(0, T - Q), achieved by concentrating all requests in one month. These are theoretical bounds. Individual input fields also have a software limit of one billion.

If the minimum bill exceeds M, the subscription cannot match it. If even the maximum is at most M, it is never more expensive. These two tests cover a zero overage rate. In other cases the largest whole number of excess requests that keeps S at or below M is the floor of (M - 12 F) / O. This is a threshold for excess requests at the given annual volume. A tie requires an integer solution.

## Reproduce the seven examples

The fee is $150, Q is 1,000, O is $0.30 and P is $0.20. Every row of [scenarios.csv](scenarios.csv) contains 12,000 requests, including 2,400 retries. Replace two ordinary months at a time with a busy and a quiet month.

| Month | Initial | Retries | All | Unused | Excess |
|---|---:|---:|---:|---:|---:|
| Ordinary | 800 | 200 | 1,000 | 0 | 0 |
| Quiet | 400 | 100 | 500 | 500 | 0 |
| Busy | 1,200 | 300 | 1,500 | 0 | 500 |

Each replacement adds 500 excess requests, 500 unused units and $150. The metered charge stays at $2,400. The seven cases are constructed examples. Their relative frequency says nothing about typical buyers.

The [even](even.csv), [equal-bill](tie.csv) and [seasonal](months.csv) inputs reproduce the first, fifth and last rows. The [Python command](usage.py) takes the file, fee, quota, overage price and metered price in that order. Run the following in the extracted ZIP with Python 3.10 or later.

~~~sh
python3 usage.py months.csv 150 1000 0.30 0.20
python3 reproduce.py
python3 -m unittest -v test_usage
~~~

Both implementations calculate integer millionths of a currency unit. Prices allow up to six decimal places and require a digit before the decimal point. Enter at most ten digits before the decimal point and values from zero to one billion. Western, Persian and Arabic digits and the decimal point or Arabic decimal separator are supported. Grouping and scientific notation are rejected.

The downloaded HTML contains its fonts and code. It makes no requests during calculation. Only explicit links leave the page. The two example prices and the demand patterns are fictional. Use the utility to examine a quote, then verify the actual billing terms.
