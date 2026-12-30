# How to compare AI evaluation runs by task ID

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [Study](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md)

## Reproduce the comparison

Use Python 3.10 or later in this directory. The scripts use the standard library and read local files. The [calculator](Samadi-Retry-Pairs.html) also works offline.

    python3 pair.py
    python3 -m unittest -v test_pair
    python3 pair.py --compare first.csv second.csv
    python3 pair.py --compare first.csv second.csv --retry-cents 125 --handoff-cents 900

The first command writes [comparisons.csv](comparisons.csv) to standard output from [trials.csv](trials.csv). The command with two files writes one summary. No request text or ID is printed. The supplied four-task files are fictional and a check of order sensitivity.

The two custom files must use UTF-8, the exact header task_id,pass and one task per line. Use 1 for a pass and 0 for a failure under a fixed rule. Use 1–5,000 distinct anonymous codes per file. Use 1–64 ASCII letters, digits, dots, underscores or hyphens, beginning with a letter or digit. No quotes, spaces or thousands separators. Treat codes as text. 01 and 1 differ. Both sets must match. Prices are whole US cents from 0 to 9999999. A browser displays dollars.

Use a separate local key table to map the full ID including domain and version to a short code. Check it is one to one before splitting files. Do not truncate long keys or renumber after sorting. The tool cannot detect two equally incomplete rosters, a revised scenario or a code reassigned to a different task. Compare both exports with your source roster and verify the grading rule.

## Inputs and sequence

[Victor Barres et al., τ²-Bench (2025)](https://arxiv.org/abs/2506.07982) · [Original archive](https://github.com/sierra-research/tau2-bench/tree/9daa383b5fe51615248e320759c86a9e100ba5fa/data/tau2/results/final) · [Eight URLs and SHA-256 checksums](sources.json) · [Original licence](Sierra-LICENSE.txt)

To regenerate every public row from the original records, place the eight exact files listed in sources.json in one local folder under their original names. Run the following command with that folder in place of inputs. It compares all 3,648 reduced rows byte for byte with trials.csv and writes the 96 comparisons to standard output.

    python3 pair.py --verify inputs

The sample uses all four retail and all four telecom files for the listed agent configurations with the archived GPT-4.1 user simulator. Each domain has 114 distinct tasks attempted four times per configuration. The tasks recur. The configurations differ and these calculations do not compare model quality. We keep the original binary reward, including 36 max-step stops in telecom. No conversations or task descriptions are redistributed.

For each domain we verified identical task definitions across the four files. The two domains shared zero exact task IDs. Within each domain the tool assigns aliases R001–R114 or T001–T114 by sorting the full ID strings lexicographically, once for the whole roster. **These local aliases are not cross-study IDs.** Do not reuse the numbering in a different project. Filtering the original simulations array to a specific trial preserves its stored order. Position is the one-based row within that filtered trial. Trial numbers here are one-based. Subtract one to compare with the original files and the [earlier telecom table](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/c096ee099f8fc2f37ebefce9fd5d54820fe1773e/examples/retry-cost/pairs.csv). All 48 ID-based telecom pairs reproduce the earlier recoveries and savings without a separate review charge.

## What changes in a row join?

Within one domain and configuration, pick one of four trials for the first attempt and any of the other three for the retry. This is hypothetical replay. It ignores timing, access to prior failures, review overhead and changes to a live agent or grading policy. The two directions of a pair are related. Do not pool the 96 rows as independent trials or extrapolate an error rate.

- **id** follows the exact task from the first trial into the second. **row** deliberately substitutes the task at the same position in the other trial. The latter is a diagnostic of a possible downstream analysis mistake. It is not a defect reported by the benchmark team.
- **displaced** counts different IDs at the same positions. **wrong_score** counts first tasks receiving a different second score under the row method. Two different tasks can have the same binary result.
- **fixed** counts failures followed by a pass. **lost** counts passes followed by failure. First passes plus fixed minus lost equals second passes under both methods. Those totals cannot verify the pairing.
- **direct_cents** is the number of first failures times the human fee. **bill_cents** charges the retry fee on every first failure, plus the human fee on each unresolved failure. **saving_cents** subtracts this bill from direct handoff cost. Positive values save money. Only opposite nonzero signs count as a reversal.

### SQL check

After importing trials.csv as trials, run this twice for the worked example. First join on task_id. Then replace only the last join condition with b.position = a.position to see the deliberately unsafe result. Always retain both domain and configuration.

    SELECT COUNT(*) AS paired,
           SUM(CASE WHEN a.passed = 0 AND b.passed = 1 THEN 1 ELSE 0 END) AS fixed
    FROM trials AS a
    JOIN trials AS b ON a.domain = b.domain AND a.configuration = b.configuration
      AND b.task_id = a.task_id
    WHERE a.domain = 'telecom' AND a.configuration = 'gpt-4.1-2025-04-14'
      AND a.trial = 1 AND b.trial = 2

Expect 114 pairs and 7 recoveries with ID matching, 114 and 22 with positional matching. Check uniqueness and coverage before using this query with other exports.

## Scope of the finding

This exploratory follow-up started with cross-domain IDs. After looking at the formats I checked within-trial order. I added the cost comparison after observing the first two trials and used the prior study's $1 and $8 illustration. These are assumed prices. Neither the order nor the bill represents an observed deployment. No independent review. AI assisted the analysis and writing. Credit this comparison separately from the benchmark.
