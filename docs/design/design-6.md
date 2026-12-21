# Design 6 — what changed and why

First called «design 3, version 2» (round 3 v2); the author renamed it design 6 / round 6 the same day so that every
design keeps its own number.

**2026-12-19.** The author, after comparing design 5 (ChatGPT's proposal of 2026-12-18) with design 3, agreed to take
the best of design 5 into design 3: «تمام أنت ممكن تاخد الأحسن من هناك وتطبقة عندنا - مع الأحسن بتاع 3 … أعمله في
تصميم جديد round 3 v 2 … اعمل ال html قبل ما تبدأ في ال angular».

- Prototype: [`prototypes/round-6.html`](prototypes/round-6.html), written by
  [`prototypes/tools/build_round6.py`](prototypes/tools/build_round6.py); new texts in
  [`prototypes/i18n/round6/texts.json`](prototypes/i18n/round6/texts.json); fonts in
  [`elements/design-6/fonts/`](elements/design-6/fonts/).
- Open it from this checkout with the five repositories side by side, through a local server at the workspace folder
  (for example `python -m http.server` in the workspace folder, then `/tajweed-docs/docs/design/prototypes/round-6.html`):
  the printed pages use the web's local King Fahd fonts beside it, and fall back to Amiri Quran without them.
- **Design 3 still governs the apps.** Nothing in `tajweed-frontend` changed. Design 6 goes to Angular only after the
  author reviews this HTML.

## 1. Kept from design 3

| What | Where it comes from |
| --- | --- |
| The 28 directions, each by day and by night, and every colour of them | `tokens-design-3.json` — the same values checked by `tools/design3_palettes.py` (the builder stops if any pair it uses is under the direction's minimum) |
| The 28 landscapes, day and night | `elements/design-3/landscapes/` — the same SVG files (0.4 – 5 KB each), never redrawn |
| The icons and the logo | `elements/design-3/` — the logo drawn in the direction's own ink and dots |
| The reason of every direction: its note, its colour roles, its ayahs and hadith | design 3's own F19 data (`var WHY` in `round-3.html`), read by the builder, never retyped |
| The printed mushaf page | the web's `mushaf.scss`: the ornamented frame, the juz and surah tabs, the surah band with «ترتيبها» / «آياتها», the oval cartouche of pages 1 – 2, the quarter's label in the outer margin, the page number in its cartouche; two pages from 1024 px, the juz list beside them |
| The prayer times on the path of the sun | design-3-meanings.md §5 |

## 2. Taken from design 5

| What | In design 6 |
| --- | --- |
| A calm home | «تابع القراءة» (surah, ayah, page, juz; متابعة and استماع), the next prayer, three shortcuts (الأذكار، القبلة، المسبحة) and a link to «كل الأقسام» |
| The grid of sections moved off the home | «كل الأقسام» holds design 3's home tiles and the Lives row, in design 3's order |
| A short header | four links (الرئيسية، القرآن، التلاوة، كل الأقسام), the Hijri date (Umm al-Qura) and the time, search, the day / night switch, settings; on a phone a dock with the same four links |
| A smaller landscape | the direction's landscape on top of the «تابع القراءة» card, 3 : 1, at most 170 px high — not across the page |
| Points on the drawing (F19) | a point over the part of the landscape each colour is named after; touching it shows the colour, its role and its value; beside it the direction's note, its ayahs (copied from Tanzil, with a link that opens the ayah in our own reader) and hadith references |

Not taken: design 5's watercolour paintings (≈ 18 MB of PNG). They may become extra directions later, as SVG or at least
compressed, with their source recorded — a separate decision of the author.

## 3. The notes the author approved on design 5, applied here

| Note | Version 2 |
| --- | --- |
| Paintings as SVG, or compressed, with their source | only design 3's SVG landscapes are used |
| F19 in all 22 languages, not English fallbacks | every text of the page exists in the 22 languages; the build stops if one is missing (the new ones in `i18n/round6/texts.json`: the role names, the logo note, Mountains' note …) |
| Tafsir links open our own screen | «تفسيرها في التطبيق» opens the ayah in our reader (the tafsirs are in its ayah actions); no link leaves the app |
| The colour-blindness check of Mountains | `design3_palettes.py` (2026-12-19): Mountains lowest 8.36 : 1 by day (deuteranopia) and 9.14 : 1 by night (protanopia); all pairs of the 28 directions pass |

## 4. The points of F19

Each direction's roles are design 3's (`WHY.roles`); the builder places one point per role at the part of the drawing
that colour is named after (design-3-meanings.md §3.1 – §3.28; the positions are in `POINTS` in the builder, in the
drawing's own 360 × 120 coordinates). A point's position is a design choice, not an interpretation — the page says so
under every direction (design 2's sentence, in the 22 languages).

## 5. The Quran on the printed pages

- The text is Tanzil's Uthmani file, copied; every line is a slice of a Tanzil ayah, and the build checks that the
  slices rebuild every one of the 6,236 ayahs exactly.
- The line breaks are DigitalKhatt's old Madinah layout (1405H), checked word by word against Tanzil; the 9,046 lines
  were compared with the backend's `mushaf_line` (read-only, 2026-12-19): the same kinds and the same last ayah on
  every line; the first ayah differs on 566 lines only where, as printed, an ayah's number opens the next line.
- The quarter at 15:49 as printed (AGENTS.md §8.1); 199 quarter marks (none before an ayah 1).
- The King Fahd QCF V1 glyphs per line from `assets/kfgqpc/mushaf.txt`: one glyph for a word and one for every mark
  Tanzil writes apart after it (a pause mark, the saktah's small seen, the sajdah sign). Four pages whose codes do not
  follow the layout word by word are drawn in Amiri Quran with the same lines: **12, 254, 566, 589** (design 5 had nine,
  because it counted the small seen inside «وَيَبْصُۜطُ» as a glyph and not the saktah after a word).

## 6. Checked on 2026-12-19

- 14 screens × 22 languages at 390 px: no missing text, no placeholder left, no horizontal scroll; the same at 320,
  820 and 1440 px in five or six languages each (both directions); right to left for Arabic, Urdu, Persian and
  Pashto, each in its own font.
- Day and night, the reader with the King Fahd fonts (two pages from 1024 px, one on a phone), the opening pages.
- No cross shape (looked at, and a simple check of the icon paths in the builder), no person, nothing of the unseen —
  the drawings are design 3's.

## 7. The watercolour samples (2026-12-19, later)

The author: «الصور المستخدمة في الصفحة الرئيسية مش عاجباني - الصور بتوع design 5 شايفهم أفضل … أعد إنشاء الصور كلها
بتاعت ال direction كلها علشان تبقي مائية … لو direction هناك مش عندنا أدرسة وهاته بالأدلة بتاعته بألوانه», and after
the agent's opinion, «Yes, two samples». Two samples first, before every direction is redrawn:
[`prototypes/round-6-samples.html`](prototypes/round-6-samples.html), written by
[`prototypes/tools/watercolour.py`](prototypes/tools/watercolour.py).

- **Vector masters, not paintings.** The watercolour look is made by SVG filters — a wet, wobbling edge, a darker rim
  where the pigment dries, granulation, the paper's grain and mottling — over washes laid one over another; every shape
  is made by code with a fixed seed. 89 – 97 KB a drawing (a design 5 painting is about 2 MB). ⚠ Android's and iOS's
  vector formats do not run SVG filters: the phones get WebP files exported from these masters at their sizes.
- **«الجنّتان» redrawn**, and two things corrected against the sources: the silver **domes are removed** — neither the
  ayahs nor al-Bukhari 4878 («جنتان من فضة آنيتهما وما فيهما») mention domes; and **no sun, moon or star** in its sky —
  «لَا يَرَوْنَ فِيهَا شَمْسًا وَلَا زَمْهَرِيرًا» (76:13): a soft light with no source; the night drawing is only the app's
  night theme. The same two rules will be applied to the other directions drawn from Paradise when they are redrawn
  (al-Kawthar, the extended shade, the rivers, the lofty dwellings, fruit hanging near, the tents). Its F19 points moved
  to the new drawing.
- **«صِنوان» (13:4), new, from design 5's list**, drawn from al-Sa'di and Ibn Kathir (quran.ksu.edu.sa, read
  2026-12-19): neighbouring plots — good land beside a salt flat that grows nothing (Ibn Kathir), crops, vines; three
  palms from one root and one on its own (al-Sa'di: «عدة أشجار في أصل واحد»); one channel of water in front of them
  all; dates yellow and red, grapes dark and pale — the difference in colour Ibn Kathir names. Its sample palette
  (grape-plum buttons, red-date dots, palm-green prayer) passes design 3's contrast and night rules (lowest 5.20 : 1).
  It becomes a full direction (its tokens, F19 note and points, the 22 languages) when the author approves the style.
- The other directions of design 5 not in design 3, for after the samples: «مَعالِم» (16:15 – 16, 6:97), «منازل»
  (10:5), the bees «مختلف ألوانه» (16:68 – 69) and «الينابيع» (39:21) — each studied in its tafsirs first.

**The author's verdict (2026-12-20):** «الرسومات مش عاجباني - حاسسها مش هاتشد ال user زي رسومات تصميم 5». The agent
agreed: drawings made by code stay tidy but lack a painting's life. **Decided: painted watercolours, generated by
ChatGPT** from a written brief per direction and checked by Claude, detail by detail, against the brief and the tafsir
— [`design-6-paintings.md`](design-6-paintings.md); the agreement between the two agents in AGENTS.md §1.1. An
exception to the vector rule for the landscapes only: the master is the PNG ChatGPT makes, the app gets WebP (about
150 KB) cut from it; icons and the logo stay SVG. The SVG samples and `tools/watercolour.py` stay as a record; what
they taught is kept in the briefs — the two gardens without domes or sky lights, and Sinwan's composition and palette.

**The first pilot in design 6 (2026-12-20):** `round-6.html` now shows a direction's painting as soon as its PNG
exists — the day half or the night half of the one file, its ground on the card's edge — and its SVG drawing when it does
not; the points of F19 stand where the brief places the subjects (`PAINTINGS` in the builder). **«صِنوان» is now a
direction of design 6** (29 directions; its tokens in `tokens-design-6.json`, its name and note in the 22 languages,
before Mountains). The author, seeing the first two paintings: too busy, like design 4 — **simple, like design 5**; the
brief rewritten with a binding «Simplicity» rule and a table of places for each painting.

**Design 6 rebuilt on design 5's layout (2026-12-20, later).** The author, with a screenshot of design 5's home: «خلي
التصميم كله زي تصميم 5 — يعني الصورة واخده معظم الشاشة … هانعمله من الأول علي تصميم 5 بالحاجات اللي عندنا كلها»;
his answers: **our directions' colours** (design 3's tokens and design 6's), **every direction shown, its old drawing
until painted**, the painting briefs **after** this rebuild, **our reader** in design 5's look. Built in
`build_round6.py` (our own code; nothing of `build_round5.py` imported):
- the header as design 5's: the name under the logo, four text links with a dot under the current one, the Hijri date
  with the time in bold beside a thin line, three bare icons; the dock on phones;
- **the home as design 5's**: the painting takes most of the screen (its half 3 : 1, its edges fading into the page),
  «تابع القراءة» beside it with the surah's name in large Amiri, the page and the juz, «متابعة» and «الاستماع»; under the
  painting the direction's name (to settings) and «لماذا هذا التصميم؟»; under a thin line the next prayer with
  «مثال توضيحي» and the three shortcuts; the sun path left for the prayer screen;
- **F19 as design 5's**: the direction's name and the chosen colour (its name, swatch, value), the note and the
  disclaimer beside the painting with its points; the colours as chips under it; the ayahs and the hadith below;
- the index, all sections, settings (each direction as a small painting or drawing), search and recitation in the
  same light style; the printed pages unchanged;
- new texts in the 22 languages: «سورة {name}», «مثال توضيحي»; new contrast pairs checked for every direction
  (primary, ink and dot on the page's background).

**2026-12-21 (ChatGPT) — the sun path returns to the home.** Below the painting, a dotted arc runs in the
reading direction. Sunrise and Maghrib sit on the horizon, Dhuhr at the peak, Fajr and Isha below the horizon.
A ring and an underlined time mark the next prayer. The summary labels the six times as examples. The arc uses
the selected colours and mirrors with the language. Its positions illustrate [design 3 §5](design-3-meanings.md).
On phones it sits between the summary and the shortcuts.

## 8. For the author

1. Review the HTML (home, القرآن, التلاوة, كل الأقسام, settings, «لماذا هذا التصميم؟»), by day and by night, on a phone.
2. Then: build design 6 in Angular — the header and dock, the new home, «كل الأقسام», and the F19 screen; the reader
   is already the web's.
3. Later and separate: design 5's paintings as extra directions.
