# Separating the human review bill

Ahmadreza Samadi · Version 1.0 · Fictional example

## Scope

The [earlier bill](https://a-samadi.com/studies/ai-retry-cost/#review) prices one extra attempt on each of 75 failures. This extension compares retrying one group with retrying both or neither. No customer data, model run, measured review time or independent human review enters this calculation. Prepared with AI assistance.

The group of each request is known before any retry. The fixes and review times in the input describe a previous trial when **both** groups received a retry. The ten fixes are not a promise of ten successes after selection. When plans alone get a second attempt, the example recovers three plans by AI and sends all 50 photos and the other 22 plans to people. The acceptance rule is constant. Each job is counted once.

## Four complete bills

Each full batch contains 25 plans and 50 photos. The common first attempt is excluded. Prices are in US dollars. Plan repairs cost $16 and photo repairs cost $4. An extra AI attempt costs $0.80 before review. Staff earn $30 an hour for checking attempts, including those that fail. Each single-group policy pays one flat $20 fee to identify and route the batch. Neither full policy pays that fee.

Let k be the number of plans among ten fixes. Of m minutes spent reviewing all retries, t minutes went to plans. Review costs $0.50 per minute.

| Policy | Bill for completing all 75 jobs |
|---|---|
| Manual only | 25 × 16 + 50 × 4 |
| Both groups | (25 − k) × 16 + (40 + k) × 4 + 75 × 0.80 + 0.50 × m |
| Plans only | (25 − k) × 16 + 50 × 4 + 25 × 0.80 + 0.50 × t + 20 |
| Photos only | 25 × 16 + (40 + k) × 4 + 50 × 0.80 + 0.50 × (m − t) + 20 |

For k = 3 and m = 30, the respective bills are 600, 599, 592 + 0.50 × t and 647 − 0.50 × t. At t = 14 the plans-only bill ties the both-groups bill. A decision based on the 12% and 14% recovery rates alone overlooks the cost of the work avoided.

## Replay and read the columns

[review-minutes.csv](https://a-samadi.com/studies/ai-retry-cost/review-minutes.csv) contains all 11 possible mixes for each of four review totals. Assigning every whole-minute split, including zero and all minutes on plans, gives 11 × (1 + 31 + 33 + 34) = 1,089 rows. These include extremes for sensitivity testing. Do not treat them as equally probable. The 44 original bills are not independent observations.

- The first five columns identify the mix and minutes. The next five give the assumed routing fee and complete policy bills. All costs use the same currency.
- `best` lists all lowest-cost policies, joined with a plus sign. Group by `plan_fixes` and `review_minutes`. Intersect the sets of winners across the splits within each bill. In six groups the intersection is empty. These have three or four fixed plans and a total of 30, 32 or 33 minutes. Three more groups with five fixed plans have a tie at the edge, with plans always among the winners.
- `fee_at_parity_usd` is the cheaper full bill minus the cheaper single-group bill before its fee. At this fee selecting one group ties the better full policy. A blank means even free selection costs more. A zero is an actual tie at zero fee.
- `saving_vs_full_options_usd` subtracts the best bill among all four policies from the cheaper full bill. It cannot be negative because both full policies remain available.

The Python replay compares exact fractions of a cent. The standalone calculator supports hundredths of a minute and compares exact values before rounding the display to cents. Rounded bills may look identical even when one is cheaper. No file leaves the device when calculating. Opening a source link requires internet access.

## What to verify on a new batch

Measure review time and acceptance by the group assigned before retrying. Apply the same acceptance rule to both groups. Include any overhead for screening all jobs and any costs that remain even when a group is excluded. The worked model assumes no shared fixed review time, stable group outcomes, and no change in manual repair prices. If routing changes the work, test the proposed policy separately before adopting it. A lower modeled cost need not reduce payroll.
