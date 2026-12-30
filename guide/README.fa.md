# کدام بررسی‌های هزینهٔ هوش مصنوعی از داده‌های آزمون یکسان استفاده می‌کنند؟

[احمدرضا صمدی](https://a-samadi.com/about.html) · Ahmadreza Samadi · [English](README.md) · [العربية](README.ar.md)

**شش تحلیل از همان ۳٬۰۸۰ درخواست بانکی استفاده کرده‌اند. مثال‌های مخابراتی پنج تحلیل دیگر هم به همان ۱۱۴ مسئلهٔ شبیه‌سازی‌شده برمی‌گردند. هنگام گزارش تعداد نمونه‌های پشت یک نتیجه، هر مجموعه را یک بار بشمار.**

[مقایسهٔ آفلاین دو نتیجه](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Guide.html) · [ماشین‌حساب هزینهٔ عامل هوش مصنوعی](https://a-samadi.com/tools/ai-agent-cost-calculator/)

## چهار شکست آخر کجا شمرده شده‌اند؟

از ۳۰ مسئله‌ای که مدل GPT-4.1 دو بار حل کرد، چهار مورد در اجرای سوم شکست خورد. از ۲۶ مورد باقی‌مانده چهار مورد در اجرای چهارم شکست خورد. این چهار مورد در شمارش هشت شکست آمده‌اند. جمع دوبارهٔ آن‌ها تعداد شکست‌ها را بیش از واقع نشان می‌دهد.

[آیا دو موفقیت پشت سر هم کافی است؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv) · [اجرای چهارم چه چیزی را آشکار کرد؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/fourth-run.csv)

برای وارد کردن هر ۲۰ ارجاع یکی از قالب‌ها را انتخاب کن. ۱۸ مدخل از ۱۷ انتشار و دو مدخل از یک نسخهٔ ثبت‌شده در گیت آمده‌اند.

[RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.ris) · [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.bib) · [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.csl.json) · [ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Guide-1.0.zip) · [CSV](sources.csv) · [JSON](sources.json)

## منابع اصلی آزمون‌ها

[BANKING77 · Casanueva et al. (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [τ²-bench · Barres et al. (2025)](https://arxiv.org/abs/2506.07982)

گروه‌بندی فقط به مثال‌های این صفحه مربوط است. مجموعه‌داده‌ها کار پژوهشگران اصلی‌اند. صمدی تحلیل‌ها را با کمک هوش مصنوعی آماده کرده است. بررسی مستقل انجام نشده و اعداد بیانگر عملکرد شرکت‌ها نیستند.

## ۳٬۰۸۰ درخواست انگلیسی در آزمون BANKING77

فایل آزمون مشترک است. هر دو از همان ۳٬۰۸۰ درخواست انگلیسی استفاده می‌کنند. زیرمجموعه‌ها، مدل‌ها یا هزینه‌ها ممکن است متفاوت باشند. هر دو تحلیل و منبع اصلی داده را ذکر کن.

### آیا ۳۰۸ درخواست دشوار، نرخ خطای کل را نشان می‌دهند؟

در ۳۰۸ موردی که امتیاز دو گزینه به هم نزدیک‌تر بود، ۲۰۶ پاسخ با برچسب مرجع نخواند. در کل ۳٬۰۸۰ درخواست، ۶۱۹ مغایرت دیده شد.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/plans.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/sources.json)

Samadi, Ahmadreza (2026). [Can you measure AI errors by reviewing the hardest cases?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit) · GitHub · `review-audit-v1.0.0`

### آیا دو صف بازبینی خطاهای یکسانی را پیدا می‌کنند؟

دو صف ۳۵۱تایی فقط ۱۷۹ درخواست مشترک داشتند. انتخاب بر اساس اختلاف دو مدل ۳۹۳ مغایرت را بیرون صف گذاشت. انتخاب بر اساس نزدیکی امتیازها ۳۸۸ مورد را.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/comparisons.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/sources.json)

Samadi, Ahmadreza (2026). [Which support tickets should a person check?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-queues-v1.0.0/examples/disagreement) · GitHub · `review-queues-v1.0.0`

### آیا نمایش ۹۰٫۰٪ برای قبولی کافی است؟

در تقسیم اول، مدل واژه‌محور ۲٬۰۴۰ مورد از ۲٬۲۶۷ درخواست ارجاع‌شده را درست تشخیص داد. حد قبولی ۲٬۰۴۱ بود. ۸۱۳ درخواست دیگر به بازبینی رفت.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/results/policies.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/sources.json)

Samadi, Ahmadreza (2026). [When 90.0% falls short in an AI support trial](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target) · GitHub · `support-target-v1.0.0`

### آیا اشتباه بازبین می‌تواند مدل برنده را عوض کند؟

از میان ۱٬۰۳۸ درخواستی که دست‌کم یک سیستم برای بازبینی فرستاد، جای ۲۵ خطای فرضی تعیین می‌کند مدل دوم ۲۴ پاسخ درست جلو باشد یا یک پاسخ عقب. بازبین واقعی آزمایش نشد.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/comparisons.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/sources.json)

Samadi, Ahmadreza (2026). [Human-in-the-loop AI evaluation for support handoffs](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/handoff-audit-v1.0.0) · GitHub · `handoff-audit-v1.0.0`

### آیا تغییر سهم موضوع‌ها انتخاب مدل را عوض می‌کند؟

مدل اول ۲٬۴۶۱ و مدل دوم ۲٬۴۴۶ پاسخ مطابق با مرجع داشت. پس از دیدن امتیازها، ۶۴ واحد از ۳٬۰۸۰ واحد وزن را به نفع مدل دوم جابه‌جا کردم و رتبه‌ها عوض شد.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/scenarios.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/inputs.json)

Samadi, Ahmadreza (2026). [How to compare two AI models on your own ticket mix](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/routing-mix-v1.0.0/examples/mix) · GitHub · `routing-mix-v1.0.0`

### هزینهٔ ارجاع اشتباه به حساب کدام تیم می‌رود؟

هزینهٔ اصلاح یک موضوع را پنج برابر فرض کردم. در ۱۰ موضوع از ۷۷ موضوع، بسته به اینکه هزینه به حساب تیم درست یا تیم دریافت‌کننده برود، مدل ارزان‌تر تغییر کرد.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/summary.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/inputs.json)

Samadi, Ahmadreza (2026). [Which support team pays for an AI routing error?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/misroutes-v1.0.0) · GitHub · `misroutes-v1.0.0`

## مخابرات · ۱۱۴ مسئلهٔ شبیه‌سازی‌شده

شبیه‌سازی‌ها مشترک‌اند. هر دو مثال از مجموعهٔ ۱۱۴ مسئله استفاده می‌کنند. اجراهای انتخابی می‌توانند متفاوت باشند. مطالعهٔ شناسه‌ها مثال جداگانه‌ای از خرده‌فروشی هم دارد.

### آیا دو موفقیت پشت سر هم کافی است؟

مدل GPT-4.1 در دو اجرای اول ۳۰ مسئله را با موفقیت انجام داد. هشت مورد در دست‌کم یکی از دو اجرای بعدی شکست خوردند.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/sources.json)

Samadi, Ahmadreza (2026). [What does a second test buy for an AI support agent?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) · GitHub · `v0.3.0`

### اجرای چهارم چه چیزی را آشکار کرد؟

مدل GPT-4.1 سه بار پیاپی ۲۶ مسئله را حل کرد و در اجرای چهارم در چهار مورد شکست خورد. این ۲۶ مسئله زیرمجموعهٔ همان ۳۰ مسئله با دو موفقیت بودند.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/fourth-run.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/patterns.csv)

Samadi, Ahmadreza (2026). [Can an AI support agent pass three times and fail on the fourth test?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run) · GitHub · `fc66d74a407a`

### آیا میانگین مثبت یعنی بیشتر تکرارها به‌صرفه‌اند؟

با فرض یک دلار برای هر تلاش و هشت دلار برای هر ارجاع، در ۱۲ جفت اجرای مرتب GPT-4.1 میانگین صرفه‌جویی هر دسته یک دلار بود. در هفت دسته هزینه بیشتر شد.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/pairs.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/sources.json)

Samadi, Ahmadreza (2026). [AI agent retry cost calculator · When does a second attempt pay?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0) · GitHub · `retry-cost-v1.0.0`

### آیا ترتیب دو اجرا اهمیت دارد؟

با فرض یک دلار برای هر تلاش و هشت دلار برای هر ارجاع، در ۵ جفت از ۲۴ جفت با عوض کردن ترتیب اجراها، صرفه‌جویی به زیان تبدیل شد یا برعکس.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/comparisons.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/sources.json)

Samadi, Ahmadreza (2026). [Can an AI retry save money while the total bill rises?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-evidence-v1.0.0) · GitHub · `retry-evidence-v1.0.0`

### آیا ترتیب ردیف‌ها صرفه‌جویی کاذب می‌سازد؟

در دو اجرای اول مخابراتی GPT-4.1، تطبیق با شناسهٔ مسئله ۱۶ دلار زیان نشان داد. تطبیق با شمارهٔ ردیف ظاهراً ۱۰۴ دلار صرفه‌جویی داشت. مثال خرده‌فروشی جداست.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/comparisons.csv) · [دادهٔ ورودی](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/sources.json)

Samadi, Ahmadreza (2026). [Did AI retries save money? Match the task IDs first](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-pairs-v1.0.0) · GitHub · `retry-pairs-v1.0.0`

## مثال‌های فرضی با هزینه‌های نمونه

### کدام درخواست‌ها را دوباره اجرا کنیم؟

با شش دقیقه بازبینی نقشه‌ها، تکرار فقط نقشه‌ها ۵۹۵ دلار و تکرار همهٔ موارد ۵۹۹ دلار هزینه دارد. با ۲۴ دقیقه، هزینهٔ گزینهٔ اول ۶۰۴ دلار می‌شود. کل بازبینی همان ۳۰ دقیقه است.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing/routing.csv)

Samadi, Ahmadreza (2026). [Should an AI agent retry only some failed requests?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing) · GitHub · `fc66d74a407a`

### آیا یک تلاش به سفارش اشتباه نسبت داده شده است؟

انتقال یک تلاش ۶٫۱۰ دلاری، سهم سفارش ردشده را از ۲٫۱۰ به ۸٫۲۰ دلار رساند. جمع هر دو حالت ۱۸٫۴۰ دلار بود. گزارش اولیه را بررسی کن.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-reconciliation-v1.0.0/examples/retry-reconciliation/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-reconciliation-v1.0.0/examples/retry-reconciliation/observations.csv)

Samadi, Ahmadreza (2026). [Which order was charged for an AI retry? Fourteen checks on a fictional workbook](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/retry-reconciliation-v1.0.0/examples/retry-reconciliation) · GitHub · `retry-reconciliation-v1.0.0`

### آیا هم تماس‌ها و هم خلاصهٔ عامل را جمع زده‌ایم؟

با یک بار شمردن مصرف، هزینهٔ هر پیش‌فاکتور پذیرفته‌شده در طرح اول از ۰٫۶۸ به ۰٫۵۰ دلار افتاد. طرح دوم همان ۰٫۶۲ دلار ماند. هر طرح سه پیش‌فاکتور پذیرفته‌شده دارد.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/otel-v1.0.0/otel/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/otel-v1.0.0/otel/scenarios.csv)

Samadi, Ahmadreza (2026). [OpenTelemetry cost per accepted AI task](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/otel-v1.0.0) · GitHub · `otel-v1.0.0`

### آیا میانگین مصرف، اثر انقضای ماهانه را پنهان می‌کند؟

برای سالی ۱۲ هزار درخواست، با مصرف یکنواخت اشتراک ۶۰۰ دلار ارزان‌تر است. با شش ماه شلوغ و شش ماه خلوت و انقضای ماهانهٔ اعتبار، اشتراک ۳۰۰ دلار گران‌تر از پرداخت به اندازهٔ مصرف می‌شود.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/monthly-usage-v1.0.0/examples/monthly-usage/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/monthly-usage-v1.0.0/examples/monthly-usage/scenarios.csv)

Samadi, Ahmadreza (2026). [AI API subscription vs pay as you go: the cost of monthly resets](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/monthly-usage-v1.0.0) · GitHub · `monthly-usage-v1.0.0`

### آیا یک ماه تمدید اعتبار مشکل را حل می‌کند؟

برای همان شش ماه پرمصرف و شش ماه کم‌مصرف، با مصرف اعتبار قدیمی‌تر در اولویت، هزینهٔ سالانه در ۹۲۴ ترتیب ممکن از ۱٬۸۰۰ تا ۲٬۷۰۰ دلار تغییر کرد.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/rollover-v1.0.0/examples/rollover/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/rollover-v1.0.0/examples/rollover/orders.csv)

Samadi, Ahmadreza (2026). [AI API credit rollover and annual cost](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/rollover-v1.0.0) · GitHub · `rollover-v1.0.0`

### آیا دو تأمین‌کننده همان فاکتورها را پذیرفتند؟

هر دو ۸۰ فاکتور از ۱۰۰ فاکتور را پذیرفتند. وضعیت صفر تا ۴۰ فاکتور می‌تواند متفاوت باشد. شناسه‌ها را مقایسه کن.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/all-splits.csv)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0) · GitHub · `v0.2.0`

### اتمام کار در کدام طرح ارزان‌تر است؟

در مثال اصلاح، طرح اول ۲۴ و طرح دوم ۲۰ دلار خرج کرده است. با احتساب کارهای باقیمانده، در هر دو حد هزینهٔ اصلاح مشترک، طرح اول دو دلار ارزان‌تر می‌شود.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/scenarios.csv)

Samadi, Ahmadreza (2026). [AI workflow cost calculator for unfinished cases](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0) · GitHub · `completion-cost-v1.0.0`

### آیا یک سنت در انتخاب پیشنهاد تفاوت ایجاد می‌کند؟

برای پیگیری هفت‌روزه، طرح دوم با قیمت ۷۴٫۶۶ دلار در هر چهار حالت ممکن و با ۷۴٫۶۷ در سه حالت ارزان‌تر است. هزینهٔ هر مورد حل‌شده ممکن است برای هر دو قیمت ۹٫۳۳ دلار نمایش داده شود.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/scenarios.csv)

Samadi, Ahmadreza (2026). [AI support cost per resolved ticket with follow-up pending](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0) · GitHub · `resolution-cost-v1.0.0`

## نرم‌افزار و قاعدهٔ شمارش

### هزینهٔ هر نتیجهٔ پذیرفته‌شده چقدر است؟

هزینهٔ کل تلاش‌ها با احتساب بازبینی و شکست‌ها را بر تعداد نتایج پذیرفته‌شدهٔ یکتا تقسیم کن. اگر هیچ نتیجه‌ای پذیرفته نشود این نسبت تعریف نمی‌شود.

[مطالعه](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/README.md) · [شواهد](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/workflow_cost.py)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.3.0) · GitHub · `v0.3.0`
