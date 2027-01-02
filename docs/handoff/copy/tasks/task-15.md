# Task 15: the ayah number, and the pages of the mushaf after the first two — a prototype

Owner: ChatGPT — the author asked for GPT-6.3 Astra (he chooses the model in ChatGPT)
Plan first: no. Make the prototype and stop: the author chooses, and Claude reviews it with him. **No repository is touched.**
Written by Claude (session «design»), 2027-01-02

## The author's words

«دايرة الآيه الحالية ممكن تبعت صورة المصاحف الحقيقية اللي انا صورتها ل chatgpt … وهو يعمل زيها ونستخدمها في كل مكان لما يعملها ونراجع عليها»

«يدخل فيها إعادة تصميم بقيت المصحف علشان يبقي متوافق مع أول صفحتين (سورة الفاتحة وأول صفحة من سورة البقرة) — الرسم الحالي جميل ولكن عاوز منه prototype نشوف لو حاجة جميلة زي أول صفحتين بنفس القواعد: مكان رقم الصفحة ومكان رقم الحزب وكل القواعد بتاعتنا، بتصميم أجمل زي أول صفحتين»

So two parts. **The present design of pages 3 – 604 is good and stays until he chooses another**; it stands in the prototype as the first choice, to compare with.

## Look at these first

Folder `C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\mushaf-design\reference\`:

| File | What it shows |
| --- | --- |
| `ayah-number-red.jpg`, `ayah-number-black.jpg` | The number of an ayah in the author's own mushaf, enlarged: **the model of part A** |
| `surah-band.jpg`, `page-corner.jpg` | Its surah band, its border, its corner and the tab of the surah |
| `our-pages-1-2-now.webp` | Our first two pages (your design ج of task 11): **the model of part B** |
| `our-pages-3-4-now.webp` | Our other pages today |

The whole photos are in `..\..\mushaf-photos\` (`7.jpg` is a spread with a surah's beginning, `5.jpg` the opening pages). They are private: never in a repository, in the prototype or in a published picture. Follow their *arrangement*; draw every line yourself, never trace.

## Part A — the number of an ayah

One small SVG that we use everywhere an ayah ends: in the mushaf, the reader, the memorisation, the adhkar, the subjects, the search.

- **Near the photo:** an upright shape with six sides; two straight double sides; above and below a pointed cap, filled with the soft colour, with a round dot in its middle and a short dash on each side; its inner edge lightly lobed; the number in ink in the empty middle.
- Two versions of it, really different in their line: one as near as our own drawing can come, one lighter for small sizes.
- **It must be clear small:** at 20, 24, 32 and 48 px of height; with one, two and three digits («٤», «٢٢», «٢٨٦»); day and night; the number the size of a reader's eye, not of an ornament.
- The colours come from the direction: the line `--t-dot`, the fill a tint of it, the number `--t-ink`. It must also take the colour of a marker (three colours) and stay clear on the tint of the ayah being recited.
- One path for a colour, `viewBox` tight around the drawing, under 2 KB each. It must work as a CSS `mask` or an inline `<svg>` without an id.
- ⚠ §8.10 of `tajweed-docs/AGENTS.md`: **no cross, no plus, no four-pointed star**. The dot with a dash on each side must not read as a cross: look at it enlarged and small.

## Part B — the pages 3 – 604

Redraw the page so that it follows pages 1 and 2 without a jump, as the next leaf of the same printed book. Quieter than them: here one reads for an hour, and the two first pages stay the most beautiful.

**Two designs, really different**, beside the present one:
- **أ — the border of pages 1 and 2, narrower and simpler:** its scallops, its fine rulings, a corner drawn for itself.
- **ب — nearer to his printed mushaf:** the thin border of `page-corner.jpg`, much air, the tabs inside the line of the border.

**These rules are kept in both, as today:**

| What | Rule |
| --- | --- |
| Lines | 15 lines a page, each with the same words as now, filling the width; the last line of a surah and the basmala centred where they are centred now |
| The letters | Not smaller than today at the same width, on a computer and on a phone; no ornament under them, no line touching the border |
| Above | The juz at the right end, the surah at the left end, each in its tab |
| Below | The page's number, in the middle |
| The hizb and its quarter | In the **outer** margin, beside the line of its ۞: at the right of an odd page, at the left of an even one |
| A surah's beginning | A band of one line: the name in the middle in the surah-names font, «ترتيبها» at one end and «آياتها» at the other; two such bands may stand on one page (604 has three) |
| The spread | Two pages side by side on a computer, the odd one at the right, mirrored around the spine; one page on a phone |
| Colours | Only from the direction (`--t-…`), right in all 29, day and night. No fixed gold or blue |
| Always | The tint of the recited ayah, of the one under the pointer and of the three markers clearly seen |

## What to make

One file that opens from the disk: `C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\mushaf-design\mushaf-design.html`; scripts and drawings beside it.

1. A control for the design (today · أ · ب), the ayah number (today · 1 · 2), day and night, and at least six directions, with «mountains» and the one of the author's pictures among them.
2. These pages: **1 and 2, then 3 and 4**, first in the file, so that the passage from the opening pages to the others is seen; **5 and 7** (odd, a quarter in the outer margin); **50 and 51** (a surah's beginning, and a quarter on 51); **an even page with a quarter** (the first whose `rubAyahIds` is not empty); **545** (the author's photo, a surah beginning in the middle); **604** (three surahs).
3. Computer 1440 and 1024, phone 390 and 320.
4. A strip for part A alone: every size, one to three digits, markers, recited, day and night, and a line of an ordinary text (Amiri Quran) with the number after **one ayah**.

**The Quran's text** is never typed, changed, drawn or made by a model. A script copies it from the running backend (`http://localhost:8080/v1/pages/{n}`), and a check compares every word shown with it. The page fonts (`public/qf-fonts`) may be loaded from the web running on this machine; they are never copied into the file; without them Amiri Quran.

Draw one unit of the border, one corner and one band large first, until each is beautiful alone, then repeat it a whole number of times. Put your page beside `our-pages-1-2-now.webp` and beside his photo, ask what is poorer, correct, and look again at least three times.

## Limits

- No repository, no database, no download. Two Claude sessions are working in the repositories now. Stop no program you did not start (the web on 4201, the backend on 8080).
- The drawing of one design: at most 60 KB raw, about 15 KB compressed, drawn once and repeated with `<use>`.
- No animation. Nothing wider than the screen at 320 px. Forced colours and printing keep the words.

## Done means

- The file opens, and you looked at it in every width above, day and night, in six directions; corners, joins and repeats enlarged: no cross, no seam, no broken lobe.
- The check of the words passes; say how many ayahs.
- `tasks/task-15-report.md`: what you drew and why, which design and which number you recommend, the size of each, what the three looks changed, how each would enter Angular (files, the width of the number inside a line of the page fonts), what you did not check, and «Found, not done».
- `BOARD.md`: the row of task 15 → 🔎. One line to the author: «task-15 done», then stop.
