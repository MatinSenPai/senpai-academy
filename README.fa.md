<p align="center">
  <strong>فارسی</strong> · <a href="README.md">English</a> · <a href="docs/i18n/README.ar.md">العربية</a> · <a href="docs/i18n/README.es.md">Español</a> · <a href="docs/i18n/README.pt-BR.md">Português&nbsp;(Brasil)</a> · <a href="docs/i18n/README.fr.md">Français</a> · <a href="docs/i18n/README.de.md">Deutsch</a> · <a href="docs/i18n/README.tr.md">Türkçe</a> · <a href="docs/i18n/README.zh-CN.md">简体中文</a> · <a href="docs/i18n/README.ja.md">日本語</a> · <a href="docs/i18n/README.ko.md">한국어</a> · <a href="docs/i18n/README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="assets/senpai-academy.png" width="100%" alt="سنپای آکادمی · SenPai Academy"></h1>

<p align="center" dir="rtl"><strong>با ایجنت خودت هرچی دوست داری یاد بگیر.</strong></p>

**این پروژه رو توی ایجنت خودت باز کن** و هدفت رو بگو. از ساخت اولین برنامه با پایتون تا مکالمهٔ فرانسوی و امتحان فیزیک، راهنماهای سنپای آکادمی به ایجنتت یاد می‌دن چطور برات درس بچینه، تمرینت رو بررسی کنه و از همون‌جایی که موندی ادامه بده.

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

<p align="center" dir="rtl">
  <a href="#start"><strong>شروع یادگیری</strong></a> · <a href="#uses">انتخاب موضوع</a> · <a href="#lesson">تمرین همین‌جا</a> · <a href="#watch">تماشای ویدئو</a> · <a href="#notebook">ادامهٔ درس</a> · <a href="#faq">سؤال‌های متداول</a>
</p>

<a href="#start">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/learning-path.fa.still.svg">
    <img src="assets/learning-path.fa.svg" width="100%" alt="پروژه رو توی ایجنتت باز کن، تمرین کن و ببین چه کارهایی رو بدون کمک انجام می‌دی.">
  </picture>
</a>

<a id="start"></a>

## اولین درس رو چطور شروع کنم؟

۱. **پروژه رو بگیر.** [فایل ZIP رو دانلود کن](https://github.com/MatinSenPai/senpai-academy/archive/refs/heads/main.zip) و از حالت فشرده دربیار. اگه با Git راحتی، می‌تونی پروژه رو کلون کنی.

۲. **یکی از ایجنت‌هات رو انتخاب کن.** پوشه‌ای که فایل [AGENTS.md](AGENTS.md) توشه رو توی ایجنت باز کن. اگه از ترمینال استفاده می‌کنی، ایجنت رو از داخل همون پوشه اجرا کن. [راهنمای هر ایجنت](adapters/README.md)

۳. **این پیام رو توی چت ایجنت بفرست.** می‌تونی هدف خودت رو هم جای جملهٔ اول بذاری.

```text
می‌خوام پایتون یاد بگیرم تا بتونم عکس‌هام رو مرتب کنم.
فایل AGENTS.md رو بخون و طبقش بهم درس بده. اگه بهش دسترسی نداری بگو.
امروز ۱۵ دقیقه وقت دارم. با چندتا اسم فایل ساختگی یه تمرین کوچیک بده.
صبر کن خودم تلاش کنم. اگه گیر کردم هر بار فقط یه سرنخ بده.
فعلاً توی چت بمونیم و هیچ فایلی رو تغییر نده.
```

مدرس باید با یه سؤال یا تمرین کوتاه شروع کنه و منتظر جواب تو بمونه. **خود آکادمی نصب، حساب کاربری، کلید API یا پایتون لازم نداره.** ایجنتت باید به مدل دسترسی داشته باشه. اگه هدفت بلندمدته، می‌تونی [یه دورهٔ کامل بسازی](#course).

<details>
<summary><strong>با ترمینال کار می‌کنی؟</strong> پروژه رو با Git بگیر</summary>

```sh
git clone --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

حالا از همین پوشه ایجنتت رو اجرا کن. مثلاً اگه OpenCode رو قبلاً نصب کردی، دستور `opencode` رو بزن. برای شروع دوره مطمئن شو می‌تونه [فایل AGENTS.md](AGENTS.md) و [راهنمای تدریس](teaching/PLAYBOOK.md) رو بخونه.

</details>

<details>
<summary><strong>فقط یه پنجرهٔ چت داری؟</strong> بدون دانلود شروع کن</summary>

متن [راهنمای چت](adapters/CHAT.md) رو توی یه گفت‌وگوی تازه کپی کن. از پیام نمونهٔ بالا خط مربوط به خوندن فایل رو حذف کن و بقیه‌اش رو بفرست. موقع توقف، یه خلاصه برای ادامه بگیر و دفعهٔ بعد خودت توی چت جدید بذار. چتی که به فایل‌ها دسترسی نداره نمی‌تونه دفترت رو روی دستگاهت به‌روز کنه.

</details>

<a id="uses"></a>

## دوست داری چه کاری رو خودت بلد باشی؟

وقتی ایجنت راهنما رو خوند، یکی از این پیام‌ها رو امتحان کن. با هر موضوع می‌تونی پنج دقیقه تمرین کنی یا یه دورهٔ کامل بسازی.

| هدف | اینو به مدرس بگو |
| --- | --- |
| **برنامه‌نویسی** | «ویدئوی پایتون رو می‌فهمم ولی جلوی فایل خالی گیر می‌کنم. یه پروژهٔ کوچیک بده و بذار اولین تابع رو خودم بنویسم.» |
| **مکالمهٔ زبان** | «نقش مسئول یه کافه توی پاریس رو بازی کن. چیزی که سفارش می‌دم تموم شده باشه. قبل از اصلاح جمله‌ام بذار به فرانسوی یه چیز دیگه بخوام.» |
| **فیزیک مدرسه** | «حرکت دوچرخه‌ای رو توصیف کن که داره سرعتش رو کم می‌کنه. من نمودار سرعت و زمان رو می‌کشم. ازم بپرس شیبش یعنی چی.» |
| **کنکور** | «۴۰ دقیقه وقت دارم. سه تست تألیفی درصد بده. جواب‌ها رو نگه دار و آخر کار برای تحلیل اشتباه‌هام وقت بذار.» |
| **دانشگاه و پژوهش** | «چکیدهٔ مقاله رو می‌فرستم. ازم بپرس کدوم ادعا با داده‌ها جور درمیاد و برای کدوم یکی باید آزمایش طراحی کنیم.» |
| **تحلیل داده** | «دو جدول کوچیک SQL بده. بذار قبل از اجرای کوئری حدس بزنم سطرهای تکراری چه اثری روی نتیجهٔ JOIN دارن.» |
| **مصاحبهٔ شغلی** | «دربارهٔ پروژه‌ای بپرس که خوب پیش نرفته. اگه کلی جواب دادم، یه سؤال دقیق‌تر بپرس و بعد بازخورد بده.» |
| **طراحی گرافیک** | «اطلاعات یه پوستر رو بده. می‌خوام فقط با فاصله‌گذاری، عنوان و تاریخ و مکان رو مرتب کنم. بعد طول عنوان رو دو برابر کن.» |
| **تدوین ویدئو** | «نسخهٔ اولیهٔ ویدئوم ۴۵ ثانیه‌ست. باید به ۳۰ ثانیه برسه. قبل از پیشنهادت ازم بخواه دلیل هر کاتی که می‌زنم رو بگم.» |
| **مهارت‌های ارتباطی** | «هم‌تیمی من باش که کار رو دیر تحویل داده. بذار بدون مقصر پیدا کردن بفهمم چی شده و روی قدم بعدی توافق کنیم.» |

**موضوعت اینجا نیست؟** بگو «می‌خوام … یاد بگیرم تا بتونم … . امروز … دقیقه وقت دارم.» حتی اگه بین دو مسیر شک داری، از مدرس بخواه باهات مقایسه‌شون کنه. [ایده‌های بیشتر](teaching/SUBJECTS.md) · [پیام‌های آماده](https://matinsenpai.github.io/senpai-academy/fa.html#prompts)

<a id="lesson"></a>

## همین‌جا یه درس رو امتحان کن

قیمت یه کالا ۱۰۰ هزار تومنه. اول ۲۰ درصد گرون می‌شه و بعد روی قیمت جدید ۲۰ درصد تخفیف می‌خوره. **آخرش بیشتر از ۱۰۰ هزار تومن می‌دی، کمتر یا دقیقاً همون‌قدر؟** قبل از باز کردن جواب، حدست رو بزن.

<details>
<summary>فقط یه سرنخ بده</summary>

اون ۲۰ درصد دوم رو از کدوم قیمت حساب می‌کنی؟

</details>

<details>
<summary>جواب و دلیلش رو ببین</summary>

قیمت جدید ۱۲۰ هزار تومنه. تخفیف ۲۰ درصدی روی این مبلغ می‌شه ۲۴ هزار تومن. پس **۹۶ هزار تومن** پرداخت می‌کنی. درصدها یکی بودن، مبلغی که درصد رو ازش حساب کردی فرق داشت.

اگه سرنخ رو باز کردی، این بار با کمک تمرین کردی. سؤال بعدی رو بدون کمک امتحان کن.

</details>

**حالا مسئله رو برعکس کن.** قیمت از ۱۰۰ هزار تومن رسیده به ۸۰ هزار تومن. چند درصد باید زیاد بشه تا برگرده به ۱۰۰ هزار تومن؟

<details>
<summary>جواب سؤال دوم رو ببین</summary>

باید ۲۰ هزار تومن به ۸۰ هزار تومن اضافه بشه. ۲۰ تقسیم بر ۸۰ یعنی **۲۵ درصد**. برای بررسی، ۸۰ رو در ۱٫۲۵ ضرب کن.

</details>

این صفحه چیزی ذخیره نمی‌کنه. [نسخهٔ تعاملی تمرین](https://matinsenpai.github.io/senpai-academy/fa.html#demo) رو ببین یا از ایجنتت بخواه با همین روش موضوع خودت رو تمرین کنین.

<a id="watch"></a>

## آکادمی چطور درس می‌ده؟

<!-- academy-poster -->
<p align="center">
  <a href="https://matinsenpai.github.io/senpai-academy/fa.html#film">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-red-fa.png">
      <source type="image/webp" srcset="assets/paper-wave-fa.webp">
      <img src="assets/preview.gif" width="100%" alt="پیش‌نمایش فیلم سنپای آکادمی، از اولین تمرین تا ادامهٔ درس با ایجنت بعدی">
    </picture>
  </a>
</p>
<!-- /academy-poster -->

<!-- academy-film -->
<p align="center">
  <a href="https://matinsenpai.github.io/senpai-academy/fa.html#film"><strong>▶ تماشای فیلم فارسی با صدا · ۵۸ ثانیه</strong></a> ·
  <a href="assets/academy-v4-fa.mp4">دانلود 1080p</a> ·
  <a href="assets/banner-red-fa.png">پوستر</a>
</p>
<!-- /academy-film -->

<a id="course"></a>

## از یه سؤال کوتاه تا یه دورهٔ کامل

می‌گی «می‌خوام پایتون یاد بگیرم». مدرس می‌پرسه **«آخرش می‌خوای باهاش چی بسازی؟»** جواب همین سؤال مسیر درس رو عوض می‌کنه.

```mermaid
flowchart TD
    Q{"پایتون برای چی؟"} --> D["تحلیل داده"]
    Q --> B["بک‌اند"]
    Q --> A["اتوماسیون"]
    D --> D1["رسم نمودار"]
    B --> B1["تست وب‌سرویس"]
    A --> A1["مرتب‌کردن عکس‌ها"]
    style Q fill:#be2017,stroke:#090909,color:#fff
```

برای یه سؤال کوتاه، مستقیم برو سر اصل مطلب. برای دورهٔ جدی، اول سر هدف، زمان و کاری که آخر دوره می‌خوای انجام بدی توافق می‌کنین. مدرس قبل از ساخت نقشهٔ راه، [طرح دوره](skills/plan/SKILL.md) رو برای تأیید بهت نشون می‌ده. تعیین سطح می‌تونه تدریجی یا جامع باشه، یا کلاً ازش بگذری. مسیر کلی رو از اول می‌بینی و جزئیات هر فصل با توجه به عملکردت شکل می‌گیره.

<details>
<summary><strong>یه دورهٔ شش‌هفته‌ای بساز</strong> · نمونهٔ تحلیل داده</summary>

```text
فایل AGENTS.md رو بخون. می‌خوام تا شش هفتهٔ دیگه بتونم از یه فایل CSV
نامرتب، یه روند پیدا کنم و برای بقیه توضیحش بدم.
چندتا فرمول بلدم ولی کد ننوشتم. روزی ۲۰ دقیقه وقت دارم.
اول باهام بررسی کن اصلاً برای هدفم پایتون لازمه یا نه.
هر بار یه سؤال بپرس. قبل از ساخت نقشهٔ راه تأییدم رو بگیر.
منابع انگلیسی باشن، فارسی درس بده و جزوه رو انگلیسی بنویس.
قبل از ذخیره ازم اجازه بگیر.
```

سرعت، عمق، زبان و روش تدریس رو جداگانه عوض کن. تغییر هدف اصلی با تأیید خودته. اگه یه موضوع فرعی جذاب بود، می‌تونی همون لحظه دنبالش بری یا برای بعد نگهش داری.

</details>

### کلاس رو با سلیقهٔ خودت تنظیم کن

| خواستهٔ تو | واکنش مدرس |
| --- | --- |
| «فقط اولین اشتباهم رو نشون بده.» | پیش‌فرض، حل تمرین با خودته. می‌تونی بخوای یه مرحله رو با هم انجام بدین یا مدرس یه نمونهٔ کامل نشون بده. |
| «هنوز نمی‌فهمم چی تغییر کرد.» | مدرس مثالش رو عوض می‌کنه. اگه [انیمیشن یا تمرین تعاملی](skills/interactive-explanation/SKILL.md) مفید باشه، اول پیشنهاد می‌ده و برای ساختش منتظر اجازهٔ تو می‌مونه. |
| «فکر کنم اشتباه تصحیح کردی.» | مدرس [صورت سؤال، جواب و معیار ارزیابی](teaching/QUALITY.md) رو دوباره بررسی می‌کنه. اگه اشتباه کرده باشه، توضیح می‌ده و برای اصلاح سوابق ذخیره‌شده اجازه می‌گیره. |
| «می‌تونم بدون سرنخ هم حلش کنم؟» | یه [مسئلهٔ تازه](teaching/TRANSFER.md) می‌گیری. بعد از وقفه هم می‌تونی قبل از مرور ببینی چی یادت مونده. |

یه ایجنت می‌تونه [همهٔ نقش‌های آموزشی](teaching/ROLES.md) رو پوشش بده. مشارکت ایجنت دیگه به اجازهٔ تو نیاز داره. [گفت‌وگوهای نمونه](examples/README.md) · [منوی کامل](teaching/ROUTE.md#menu)

اگه می‌خوای بدونی کجای مسیری، بپرس «تا اینجا چی رو خودم انجام دادم؟ کجا کمک گرفتم؟ قدم بعدیم چیه؟» [نمونهٔ گزارش پیشرفت](examples/obsidian/Courses/design/Overview.md) رو ببین.

<a id="notebook"></a>

## فردا از همین‌جا ادامه بده، حتی با یه ایجنت دیگه

بگو **«همین‌جا توقف کن. جوابم، سرنخ‌هایی که گرفتم و سؤال بعدی رو نگه دار.»** خلاصهٔ قابل کپی بگیر یا برای ذخیره در پوشه‌ای خصوصی بیرون از پروژه اجازه بده. اول نوشتن ایجنت قبلی رو متوقف کن، بعد توی ایجنت تازه پروژه رو باز کن و خلاصه یا دسترسی به همون دوره رو بهش بده.

```text
فایل AGENTS.md و یادداشت ادامهٔ دوره‌ام رو بخون.
داشتم به چه سؤالی جواب می‌دادم؟ چه سرنخ‌هایی گرفته بودم؟
چی رو باید مرور کنم؟ قبل از نشون دادن راه‌حل منتظر جوابم بمون.
```

توی [تمرین نیمه‌کارهٔ Rust](examples/obsidian/Courses/rust/NEXT.md) یک جلسه تموم شده. دانشجو توی جلسهٔ دوم حدس زده برنامه چی چاپ می‌کنه و هنوز سرنخی نگرفته. ایجنت بعدی باید از همون حدس ادامه بده.

<details>
<summary><strong>پیشرفت چهار دورهٔ نمونه رو ببین</strong> · Markdown و Obsidian</summary>

| دوره | یه درس رو باز کن | قدم بعدی |
| --- | --- | --- |
| [طراحی](examples/obsidian/Courses/design/Overview.md) | [گروه‌بندی با فاصله](examples/obsidian/Courses/design/sessions/0001.md#reflection) | چیدمان رو برای گوشی عوض کن |
| [فرانسوی](examples/obsidian/Courses/french/Overview.md) | [تغییر برنامه](examples/obsidian/Courses/french/sessions/0001.md#reflection) | یه محل ملاقات دیگه پیشنهاد بده |
| [راست](examples/obsidian/Courses/rust/Overview.md) | [قرض گرفتن عنوان](examples/obsidian/Courses/rust/sessions/0001.md#reflection) | توضیح بده مالک متن کیه |
| [ژاپنی](examples/obsidian/Courses/japanese/Overview.md) | [دو نشانهٔ دستوری در کتابخونه](examples/obsidian/Courses/japanese/sessions/0002.md#reflection) | یه کار رو در مکان تازه‌ای توصیف کن |

[دفتر نمونه رو ببین](examples/obsidian/Home.md) یا [نسخهٔ قابل دانلود](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.2.0/SenPai-Academy-Obsidian-Demo.zip) رو بگیر. بعد از خارج کردن از حالت فشرده، پوشهٔ `Academy` رو در Obsidian به‌عنوان Vault باز کن و از **Home** شروع کن. مثال‌ها رو از جزوه‌های شخصی جدا نگه دار.

با اجازهٔ تو، ایجنت دوره‌ها رو توی `~/Academy/Courses/` یا مسیر دلخواهت ذخیره می‌کنه. برنامه توی `PROFILE.md`، وضعیت ادامه توی `NEXT.md` و درس‌ها توی `sessions/` قرار می‌گیرن. [راهنمای Obsidian](OBSIDIAN.md) · [دوره‌های قدیمی](OBSIDIAN.md#already-using-version-01)

</details>

<a id="faq"></a>

## سؤال‌های متداول

<details>
<summary>باید برنامه‌نویسی بلد باشم؟ هزینه داره؟</summary>

نه، می‌تونی ZIP رو بگیری یا از [راهنمای چت](adapters/CHAT.md) استفاده کنی. آکادمی متن‌باز و رایگانه. هزینهٔ استفاده از مدل به ایجنت و سرویس‌دهنده‌ات بستگی داره.

</details>

<details>
<summary>می‌تونم از ایجنت دیگه‌ای استفاده کنم؟ اگه راهنما رو نخوند چی؟</summary>

هر ایجنتی که به پوشهٔ پروژه یا متن راهنما دسترسی داشته باشه ارزش امتحان کردن داره. قابلیت‌هاشون فرق می‌کنه. ازش بخواه [AGENTS.md](AGENTS.md) رو بخونه و اگه نتونست، صریح بگه. بررسی کن پوشهٔ درست رو باز کردی. اگه دسترسی به فایل نداره، محتوای [CHAT.md](adapters/CHAT.md) رو کپی کن. [راهنمای ایجنت‌ها](adapters/README.md)

</details>

<details>
<summary>می‌تونم با کتاب، اسلاید دانشگاه یا پروژهٔ خودم درس بخونم؟</summary>

آره. بخشی رو که اجازهٔ استفاده ازش داری به مدرس بده و ازش بخواه سؤال‌ها رو از همون متن طرح کنه و هر جا مدرک کافی نداره بگه. برای پروژهٔ شخصی مشخص کن کدوم فایل‌ها رو اجازه داره ببینه. قبل از تغییر یا اجرای چیزی باید ازت اجازه بگیره.

</details>

<details>
<summary>ایجنت خودش من رو یادش می‌مونه؟ اطلاعاتم کجا می‌ره؟</summary>

ایجنت‌ها خودکار با هم همگام نمی‌شن. توی حالت چت، انتقال خلاصه با خودته. نوشتن فایل به اجازه‌ات نیاز داره. سرویس‌دهندهٔ ایجنت ممکنه پیام‌هات رو پردازش یا نگهداری کنه. یادداشت‌های خصوصی رو بیرون از ریپوی عمومی نگه دار و تنظیمات سرویس رو بررسی کن. [حریم خصوصی](PRIVACY.md)

</details>

<details>
<summary>از کجا بفهمم پیشرفت کردم؟ آزمون اجباریه؟</summary>

بپرس «الان چه کاری رو بدون کمک بلدم؟» یا نمودار پیشرفت بخواه. تعداد مرحله‌های طی‌شده، تمرین با کمک و [ماندگاری یادگیری](teaching/TRANSFER.md#after-a-real-gap) جدا بررسی می‌شن. به‌طور پیش‌فرض مدرس هر چهار جلسه نیاز به آزمون رو بررسی می‌کنه. می‌تونی آزمون رو عقب بندازی یا بدون چالش نهایی دوره رو تموم کنی. تأیید تسلط به چالش مستقل نیاز داره. [مرور بعد از دوره](skills/review/SKILL.md) اختیاریه.

</details>

<details>
<summary>باید دستور خاصی حفظ کنم؟</summary>

با زبان خودت حرف بزن. اگه ایجنتت دستورها رو به مدرس می‌رسونه، برای منو از `/academy`، برای مسیر از `/roadmap`، برای تمرین از `/practice` و برای وضعیت پیشرفت از `/progress` استفاده کن. [همهٔ میان‌برها](teaching/ROUTE.md#menu)

</details>

<details>
<summary>اگه مدرس اشتباه کنه چی؟</summary>

مدل‌ها ممکنه اشتباه کنن. ازش منبع، معیار دقیق و یه مثال نقض بخواه. با زبان خودت به ارزیابی اعتراض کن یا از `/challenge` استفاده کن. ادعاهای مهم رو مستقل بررسی کن. گواهی پایان دوره شخصی و غیررسمیه.

</details>

## راهنمای پروژه

[راهنمای فارسی](https://matinsenpai.github.io/senpai-academy/fa.html#start) · [تغییرات](CHANGELOG.md) · [مهارت‌های تدریس](skills/README.md) · [پروتکل](SPEC.md) · [امنیت](SECURITY.md)

برای درس خوندن Markdown کافیه. [ابزارهای اختیاری پایتون](tools/README.md) برای [مدیریت وضعیت دوره](tools/STATE.md) و [گزارش پیشرفت](tools/TRANSFER.md) هم در دسترسن. [۲۵۴ سناریوی تدریس](tests/cases/README.md) · [تست‌های پذیرش](tests/acceptance.md) · [بررسی خودکار پروژه](.github/workflows/ci.yml)

## مشارکت در پروژه

توسعه و نگهداری این پروژه فقط به عهدهٔ [متین سنپای](https://github.com/MatinSenPai) است. برای گزارش باگ، بازخورد دربارهٔ تدریس یا پیشنهاد قابلیت جدید، لطفاً [یک Issue ثبت کن](https://github.com/MatinSenPai/senpai-academy/issues/new/choose). پول ریکوئست‌های دیگران بدون ادغام بسته می‌شن. جزئیات بیشتر در [راهنمای مشارکت](CONTRIBUTING.md) اومده.

**مستندات فنی** · [پروتکل](SPEC.md) · [مجوزها](docs/PERMISSIONS.md) · [ارزیابی](skills/assess/SKILL.md) · [اصلاح داوری](skills/correction/SKILL.md) · [ادامهٔ جلسه](skills/session-handoff/SKILL.md)

<details>
<summary>فیلم قبلی و دانلودها</summary>

<p align="center">
  <a href="assets/SenPai-Academy-Paper-Wave-v3.mp4">Paper Wave III</a> · <a href="assets/SenPai-Academy-Paper-Wave-v2.mp4">Paper Wave II</a> · <a href="https://github.com/MatinSenPai/senpai-academy/releases/download/v0.2.0/SenPai-Academy-Paper-Wave-v2.mp4">دانلود نسخهٔ دوم</a>
</p>

</details>

## مجوز

سنپای آکادمی پروژه‌ای مستقل با [مجوز Apache-2.0](LICENSE) است. [آیکون‌های ایجنت‌ها](assets/agents/README.md) مجوز MIT دارن. نشان‌های تجاری متعلق به صاحبان خودشون هستن.

---

<p align="center">
  <img src="assets/logo.png" width="74" alt="Matin SenPai"><br>
  <strong>Matin SenPai · 先輩</strong><br>
  <a href="https://matinsenpai.com/">Website</a> ·
  <a href="https://www.youtube.com/@Matin_SenPai">YouTube</a> ·
  <a href="https://t.me/MatinSenPaii">Telegram</a> ·
  <a href="https://www.instagram.com/matinsenpai">Instagram</a> ·
  <a href="https://x.com/MatinSenPai">X</a> ·
  <a href="https://linktr.ee/matinsenpai">Linktree</a><br>
  <a href="mailto:senpaimatin@gmail.com">senpaimatin@gmail.com</a>
</p>
