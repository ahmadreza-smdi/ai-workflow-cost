# How to compare support offers before every check finishes

Ahmadreza Samadi · 29 December 2026 · [Worked example](README.md)

## Fix the rules before the trial

Use the same issue list, evidence standard, currency, clock and observation period. Count a real correction only when the underlying record supports it. A closed status alone is insufficient. Work out which tickets refer to the same issue before using this tool. Include all agreed costs regardless of how many fixes qualify. The metric leaves any future expense beyond the contract out of scope.

The fictional examples assume a complete log through the observation hour. Incomplete follow-up data can make a fix look successful. Wait for missing data or use an earlier observation hour. After the freeze, no new fixes enter this comparison. A repeat within the window disqualifies the first fix even if another attempt later works.

## What goes in the CSV?

Use one anonymous row per issue per plan in [tickets.csv](tickets.csv). Save UTF-8 CSV with the exact five column names in the same order. Keep any real customer data private. Never publish your own input by accident.

| Column | Meaning |
|---|---|
| issue_id | Same case-sensitive ID for both plans. Start with an ASCII letter or digit. Letters, digits, dot, underscore and hyphen are allowed up to 64 characters. |
| plan | Either A or B. Supply the same nonempty issue set for each. |
| fixed_hour | First documented fix by the freeze hour, inclusive. Leave blank for an issue without one. |
| first_repeat_hour | First later return of that issue. A blank means none observed through the reporting hour. The supplied log runs through hour 516. |
| repeat_type | Use linked for a separate request about the same issue or reopened for a reopened ticket. Leave blank when there is no return. |

Use whole elapsed hours from one origin, 0 to 999999999. These data cannot distinguish multiple events within an hour. Only the first later return matters. Check the log for mistakes before assuming a missing event means no return. The script validates all records, then ignores later events when classifying a snapshot.

The example stops accepting new fixes at hour 360. A repeat at or before 168 hours after a fix disqualifies it if the repeat has already occurred. A fix with no such return counts as confirmed when the reporting hour reaches the end of the window. Until then it is pending. The 168-hour rule is an illustration.

## Decision and price limit

Let the price be the whole batch fee. If five fixes are confirmed and one remains pending, the unit cost ranges from price divided by six to price divided by five. A lower price per confirmed fix is preferable on this measure alone. Report the two counts beside it. A zero denominator has no unit cost. The tool withholds a winner if either plan could finish at zero.

For a strict B win across all combinations, B’s highest unit cost must fall below A’s lowest. Compare whole cents and counts.

```text
fee_B × (clear_A + pending_A) < fee_A × clear_B
largest_fee_B_in_cents = (fee_A × clear_B − 1) // (clear_A + pending_A)
```

Here // means division rounded down. Subtracting one before division excludes an exact tie. Swap the labels to check A. No nonnegative offer can beat a free alternative strictly. The computed limit may exceed the input ceiling. Inputs allow up to 1,000,000 currency units per plan with at most two decimal places and up to 1,000,000 issues per plan. A zero price is valid. The command line returns exact fractions in major currency units and rounds the display half up.

At hour 480, A has five confirmed and one pending. B has eight confirmed and one pending. The strict limit for B is (5600 × 8 − 1) // 6 = 7466 cents. The only outcome in [the price comparison](scenarios.csv) where A wins is six against eight at $74.67. The difference is 1/2400 of a dollar per fix. That tiny margin illustrates rounding risk. Practical decisions may require a larger margin.

The bounds allow any combination of pending outcomes. No independence or probabilities are assumed. If the outcomes must move together, some combinations may be infeasible. A guarantee still holds over any subset, but an undecided result may need further analysis.

## Reproduce the test

Open a terminal in the extracted folder. Use Python 3.10 or later with its standard library.

```sh
python3 compare_tickets.py tickets.csv --fee-a 56 --fee-b 72 --freeze 360 --at 480 --window 168
python3 -m unittest -v
```

Change the observation hour to 360, 408, 480 and 516. With B at $72 the decision reads either, either, B and B. At 480, repeat with 74.66 and 74.67. The decision changes from B to either. A_or_tie and B_or_tie indicate a possible tie without a win for the other plan. The decision tie means the costs are equal throughout. The code zero_possible means at least one plan could finish without any qualifying fix.

[Original study and data](https://a-samadi.com/studies/ai-cost-per-resolution/) · The only record changed for this companion is T10 in plan B. Its fix moved from hour 192 to 348. The higher prices are hypothetical. AI assisted in developing this example. No independent review.
