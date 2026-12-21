# Reproduce the retest comparison

[Study](README.md) · [Plan written before counting](DESIGN.md) · [Pinned inputs](sources.json) · [All splits](splits.csv)

## For your own tasks

The calculator in `index.html` needs only counts. The Python tool also shows sensitivity to the choice of runs. Run these commands from this folder or the extracted ZIP with Python 3.10 or later. No installation or network connection is required for the calculation.

```sh
python3 -B retest.py --cases sample.csv
python3 -B retest.py --cases sample.csv --splits
python3 -B -m unittest -v test_retest
```

Make a local copy of [sample.csv](sample.csv) and replace its fictional rows. Use a unique anonymous task key and four binary scores in order. A score of 1 means pass and 0 means fail. Keep trial labels consistent across tasks. Do not mix versions, change the acceptance rule mid-test, skip difficult tasks or fill in missing scores. The tool rejects malformed scores and duplicate keys. It cannot detect an omitted task without a separate roster. The output contains aggregate counts and rates. A zero denominator yields `NA`.

In the sample, 13 of the 24 calls passed. Across the 12 splits there were 21 flags among 39 clearances under A and 14 among 26 under B. Both rates are 53.85%. Six withheld decisions would have passed both checks.

## Reproduce the historical analysis

[Barres et al.](https://arxiv.org/abs/2506.07982) evaluated simulated agents and users. An [earlier public discussion of run variation](https://github.com/sierra-research/tau2-bench/issues/540) points to the archived trial files. Our question concerns the work required by a rule that retests every first pass. The [archive note](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final) explains why the original telecom tasks were chosen over airline and retail.

The [manifest](sources.json) lists the four original files, their byte counts, Git blob IDs and SHA-256 checksums. Download those four URLs into a separate folder called `inputs`, preserving the original filenames. Allow about 167 MB for the files. Treat the raw files as benchmark material. Keep them out of training data. No task content or transcripts are bundled here.

```sh
python3 -B retest.py --verify inputs
```

This verifies the bytes before reading the outcomes. It requires the same 114 task definitions and exactly four labeled trials per task in each file. All 1,824 calls had binary scores. The only recorded stops were `user_stop` and `max_steps`. Recorded grades are taken as given. The script compares fresh results with [the summary](results.csv), [the 48 splits](splits.csv) and [the sensitivity table](sensitivity.csv). It writes no files.

## Count the decisions

Choose one of four trials as the first screen and one of three remaining trials as the second. Hold the other two fixed. These are replay choices, with no chronological interpretation. Rule A screens every task once and ignores the second trial. Rule B retests each first pass and requires a second pass. A flag is a cleared task with one or more failures in the two checks.

For one task with exactly `k` passes, count the 12 possible ordered choices. Each passing first trial occurs three times. Any ordered pair of passes clears rule B.

| Passes k | Cleared A | Flagged A | Cleared B | Flagged B | Flags removed | Withheld despite passing both checks |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 3 | 3 | 0 | 0 | 3 | 0 |
| 2 | 6 | 6 | 2 | 2 | 4 | 0 |
| 3 | 9 | 6 | 6 | 6 | 0 | 3 |
| 4 | 12 | 0 | 12 | 0 | 0 | 0 |

**The three-pass row explains the tradeoff.** If the only failure occurs in the second screen, both checks pass. If it occurs in the checks, the task passes both screens. Retesting this group removes no flags under this definition. It still costs nine calls and withholds three otherwise clean decisions per task across the 12 choices.

Multiply each row by the number of tasks with that many passes and add each column. The calculator uses these counts. Python enumerates the individual choices. For either rule, divide its flagged total by its cleared total. The second rule costs one extra test for each rule A clearance. Divide those extra calls by the difference in flag counts. Reversing the screens preserves rule B, so each of its six unordered pairs occurs twice. Rule A can change on reversal. Split ranges use only defined percentages.

## Rebuild the download

Run `python3 -B build.py` from the extracted kit to produce a fresh ZIP. The script takes the files listed in its source and the MIT licence. It refuses to overwrite an existing ZIP.

## Interpretation

Four runs cannot establish the chance of success in a new setting. Task difficulty, the simulated user, agent choices and grading all affect the result. The same four trial seeds recur within a file. There is no assumption of independent observations. Differences between configurations may reflect implementation choices. The mini file carries a different source revision and the label `base`. The other three carry `default`. This is a within-file exercise.

The additional step-limit calculation came after inspecting the recorded stop reasons. It excludes all four runs for any task with at least one step-limit stop, separately per file. This can systematically exclude harder tasks. No other filter changes. There is no production pricing, ground-truth adjudication or claim that a withheld task would cause harm.

Original analysis and software by [Ahmadreza Samadi](https://a-samadi.com/about.html), with AI assistance. The repository MIT licence covers this contribution. The upstream project retains its own [licence](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/LICENSE).
