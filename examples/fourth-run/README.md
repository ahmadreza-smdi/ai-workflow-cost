# Can an AI support agent pass three times and fail on the fourth test?

Ahmadreza Samadi · 30 December 2026 · 1.0 · [Vendor scorecard](https://a-samadi.com/studies/ai-vendor-scorecard/)

[Download Fourth.html](https://raw.githubusercontent.com/ahmadreza-smdi/ai-workflow-cost/main/examples/fourth-run/Fourth.html) and open it locally. Choose a configuration and swap the two remaining checks. Select the last menu option for a six-task example or paste one four-run sheet. Only use anonymous task codes. The input is processed locally and the tool does not save it. A correct file format cannot establish whether the roster is complete. Compare the IDs with a separate plan.

فارسی · برای [مطالعهٔ فارسی](https://a-samadi.com/fa/studies/ai-vendor-scorecard/) یا آزمایش داده‌های خودتان، فایل Fourth.html را باز کنید و «فارسی» را بزنید. ستون‌های صفر تا سه به ترتیب با اجراهای یک تا چهار در ابزار متناظرند. برای هر کار یک ردیف با شناسهٔ ناشناس لازم است.

العربية · افتح Fourth.html واختر العربية لتجربة بياناتك. تقابل الأعمدة من صفر إلى ثلاثة مرات التشغيل من واحد إلى أربعة. استخدم صفًا واحدًا لكل مهمة ومعرّفًا مجهول الهوية. [الشرح بالعربية](https://a-samadi.com/ar/studies/ai-vendor-scorecard/)

## A worked example

Take the GPT-4.1 simulation in recorded order. Of 114 tasks, 30 passed the first two runs. Among those 30, one failed both remaining checks, three failed only the third, four failed only the fourth and 22 passed both. If the third check is the last one shown to a buyer, 26 tasks still look good. Four of those 26 failed the reserved run (15.38%). All eight failures among the 30 include four already seen on the third check.

Reserve run 3 instead of run 4. Five of the 30 now fail the next check. Three of the 25 remaining tasks fail the last one (12%). Before seeing scores, agree which runs are for selection and which ones to hold back. Ask for the same task IDs and every recorded result, even if a run fails.

## Reproduce the 48 comparisons

Run Python 3.10 or later in this folder. No installation, network access or model calls are needed.

    python3 replay.py
    python3 -m unittest -v test_replay

The script reads patterns.csv and prints fourth-run.csv. Keep pass_mask as four characters so leading zeros survive. Each digit represents a run from left to right. A 1 is a pass and a 0 is a failure under the recorded grading rule. The input uses columns trial_0 to trial_3 for run labels 1 through 4 in the reader and output.

Select two runs for the first check. Require both to pass. There are six possible pairs and two choices for the reserved run per pair. Reversing the first two runs makes no difference. Four configurations give 48 rows. The order is an analysis choice, not a calendar sequence. These are repeated measurements of the same 114 simulated telecom tasks. Do not add rows together as separate tasks.

The denominator for the last column is passed_first_three. Its numerator is failed_last_only. The ratio is undefined with no three-pass cases. Holding the last run fixed gives the same final fraction for all three choices of first pair. For GPT-4.1 there were 2, 3, 3 or 4 last failures depending on which run was reserved. The raw counts do not estimate future customer risk. A model comparison would need a separate design.

## Sources and citation

- Victor Barres and colleagues, [τ²-Bench](https://arxiv.org/abs/2506.07982), 2025, provided the benchmark. [Original files and checksums](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/657ab1e62a5e04168c88f495a1d2d6c5c6566cb5/references/sources.json).
- Ahmadreza Samadi prepared the [aggregate pass patterns](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/657ab1e62a5e04168c88f495a1d2d6c5c6566cb5/references/patterns.csv) and [input notes](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/657ab1e62a5e04168c88f495a1d2d6c5c6566cb5/references/METHOD.md). The raw simulation logs are excluded. Compare with the [earlier two-pass analysis](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest).
- Cite the new calculation as Ahmadreza Samadi (2026), *Can an AI support agent pass three times and fail on the fourth test?*, version 1.0. Use the supplied RIS file for this comparison and credit the original benchmark separately.

This is an exploratory follow-up prepared with AI assistance after inspecting the earlier data. No independent review or endorsement. The example is separate from the fictional supplier trial in the vendor scorecard.
