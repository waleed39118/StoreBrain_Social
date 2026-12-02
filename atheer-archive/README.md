# أرشيف مشروع أثير · Atheer Project Archive

**الحالة:** متوقف بقرار من صاحب المشروع (ديسمبر 2026)، بعد ظهور منافس في البحرين يقدّم نظام إدارة عيادات متكاملًا (EMR) بسعر 50 دينارًا شهريًا. كل العمل محفوظ هنا وفي GitHub، ويمكن استئنافه في أي وقت.

[العربية](#العربية) · [English](#english)

---

<div dir="rtl">

## العربية

### أين يوجد كل شيء

| ما هو | المكان |
|---|---|
| **نسختي من أثير** (76 اختبارًا: المواعيد، والطابور، والحسابات، والصوت، والترخيص، والشاشات الثلاث، والتثبيت بنقرة) | المجلد `atheer/` في هذا المستودع، على الفرع `claude/youthful-planck-3agwbh` |
| **مصدر الفيديو الترويجي** (لإعادة إنتاجه) | المجلد `marketing/atheer-promo/` في هذا المستودع |
| **الحزمة النهائية المختبرة** | `release/atheer-final.zip` (مختبرة على Python 3.11 و3.12 و3.13) |
| **الفيديو الترويجي** (دقيقة و57 ثانية، 1080p) | `video/atheer-promo.mp4` |
| **صفحة المشترين** | `pages/buyers-overview.html`، ونسختها المنشورة: https://claude.ai/artifact/Mmr4SnCzgVUyNwHYnb1kt5 |
| **صفحة المستثمرين** | `pages/investors.html`، ونسختها المنشورة: https://claude.ai/artifact/EPXxouCHYQwu81LPb2nv65 |
| **أثير 1.1.0** (نسخة أخرى، 26 اختبارًا) | المستودع `waleed39118/atheer`، الفرع `main` (النسخة `f333a20`) |
| **أثير الأحدث** (النسخة الأكمل، نحو 220 اختبارًا: حسابات الموظفين، والنسخ الاحتياطي المشفّر، و55 دولة، والمثبّتات) | المستودع `waleed39118/atheer`، الفرع `claude/loving-mayer-3t1gkc` (النسخة `ef928f4`) |
| **عمل الدمج غير المكتمل** | `wip-merge-licensing/` (انظر أدناه) |

صفحتا المشترين والمستثمرين محفوظتان بصيغة مصدر الصفحة المنشورة. افتح الرابطين المنشورين لرؤيتهما بالتصميم الكامل.

### القرارات المتخذة قبل التوقف
- **الدمج المتفق عليه:** النسخة الأحدث أساسًا، مع نقل نظام ترخيص الاشتراك من نسختي إليها، ثم حذف النسختين المكررتين، وجعل المستودع `waleed39118/atheer` مكان المشروع الوحيد. **لم يُنفَّذ الحذف ولا الدمج**، فكل النسخ ما زالت موجودة.
- **الأسعار المقترحة (السعودية):** عيادة 450 ريالًا شهريًا، ومركز طبي 1,200 ريال، ومستشفى من 36,000 ريال سنويًا، مع رسوم تركيب. **تحتاج مراجعة** بعد ظهور المنافس المذكور أعلاه.
- **قرارات السلامة الثابتة:** لا تشخيص طبي، والتحقق من الجرعات فقط مع مراجعة الطبيب، ولا أسماء على سماعات الصالة، والصوت يبقى داخل العيادة، والتحديث الذاتي للمحتوى فقط.

### عمل الدمج غير المكتمل (`wip-merge-licensing/`)
نقل نظام الترخيص إلى النسخة الأحدث، مكتوب بأسلوبها (يعتمد على `AtheerError` ويعيد الرمز 402):
- `licensing.py` ← مكانه `app/services/licensing.py`
- `vendor_key.py` ← مكانه `app/core/vendor_key.py`

**المتبقي لإكماله:**
1. إضافة `license_file` إلى إعدادات `app/core/config.py`.
2. إنشاء `LicenseGuard` في `create_app` داخل `app/main.py`، وإضافة ملخص الترخيص إلى `/health`.
3. ربط الترخيص بإنشاء الحجز وتعديله، وتسجيل الحضور، ونداء التالي، وإضافة مريض، وحد الأطباء عند إضافة طبيب. **لا يُربط بالمساعد** (`/api/assistant/chat`)، لأنه يطلق تنبيهات الطوارئ.
4. أوامر `license-keygen` و`license-issue` و`license-status` في `scripts/manage.py`.
5. الاختبارات والتوثيق.

### ملاحظات للاستئناف
- **اتجاهان ممكنان بعد ظهور المنافس:**
  - أثير كـ**إضافة بسعر أقل** فوق أنظمة إدارة العيادات (الصوت العربي، والطابور، وشاشة الانتظار، والعمل دون إنترنت).
  - **شراكة** مع شركات أنظمة الإدارة بدل منافستها.
- **الفيديو والصفحتان تصف نسختي** (76 اختبارًا). إذا اعتُمدت النسخة الأحدث، فيجب تحديث الأرقام والردود فيها.
- **تنبيه أمني ما زال قائمًا:** الملف `render API KEY.txt` في جذر هذا المستودع يحتوي على مفتاح مكشوف. أنشئ مفتاحًا جديدًا بدلًا منه.

</div>

---

## English

**Status:** paused by the project owner (December 2026) after a competitor in Bahrain launched a full clinic management system (EMR) at 50 BHD per month. All work is preserved here and on GitHub and can be resumed at any time.

### Where everything is

| What | Location |
|---|---|
| **My Atheer version** (76 tests: scheduling, queue, calculations, voice, licensing, three web screens, one-click install) | `atheer/` in this repository, branch `claude/youthful-planck-3agwbh` |
| **Promo video source** (to re-render) | `marketing/atheer-promo/` in this repository |
| **Final tested package** | `release/atheer-final.zip` (tested on Python 3.11, 3.12 and 3.13) |
| **Promo video** (1:57, 1080p) | `video/atheer-promo.mp4` |
| **Buyer page** | `pages/buyers-overview.html`; published: https://claude.ai/artifact/Mmr4SnCzgVUyNwHYnb1kt5 |
| **Investor page** | `pages/investors.html`; published: https://claude.ai/artifact/EPXxouCHYQwu81LPb2nv65 |
| **Atheer 1.1.0** (another version, 26 tests) | repository `waleed39118/atheer`, branch `main` (`f333a20`) |
| **Newest Atheer** (most complete, ~220 tests: staff accounts, encrypted backups, 55 countries, installers) | repository `waleed39118/atheer`, branch `claude/loving-mayer-3t1gkc` (`ef928f4`) |
| **Unfinished merge work** | `wip-merge-licensing/` (see below) |

The two pages are stored as the source of the published page; open the published links to see them fully styled.

### Decisions made before the pause
- **Agreed merge plan:** use the newest version as the base, port the subscription licensing from my version, delete the two duplicate copies, and make `waleed39118/atheer` the single home. **Neither the deletion nor the merge was carried out**; all versions still exist.
- **Proposed prices (Saudi Arabia):** clinic SAR 450/month, medical center SAR 1,200/month, hospital from SAR 36,000/year, plus setup fees. **Needs revisiting** in light of the competitor above.
- **Fixed safety decisions:** no medical diagnosis; dose verification only, with clinician review; no names on lobby speakers; audio stays on-premises; self-update for content only.

### Unfinished merge work (`wip-merge-licensing/`)
The licensing port to the newest version, written in its style (built on `AtheerError`, returns HTTP 402):
- `licensing.py` → `app/services/licensing.py`
- `vendor_key.py` → `app/core/vendor_key.py`

**Remaining steps:**
1. Add `license_file` to the settings in `app/core/config.py`.
2. Create a `LicenseGuard` in `create_app` (`app/main.py`) and add the license summary to `/health`.
3. Enforce it on creating and rescheduling bookings, check-in, call-next, adding a patient, and the doctor limit when adding a doctor. **Do not enforce it on the assistant** (`/api/assistant/chat`): it raises emergency alerts.
4. `license-keygen`, `license-issue` and `license-status` commands in `scripts/manage.py`.
5. Tests and documentation.

### Notes for resuming
- **Two possible directions given the competitor:**
  - Atheer as a **lower-priced add-on** to existing clinic management systems (Arabic voice, queue, waiting-room display, offline operation).
  - A **partnership** with clinic-system vendors instead of competing with them.
- **The video and both pages describe my version** (76 tests). If the newest version is adopted, update the figures and replies in them.
- **Open security issue:** `render API KEY.txt` in the root of this repository contains an exposed key. Replace it with a new one.
