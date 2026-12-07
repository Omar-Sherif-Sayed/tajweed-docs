# F12 adhkar from «حصن المسلم» — the plan, approved and built (2026-12-08)

**Status: ✔ approved by the author on 2026-12-08 («Approved, build it» — the five tables, the book's text as a public
file, the ayahs from Tanzil, the counts from the reviewed list; the Quran passages' columns changed as in §3, «موافق
(المقترح)») and built the same day: `tajweed-backend` 1a043c4 (migration 1.7.0 / 1.7.1, module `adhkar`),
`tajweed-frontend` 051286d (`/adhkar`, the virtues page). What was built: §6.**

## The author's decisions (2026-12-07)

> «لا أنا مش مع إرسال إيميلات تخص الكتاب / الشيخ نفسه رحمه الله عليه عاوز كتابه يتنشر هانعتمد علي كده - الأذكار
> والكتاب هاتحط فيهم المصدرين (sunna.com و موقع الشيخ الرسمي) وكمان هاتخليهم في صفحة المصادر ماتنساش تحط فيها موقع
> الشيخ / بالنسبة للكلام هاتقارنه وتاخد التشكيل الأكثر اللي من الكتاب … / ماتنساش لو لقيت اي فضل فيه تحطه في قسم
> الفضائل»

1. **No letter about the book.** The permission is the book's own printed notice (print and distribute free of
   charge, without deletion, addition or change, «وقف لله تعالى») and the author's wish in his preface that it be
   spread (`../permissions/answers/04-hisn-almuslim-printed-notice-2026-12-07.md`).
2. **Both sources on every dhikr and on the Sources page:** the Sheikh's official site (`binwahaf.com/ar/book/854/`)
   and sunnah.com (`hisn`).
3. **The text and its tashkeel are the book's** (the Sheikh's own edition — fuller marks than sunnah.com's), compared
   with sunnah.com.
4. **Every virtue the book states goes to the virtues section (F29).**

## 1. The book's text, taken from the official PDF — done, nothing typed

The PDF's text layer is broken, but its fonts keep **the name of every glyph** (`lam.1`, `fatha`, `afii57458`,
`shaddafatha` …). A decoder (kept privately with the PDF, `ai-agent-workspace\Tajweed\sources\hisn-almuslim\extract\`)
reads each page's glyphs with their positions, turns each name into its letter or mark, puts each mark on the letter
under it and rebuilds the lines right to left. No word was typed or guessed. One page (p. 33) uses fonts without
names: its glyphs were matched by shape against the named glyphs of the other pages, and checked on a glyph sheet.

| Check | Result |
| --- | --- |
| Structure | the preface, «فضل الذكر», **132 chapters** (numbers 1 – 132 in order), **267 adhkar** (1 – 267, none missing, none twice), **314 footnotes** — every footnote has its mark in the text and every mark its footnote |
| The words, against sunnah.com's `hisn` (268 entries) | **260 match letter for letter.** The other 8 are explained: sunnah.com puts the evening wording inside 78 and 89 (the book has it in a footnote), adds the count's words to 80 and 90, splits 75 (75, 75a), and numbers chapter 31's last steps differently (115); 82 has one extra «الله»; **133 is the one real difference** — the book «يَنْتَهِي عَمَّا وَسْوَسَ فِيهِ», sunnah.com «عما شك فيه» |
| The tashkeel | the book **0.83 marks per letter**, sunnah.com 0.59 (and sunnah.com writes tatweel). Where both put a vowel on the same letter and differ (67 places) the differences are sunnah.com's (e.g. «اللهُمِّ» seven times, «نَبِيِّنا») or a stop on a sukun; the three that were the decoder's (a mark on the wrong letter) were corrected and each checked on the page image: «وَالعِلَاجُ» (p. 5), «لِلْمَرِيضِ» (p. 94), «جَابِرٌ» (p. 126) |
| Pages read beside their images | 7, 13, 14, 33, 79, 80 and the three above |

What the decoder keeps apart, because the book draws them apart: the **sub-steps of a dhikr** «(١) (٢)…» (blue, on
the line) and the **footnote marks** (black, small and raised), and the quote marks «» around the Prophet's ﷺ words.

**The Quran inside the book** (Ayat al-Kursi, the last two ayahs of al-Baqarah, al-Ikhlas and al-Muawwidhatayn, 3:190 –
200, the ayahs of «فضل الذكر» …): each is marked by its footnote («سورة البقرة، الآية: ٢٥٥»). By §6.1 the
application shows **the ayahs from the Tanzil text it ships**, by surah and ayah, not the book's copy (which is in
everyday spelling in places, e.g. «وَاشْكُرُواْ»). ✔ The author approved (2026-12-08).

## 2. The virtues (F29) — 52, each with the book's takhrij

| Where in the book | Entries |
| --- | --- |
| «فضل الذكر» | 4 ayahs (2:152, 33:41, 33:35, 7:205 — shown from Tanzil) and 9 hadiths |
| Chapter 50 «فضل عيادة المريض», 107 «فضل الصلاة على النبي ﷺ», 130 «فضل التسبيح والتحميد والتهليل والتكبير» | 18 adhkar (149; 219 – 223; 254 – 265) |
| Footnotes that state a dhikr's virtue — «من قالها حين يصبح …» | 19 (adhkar 2, 69, 71, 75, 76, 79, 80, 81, 83, 86, 87, 91, 93, 97, 100, 101, 106, 111, 143) |
| Adhkar whose own text is a virtue | 2 (153 «من كان آخر كلامه لا إله إلا الله دخل الجنة», 250) |

Each is shown verbatim with the book's takhrij as the book gives it (often with al-Albani's grading). ⚠ One to note
(F29 shows only authentic narrations, with the grade its source states): the virtue of dhikr 83 («حسبي الله …» seven
times) — the book's takhrij says Ibn al-Sunni has it raised to the Prophet ﷺ and Abu Dawud as a Companion's saying,
and «صحّح إسناده شعيب وعبدالقادر الأرناؤوط». It is shown with exactly that takhrij.

## 3. The tables — ✔ approved 2026-12-08 (migration 1.7.0, module `adhkar`)

| Table | Columns |
| --- | --- |
| `hisn_chapter` | `pk_id` smallint PK (0 = «فضل الذكر», 1 – 132 — the book's numbers; check 0 – 132) · `title` text NOT NULL (verbatim) · `page` smallint NOT NULL · `text` text NULL (the text of chapter 0) · `created_at`, `updated_at` |
| `hisn_item` | `pk_id` smallint PK (1 – 267, the book's number) · `chapter_id` smallint NOT NULL FK `hisn_chapter` · `number_in_chapter` smallint NULL (the book's «(n)») · `page` smallint NOT NULL · `text` text NOT NULL (verbatim, the footnote marks kept as positions) · `repeat_count` smallint NULL · `repeat_text` text NULL (the book's own words for the count, e.g. «ثلاث مرات») · `sunnah_hadith_number` varchar(20) NULL (sunnah.com's `hisn` number: «75», «75a») · `created_at`, `updated_at` · unique (`chapter_id`, `number_in_chapter`) |
| `hisn_footnote` | `pk_id` serial PK · `chapter_id` smallint NULL FK · `item_id` smallint NULL FK (one of the two — named check) · `page` smallint NOT NULL · `marker` smallint NOT NULL (its number on that page) · `text` text NOT NULL (verbatim) · `created_at`, `updated_at` · unique (`page`, `marker`) |
| `hisn_quran_passage` | `pk_id` serial PK · `footnote_id` integer NOT NULL FK (the footnote that names the ayahs) · `surah_id` smallint NOT NULL FK `surah` · `ayah_from`, `ayah_to` smallint NOT NULL · `created_at`, `updated_at` |
| `hisn_virtue` | `pk_id` serial PK · `position` smallint NOT NULL UNIQUE · `kind` varchar(20) NOT NULL (`FADL_AL_DHIKR`, `CHAPTER`, `FOOTNOTE`, `ITEM` — named check) · `item_id` smallint NULL FK · `footnote_id` integer NULL FK · `created_at`, `updated_at` |

**Changed with the author's approval (2026-12-08, «موافق (المقترح)»):** `hisn_quran_passage` points at the text that
holds the passage, not at a footnote — `chapter_id` or `item_id` (one of the two), `occurrence` (the n-th ﴿ ﴾ of that
text), `surah_id`, `ayah_from`, `ayah_to`, and `word_from` / `word_to` (null = the whole ayah; else where the book
quotes part of an ayah, counted in Tanzil's words) — because several passages have no footnote of their own and some
quote part of an ayah. `hisn_chapter` also holds the preface as −1.

The text is never repeated: a virtue points at the dhikr or the footnote it comes from. sunnah.com's own text and
English stay in the `sunnah_*` tables of 1.6.0 (database only, their terms), joined by `sunnah_hadith_number`.

**Where the book's text is kept (✔ the public file, 2026-12-08).** Recommended: a content file in `tajweed-backend`
(`src/main/resources/content/hisn-almuslim/`), imported by a Java migration that checks its SHA-256 and its counts
(132, 267, 314) — as the Quran text is — and a `content_source` row (the book, the official site, «the author's
printed notice: free to print and distribute, unchanged», the PDF's SHA-256), which also puts it on the Sources page.
The notice allows the book to be copied unchanged and free, so a public file is within it; the PDF itself stays
private. The alternative: the same file kept privately and loaded into the database only.

`repeat_count` is filled from a reviewed list (`content/reviewed/hisn-repeat-counts.csv`) that quotes the book's own
words for every count — e.g. 3 for «ثلاث مرات», 100 for «مائة مرة» — for the author to read (✔ approved 2026-12-08).

## 4. Endpoints and screens (after the tables are approved)

- `GET /v1/adhkar/chapters` (chapter 0 first) · `GET /v1/adhkar/chapters/{n}` (its adhkar with their footnotes, the
  Quran passages as references, the sunnah.com number and link, the English from sunnah.com when it has it) ·
  `GET /v1/adhkar/virtues`.
- The web (as the author asked on 2026-11-20, like the Hisn al-Muslim application): «الأذكار» — the chapters, «فضل
  الذكر» first, searchable; one dhikr per page with its count, its takhrij, and a counter at the bottom that counts
  down and opens the next dhikr (F24); under every dhikr **both sources**: «حصن المسلم — سعيد بن علي بن وهف القحطاني
  رحمه الله» linked to the official site, and «sunnah.com» linked to that dhikr's page; «وقف لله تعالى» on the
  chapter list. The virtues page (F29) gets a «حصن المسلم» part with the 52 entries.
- **The Sources page (now):** a list of the sites the content comes from, with the Sheikh's official site and
  sunnah.com (done 2026-12-08 on the web, `tajweed-frontend` `web-credits.ts` `CONTENT_SITES`).

## 5. Questions for the author

1. The five tables above — approved as written?
2. The book's text as a file in the public `tajweed-backend` (recommended), or private and in the database only?
3. The ayahs inside the book shown from the Tanzil text the application ships (recommended, §6.1)?
4. The counts from the reviewed list quoting the book's words?

✔ All four answered «Approved, build it» (2026-12-08).

## 6. What was built (2026-12-08)

- **Backend** (`tajweed-backend` 1a043c4): migration 1.7.0 (the five tables) and `V1_7_1__ImportHisnAlMuslim` — the
  book from `content/hisn-almuslim/hisn-almuslim.json` (134 parts with the preface and «فضل الذكر», 267 adhkar, 314
  footnotes, 27 Quran passages, 52 virtues) and the 22 counts from `content/reviewed/hisn-repeat-counts.csv`, after both
  files' SHA-256, the order, every mark, every passage and every count's words are checked; two `content_source` rows;
  module `adhkar` — `GET /v1/adhkar/chapters`, `/v1/adhkar/chapters/{number}`, `/v1/adhkar/virtues`; the Quran of
  every passage served from Tanzil's text, cut at the quoted words; each dhikr with its sunnah.com link (`urn` when
  synced, else `hisn:{n}`) and English when synced. Its integration test checks every part (marks, passages), the
  ayahs against Tanzil (2:152, part of 33:35, «الم», Ayat al-Kursi, 3:190 – 200, the three surahs of dhikr 76), the
  counts and the virtues.
- **Dhikr 76** (found in the browser check): page 57 prints the bracket before al-Falaq the other way and «﴾(ثلاث
  مرات)» after al-Nas, so the two surahs were not recognised as Quran; both brackets restored as dhikrs 70 and 99
  print them — now all three surahs come from Tanzil (passages 25 → 27).
- **Web** (`tajweed-frontend` 051286d): `/adhkar` (the parts, searchable, both sources and the book's notice),
  `/adhkar/:chapter?d=<number>` (one dhikr at a time, its takhrij, the book's words for its count, its page, its
  sunnah.com link, a counter at the bottom that counts down with a short vibration and opens the next dhikr); the
  virtues page's «من «حصن المسلم»» section with the 52 virtues, each linked to its dhikr; the misbaha links to the
  adhkar; texts in the 22 languages. Checked in the browser against a separate local backend (dhikr 76, the counter
  3 → 2 → 1 → dhikr 77, the virtues, the English interface).
- **The author's own backend** gets the tables when it is restarted (Flyway runs 1.7.0 and 1.7.1 at start).
