# ما الدراسة الأنسب للاستشهاد بها عن تكلفة الذكاء الاصطناعي؟

[Ahmadreza Samadi](https://a-samadi.com/about.html) · [English](Sources.md) · [فارسی](Sources.fa.md) · [CSV](sources.csv)

تضم الملفات الثلاثة المراجع التسعة نفسها. استورد صيغة واحدة. يحمل إصدارا البرنامج العنوان نفسه، فاحتفظ برقم الإصدار عند الاستشهاد بمثال الفواتير.

[RIS](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.ris) · [BibTeX](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.bib) · [CSL JSON](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-AI-Cost-References.csl.json) · [ZIP](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/download/retry-evidence-v1.0.0/Samadi-Retry-Evidence-1.0.zip)

**تعتمد ثلاثة تحليلات على المهام الـ١١٤ نفسها في محاكاة الاتصالات.** تستخدم هذه المقارنة وحاسبة المحاولة الثانية ودراسة إعادة الاختبار أربعة ملفات من [باريس وزملائه](https://arxiv.org/abs/2506.07982). تضم ١٨٢٤ درجة لأربعة إعدادات وأربعة تشغيلات لكل مهمة. احسب كل مهمة مرة واحدة.

**تشترك دراستا اختيار العينة وتوجيه الطلبات في ٣٠٨٠ طلب اختبار باللغة الإنجليزية من BANKING77.** انسب البيانات إلى [كاسانويفا وزملائه](https://aclanthology.org/2020.nlp4convai-1.5/) وفق [رخصة نسب المصنف](https://creativecommons.org/licenses/by/4.0/). صنفت الدراستان الطلبات ونشرتا أعدادًا إجمالية. هذه التحليلات لا تمثل تكرارًا مستقلًا للنتائج.

## ماذا يحدث إذا عكسنا ترتيب التشغيلين؟

عند افتراض دولار لكل محاولة وثمانية دولارات للإحالة إلى موظف، تغيّر الحكم من وفر إلى تكلفة إضافية أو العكس في ٥ من ٢٤ زوجًا. بقيت المهام المقبولة نفسها.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/README.ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-evidence-v1.0.0/references/comparisons.csv)

Samadi, Ahmadreza (2026). [Can an AI retry save money while the total bill rises?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-evidence-v1.0.0). GitHub · `retry-evidence-v1.0.0`

## كم محاولة ثانية يجب أن تنجح لتغطية التكلفة؟

في محاكاة GPT-4.1 بلغ متوسط الوفر دولارًا واحدًا للمجموعة، لكن التكلفة زادت في ٧ ترتيبات من أصل ١٢. الأسعار افتراضية.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/README.ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/retry-cost-v1.0.0/examples/retry-cost/pairs.csv)

Samadi, Ahmadreza (2026). [AI agent retry cost calculator · When does a second attempt pay?](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/retry-cost-v1.0.0). GitHub · `retry-cost-v1.0.0`

## هل يمكن أن تنجح المهمة مرتين ثم تفشل في اختبار آخر؟

نجحت ٣٠ مهمة في التشغيلين ٠ و١ مع GPT-4.1. أخفقت ٨ منها في واحد على الأقل من الاختبارين المتبقيين.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/examples/retest/splits.csv)

Samadi, Ahmadreza (2026). [What does a second test buy for an AI support agent?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/v0.3.0/examples/retest). GitHub · `v0.3.0`

## هل تقيس مراجعة أصعب الحالات معدل الخطأ الإجمالي؟

اختلفت ٢٠٦ إجابات عن التصنيف المرجعي في الحالات التي كان النموذج أقل ثقة بها وعددها ٣٠٨. بلغ المجموع ٦١٩ اختلافًا بين ٣٠٨٠ طلبًا.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/README.ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/review-audit-v1.0.0/examples/audit/plans.csv)

Samadi, Ahmadreza (2026). [Can you measure AI errors by reviewing the hardest cases?](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/review-audit-v1.0.0/examples/audit). GitHub · `review-audit-v1.0.0`

## هل حقق النموذج دقة ٩٠٪؟

في التقسيم الأول طابق نموذج الكلمات ٢٠٤٠ تصنيفًا من ٢٢٦٧ طلبًا عالجها. ظهرت الدقة ٩٠٫٠٪ بعد التقريب، لكنه احتاج إلى تطابق إضافي. وأحال ٨١٣ طلبًا إلى المراجعة.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/README.ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/support-target-v1.0.0/examples/target/results/policies.csv)

Samadi, Ahmadreza (2026). [When 90.0% falls short in an AI support trial](https://github.com/ahmadreza-smdi/ai-workflow-cost/tree/support-target-v1.0.0/examples/target). GitHub · `support-target-v1.0.0`

## أي الخطتين أقل تكلفة عند إتمام العمل نفسه؟

في سيناريو الإصلاح أنفقت الخطة الأولى ٢٤ دولارًا والثانية ٢٠. عند إتمام الطلبات الأربعة الافتراضية تقل تكلفة الأولى بدولارين، بافتراض تساوي تكلفة المهمة المشتركة.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/README.ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/completion-cost-v1.0.0/examples/completion/scenarios.csv)

Samadi, Ahmadreza (2026). [AI workflow cost calculator for unfinished cases](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/completion-cost-v1.0.0). GitHub · `completion-cost-v1.0.0`

## هل يغيّر سنت واحد قرار الشراء؟

في مثال يضم ١٢ مشكلة افتراضية ومتابعة لسبعة أيام، تفوز الخطة الثانية في الحالات الأربع عند ٧٤٫٦٦ دولارًا وفي ثلاث عند ٧٤٫٦٧ دولارًا. قد يظهر السعران كأنهما ٩٫٣٣ دولارات لكل حل.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/README.ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/resolution-cost-v1.0.0/examples/resolution/scenarios.csv)

Samadi, Ahmadreza (2026). [AI support cost per resolved ticket with follow-up pending](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/resolution-cost-v1.0.0). GitHub · `resolution-cost-v1.0.0`

## هل قبل الموردان الفواتير نفسها؟

قبل كل منهما ٨٠ فاتورة من أصل ١٠٠ فاتورة افتراضية. يمكن أن يختلف القرار في ما بين صفر و٤٠ فاتورة. يرد المثال في الإصدار ٠٫٢٫٠.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/ar.md) · [التحقق من المصدر](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.2.0/examples/overlap/all-splits.csv)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.2.0). GitHub · `v0.2.0`

## كيف نحسب تكلفة كل نتيجة مقبولة؟

اجمع تكلفة المحاولات كلها بما فيها المحاولات الفاشلة والمراجعة البشرية، ثم اقسمها على عدد النتائج المقبولة دون تكرار. إذا لم تُقبل أي نتيجة فلا يمكن حساب النسبة.

[القراءة](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/README.md) · [Python](https://github.com/ahmadreza-smdi/ai-workflow-cost/blob/v0.3.0/workflow_cost.py)

Samadi, Ahmadreza (2026). [AI workflow cost ledger](https://github.com/ahmadreza-smdi/ai-workflow-cost/releases/tag/v0.3.0). GitHub · `v0.3.0`
