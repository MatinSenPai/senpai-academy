# Edition format

Keep the working JSON and extraction private. Put images below the JSON folder. Write natural UTF-8 strings, no Markdown syntax except paired backticks around each entire English expression, including internal punctuation. Use normal Persian outside the pairs. Use plain strings for alt text and source locators. Avoid invisible direction overrides. The renderer escapes prose, isolates these spans and treats code and diagram content separately.

Use this compact example as a **schema only**. Supply actual source locations and content for every unit. Choose the number of levels by substance. Order units for linear reading. A topic is a stable slug shared across levels, at most once per level. IDs are globally unique lowercase slugs beginning with a letter. Point requires only to earlier units. A recap is optional, one or two sentences. Use extra only for useful model additions.

Include `map` in every new edition. Its root and group titles are plain short labels. Its insight gives the central idea in Persian. Each group lists the IDs of its first-level units in reading order. Include each first-level unit exactly once. The renderer draws the linked tree from these fields. The old unmapped schema still renders for existing editions.

For the first level, use a short concept name in title, related terms or a compact relationship in delta, and one brief concrete explanation in blocks. The diagram shows title and delta. The reader opens the example on demand. At deeper levels, delta is the visible opening insight. Develop it with evidence or a worked example in blocks.

~~~json
{
 "title":"`Example Book`",
 "scope":"فصل‌های ۱ و ۲ · چاپ اول",
 "map":{"root":"Service Design","insight":"برای پیدا کردن مرز سرویس، ببین کدام تغییرها چند بخش را با هم درگیر می‌کنند.",
        "groups":[{"title":"Service Boundaries","units":["change"]}]},
 "levels":[
  {"title":"نقشهٔ مفهومی","units":[
   {"id":"change","topic":"coupling","title":"`Coupling`",
    "delta":"`Contract Changes • Temporal Coupling`",
    "blocks":["اگر دو سرویس نام فیلد را در کد خود ثابت نگه دارند، تغییر نام همین یک فیلد می‌تواند هر دو را درگیر کند."],
    "source":["فصل ۱، قراردادها"]}]},
  {"title":"مرز سرویس‌ها","units":[
   {"id":"time","topic":"coupling","requires":["change"],"title":"اگر سرویس دوم در دسترس نباشد چه می‌شود؟",
    "delta":"گاهی قرارداد ثابت می‌ماند و باز هم ادامهٔ کار یک سرویس به پاسخ فوری سرویس دیگر وابسته است.",
    "blocks":["اگر ثبت سفارش منتظر پاسخ سرویس پیامک بماند، اختلال پیامک می‌تواند ثبت سفارش را متوقف کند. به این وابستگی زمانی `Temporal Coupling` می‌گوییم."],
    "extra":["در پروژهٔ خودت بررسی کن کدام مرحله‌ها واقعاً باید پیش از تأیید سفارش تمام شوند."],
    "source":["فصل ۲، زمان‌بندی"]}]}
 ],
 "companion":[{"title":"تمرین اختیاری","blocks":["اگر پیامک با تأخیر برسد، کدام بخش سفارش تحت تأثیر قرار می‌گیرد؟"]}]
}
~~~

Use these block forms in blocks, extra or companion entries. Each object has exactly one key.

- A string for a paragraph.
- {"ul":["...","..."]} or {"ol":["...","..."]} for lists.
- {"code":"def total(items):\n    return sum(items)"} for exact code without added backticks.
- {"table":[["معیار","گزینه"],["...","..."]]} for an equal-width matrix with header row.
- {"image":{"file":"figures/queue.png","origin":"source","alt":"...","caption":"..."}} for a local image. Set origin to source, redrawn or ai. Use PNG, JPEG, WebP, or standalone static SVG with no linked files. Prefer a legible diagram with a solid background in both themes. Inspect the actual image before including it. Explain the takeaway in the caption. Locate the figure in the unit's source list.

Run python3 PATH_TO_SKILL/scripts/render.py edition.json book-air.html from the working directory. The HTML reader works offline, with concept links, optional notes, status and resume on browsers that allow local storage. State is local to the browser and file location. Do not promise portability. The text, outline and collapsible notes work with scripting off. Verify the output file in a browser where possible, including mobile width, mixed punctuation, code, figures, links and reopening.

## Other formats
Open with the same concept tree as a legible diagram with accessible labels. Reuse the same ordered units and original images. Follow the environment's applicable document or PDF workflow. For DOCX use RTL paragraph direction and right alignment, explicitly isolated LTR runs and separate LTR code paragraphs. Preserve heading hierarchy, image captions, navigation and an end appendix. For PDF use a shaping-capable renderer, enable all essential content, expand useful optional notes, remove controls and check page breaks visually. For EPUB use semantic XHTML, package the local media, mark direction and language on each chapter, add a navigation document and verify the archive. Use Markdown only if specifically requested. For other languages localize the interface and set direction before delivery. Never rename an HTML file to impersonate another format.
