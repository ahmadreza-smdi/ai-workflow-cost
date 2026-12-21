# Does a second pass buy enough evidence?

Analysis plan by Ahmadreza Samadi · 21 December 2026

Written before counting the outcomes. This local plan was not registered with an outside service.

## Source and selection

Use the [original June 2025 τ²-bench archive](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final) at commit `9daa383b5fe51615248e320759c86a9e100ba5fa`. The archive note flags changes to airline and retail. Limit the question to simulated telecom support, without the separate workflow variant or operator and no-user ablations. Take **every** direct JSON file with `_telecom_default_` or `_telecom_base_` and suffix `gpt-4.1-2025-04-14_4trials.json`. Keep the four files separate. Never infer a model ranking or generalize to customers.

Use only recorded binary rewards. Check exactly one result per task per trial, common trial labels, a complete roster and no unscored calls or infrastructure failures. Report any discrepancy. Do not repair scores or replace missing results with a zero. Do not publish tasks, conversations or individual outcomes.

## Decision and comparison

A team tests a set of support scenarios. Should it spend one more test on each initial success before clearing the scenario? Compare two rules using the same two held-out trials.

1. Choose a first trial and a distinct second trial. The remaining two form the check. Treat four trial labels as interchangeable for this exercise. They do not represent a timeline.
2. Rule A clears each task that passes the first trial. Rule B retests those tasks and clears only double passes. A flag means at least one of the held-out pair failed. Record how many cleared tasks are flagged under each rule.
3. Primary measure for each file is flagged double passes divided by all double passes across all 12 ordered choices. Also show the full range over choices, with denominators. A zero denominator means undefined.
4. Record the screening workload, flags removed and extra cases withheld despite two held-out passes. Report additional screening calls per flag removed, using sums across choices. A single additional test counts as one unit regardless of duration. Exclude both held-out runs from screening cost. No monetary prices, claims about recovered revenue or human review times.
5. Provide counts by total passes from zero through four, plus a small example and reusable calculator. Check the enumeration independently from these counts. Keep the per-choice counts so the averaging can be audited.

Reuse across choices creates dependent observations. Do not attach independent-sample confidence intervals or interpret any contrast as a causal effect. Even four passes do not certify a task as safe. The held-out check is a diagnostic on historical runs, not a forecast of harm.
