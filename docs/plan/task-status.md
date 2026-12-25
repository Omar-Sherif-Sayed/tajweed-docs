# Phases and task status

**The only place where the status of a task is kept.** The detail of each task: [`execution-plan.md`](execution-plan.md).
Section numbers are those of the parent [`AGENTS.md`](../../AGENTS.md), where this text stood until 2026-12-24. A path in
`code` is relative to the repository.

---

## 14. Execution plan

The phases are below; **every task with its status is in §14.1**; what each task means, step by step, is in
[`docs/plan/execution-plan.md`](execution-plan.md).

**The first public release is complete (author, 2026-11-20):** every feature of §2 that can be built with verified,
licensed content. The phases are the order of building, not separate releases; content that cannot be verified or
licensed by then is left out (§6) and added in a later version.

Each feature is a vertical slice in this order: **verified data → backend API → web → Android → iPhone**, and a slice
is done only when: the data is in the register with its checksum / review; unit tests pass; both languages are
complete; the repository `AGENTS.md` and `README.md` are updated; the author has reviewed it.

| Phase | Content | Output |
| --- | --- | --- |
| **0. Foundations** | Answers to §18 · create the repositories · scaffold the four projects with CI · per-repository `AGENTS.md` / `README.md` · design tokens and key screens · data-source register · permission requests (§7.5) · choose the Quran text and font | Empty applications that build, a reviewed design, a signed-off source list |
| **1. Quran core** | F1 language · F2 reader with full tashkeel · F16 search · F3 recitation (surah, range, endless) · F11 resilient playback · F15 about | First usable release on web and Android |
| **2. Prayer** | F8 prayer times and backgrounds · F9 adhan · F10 Qibla | |
| **3. Radio** | F7 stations with health checks, on the same resilient player | |
| **4. Understanding** | F5 tafsir per ayah · F4 muallim mushaf | |
| **5. Tajweed** | F6 full curriculum with memory words and audio examples, after the reviewer's sign-off | |
| **6. Adhkar** | F12 with counters and reminders | |
| **7. Hadith** | F13 in the agreed scope with references | |
| **8. Books** | F14 reader | |
| **9. Lives** | F20 prophets · F21 Companions · F22 Rightly Guided Caliphs (§8.11) | |
| (added to phases 1, 2, 6, 7 — 2026-11-20) | F25 markers, F26 ayah actions, F28 offline listening (phase 1) · F27 Hijri date and clock (phase 2) · F23 duas, F24 misbaha (phase 6) · F29 virtues (phase 7) — §8.12 | |
| **10. Study, worship tools, guides, device** | F30 – F50 (§8.13, §8.14) — added by the author, 2026-11-20 | |
| **Release track** (parallel, starts in phase 1) | Hosting, domain, privacy policy, store accounts, Google Play closed test (takes at least 14 days), TestFlight, store listings | Public availability — §15 |

### 14.1 Task list and status (the only place where status is kept)

Status: ☐ not started · ◐ in progress · ✔ done (with the date) · ⏸ waiting (for the author, a permission or a
reviewer). Task ids: `P<phase>-<area><n>`, areas **D** data · **B** backend · **W** web · **A** Android · **I** iPhone ·
**Q** acceptance.

**Phase 0 — Foundations.** Suggested order: 01 → 02 → 03, 04 → 11 (in parallel) → 05, 06 → 07 → 08 → 12, 13 → 14 → 09
→ 10 → 15.

| Task | What | Status |
| --- | --- | --- |
| P0-01 | Documentation repository: this folder, `docs/`, the detailed plan, first session record, first commit | ✔ 2026-11-17 (local; GitHub in P0-03) |
| P0-02 | The author confirms R1 (create and push), R3 (application id) and R10 (commit e-mail) — §18.2 | ✔ 2026-11-17 |
| P0-03 | Create the five public GitHub repositories through the author's Chrome session; remotes; first push | ✔ 2026-11-17 — created, pushed over SSH, pages checked |
| P0-04 | Licences: MIT for code; the licence of these documents; the content notice | ✔ 2026-11-17 — MIT in the four application repositories; CC BY 4.0 for the documents and designs here (`LICENSE`); third-party content keeps its own licence (`README.md`) |
| P0-05 | Machine: install Android Studio; confirm Docker runs | ✔ 2026-11-17 — Android Studio, SDK and an emulator installed; Docker installed (start it before P0-07) |
| P0-06 | Re-verify every version on scaffold day and write it down | ◐ backend ✔ 2026-11-21 (`tajweed-backend/AGENTS.md`); web ✔ 2026-11-26 (`tajweed-frontend/AGENTS.md`); Android, iPhone on their scaffold days |
| P0-07 | Scaffold `tajweed-backend` with CI and `GET /v1/app-info` | ✔ 2026-11-21 — 42 tests green, run locally; CI green on GitHub (run #2) |
| P0-08 | Scaffold `tajweed-frontend`: Angular 22, Material, Tailwind, wrappers, language choice, CI | ✔ 2026-11-26 — Angular 22.3 with SSR (the author), the language in the URL, the first launch as in design 3, TanStack Query; 14 tests, lint 0 errors with TSDoc, CI (`docs/plan/web-plan.md` §5; `tajweed-frontend/AGENTS.md`) |
| P0-09 | Scaffold `tajweed-android`: Kotlin, Compose, both languages, CI | ☐ (needs P0-05) |
| P0-10 | Scaffold `tajweed-ios`: generated project, SwiftUI, CI on a macOS runner | ☐ |
| P0-11 | Design: tokens, colour directions, HTML prototypes, the author's approval, then Figma | ◐ **2026-12-24: [Task 08](../handoff/copy/tasks/task-08-review.md) approved: the shared header, 29 directions, the home, the live prayer panel and the 51 sections are on the web. 2026-12-25: [Task 09](../handoff/copy/tasks/task-09-review.md) approved: Settings, F19, first launch and the juz list. [Task 10A](../handoff/copy/tasks/task-10-review.md) approved: the nine reading, listening and study screens. [Task 10B](../handoff/copy/tasks/task-10-review.md) approved: prayer, Qibla, Hijri calendar, blessed days, tracker and mosques. 10C (Claude): the rest. The whole web is in Design 7; the author's look at 10C is left.** **[Task 07](../handoff/copy/tasks/task-07-review.md) approved by Claude, Design 7 and its icons approved by the author, and [the web plan](design-7-web-plan.md).** **[Design 7](../design/prototypes/round-7.html) · all 29 directions and separate biographies for review (ChatGPT).** **[Painting briefs](../design/design-6-paintings.md) §§4.3–4.29 in review, task 02 step A.** **2026-12-21 (ChatGPT) · Design 6 home sun path restored, awaiting review.** **2026-12-19: [design 6 HTML](../design/prototypes/round-6.html) for review** (design 3 with the best of design 5). ✔ **design 3 reviewed and approved by the author (2026-11-21)**; left: the Figma elements and `P0-17`. 2026-11-21: all remaining screens drawn (28, six batches); earlier the same day: home reorganised, «كل الأقسام», the scholars, the library, the Sources screen with four states (design 3 only). **design 3 chosen (author, 2026-11-20)** — `round-3.html`, 28 directions with landscapes checked against their tafsirs, all screens so far in 22 languages; designs 1 and 2 kept unchanged. Still to do: the remaining screens in design 3 (§13), its elements in Figma (⏸ the Starter plan's limit), the exports `P0-17` |
| P0-12 | Data-source register; choose the Quran text and font; checksums | ◐ **2026-11-26: the layout moved to the backend** — `mushaf_line` (9,046 lines, every Tanzil word placed once, checked at import), the DigitalKhatt file with its SHA-256 in `tajweed-backend/docs/data-sources/README.md`; the quarter rule (۞ before a quarter's first ayah, not at an ayah 1) in `/v1/pages`. Before: text, layout and default font chosen (Tanzil Uthmani; old Madinah 1405H layout from DigitalKhatt; King Fahd page fonts — author, 2026-11-17); quarter at 15:49 settled by the printed copy. Still to do: the register, the 9-ayah glyph table, justification, Makki / Madani compared with the printed index, the move to the backend repository |
| P0-13 | Permission letters, sent by the author, tracked | ◐ 2026-11-20: the tracker `docs/permissions/README.md` — every pending source with how it is cleared (read the licence / ask in writing / check the content), who does it and its status; fonts and the Adhan library cleared; Dorar's API terms read. **eight letters ready** in `docs/permissions/letters/` (King Fahd Complex, QuranEnc, Ibn Uthaymeen Foundation, Hisn al-Muslim, al-Badr, Dorar, mp3quran, EveryAyah) — ⏸ seven sent by the author on 2026-11-20 (King Fahd Complex, QuranEnc, Ibn Uthaymeen Foundation, al-Badr, EveryAyah — Quran.com request #20971, Hisn al-Muslim, Dorar), waiting for answers; mp3quran's form fails (optional — its terms already allow use); the book editions' letters after the editions are chosen. 2026-11-21: 09 HadeethEnc sent; 10 sunnah.com — issue #4480 opened; 11 the Quran Foundation — ✔ app created by the author (2026-11-21). 2026-11-22: **09 HadeethEnc ✔ permission given**; 01 the King Fahd Complex asked for a formal letter — 01b sent. 2026-11-26: **01b answered ✔** — the publications on the Complex's official site permitted (unchanged, credited, never commercial); the page fonts are not on the site — 01c sent by the author the same day |
| P0-14 | Content pipeline decisions D1, D2; API contract for phase 1 | ✔ 2026-11-22 — D1 / D2 approved with the backend plan (B4, 2026-11-21); the contract `tajweed-backend/docs/api/client-guide.md` with `openapi.yaml`; D1 built: the phones' Quran bundle (`./gradlew quranBundle`) — ☐ how it reaches the phone repositories, decided on `P0-09` |
| P0-15 | Phase 0 review with the author | ☐ |
| P0-16 | The reason for every colour, icon and the logo of design 2 (`docs/design/design-2-meanings.md`) and design 3 (`design-3-meanings.md`) — basis of F19 | ◐ 2026-11-17: written; 2026-11-19: design 3 written; ayahs copied and checked by script; ⏸ the author reads it; ☐ hadith gradings and tafsir quotes copied from their sources |
| P0-17 | Asset exports at the best quality for the chosen design: SVG masters → Android vector drawables, iPhone vector assets, web SVG; store PNGs (1024, 512, feature graphic, adaptive-icon layers) from the masters; saved in `docs/design/elements/` (§13) | ☐ (after the author chooses the design) |

**Phase 1 — Quran core (F1, F2, F16, F3, F11, F15).**

| Tasks | What | Status |
| --- | --- | --- |
| P1-D1 … D5 | Quran text import and checks · surah / page / juz metadata · search text and surah-name spellings · reciters, sources and timings · About content | ◐ 2026-11-21: **D1 ✔** the Tanzil Uthmani text imported byte for byte (SHA-256 checked, every ayah compared with the file by a test) · **D2 ✔** surahs, pages, juz, quarters (the reviewed 15:49 correction), sajdahs from Tanzil's metadata · D3 ◐ the search text ✔ (Tanzil «Simple» and «Simple (Clean)», downloaded with the author's permission and imported verbatim, 2026-11-21; letter equivalences fixed), ☐ the common spellings of surah names from a named source · **D4 ✔** 2026-11-22: the reciter catalogue — 37 recitations, every audio file checked, timings checked against the Tanzil count (`tajweed-backend/docs/data-sources/README.md`) · D5 ◐ About and Sources served (`/v1/app-info`, `/v1/content-version`); ☐ the privacy statement (`RT-04`) |
| P1-B1 … B7 | Migrations · `quran`, `reciter`, `appinfo` endpoints · public API hygiene · source health scheduler · tests | ◐ 2026-11-21: **B1** migrations 1.1.0 / 1.1.1 ✔ · **B2** `quran` endpoints ✔ (`/v1/surahs`, `/v1/surahs/{n}/ayahs`, `/v1/surahs/{n}/ayahs/{a}`, `/v1/pages/{p}`, `/v1/juzs`), `/v1/content-version` ✔, `/v1/quran-search` ✔ (2026-11-21, migrations 1.2.0 / 1.2.1), **B3 `reciter` ✔** (2026-11-22, migrations 1.3.0 / 1.3.1: `/v1/reciters`, `/v1/reciters/{id}`, `/v1/recitations/{id}`, `…/surahs/{n}/timings`) · hygiene: rate limit, ETag, `Cache-Control`, CORS ✔ · **B6 health scheduler ✔** (daily `HEAD` of every source, ShedLock 7.11.0) · tests ✔ (90) |
| P1-W1 … W8 | Home and language · reader · search · resilient audio engine · recitation modes · reciter picker · About / sources / privacy · tests | ◐ 2026-11-26 (`tajweed-frontend` 00b7527): **W1, W3 – W6, W8 ✔**; W2 ✔ by surah and **✔ the printed pages 2026-11-26** (two pages as design 3, Amiri Quran), **✔ the printed look 2026-11-27** (ornament, tabs, bands, margin labels, opening pages); **✔ the King Fahd QCF V1 letter shapes 2026-11-27**; W7 ✔ About, Sources, report a mistake, **✔ the privacy page 2026-11-27** |
| P1-A1 … A6 | Bundled Quran database · reader · Media3 playback service · modes and picker · About · tests and device checklist | ☐ |
| P1-I1 … I6 | The same on iPhone, after Android is accepted | ☐ |
| P1-B9, P1-W13 | F3: the seek bar, a waveform cut by the ayahs ([plan](seek-bar-plan.md)) | ✔ 2026-12-25 on the backend (1.9.0, `audio_waveform`) and the web; the author's look is left. ☐ Later: EveryAyah's ayah files, the phones |
| P1-W14 | F2, F3, F16: the mushaf's constant page size, the button to the recited ayah, the index's search (the author, 2026-12-25) | ✔ 2026-12-25 on the web ([session](../sessions/2026-12-25-mushaf-and-index.md)); the author's look is left. ☐ The phones |
| P1-B10, P1-W15 | F52: the Arabic dictionary, eight books ([plan](dictionary-plan.md)) | ✔ 2026-12-25 on the backend (1.10.0) and the web ([session](../sessions/2026-12-25-dictionary.md)); the author's load of the books and his look are left. ⚠ The tashkeel's rights before the public release. ☐ Later: the other 45 books, the phones |
| P1-D6, P1-W9, P1-A7, P1-I7 | F19 "Why this design": content in both languages (§8.10), then the screen on each client | ☐ (after the design is chosen) |
| P1-Q1 | Eight acceptance checks, tried by hand and recorded | ◐ **the web 2026-11-29** (`docs/quality/p1-q1-web-2026-11-29.md`): 1, 6, 8 ✔; 3 ✔ after the two fixes of 2026-12-01; 2 ⏸ the author; 4, 5 ☐ by hand; 7 Android |

**Phases 2 – 8 and the release track.**

| Tasks | What | Status |
| --- | --- | --- |
| P2-D1 … D3, P2-B1, P2-W/A/I-1 … 4, P2-Q1 | Prayer times, adhan, Qibla; times compared with the official calendars. **`P2-D1` (the default method per country, each with a named source) may be done at any time — author, 2026-11-17** | ◐ **`P2-D1` first batch 2026-11-23**: Saudi Arabia, Egypt, Türkiye, Malaysia, Singapore — each method computed from the official body's own timetable (`docs/data-sources/prayer-methods.md`; Malaysia uses 18°, not the library's 20° preset); the other countries MWL with a note until read; **the shared data file `docs/data-sources/prayer-methods.json` (2026-11-26)** · **W1 (times), W3 (Qibla) ✔ on the web 2026-11-26** · the rest ☐ (the adhan W2 ⏸ muezzin recordings) |
| P3-D1, P3-B1, P3-W/A/I-1, P3-Q1 | Radio stations with health checks on the resilient player | ◐ **D1, B1 ✔ 2026-11-23**: 133 mp3quran stations, recitation only (the author), a decision for every channel, daily stream check, `/v1/radios`; ☐ national stations from their broadcasters' own pages (the Saudi Quran radio first); **W1 ✔ 2026-11-26** (the web, on the resilient player); A, I ☐ |
| P4-D1, P4-B1, P4-W/A/I-1, P4-D2, P4-W/A/I-2 | Tafsir per ayah; muallim recitation | ◐ **B1 built 2026-11-23**: the Quran Foundation's Content Sync of seven Arabic tafsirs (Ibn Kathir, al-Tabari, al-Qurtubi, al-Baghawi, al-Sa'di, al-Muyassar, al-Wasit), `/v1/surahs/{n}/ayahs/{a}/tafsirs`; ✔ live check 2026-11-26 — pre-live (293 rows of tafsir 169; it offers none of our seven) and **production with the author's keys: the seven tafsirs synced, 42,623 rows, all covering 1:1**; translated tafsirs only when their translator is named; QuranEnc ⏸ its answer; **W1 ✔ 2026-11-26** (all the tafsirs of an ayah in the ayah actions, with the credit); A, I ☐ |
| P5-D1 … D4, P5-B1, P5-W/A/I-1 | Tajweed curriculum | ☐ (explanations ⏸ reviewer or permitted source, §6.10) |
| P6-D1, P6-B1, P6-W/A/I-1 | Adhkar with counters | ◐ **D1, B1, W1 ✔ 2026-12-08**: Hisn al-Muslim's text taken from the official PDF by its glyph names (132 chapters, 267 adhkar, 314 footnotes), compared with sunnah.com — the author's decision of 2026-12-07 (no letter; both sources; the book's tashkeel); the tables approved and built (`tajweed-backend` 1.7.0 / 1.7.1, module `adhkar`), the web's `/adhkar` with the counter (`docs/plan/adhkar-hisn-plan.md` §6); A, I ☐ |
| P7-D1, P7-D2, P7-B1, P7-W/A/I-1 | Hadith with references | ◐ **sunnah.com's collections built 2026-12-07** (every collection, every language it gives; backend 1.6.0 and the web's «كتب الحديث» — ✔ the first sync started 2026-12-07 on the author's backend, checked in the browser; the whole fill takes several days) · **HadeethEnc ✔ in the backend 2026-11-23** (their permission, database only): categories, hadiths, grades, explanations, translations in 21 of our languages, `/v1/hadiths/{id}`; Dorar's rulings (⏸ key) ☐; **W1 ✔ 2026-11-26** (categories, list, the hadith with everything HadeethEnc gives and its credit); A, I ☐ |
| P8-D1, P8-B1, P8-W/A/I-1 | Books reader | ☐ (⏸ edition rights) |
| P9-D1 … D4, P9-B1, P9-W/A/I-1 … 3, P9-Q1 | Prophets, Companions, Rightly Guided Caliphs (§8.11) — added 2026-11-19 | ☐ (⏸ edition rights; the disputes between Companions ⏸ reviewer) |
| P1-W10 … 12, P1-A8 … 10, P1-I8 … 10 | F25 ayah markers, F26 actions on an ayah or a range (reciter, repeat, download), F28 offline listening (§8.12) — added 2026-11-20 | ◐ **W10, W11 ✔ on the web 2026-11-26** (markers as the tint with the ayah number; actions: markers, copy, listen to a range with repeat, all the tafsirs — the virtue ⏸ `P7-D3`); W12 ⏸ download permission per source; A, I ☐ |
| P2-D4, P2-W/A/I-5 | F27 Hijri date (Umm al-Qura + adjustment) and the clock for the location (§8.12) — added 2026-11-20 | ◐ **W5 ✔ 2026-11-26** (home and the calendar screen, the platform's Umm al-Qura calendar, −2 … +2); A, I ☐ |
| P6-D2, P6-B2, P6-W/A/I-2 … 3 | F23 duas, F24 misbaha (§8.12) — added 2026-11-20 | ☐ (Sunnah duas ⏸ edition rights, `P6-D1`) |
| P7-B2 | The Dorar client (`dorar` module) under the binding rules of §8.14 — added 2026-11-20 | ☐ (⏸ Dorar's key; request submitted 2026-11-20) |
| P7-D3, P7-W/A/I-2 | F29 virtues from authentic hadiths, linked to prayer, surahs, ayahs and other subjects (§8.12) — added 2026-11-20 | ◐ **2026-12-08**: the 52 virtues «حصن المسلم» states, each with the book's takhrij, on the web's virtues page beside HadeethEnc's (W2); the rest ☐ (⏸ the hadith edition, `P7-D1`) |
| P10-D1, P10-W/A/I-1 … 10, P10-Q1 | F30 – F47: hifz, khatma, notes, share, word meanings and asbab al-nuzul, Islamic days, the last third of the night, tracker, ruqyah, the Names of Allah (three explanations by book), the names of the Prophet ﷺ (F48), guides, kids, Zakat, widgets, watch, car, mosques map, settings file , F49 ethics and conduct, F50 Islamic manners (§8.13, §8.14) — added 2026-11-20 | ◐ **on the web 2026-11-27**: F30 memorisation, F31 khatma, F32 notes, F33 share as text, F37 tracker, F41 kids (with F4), F42 Zakat (Egypt and Saudi Arabia side by side), F47 settings file; **2026-11-29**: F29 virtues, F35 blessed days, F24 misbaha (no words yet), **F46 nearby mosques** (backend and web); the rest ☐ (⏸ the rights of each book; F33 as an image ⏸ the font's permission; sources researched: `docs/data-sources/candidates-2026-11-27.md`) |
| RT-01 … RT-07 | Hosting, domain, deployment, privacy pages, Google Play, App Store, store listings | ◐ RT-04: the privacy policy drafted 2026-11-23 (`docs/legal/privacy-policy.md`, Arabic and English) — ✔ the postal address (2026-11-27), ✔ the web page `/privacy`; ⏸ the host, the date · the rest ☐ (author: accounts, costs, the Mac) |
| LANG-03 | The translation of the meanings in each language | ◐ **2026-12-18**: QuranEnc's API beside the Quran Foundation, each with its source, as tabs (`translations-quranenc-plan.md`) — 20 languages from QuranEnc, **Italian and Korean added** (Korean's surahs 14 – 35 empty at the source), 18 of them from both; Malay ⏸ (48:10, letter 21). **2026-12-01**: 18 languages through the Quran Foundation, each reviewed by QuranEnc and creed-checked (`candidates-2026-11-27.md` §1.1), shown with its source on the web; Italian, Korean, Malay ⏸ QuranEnc (letter 02b) |
| LANG-01 … LANG-04 | The 22 languages (§8.9): ✔ the list (2026-11-18); ✔ all in the first release (2026-11-19); draft interface texts written for the prototype · per language: interface strings translated by the agent and corrected from users' GitHub reports (no native readers — author, 2026-11-19), its font, its RTL / LTR check · the published translation of the meanings with written permission (QuranEnc, `P0-13`) · store listings in that language | ◐ (part of the first release; ⏸ native readers) |
