# Can an AI retry go to the wrong order without changing the total?

In Ahmadreza Samadi’s fictional example, **one $6.10 retry moved to the wrong order**. The batch still cost $18.40. The cost per accepted result stayed at $9.20. But the amount attributed to the rejected order jumped from $2.10 to $8.20.

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [Download the workbook, log and Python checker](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-reconciliation-v1.0.0/Samadi-Retry-Reconciliation-1.0.zip) · [فارسی](README.fa.md) · [العربية](README.ar.md)

## Check the result in one minute

The workbook lists three orders. On the Attempts sheet, row 11 is the second AI attempt for the first order. Its cost is $0.10 for the model plus 15 minutes at $24 an hour. Only the third order was rejected by the AI workflow.

| Value in `Attempts!B11` | AI cost per accepted result | Cost assigned to the rejected order | Compared with the original log |
| --- | ---: | ---: | --- |
| `record-1` | $9.20 | $2.10 | Matches |
| `record-2` | $9.20 | $2.10 | Wrong order |
| `record-3` | $9.20 | $8.20 | Wrong order |

The second row is easy to miss. Both orders were accepted. Even the amount assigned to the rejected order stayed the same. Ask the supplier to match each attempt to its order in a separate log before trusting the cost breakdown.

## Run the offline check

Download and extract the ZIP. Use a terminal in the extracted folder with Python 3.10 or later. No package installation is needed. The first command checks the unchanged example. The second runs the 14 substitutions in memory.

```sh
python3 -B check_workbook.py AI-Workflow-Experiment.xlsx --log sample.csv
python3 -B replay.py
```

For a personal copy of this template, replace both filenames in the first command. Supply a separate UTF-8 CSV using the seven columns in [the fictional log](sample.csv). The combination of workflow, result ID and attempt ID must identify one row. Include every attempt, including failures. Enter zero explicitly for a known zero charge. Keep identifiers as text and match spelling and case exactly. Use one currency and the same period.

- `rows-only` means the rows passed internal checks. Without `--log`, a different valid order can still pass.
- `log-matched` means the keys, three non-labor amounts and labor minutes matched the supplied CSV. Check the two hourly rates and final outcomes separately.
- `stop` withholds the totals. Compare the indicated sheet row or CSV record with its source. CSV record 1 is the header. Check omissions before deleting or changing anything.

Use a trusted local copy. Do not upload real orders or attach private files to an issue. The program reads the saved input cells directly and does not execute workbook formulas. It requires the original English headers, a closed batch, up to 10 results and 30 attempts. It checks populated input cells beyond those ranges, including hidden rows. File size and format limits apply. See [the method](METHOD.md) before relying on a check.

## What did the test measure?

Each of seven attempt rows had two other possible orders. In 14 separate trials the original workbook reported an input problem 12 times. Both changes to B11 passed. The tool found all 14 differences when it compared the rows with the unchanged fictional log. These deliberately constructed cases do not estimate how often mistakes occur. Formula results were observed in Artifact Tool. Native Excel and Google Sheets remain unverified.

[All 14 observations](observations.csv) · [Citation](CITATION.cff) · [MIT](LICENSE)

Prepared with AI assistance.
