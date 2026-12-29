# Is an AI API subscription cheaper than pay as you go?

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [فارسی](README.fa.md) · [العربية](README.ar.md)

**The monthly average can point to the wrong plan.** Both teams in this fictional example make 1,000 requests a month on average. One saves $600 a year with a subscription. The other would spend $300 more.

**[Open the offline calculator](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/monthly-usage-v1.0.0/Samadi-AI-Monthly-Usage.html) · [Download code, data and tests](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/monthly-usage-v1.0.0/Samadi-AI-Monthly-Usage-1.0.zip)**

## A quote to test

The subscription costs $150 a month, includes 1,000 requests each month and charges $0.30 per excess request. Unused requests expire. The alternative charges $0.20 per request without a fixed fee. Both teams make 9,600 initial requests and 2,400 billed retries.

| How 12,000 requests arrive | Excess requests | Subscription | Pay as you go | Lower bill |
|---|---:|---:|---:|---|
| 1,000 every month | 0 | $1,800 | $2,400 | Subscription by $600 |
| Four months each at 500, 1,000 and 1,500 | 2,000 | $2,400 | $2,400 | Equal |
| Six months at 500 and six at 1,500 | 3,000 | $2,700 | $2,400 | Pay as you go by $300 |

In the last row, 500 included requests go unused in each quiet month. In each busy month 500 requests cost extra. Those 3,000 excess requests add $900 to the bill. [Compare all seven demand patterns](scenarios.csv).

## Where is the break-even point?

The $2,400 metered bill leaves $600 after twelve $150 fees. That covers exactly 2,000 excess requests at $0.30. At 2,001, the subscription costs $0.30 more. Hold the annual volume fixed when using this threshold. Other prices may change the cheaper option without producing an exact tie.

**Ask before signing** whether unused requests carry forward, which retries count, and when each quota resets. If one offer bills tokens or has different retry rules, price it separately. The [calculation notes](METHOD.md) explain the assumptions.

## Use your own volumes

Open the downloaded HTML file in a browser. Choose a sample first, then replace the four prices and quantities and enter twelve months of initial requests and billed retries. Selecting another example resets all inputs. Type zero for an idle month. If your volume already includes retries, enter the combined count in the first column and zero in the second. The split between initial and repeat requests will then be unavailable.

To check one case with Python 3.10 or later, extract the ZIP, copy [months.csv](months.csv) and run the following in the extracted folder.

~~~sh
python3 usage.py months.csv 150 1000 0.30 0.20
python3 -m unittest -v test_usage
~~~

Both plans are assumed to deliver the same work and quality. This comparison covers API charges alone. For an estimate including review time and acceptance, try [the AI agent cost calculator](https://a-samadi.com/tools/ai-agent-cost-calculator/).

Fictional example by Ahmadreza Samadi. Prepared with AI assistance, without independent review. [Release](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/monthly-usage-v1.0.0) · [Citation (RIS)](citation.ris) · [BibTeX](citation.bib)
