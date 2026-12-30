# أي دراسات تكاليف الذكاء الاصطناعي تستخدم بيانات الاختبار نفسها؟

[أحمدرضا صمدي](https://a-samadi.com/about.html) · Ahmadreza Samadi · [English](README.md) · [فارسی](README.fa.md)

**تستخدم ستة تحليلات الطلبات المصرفية ذاتها وعددها ٣٬٠٨٠. وتعتمد أمثلة الاتصالات في خمسة تحليلات أخرى على ١١٤ مهمة محاكاة مشتركة. عند ذكر عدد الحالات التي يستند إليها استنتاجك، احسب كل مجموعة مرة واحدة.**

[قارن أي نتيجتين دون اتصال](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Guide.html) · [حاسبة تكلفة وكيل الذكاء الاصطناعي](https://a-samadi.com/tools/ai-agent-cost-calculator/)

## أين احتُسبت الإخفاقات الأربعة الأخيرة؟

من المهام الثلاثين التي نجح فيها GPT-4.1 مرتين، أخفق في أربع في الجولة الثالثة. ومن الـ٢٦ الباقية أخفق في أربع في الجولة الرابعة. هذه الأربع محسوبة ضمن الثماني، وإضافتها مرة أخرى تضاعف عدّها.

[هل يكفي النجاح في محاولتين متتاليتين؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv) · [ماذا كشف الاختبار الرابع؟](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/fourth-run.csv)

لاستيراد المراجع العشرين اختر صيغة واحدة. هناك ١٨ مدخلًا من ١٧ إصدارًا ومدخلان مرتبطان بنسخة محددة في مستودع الشفرة.

[RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.ris) · [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.bib) · [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Sources.csl.json) · [ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/cost-sources-v1.0.0/Samadi-AI-Cost-Guide-1.0.zip) · [CSV](sources.csv) · [JSON](sources.json)

## مصادر الاختبارات الأصلية

[BANKING77 · Casanueva et al. (2020)](https://aclanthology.org/2020.nlp4convai-1.5/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [τ²-bench · Barres et al. (2025)](https://arxiv.org/abs/2506.07982)

يخص التصنيف الأمثلة المعروضة هنا فقط. أعدّ الباحثون الأصليون مجموعات الاختبار، وأجرى صمدي التحليلات بمساعدة الذكاء الاصطناعي. لم تُراجع بصورة مستقلة ولا تعبّر عن أداء شركات.

## ٣٬٠٨٠ طلبًا بالإنجليزية من اختبار BANKING77

ملف الاختبار مشترك. يستند التحليلان إلى الطلبات الإنجليزية نفسها وعددها ٣٬٠٨٠. قد تختلف العينات الفرعية أو النماذج أو التكاليف. اذكر التحليلين ومصدر البيانات.

### هل تكشف أصعب ٣٠٨ طلبات عن معدل الخطأ العام؟

خالفت النتيجة التصنيف المرجعي في ٢٠٦ من الحالات الـ٣٠٨ ذات أصغر فارق بين الخيارين، وفي ٦١٩ من إجمالي ٣٬٠٨٠ طلبًا.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/plans.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/sources.json)

Samadi, Ahmadreza (2026). [Can you measure AI errors by reviewing the hardest cases?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit) · GitHub · `review-audit-v1.0.0`

### هل تكشف قائمتا المراجعة الأخطاء نفسها؟

ضمت كل قائمة ٣٥١ طلبًا، منها ١٧٩ فقط مشتركة. بقيت ٣٩٣ مخالفة خارج قائمة اختلاف النموذجين و٣٨٨ خارج قائمة تقارب الدرجات.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/comparisons.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-queues-v1.0.0/examples/disagreement/sources.json)

Samadi, Ahmadreza (2026). [Which support tickets should a person check?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-queues-v1.0.0/examples/disagreement) · GitHub · `review-queues-v1.0.0`

### هل تكفي نسبة ٩٠٫٠٪ المعروضة لبلوغ الهدف؟

في التقسيم الأول أصاب نموذج الكلمات في ٢٬٠٤٠ من ٢٬٢٦٧ طلبًا وجّهها آليًا. تطلب النجاح ٢٬٠٤١ إصابة. أُحيلت ٨١٣ حالة أخرى إلى المراجعة.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/results/policies.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/sources.json)

Samadi, Ahmadreza (2026). [When 90.0% falls short in an AI support trial](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target) · GitHub · `support-target-v1.0.0`

### هل تغيّر أخطاء المراجع النظام الفائز؟

ضمن ١٬٠٣٨ طلبًا أحالها نظام واحد على الأقل، قد تجعل ٢٥ غلطة افتراضية النظام الثاني يتقدم بـ٢٤ قرارًا صحيحًا أو يتأخر بقرار واحد. لم نختبر مراجعين فعليين.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/comparisons.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/handoff-audit-v1.0.0/examples/handoffs/sources.json)

Samadi, Ahmadreza (2026). [Human-in-the-loop AI evaluation for support handoffs](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/handoff-audit-v1.0.0) · GitHub · `handoff-audit-v1.0.0`

### هل يؤثر توزيع المواضيع في اختيار النموذج؟

طابق النموذج الأول ٢٬٤٦١ تصنيفًا والثاني ٢٬٤٤٦. انعكس الترتيب حين نقلت ٦٤ من ٣٬٠٨٠ وحدة وزن لصالح الثاني بعد الاطلاع على النتائج.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/scenarios.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/routing-mix-v1.0.0/examples/mix/inputs.json)

Samadi, Ahmadreza (2026). [How to compare two AI models on your own ticket mix](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/routing-mix-v1.0.0/examples/mix) · GitHub · `routing-mix-v1.0.0`

### أي فريق يتحمل تكلفة التوجيه الخاطئ؟

افترضت أن تكلفة التصحيح لموضوع واحد تبلغ خمسة أضعاف المعتاد. اختلف النموذج الأقل كلفة في ١٠ من ٧٧ موضوعًا حسب إسناد التكلفة للفريق المقصود أو المستلم.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/summary.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/misroutes-v1.0.0/examples/misroutes/inputs.json)

Samadi, Ahmadreza (2026). [Which support team pays for an AI routing error?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/misroutes-v1.0.0) · GitHub · `misroutes-v1.0.0`

## الاتصالات · ١١٤ مهمة محاكاة

المحاكاة مشتركة. يستخدم المثالان المجموعة نفسها من ١١٤ مهمة، وقد تختلف الجولات المختارة. تتناول دراسة المعرّفات أيضًا مثالًا منفصلًا من قطاع التجزئة.

### هل يكفي النجاح في محاولتين متتاليتين؟

نجح GPT-4.1 في أول جولتين في ٣٠ مهمة. أخفق في ثمانٍ منها في جولة واحدة على الأقل من الجولتين الباقيتين.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/sources.json)

Samadi, Ahmadreza (2026). [What does a second test buy for an AI support agent?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest) · GitHub · `v0.3.0`

### ماذا كشف الاختبار الرابع؟

من أصل ٢٦ مهمة نجح فيها GPT-4.1 ثلاث مرات متتالية، أخفق في أربع في الجولة الرابعة. هذه المهام جزء من الثلاثين التي اجتازت جولتين.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/fourth-run.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run/patterns.csv)

Samadi, Ahmadreza (2026). [Can an AI support agent pass three times and fail on the fourth test?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/fourth-run) · GitHub · `fc66d74a407a`

### هل يعني متوسط التوفير أن أغلب الدفعات أقل كلفة؟

بتكلفة مفترضة قدرها دولار للمحاولة وثمانية للإحالة، بلغ متوسط التوفير دولارًا للدفعة عبر ١٢ زوجًا مرتبًا من جولات GPT-4.1. زادت التكلفة في سبع دفعات.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/pairs.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/sources.json)

Samadi, Ahmadreza (2026). [AI agent retry cost calculator · When does a second attempt pay?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0) · GitHub · `retry-cost-v1.0.0`

### هل يهم ترتيب الجولتين؟

عند افتراض دولار للمحاولة وثمانية للإحالة، تحوّل التوفير إلى خسارة أو العكس في ٥ من ٢٤ زوجًا عند عكس الترتيب.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/comparisons.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/sources.json)

Samadi, Ahmadreza (2026). [Can an AI retry save money while the total bill rises?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-evidence-v1.0.0) · GitHub · `retry-evidence-v1.0.0`

### هل يوحي ترتيب الصفوف بتوفير وهمي؟

في أول جولتين للاتصالات مع GPT-4.1، أظهرت المطابقة بمعرّف المهمة خسارة ١٦ دولارًا. أوحت المطابقة بالصف بتوفير ١٠٤ دولارات. مثال التجزئة منفصل.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/comparisons.csv) · [المدخلات](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-pairs-v1.0.0/examples/retry-pairs/sources.json)

Samadi, Ahmadreza (2026). [Did AI retries save money? Match the task IDs first](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-pairs-v1.0.0) · GitHub · `retry-pairs-v1.0.0`

## أمثلة افتراضية بتكاليف توضيحية

### أي الطلبات نعيد تنفيذها؟

تكلف إعادة المخططات وحدها ٥٩٥ دولارًا عند تخصيص ست دقائق لمراجعتها، مقابل ٥٩٩ لإعادة الكل. عند تخصيص ٢٤ دقيقة ترتفع الأولى إلى ٦٠٤ دولارات. إجمالي المراجعة ٣٠ دقيقة.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing/routing.csv)

Samadi, Ahmadreza (2026). [Should an AI agent retry only some failed requests?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/fc66d74a407ac15a2899b3c767d39b3b00a23999/examples/retry-routing) · GitHub · `fc66d74a407a`

### هل نُسبت المحاولة إلى طلب آخر؟

نقل محاولة كلفتها ٦٫١٠ دولارات رفع حصة الطلب المرفوض من ٢٫١٠ إلى ٨٫٢٠. بقي الإجمالي ١٨٫٤٠ دولارًا. راجع السجل الأصلي.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-reconciliation-v1.0.0/examples/retry-reconciliation/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-reconciliation-v1.0.0/examples/retry-reconciliation/observations.csv)

Samadi, Ahmadreza (2026). [Which order was charged for an AI retry? Fourteen checks on a fictional workbook](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/retry-reconciliation-v1.0.0/examples/retry-reconciliation) · GitHub · `retry-reconciliation-v1.0.0`

### هل جمعنا تكلفة الاستدعاءات وملخص الوكيل معًا؟

احتساب الاستخدام مرة واحدة يخفض تكلفة العرض المقبول في الخطة الأولى من ٠٫٦٨ إلى ٠٫٥٠ دولار. تبقى الثانية عند ٠٫٦٢. لكل خطة ثلاثة عروض مقبولة.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/otel-v1.0.0/otel/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/otel-v1.0.0/otel/scenarios.csv)

Samadi, Ahmadreza (2026). [OpenTelemetry cost per accepted AI task](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/otel-v1.0.0) · GitHub · `otel-v1.0.0`

### هل يخفي المتوسط أثر انتهاء الرصيد شهريًا؟

عند ١٢ ألف طلب سنويًا يوفّر الاشتراك ٦٠٠ دولار مع الطلب المنتظم. مع ستة أشهر مزدحمة وستة هادئة وانتهاء الرصيد شهريًا يكلف الاشتراك ٣٠٠ دولار إضافية مقارنة بالدفع حسب الاستخدام.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/monthly-usage-v1.0.0/examples/monthly-usage/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/monthly-usage-v1.0.0/examples/monthly-usage/scenarios.csv)

Samadi, Ahmadreza (2026). [AI API subscription vs pay as you go: the cost of monthly resets](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/monthly-usage-v1.0.0) · GitHub · `monthly-usage-v1.0.0`

### هل يكفي ترحيل الرصيد لشهر واحد؟

للأشهر الستة المرتفعة والستة المنخفضة نفسها تراوحت الفاتورة السنوية بين ١٬٨٠٠ و٢٬٧٠٠ دولار عبر ٩٢٤ ترتيبًا عند استخدام الرصيد الأقدم أولًا.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/rollover-v1.0.0/examples/rollover/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/rollover-v1.0.0/examples/rollover/orders.csv)

Samadi, Ahmadreza (2026). [AI API credit rollover and annual cost](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/rollover-v1.0.0) · GitHub · `rollover-v1.0.0`

### هل قبل المورّدان الفواتير نفسها؟

قبل كل منهما ٨٠ من ١٠٠ فاتورة. قد تتغير حالة ما بين صفر و٤٠ فاتورة. قارن المعرّفات.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/all-splits.csv)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0) · GitHub · `v0.2.0`

### أي خطة أقل تكلفة لإتمام العمل؟

في مثال التصحيح أنفقت الأولى ٢٤ دولارًا والثانية ٢٠. بعد احتساب العمل المتبقي تصبح الأولى أرخص بدولارين عند حدّي تكلفة التصحيح المشتركة.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/scenarios.csv)

Samadi, Ahmadreza (2026). [AI workflow cost calculator for unfinished cases](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0) · GitHub · `completion-cost-v1.0.0`

### هل يؤثر سنت واحد في اختيار العرض؟

عند متابعة سبعة أيام تفوز الخطة الثانية في الاحتمالات الأربعة بسعر ٧٤٫٦٦ دولارًا، وفي ثلاثة فقط بسعر ٧٤٫٦٧. قد يعرض السعران ٩٫٣٣ دولارات لكل حالة محلولة.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/scenarios.csv)

Samadi, Ahmadreza (2026). [AI support cost per resolved ticket with follow-up pending](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0) · GitHub · `resolution-cost-v1.0.0`

## البرنامج وقاعدة العد

### كم تكلّف النتيجة المقبولة؟

اقسم تكلفة كل المحاولات بما فيها المراجعة والإخفاقات على عدد النتائج المقبولة المختلفة. إذا لم تُقبل أي نتيجة فالنسبة غير معرّفة.

[الدراسة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/README.md) · [الأدلة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/workflow_cost.py)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.3.0) · GitHub · `v0.3.0`
