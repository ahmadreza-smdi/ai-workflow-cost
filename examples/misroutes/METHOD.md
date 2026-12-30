# How to compare the cost of misrouted support tickets

Ahmadreza Samadi · 30 December 2026 · [Question and results](README.md) · [Analysis plan](DESIGN.md)

## Which team does the extra work?

Consider an unrelated question sent to an automatic top-up specialist. If that specialist has to read and forward it, count the mistake at its destination. If instead the cost comes from the correct team having to chase a missing ticket, count the mistake under its reference label. These rules price different tasks. A label is only a stand-in for a queue.

Pick a topic, a rule and a multiplier m. Each correct route costs zero. For each model let E be all its errors and X the subset that qualifies under the chosen rule. The total is

    cost = (E − X) + m × X = E + (m − 1) × X

If both teams incur costs, measure those costs separately. Adding these two totals would count every base error twice.

## How close was the decision?

For automatic top-up, both models sent six relevant requests elsewhere. The cost difference stays at 15 units under the reference rule. At the destination, A received eight unrelated requests and B received four. B saves four additional units relative to A with each one-unit increase in m. They tie when m = 1 + (634 − 619) / (8 − 4) = 4.75. Both then cost 649. At 5 the advantage is just one unit. Changing a single charge by two units could reverse that decision.

The 5× comparison gave 75 wins for A by reference and 69 by destination. Those totals obscure which topics switched. Eight switched from A to B and two from B to A. Count strict switches on matched topics. A tie is separate. The example is the first strict switch by multiplier and then topic name.

## Reproduce the results

Use Python 3.10 or later. No extra libraries are required. Obtain the two unmodified files from the URLs in [the input manifest](inputs.json) and save them in a separate folder. The code checks the SHA-256 values before training. Run from this directory and choose a new output directory.

    python3 -m unittest -v test_misroutes
    python3 misroutes.py /path/to/banking_data rebuilt

Compare rebuilt with the three supplied CSV files. The calculator in Samadi-Routing-Errors.html works directly from the saved counts. Download and open it locally to try other prices or your own counts.

- [topics.csv](topics.csv) gives all error counts and both subsets. A tie threshold is an exact fraction or integer at or above one. The value "none" means no such tie, and "all" means equal costs throughout.
- [comparisons.csv](comparisons.csv) covers 77 topics, four prices and two overlapping samples. Each row includes both rules. The last column is 1 only for a strict reversal.
- [summary.csv](summary.csv) counts winners, ties and reversals. These scenarios reuse the same predictions. The fractions are descriptive and cannot establish the probability of a reversal in a business.

Both classifiers use multinomial naive Bayes, uniform class priors and add-one smoothing. Model A counts lowercased runs of ASCII letters and digits. B also counts adjacent pairs of those tokens. Each ignores features outside its training vocabulary. Scores are rounded to ten decimal places and ties break by label in alphabetical order. The [classification code](paired/reproduce.py) uses 10,003 English training examples. Both models predict the same 3,080 test rows. A disagreement with the supplied label counts as one error.

The second sample excludes every test row whose token sequence occurs more than once. This leaves 3,072 rows and 618 versus 633 errors. For automatic top-up at 5× the destination totals become 650 and 649. We did not retrain the models. This check addresses repetition within the test file only.

## Sources and limits

BANKING77 by Casanueva, Temčinas, Gerz, Henderson and Vulić (2020) · [Paper](https://aclanthology.org/2020.nlp4convai-1.5/) · [Dataset](https://github.com/PolyAI-LDN/task-specific-datasets/tree/57ec275d8078af65b7731c2a98be812d844a6d6b/banking_data) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data were tokenized, classified and aggregated for this analysis. The tables contain derived counts and hypothetical costs. No original requests are included. The MIT license covers the software. Retain the source attribution when reusing the analysis.

The prices are assumptions. We did not measure staff time, service quality, financial loss or customer harm. The benchmark was already familiar to the author. This follow-up used AI assistance and has no independent review.
