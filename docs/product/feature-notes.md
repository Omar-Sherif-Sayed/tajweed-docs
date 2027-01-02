# Feature notes and platform limits

The rules, the limits and the research behind each feature.
Section numbers are those of the parent [`AGENTS.md`](../../AGENTS.md), where this text stood until 2026-12-24. A path in
`code` is relative to the repository.

---

## 8. Feature notes and platform limits

### 8.1 F2 / F16 — Quran reader and search

**Opening the printed mushaf (2026-12-28, [11B](../sessions/2026-12-28-opening-pages.md), ChatGPT).**
Pages 1 and 2 use the approved ج illumination in the visitor's Design 7 colours. The mirrored leaves each
have seven lines between two panels, the surah name and order above, the ayah count below. The juz and
page number occupy the outer margins. Both basmalas have the same size. The first is numbered, the second
a heading. At night the tablets keep the full accent, and the three markers and their rosettes are lifted
on these two pages. A pending or failed QCF request keeps the Tanzil lines and plain surah title visible.
From page 3 on, the border is the same, narrower, with the juz, the surah and the page's number in tabs on its line
(2027-01-02, [record](../sessions/2027-01-02-mushaf-pages.md)).

**Reader (F2) — decision (author, 2026-11-17): a standard mushaf. One text colour, complete tashkeel, no coloured
words.**

- **Text:** the fully vocalised Uthmani script of the printed mushafs (Hafs, 6,236 ayahs), imported byte for byte
  (§6.1). It is drawn with the font made for that text, so that every mark appears exactly as printed: the tashkeel,
  the small alef, the madd sign, the sukun, the pause marks.
- **Rendering check on every client:** sample pages are compared with a printed mushaf, mark by mark, on real
  devices — a wrong font or a missing mark is treated as wrong data.
- **Page layout identical to the printed mushaf (author, 2026-11-17)** — so that a person who memorises from a
  printed mushaf finds no difference: page 1 is Al-Fatihah; page 5 begins with 2:25 and its first line ends with
  «جَنَّٰتٖ»; every page has 15 lines (pages 1 and 2 are the decorated opening pages); juz, hizb and quarter marks
  (۞) stand where the printed copy has them. This is the default reading view; a continuous "by surah" view is a
  second option. Go to surah / juz / hizb / page / ayah. Light and dark theme.
- **Which printed edition — research of 2026-11-17.** Two Madinah layouts exist in open data. The author's
  photographed page 545 (58:22 – 59:3) matches, line by line, the **old Madinah layout (1405H print, written by
  Uthman Taha)** and not the newer one, which breaks the same page differently. Proposed: the old Madinah layout.
  In that layout, ayah 2:25 takes lines 1–4 of page 5 (line 1 ends with «جَنَّٰتٖ», line 4 with «خَٰلِدُونَ ٢٥») —
  ✔ confirmed by the author on his printed copy (2026-11-17).
- **Layout source — candidates (☐ decided in task P0-12):**
  - **DigitalKhatt** (github.com/DigitalKhatt, sponsored by Tarteel): the whole Quran as 604 pages × lines, old and
    new Madinah layouts, in the `digitalkhatt.org` repository (MIT licence); fonts made for those layouts —
    `oldmadinafont` and `madinafont` (SIL Open Font Licence 1.1). ✔ Checked 2026-11-17: 604 pages; page 5 and page
    545 as above; the ۞ quarter marks are in the text. ⚠ The text's own origin is not stated: before use, a script
    must prove that every one of the 6,236 ayahs has the same words as the verified text (§6.1); any difference is
    listed and not shipped.
  - **King Fahd Complex page fonts (QPC V1, 1405H)** — one font per page, used by large Quran sites. ⚠ The
    Complex's own site lists its fonts as «قريباً» (no download, 2026-11-17); copies exist only on third-party
    mirrors with no licence file — not usable until the licence is confirmed (§6.8).
  - **QUL (qul.tarteel.ai) layout databases** — ⚠ the resource page says it has no copyright information; several
    open questions ask the same. Not usable until answered.
- **Round 2 findings (2026-11-17)** — details in `docs/design/prototypes/assets/README.md`:
  - The **King Fahd page fonts** reproduce the printed page exactly (checked on pages 1, 2, 5, 545, 546). Their
    glyph list matches the layout word by word except in **9 ayahs** (2:79, 13:37, 18:1, 19:38, 36:52, 69:8, 69:28,
    75:27, 83:14 — mostly saktah signs drawn as separate glyphs) and gives page 588 instead of 589 for 83:35: these
    need an explicit, reviewed table in `P0-12` before every page is shipped.
  - **Quarter sign at 15:49** — ✔ settled 2026-11-17: the author's printed copy (photo of pages 263–264) has the
    ۞ before 15:49, as the layout and the King Fahd data; Tanzil's metadata gives 15:50. In the applications the
    quarter positions come from the layout, not from Tanzil's metadata (`P0-12`).
  - **Fonts that can ship:** King Fahd page fonts (author's decision), DigitalKhatt Old and New Madina, Amiri Quran,
    Scheherazade New. KFGQPC Uthmanic HAFS 0.09 and 3.0 cannot (U+06DF shown as a dotted circle — the author,
    2026-11-26: no font with a wrongly drawn mark is used). DigitalKhatt Old Madina with the Tanzil text cannot either
    (tested 2026-11-26: the pause mark ۛ of 2:2 on the line, 9:1's small waw with madd broken). **The printed pages
    use Amiri Quran until the King Fahd page fonts are permitted** (the author, 2026-11-26): the same 15 lines and the
    same words on every line as the print — the line breaks in `mushaf_line`, the text always Tanzil's — only the
    letter shapes are Amiri's. **2026-11-27 (the author): the King Fahd QCF V1 page fonts through the Quran Foundation**
    (their font guide: bundling allowed while the account is active, credited, never offered separately), the words'
    glyphs and lines by Content Sync (`mushafs:2`); Amiri stays the fallback. A pause mark is drawn attached to its
    word, as printed (the author, 2026-11-27). ✔ **Default chosen by the author
    (2026-11-17): the King Fahd page fonts — Madinah mushaf 1405H.**
  - **The author's printed copy** (title page photographed 2026-11-17): «القرآن الكريم برواية حفص عن عاصم بالرسم
    العثماني», printed by دار طيبة, Cairo. Its pages 1, 2, 5, 263, 264, 545 and 546 match the old Madinah layout
    line by line. «بالرسم العثماني» names the spelling of the words (the Uthmani rasm), which every Madinah mushaf
    and the Tanzil Uthmani text follow — it is not the name of a font.
- **Surah details and the index (author, 2026-11-18).** Beside each surah's name: Makki or Madani, its number of
  ayahs and its order in the mushaf. On the mushaf page itself the header line shows «ترتيبها» and «آياتها» as
  the author's printed copy does; Makki / Madani is shown in the reader's title bar. An index (فهرس) lists the 114
  surahs (order, name, Makki / Madani, ayahs, first page) and the 30 juz (first ayah, first page). Source: Tanzil's
  metadata (`type`, `ayas`, page starts). ☐ `P0-12`: compare Makki / Madani with the index of the printed Madinah
  mushaf, surah by surah, and record any difference — the classification of a few surahs differs between sources.
- **Justification:** printed lines are filled by stretching letters (kashida), not by wider spaces. The DigitalKhatt
  fonts can do this; other fonts can only widen spaces. ☐ Decided with the font (P0-12).
- **The coloured name of Allah is withdrawn.** History, so that it is not proposed again without new facts: requested
  on 2026-11-16; the author's printed mushaf (reviewed by the Al-Azhar committee, Hafs) prints «الله» in red; no
  digital word list of that edition exists; printed mushafs do not agree on which words are coloured; deciding what a
  pronoun refers to is tafsir; a scholarly opinion objects to the colouring itself (islamqa.info, answer 21875). The
  author's rule: *"if you do not have a good example, don't do it."* It may return only as an optional setting, and
  only with a word list from an authoritative source that a qualified reviewer has checked.

**Search (F16) — added by the author, 2026-11-17.** One search box, three kinds of search:

| Kind | What the user types (illustration) | Result |
| --- | --- | --- |
| A word or several words, **with or without tashkeel** | the word with its marks, or the same letters without any mark | The ayahs that contain it, the match highlighted, the number of results, grouped by surah |
| **Surah name** | the Arabic name with or without «سورة» / «ال», the English name in its common spellings, or the surah's number | The surah |
| **Ayah number** | `2:255` · a surah name followed by a number · a number alone inside an open surah | The ayah, opened in the reader |

Rules:

1. **The displayed text is never changed for the search** (§6.1). Search uses a separate **search text** kept beside
   each ayah and never shown.
2. ⚠ **Why removing the tashkeel from the displayed text is not enough.** The mushaf is written in الرسم العثماني, and
   many words are spelled differently from everyday writing (for example the words for "the prayer" and "the book"
   carry a small alef instead of a written one). A user types the everyday spelling and would find nothing.
   **Solution:** the search text is the same Quran in everyday spelling, taken from a verified source — candidate:
   Tanzil's "Simple" (with tashkeel) and "Simple (Clean)" (without) text types (✔ they exist on tanzil.net/download,
   2026-11-17; same licence as §7.1). It is imported byte for byte, with its checksum, and a test proves it has the
   same 6,236 ayahs in the same order as the displayed text.
3. **What the user types is tidied before matching** — this is done to the query, not to the Quran: tashkeel and
   tatweel are removed when the query has no tashkeel; the forms of alef (أ إ آ ٱ ا) are treated as one letter;
   extra spaces are ignored. The same function is applied to the search text when the index is built, by code, in
   one place, with tests. ✔ **Fixed 2026-11-21 (P1-D3)**, in this order: Unicode NFC (marks typed in any order compare equal); the tatweel removed; the Quranic annotation signs U+06D6 – U+06ED (pause marks, small high letters, ۞, ۩) removed; أ إ آ ٱ → ا; ى → ي; ة → ه; without tashkeel every mark removed, with tashkeel the marks kept; spaces collapsed. A match is the tidied query anywhere inside the tidied ayah. Code: `ArabicSearchNormalizer` in `tajweed-backend`; ten reference queries with their counts in its `src/test/resources/search/reference-queries.csv`, computed by an independent implementation. Where the two spellings split words differently (363 ayahs, e.g. «يَـٰٓأَيُّهَا» / «يا أيها»), the whole ayah is highlighted, never a guessed word.
4. **With tashkeel:** when the query contains tashkeel, it is matched against the vocalised search text, so the marks
   the user typed must agree. **Without tashkeel:** all marks are ignored.
5. **The same results everywhere.** The web asks the backend (`GET /v1/quran-search`, PostgreSQL); the phones search
   on the device so that it works without a network (SQLite full-text search). All three are built from the same
   search-text file, and a fixed list of test queries with their expected number of results runs on all three.
6. **Surah names** are matched against our own list (Arabic names, English names, common spellings), tidied by the
   same function. The list is data with a source, like everything else.
7. Searching inside translations and tafsirs is not part of F16 (it depends on the licences of §7.2).

### 8.2 F3 / F4 — Recitation

- Modes: one surah · an ayah range · from a start ayah to the end of the Quran and again from Al-Fatiha, without end.
- Per-ayah playback and highlighting use either ayah files (EveryAyah) or surah files with ayah timings (mp3quran).
- A recitation style is offered only where it really exists (§7.3); an incomplete mushaf shows which surahs it has.
- Background playback with lock-screen / notification controls on both phones; Media Session on the web.

### 8.3 F11 — Resilient playback (radio and recitation)

- Every recitation and station has an **ordered list of sources**. On an error: retry the same source with a growing
  delay (capped, e.g. 30 s), then the next source, round and round, **without limit**, until the user stops it.
- The device's "network is back" signal triggers an immediate retry. A file resumes at the same position; a radio
  resumes at the live point. The screen shows «جارٍ إعادة الاتصال…» instead of an error.
- Android: Media3 ExoPlayer in a media-playback foreground service. iPhone: AVPlayer + network path monitor +
  background audio mode. Web: the audio element + `online` event (⚠ the browser tab must stay open).

### 8.4 F7 — Radio

- A station record: country, names (AR / EN), the broadcaster's site, stream addresses (primary + alternatives),
  verification date, health status. A backend scheduler tests the streams and hides dead ones.
- "Free and available" is applied as: **only a stream the broadcaster itself publishes openly**; we never re-broadcast
  it through our server. ⚠ We cannot certify each country's broadcast law; a station is removed at its owner's request.

### 8.5 F8 / F10 — Prayer times and Qibla

- Calculated on the device from its location (or a chosen city): calculation method, Asr school (Shafi'i / Hanafi),
  high-latitude rule, per-prayer minute adjustment. The default method follows the country; the user can change it.
  ⚠ Times can differ by a minute or two from a local mosque's calendar — the method and adjustments are shown.
- **By the user's own location, on the web and on the phones (author, 2026-11-17)** — Egypt, Saudi Arabia and
  Japan get different times, and a different default method where the country has an official one: Egypt → the
  Egyptian General Authority of Survey; Saudi Arabia → Umm Al-Qura (☐ each confirmed with a named source in
  `P2-D1`). A country without a verified source falls back to Muslim World League and the screen says so. Web:
  the browser asks for the location (or the user picks a city); the calculation runs in the browser and the
  location is never sent to the backend.
- **Not to be forgotten (author, 2026-11-17):** `P2-D1` — the default prayer-time method of every country, each with a named official source (the author, 2026-11-17: it may be done at any time, before phase 2 starts). Plan: `docs/plan/execution-plan.md`, `P2-D1`.
- Background by time of day (Fajr, sunrise, Dhuhr, Asr, Maghrib, Isha) — §13.
- Qibla: bearing calculated from the location to the Kaaba + the phone's compass, with a calibration hint.
  ⚠ Web on a computer has no compass: it shows the bearing on a map / as degrees.

### 8.6 F9 — Adhan (⚠ real platform limits)

| Platform | What is possible |
| --- | --- |
| Android | Full adhan at the exact time, even when the app is closed (exact alarm + playback service). Needs the notification and exact-alarm permissions; some manufacturers' battery savers must be disabled by the user. |
| iPhone | ⚠ When the app is not open, iOS only plays a **notification sound shorter than 30 seconds**. So: a short adhan in the notification; the **full adhan plays when the user opens the app** (or taps the notification). This is Apple's rule for all applications. |
| Web | ⚠ Only while the page is open. No reliable adhan from a closed browser. |

### 8.7 F6 — Tajweed curriculum (content scope)

Order follows the classical teaching order. Every lesson: the rule, its letters, the memory word, examples from the
Quran with audio (an ayah or a word clip from the chosen reciter), and the source. Memory words to include — each one
is re-checked against تحفة الأطفال / المقدمة الجزرية before publishing:

| Topic | Rules and memory words |
| --- | --- |
| النون الساكنة والتنوين | الإظهار الحلقي (ء هـ ع ح غ خ): أوائل «أخي هاك علمًا حازه غير خاسر» و«إن غاب عني حبيبي همّني خبره» · الإدغام: «يرملون» (بغنة «ينمو»، بغير غنة: ل ر) · الإقلاب: الباء · الإخفاء (15 حرفًا): أوائل «صف ذا ثنا كم جاد شخص قد سما / دم طيبًا زد في تقى ضع ظالمًا» |
| الميم الساكنة | الإخفاء الشفوي (ب) · إدغام المثلين الصغير (م) · الإظهار الشفوي (باقي الحروف) |
| النون والميم المشددتان | الغنة |
| اللام | القمرية: «ابغ حجك وخف عقيمه» · الشمسية: أوائل «طب ثم صل رحمًا تفز ضف ذا نعم / دع سوء ظن زر شريفًا للكرم» · لام لفظ الجلالة (تفخيم وترقيق) |
| المدود | حروف المد «نوحيها» · الطبيعي والبدل والعوض والصلة · المتصل والمنفصل · العارض للسكون واللين · اللازم (كلمي وحرفي) · الحروف المقطعة: «نقص عسلكم»، «حي طهر»، «صله سحيرًا من قطعك» |
| مخارج الحروف | الجوف، الحلق، اللسان، الشفتان، الخيشوم |
| صفات الحروف | الهمس «فحثه شخص سكت» · الشدة «أجد قط بكت» · التوسط «لن عمر» · الاستعلاء «خص ضغط قظ» · الإطباق (ص ض ط ظ) · الإذلاق «فر من لب» · الصفير (ص ز س) · القلقلة «قطب جد» · اللين، الانحراف، التكرير، التفشي، الاستطالة |
| التفخيم والترقيق | حروف الاستعلاء · أحكام الراء · أحكام اللام والألف |
| المتماثلان والمتجانسان والمتقاربان | الإدغام وأنواعه |
| الوقف والابتداء | أنواع الوقف، علامات الوقف في المصحف، السكت، همزة الوصل والقطع، الروم والإشمام |

### 8.8 F5, F12, F13, F14 — Text content

- **Tafsir (F5):** "all its tafsirs" = a fixed list of named tafsirs we have the right to show (§7.2), Arabic first.
- **Adhkar (F12):** categories, each dhikr with its text, repeat count, reference and virtue as in the source book; a
  tap counter; no reminders (the only notification is the adhan, §2).
- **Hadith (F13):** ⚠ "all hadiths" is hundreds of thousands of narrations. Proposed start: الأربعون النووية, then صحيح
  البخاري and صحيح مسلم, each hadith with number, grade and a link to its page on الدرر السنية for the takhrij and
  explanation (we link to the explanation rather than copy it, unless Dorar permits) — §18 Q11.
- **Books (F14):** a reader with volumes / chapters / pages and search; large texts are loaded by chapter.

### 8.9 More languages (author, 2026-11-17 and 2026-11-18)

Arabic and English first. The author asked on 2026-11-17 for German, Italian, Japanese and Chinese, and on 2026-11-18
for Russian, Spanish, German, Italian, French, Urdu ("Pakistani" — Urdu is Pakistan's national language), Hindi,
Korean and Indonesian, and asked which others should be there. The agent recommended Turkish, Bengali, Persian,
Malay, Swahili, Hausa, Portuguese, Pashto and Uzbek — languages of large Muslim communities, each with a published
translation of the meanings on QuranEnc. ✔ **The author accepted all nine (2026-11-18): 22 languages in all.** He
confirmed that «الباكستانية» means Urdu, and that Hindi, written twice in his message, is one language. Others on
QuranEnc, not planned, can be added later: Tamil, Bosnian, Albanian, Kurdish, Somali, Amharic, Tagalog, Thai.

**All 22 available from the first release (author, 2026-11-19: "make all languages available now").** What it
means, and the conditions that keep it correct:

- The interface works in every language: its texts, its direction (right to left for Arabic, Urdu, Persian, Pashto),
  its font, and numbers and times in its own format (the platform's locale functions; Persian, Pashto and Bengali
  use their own digits). **Arabic: «١٢٣» for every number, date, time and number field, like the mushaf (author, 2026-12-25)**, in
  every client. Texts of the sources, licence names, versions of a source, links and codes stay as they are.
- **Interface texts:** the agent wrote drafts of all 20 languages for the prototype (`docs/design/prototypes/i18n/`,
  153 texts each with round 4, checked by the build: every key present, every number slot kept). **No native
  readers** (author, 2026-11-19): the screen says "Interface translation by the project. Found a mistake? Report it
  on GitHub."; the author collects the reports (GitHub issues) and the agent corrects them (`LANG-02`). The texts
  most likely to need corrections are Hausa, Pashto, Uzbek and Swahili.
- **Religious content does not change:** the Quran is always the Arabic text; a meaning in a language is shown only
  from a published translation by a named translator with permission (QuranEnc, `P0-13`); without it the Arabic is
  shown with a note (§6.10). Hadith and adhkar texts likewise.
- **Surah names:** Arabic names for Arabic-script languages, Tanzil's transliteration for the others in the
  prototype; ☐ a named source for surah names per language (`LANG-02`).
- The first release is therefore larger: 22 store listings and more fonts to ship.

**On the first screen (author, 2026-11-18: "a drop-down list or anything better"):** a language button shows the
current language in its own script and the number of languages; it opens a list over the screen with a search box
(a language can be found by its own name, its Arabic name, its English name or its code), the device's own language
first (read on the device, never sent anywhere), then all 22 languages. Each row shows the language in its own
script, its name in the interface language and "right to left" where it applies; choosing one switches the whole
interface at once. Prototypes: phone 1 of each design (`docs/design/prototypes/round-1.html` … `round-3.html`).

| Code | Language | Script, direction | Interface font (☐ licence read before use) | Published translation of the meanings — QuranEnc, read 2026-11-18 |
| --- | --- | --- | --- | --- |
| ar | العربية — Arabic | Arabic, RTL | Noto Naskh Arabic; the books in Amiri (R25) | — (the Quran itself) |
| en | English | Latin, LTR | Inter | ☐ several on QuranEnc (e.g. Saheeh International) |
| ru | Русский — Russian | Cyrillic, LTR | Inter | ☐ Rowwad Translation Center; Abu Adel |
| es | Español — Spanish | Latin, LTR | Inter | ✔ Muhammad Isa García; Noor International Center |
| de | Deutsch — German | Latin, LTR | Inter | ✔ Frank Bubenheim and Dr. Nadeem Elyas; Rowwad; Abu Rida |
| it | Italiano — Italian | Latin, LTR | Inter | ✔ Rowwad Translation Center |
| fr | Français — French | Latin, LTR | Inter | ✔ Rashid Maash; Dr. Nabil Radwan; Muhammad Hamidullah |
| ur | اردو — Urdu (the national language of Pakistan) | Arabic script (Nastaliq), RTL | Noto Nastaliq Urdu | ☐ Muhammad Ibrahim Junagarhi; Dr. Muhammad Luqman Salafi |
| hi | हिन्दी — Hindi | Devanagari, LTR | Noto Sans Devanagari | ☐ Azizul Haq al-Umari |
| ko | 한국어 — Korean | Hangul, LTR | Noto Sans KR | ☐ Hamid Choi; Rowwad |
| id | Bahasa Indonesia — Indonesian | Latin, LTR | Inter | ☐ Indonesian Ministry of Religious Affairs; Sabiq |
| ja | 日本語 — Japanese | Japanese, LTR | Noto Sans JP | ☐ Saeed Sato |
| zh | 中文 — Chinese | Chinese (simplified), LTR | Noto Sans SC | ☐ Muhammad Makeen (attribution to be checked) |
| tr | Türkçe — Turkish | Latin, LTR | Inter | ✔ Rowwad Translation Center; ☐ others |
| bn | বাংলা — Bengali | Bengali, LTR | Noto Sans Bengali | ☐ Abu Bakr Zakaria; Rowwad |
| fa | فارسی — Persian | Arabic script, RTL | Vazirmatn or Noto Naskh Arabic | ☐ Rowwad Translation Center |
| ms | Bahasa Melayu — Malay | Latin, LTR | Inter | ☐ Abdullah Basmeih |
| sw | Kiswahili — Swahili | Latin, LTR | Inter | ✔ Ali Muhsin al-Barwani; Dr. Abdullah Muhammad Abu Bakr and Sheikh Nasser Khamis; Rowwad |
| ha | Hausa | Latin, LTR | Inter | ✔ Abubakar Mahmoud Gumi |
| pt | Português — Portuguese | Latin, LTR | Inter | ✔ Dr. Helmi Nasr |
| ps | پښتو — Pashto | Arabic script, RTL | Noto Naskh Arabic | ☐ Rowwad; others |
| uz | Oʻzbekcha — Uzbek | Latin, LTR | Inter | ☐ Muhammad Sadiq Muhammad Yusuf; Rowwad |

✔ = read word for word on quranenc.com/en/home; ☐ = read only in a summary of that page, to be checked. Al-Mukhtasar
and Tafsir al-Sa'di entries on QuranEnc are tafsirs, not translations of the meanings. ⚠ QuranEnc says its
translations "can be downloaded and re-published, subject to" its Terms and Policies, but the link to them leads
nowhere (2026-11-18) → ask in writing (`P0-13`) before any translation is shipped.

What this means from day one, in all four codebases:

- No user-facing text in code: every text has a key in a language file (`ar`, `en`; later the other 20 codes of the
  table above).
- Numbers, dates and times are formatted through the platform's locale functions, never by hand.
- Layouts work in both directions (Arabic right to left, the others left to right) and do not assume a word
  length: German is long, Japanese and Chinese are short and need their own interface fonts.
- The language list is data (code, native name, direction, font), so adding a language does not change screens.
- Four of the planned languages are written right to left (Arabic, Urdu, Persian, Pashto); Urdu needs a Nastaliq
  font. Hindi, Bengali, Korean, Japanese and Chinese need their own fonts.
- Every language's interface text is translated by the agent and corrected from users' reports on GitHub (`LANG-*`
  tasks, §14.1; author, 2026-11-19 — no native readers).
- Backend: `Accept-Language` decides the language of messages and of names that exist in that language; content
  tables keep one row per language.
- ⚠ **Religious content in a new language** (meaning of the ayahs, tafsir, hadith, adhkar) is only a **published
  translation by a named translator with permission** (§6.10) — never a machine or AI translation. Where none
  exists, the screen shows the Arabic with a note. The interface (buttons, menus) can be translated freely.

### 8.10 F19 — Why this design (author, 2026-11-17)

The author asked that every colour, icon and the logo have a reason taken from the Quran, the hadith and the first
era of Islam, and that the reasons become a section of the application. The reasons are written in
`docs/design/design-2-meanings.md` (design 2) and `docs/design/design-3-meanings.md` (design 3); the section follows
the rules there:

- a colour is "named after a word" of an ayah — never "the meaning" of an ayah (that is tafsir, §6.10);
- the ayah is shown whole, from the Quran text the application ships, with its reference; never typed;
- a hadith is shown by book, number and the grading stated by its source;
- where a word needs explaining, only the verbatim text of a named, licensed tafsir;
- every card says "This is a design choice, not an interpretation" in both languages;
- **Paradise and every ayah drawn from its tafsirs** (author, 2026-11-20): a landscape follows the ayah, its authentic
  tafsirs (al-Sa'di, Ibn Kathir) and the authentic hadith that describes it — the review is in `design-3-meanings.md`
  §3.0; **never drawn: a person, a face, clothing on a body, a cup, or the unseen** (for example Sidrat al-Muntaha);
- **no cross shape anywhere** — no plus sign, no four-armed star or spark, in any icon, logo or drawing (author,
  2026-11-19: it is a symbol of Christianity, and this is an Islamic application); a star is a round dot;
- 30:22 (the languages of people) is shown beside the language choice only — after reading its tafsirs, its
  colours are people's colours, so it is not used for the colour directions (author's request, 2026-11-18);
- **only Mountains** («الجبال — لضعف البصر وعمى الألوان») is made for readers with colour blindness or weak sight —
  7 : 1, also as simulated for the three kinds of colour blindness, and colour is never its only signal; the
  other directions and their night themes are not built for it (author, 2026-11-18);
- English shows an ayah's meaning only from a published translation;
- before release a qualified reviewer reads it (§6.6), or it stays inside the rules above.

Tasks: `P0-16` (the document — done in draft), `P1-D6` (content in both languages), `P1-W9`, `P1-A7`, `P1-I7`
(the screen).

### 8.11 F20, F21, F22 — Prophets, Companions, Rightly Guided Caliphs (author, 2026-11-19)

The author asked to add the stories of the prophets, the Companions and the Rightly Guided Caliphs, "everything about
them, from trusted sources", with a section for them — one or three; he thought three is better.

**Decision (agent's recommendation, in line with the author's view): three sections, shown together.** Three sections,
because the three differ in their sources, their scope and their rules (the prophets' first source is the Quran; the
Companions are thousands of people; the caliphs are four eras of history), and each can be released on its own when
its sources are verified. On the home screen they sit side by side under one heading «السِّيَر» (Lives), so the home
grid stays short; inside, each is its own section with its own index and search. They link to each other: a caliph's
page in F22 holds his caliphate (the era and its events) and links to his life in F21, so nothing is written twice.

| | F20 — the prophets | F21 — the Companions | F22 — the Rightly Guided Caliphs |
| --- | --- | --- | --- |
| Scope | The 25 prophets named in the Quran, in their order in time; the Seerah of the Prophet ﷺ last (☐ R11) | Start: the ten promised Paradise, the Mothers of the Believers, the people of Badr; then more, one source entry at a time (☐ R12) | Abu Bakr, Umar, Uthman, Ali — the caliphate of each |
| First source | The Quran: the ayahs about each prophet, copied from the shipped text (☐ the list of ayahs per prophet from a named index, never chosen by us) | The hadiths of virtues: Sahih al-Bukhari «كتاب فضائل أصحاب النبي ﷺ», Sahih Muslim «كتاب فضائل الصحابة» (numbers and grades as published) | The hadiths of their virtues (as F21) |
| The story — ☐ candidates, each edition's rights checked (`P9-D1`) | Ibn Kathir «قصص الأنبياء» (from «البداية والنهاية»), a named verified edition; for the Seerah: Ibn Hisham «السيرة النبوية», Ibn Kathir «السيرة النبوية» | Ibn Hajar «الإصابة في تمييز الصحابة», Ibn al-Athir «أسد الغابة», Ibn Abd al-Barr «الاستيعاب», al-Dhahabi «سير أعلام النبلاء» | al-Suyuti «تاريخ الخلفاء», Ibn Kathir «البداية والنهاية» |
| Each entry | name, lineage, the ayahs, the hadiths, the story with book · volume · page, places and a timeline where the source gives them | name, lineage, kunya, Islam, hijrah, battles, death — as the source gives them; the hadiths; the life with book · volume · page | start, events by year, end — each with book · volume · page; links to F21 |

Rules (in addition to §6):

1. **Verbatim only** (§6.10): every text is copied from its named edition with book, volume and page; nothing is
   summarised, retold, merged or written by us or by an AI model. "Everything about them" means everything the
   chosen sources hold — not what we add.
2. **Authentic only.** A hadith is shown with the grade its source states. ⚠ The story books contain weak narrations
   and Israiliyyat; Ibn Kathir often marks them himself. Until a qualified reviewer exists, a narration is shown only
   with the source's own judgement beside it, or left out; a verified edition (تحقيق) that grades the narrations is
   preferred (☐ which edition, `P9-D1`).
3. **No pictures of any prophet or Companion** — no face, figure, silhouette or portrait in any illustration, icon or
   video; places only, and only as they were in that era (§8.10).
4. **Honorifics** as the source writes them: ﷺ for the Prophet, «عليه السلام» for the prophets, «رضي الله عنه / عنها /
   عنهم» for the Companions; in the other languages too, never left out.
5. **The Companions are spoken of with respect** (the creed of أهل السنة والجماعة). A text that touches the disputes between them is shown **with all
   its sources** (the author, 2026-12-30, R20): each source verbatim and whole, none preferred, and no word of ours beside it. Before that day
   such texts were left out until a reviewer signed them.
6. **Languages:** the Arabic text always; another language only from a published translation by a named translator
   with permission (§6.10); otherwise the Arabic with a note. The interface is in all 22 languages (§8.9).
7. Search inside these sections, a "report a mistake" button on every entry (§6.9), and the source of every entry in
   F17.

### 8.12 F23 – F29 — Duas, misbaha, ayah markers, ayah actions, Hijri date, offline listening, virtues (author, 2026-11-20)

The author asked (2026-11-20) for: a duas section; a misbaha and a good counter for the adhkar that are said 3 or
100 times; coloured markers on any ayah like the Ayah application; choosing a reciter for a chosen ayah or range and
seeing all its tafsirs; the Hijri calendar and the time for the location; downloading a recitation to listen without
internet; and the virtues of prayer, surahs and ayahs from authentic hadiths "in everything".

| Feature | Data and its source | Where it is kept | Rules |
| --- | --- | --- | --- |
| F23 Duas | Quran duas: the shipped Quran text (surah, ayah); Sunnah duas: a named collection (☐ حصن المسلم and the two Sahihs, with the rights of the edition, `P6-D1`) | backend `dua` module | §6.10: verbatim, with reference and grade; never translated by us |
| F24 Misbaha, F12 counter | the words of each dhikr and its count from authentic hadiths with their reference (`P6-D1`) | the counts and rounds on the device only | the words are not written by us; the misbaha shows them as the source writes them |
| F25 Ayah markers | — | the device only (no account) | a display layer (§6.3); the Quran text keeps one colour (§8.1); the look is chosen by the author (ribbon or tint) |
| F26 Ayah and range actions | reciters and their per-ayah audio (§7.3); the tafsirs we have the right to show (§7.2, `P4-D1`) | — | a tafsir appears only after its licence is confirmed; a reciter only where his recitation exists |
| F27 Hijri date and clock | the Umm al-Qura calendar of the platform (Android, iOS and the browser all have it) and the device's time zone | the adjustment on the device | the screen names the calendar; ⚠ the Hijri month can differ by a day from a country's announcement — hence the adjustment |
| F28 Offline listening | the audio sources (§7.3) | the device's storage | ⚠ downloading is a copy: allowed only where the source's terms or a written permission allow it (§7.5, `P0-13`); otherwise streaming only |
| F29 Virtues | authentic hadiths only, with collection, number and the source's grade (Sahih al-Bukhari, Sahih Muslim; others only when graded sahih or hasan by a named source) | backend `hadith` module, linked to a surah, an ayah or a subject | ⚠ many narrations about the virtues of surahs are weak or fabricated: nothing without a stated authentic grade (§6.10) |

The screens of all seven are in the three design prototypes (§13, 2026-11-20). **The author's second message of
2026-11-20:** the markers use the tint with the ayah number; the Hijri date and time also stand on the home screen;
the adhkar follow the Hisn al-Muslim application; the duas are grouped by category, from a named book's chapters, and a
dua may repeat.

### 8.13 F30 – F47 — a complete first release (author, 2026-11-20)

The author asked what features and services a complete Islamic application can offer — one that replaces every other
application except Nusuk (its bookings for Hajj, Umrah and the Rawdah cannot be offered) — because he wants the first
release complete, with every feature that can be built. He accepted all the groups the agent proposed (F30 – F47, §2)
and set one rule: **no notification except the adhan** (§2).

| Group | Features | Data and its source | Rules |
| --- | --- | --- | --- |
| Quran study | F30 hifz, F31 khatma, F32 notes, F33 share, F34 word meanings and asbab al-nuzul | the shipped Quran text; F34 ☐ a named «غريب القرآن» book and al-Wahidi «أسباب النزول» (or another named book), each with its edition's rights (`P10-D1`) | progress and notes on the device only; F34 verbatim, never written by us (§6.10); F33 images need the font's permission (`P0-13`) |
| Worship tools | F35 Islamic days, F36 last third of the night, F37 tracker, F38 ruqyah, F39 Names of Allah, F48 names of the Prophet ﷺ | F35 each day with its authentic hadith (`P7-D1`); F36 calculated (the hadith of the descent — ☐ its reference copied from the source); F38 a named book; F39 ⚠ the hadith that lists the 99 names (al-Tirmidhi) is graded weak by many scholars, so the list comes from a named scholar's book with each name's evidence, and the explanations from three books in the author's order (F39); F48 ☐ the classical lists — al-Suyuti «الرياض الأنيقة في شرح أسماء خير الخليقة», Ibn al-Qayyim «زاد المعاد» and others — each edition and its rights checked (`P10-D1`) | no reminder; the tracker is private, on the device |
| Guides and kids | F40 wudu, prayer, Hajj and Umrah; F41 kids; F42 Zakat | F40 a named book; F41 the muallim recitations (§7.3); F42 a named fatwa body for the nisab and the rules | no picture of a person in a guide (diagrams of places and steps only); no picture of a prophet or Companion anywhere; ⚠ no inheritance calculator; Zakat results checked against the fatwa body's worked examples |
| Device | F43 widgets, F44 watch, F45 car, F46 mosques map, F47 settings file | F46 OpenStreetMap (ODbL, attribution) | the location never leaves the device; a widget is not a notification |

⚠ Scope: with F30 – F47 the product has 47 features on three clients for one person; a complete first release takes
much longer than the phase-1 release planned before (§16). Content that cannot be verified or licensed by then is
left out of the release (§6), not shipped half-checked.

### 8.14 Dorar's encyclopedias — the access request and the terms the author accepted (2026-11-20)

The author submitted Dorar's API access request on 2026-11-20 for **all seven encyclopedias** and accepted its terms
(`https://dorar.net/api-services/terms`, as published that day). ⏸ The key has not arrived yet. What each one serves:

| Dorar encyclopedia (endpoint) | Features | Role |
| --- | --- | --- |
| الموسوعة الحديثية (`/api/v1/hadith/search`) | F13, F29, F35, F48 | every scholar's ruling on a hadith, with its source and link (F13 rule) |
| موسوعة التفسير (`/api/v1/tafseer/search`) | F5, F34 | tafsir, word meanings, benefits — beside the tafsirs we ship |
| الموسوعة العقدية (`/api/v1/aqeeda/search`) | F39 | the Names of Allah and their meanings, as Dorar publishes them |
| الموسوعة الفقهية (`/api/v1/feqhia/search`) | F40, F42 | the rulings of wudu, prayer, Hajj, Umrah, Zakat |
| موسوعة الأخلاق والسلوك (`/api/v1/alakhlaq/search`) | **F49** | the whole section |
| موسوعة الآداب الشرعية (`/api/v1/aadab/search`) | **F50** | the whole section |
| الموسوعة التاريخية (`/api/v1/history/search`) | F20 – F22 | events by year, with links |

**Binding rules from the accepted terms** — every client and the backend follow them; a review against this list is
part of the task that builds the Dorar client (`P7-B2`):

1. **Attribution:** «الدرر السنية» named on every text from the API, and the `url` field shown as a visible, clickable
   link.
2. **Nothing changed:** a ruling is never reworded, shortened or inferred; a hadith's text is never shown without the
   ruling that comes with it; nothing is presented as Dorar's own fatwa or preference — "copied from the encyclopedia".
3. **Online only, through our backend:** the API key lives only on our server, in an environment variable or secret —
   **never in any repository (all four are public), never in an app**; every call over HTTPS (TLS 1.2 at least).
4. **No bulk copy:** no scraping, bulk download, rebuilding or full storage of their database; no re-publishing, no
   sub-API for others; use only inside this application.
5. **Cache at most 24 hours** (their limit is 24 – 48), for speed only; refreshed regularly so corrections appear;
   **everything deleted at once** if the key is revoked or the service ends. The phones show Dorar content only while
   online (a cached answer up to 24 hours old may be shown offline); the offline content comes from the editions we ship.
6. **Rate:** at most 60 requests a minute for the whole application — the backend queues and caches so users never
   exceed it.
7. **Review before publishing:** a test environment (web link and Android test build) is given to Dorar before any
   public release that uses their content — the author committed to two weeks ahead.
8. **A leaked key or a security hole is reported to Dorar within 24 hours** (support@dorar.net), and the key replaced.
9. Content: the application must contain nothing against the Sharia or the laws of Saudi Arabia, nothing that invites
   fitnah — already the product's rules; and Dorar's free content is never sold or put behind a fee (the app is free).
10. The service is "as is" and may change or stop: every Dorar screen degrades gracefully ("this part needs an internet
    connection" / "the source is unavailable"), and no feature depends on Dorar alone for its offline core.
