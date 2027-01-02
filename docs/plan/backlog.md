# Backlog — what is left, by milestone

**The only place where the status of a task is kept** (since 2026-12-31; before: [`task-status.md`](task-status.md), kept as
it stood, with the history of every task). What a task means, step by step: [`execution-plan.md`](execution-plan.md). What
was released, and the commit of every change: [`releases.md`](../history/releases.md).

**How it is kept.** Every session changes the row of its task in the same commit as the work, and the date below. A new wish
of the author gets a row the day he says it. A finished row moves to «Done» of its milestone with its date, in a few words.
The story of a task goes to its session record, never here: one or two lines a row.

**Status:** ☐ not started · ◐ in progress · ✔ done · ⏸ waiting for someone.
**Priority:** **1** before the web goes online · **2** soon after, or before the complete public release · **3** later. The priorities
are Claude's proposal of 2026-12-31; the author changes any of them.
**Task ids:** `P<phase>-<area><n>`: **D** data · **B** backend · **W** web · **A** Android · **I** iPhone · **Q** acceptance; `RT` release track; `LANG`
languages; `DOC` documents.

*Last changed: 2026-12-31.*

---

## 1. Where every milestone stands

The milestones are the phases of the plan. «Web» stands for the backend and the web together.

| Milestone | Web | Android | iPhone | What is left on the web |
| --- | --- | --- | --- | --- |
| [Production](#3-production--going-online-and-staying-online) | ◐ | ☐ | ☐ | the server, the domain, the author's decisions |
| [0 · Foundations](#4-phase-0--foundations) | ◐ | ☐ | ☐ | answers to letters, the review of phase 0 |
| [1 · The Quran core](#5-phase-1--the-quran-core) | ◐ | ☐ | ☐ | offline listening, «أسباب النزول», acceptance by hand |
| [2 · Prayer](#6-phase-2--prayer) | ◐ | ☐ | ☐ | the adhan (recordings), five countries |
| [3 · Radio](#7-phase-3--radio) | ◐ | ☐ | ☐ | national stations |
| [4 · Understanding](#8-phase-4--understanding) | ✔ | ☐ | ☐ | — |
| [5 · Tajweed](#9-phase-5--tajweed) | ◐ | ☐ | ☐ | the plan of «التجويد الميسر» |
| [6 · Adhkar and duas](#10-phase-6--adhkar-and-duas) | ✔ | ☐ | ☐ | — |
| [7 · Hadith](#11-phase-7--hadith) | ◐ | ☐ | ☐ | Dorar (its key), three collections |
| [8 · Books and subjects](#12-phase-8--books-and-subjects) | ◐ | ☐ | ☐ | the next books, the other subjects |
| [9 · Lives](#13-phase-9--lives) | ◐ | ☐ | ☐ | «المناقب», «الإصابة», the scholars' books |
| [10 · Study, worship, guides](#14-phase-10--study-worship-tools-guides) | ◐ | ☐ | ☐ | F40, F48, F49, F50 |
| [Languages](#15-languages) | ◐ | ☐ | ☐ | Malay's translation |

## 2. What waits for the author

| # | What | Task | Priority |
| --- | --- | --- | --- |
| 1 | He orders the server at OVH ([what to choose](../deployment/README.md#the-order-at-ovh)): a closed trial first | RT-01 | 1 |
| 2 | The two people, the GitHub organisation, the light copy: [the seven decisions](../deployment/continuity-plan.md#8-the-authors-decisions) | RT-01, RT-02, RT-10 | 1 |
| 3 | A student of knowledge to read the religious content before the public release (`AGENTS.md` §6.6) | RT-12 | 1 |
| 5 | His look at the last screens of Design 7 (group 10C), the seek bar, the mushaf's size and the dictionary | P0-11, P1 | 1 |
| 6 | Pages 1, 604, 5, 263 and 545 compared with his printed mushaf | P1-Q1 | 1 |
| 7 | Letters written and not sent: 07b mp3quran, 14 the Cairo radio, 15 Azure, 20 Islamic Network (21 IslamHouse: not sent, R34) | P0-13 | 2 |
| 8 | He listens to [the recordings that look wrong](../data-sources/recordings-to-check-2026-12-26.md) | P1-D4 | 2 |
| 9 | Korean's empty surahs 14 – 35: a note on each ayah (as built), or shown only where translated | LANG-03 | 2 |
| 10 | His yes to [the Android plan](android-plan.md), with its questions | P0-09 | 2 |
| 11 | QuranicAudio and Islamic Network as second audio sources ([comparison](../data-sources/second-audio-sources-2026-12-14.md)) | P1-D4 | 2 |
| 12 | His reading of `design-3-meanings.md` | P0-16 | 3 |
| 13 | The lessons beside the dictionary ([what was found](../data-sources/dictionary-lessons-hosting-2026-12-25.md)) · the voice of the screen reader ([plan](read-aloud-plan.md) §8) | — | 3 |
| 14 | A subject «الرؤيا» ([why](../sessions/2026-12-31-remembrance-explanations.md)) · what the first version of [the television](tv-plan.md) holds | P1-B12, TV-01 | 2 |

---

## 3. Production — going online and staying online

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| RT-01 | Hosting | 1 | ◐ [the files and the guide](../deployment/README.md) ✔ 2026-12-26; OVH ✔ 2027-01-02, a closed trial first (its password is built); the account ✔ 2027-01-02; ⏸ OVH has no VPS to sell since that evening ([the state](../deployment/README.md#the-order-at-ovh)), then the author orders |
| RT-02 | The domain: **`tajweedforall.org`**, with `tajweedforall.com` leading to it | 1 | ◐ both bought by the author ✔ 2027-01-01 (Cloudflare, until 2028-01-01); ✔ the `.com` and `www` lead to the `.org` (Caddy, 2027-01-02); ☐ the addresses to the server, with RT-01; ☐ more years, up to ten, after the release |
| RT-03 | The stack tested and its images published, then the first deployment | 1 | ◐ the whole server tried with the real texts ✔ 2026-12-31 ([record](../sessions/2026-12-31-server-fixes.md)); ☐ the images published; ⏸ RT-01, RT-02 |
| RT-04 | The privacy policy and the sources pages on the domain | 1 | ◐ both pages are on the web; ⏸ the host's name and the date in the policy |
| RT-10 | The product goes on without the author: who holds the keys, payment for years, copies in several places, a guide for whoever continues | 1 | ◐ [the plan and its costs](../deployment/continuity-plan.md) ✔ 2026-12-31; ⏸ his decisions (its §8) |
| RT-15 | The server looks after itself: limits on the logs (without them they fill the disk), automatic updates, an encrypted copy outside the server; and the whole stack tried under 4 GB ([why](../deployment/continuity-plan.md#4-the-costs)) | 1 | ✔ 2026-12-31 the files, tried here and on GitHub ([record](../sessions/2026-12-31-self-running-server.md)); the store outside and its key wait for the author, with the server |
| RT-20 | The pages come faster when many visitors come at once ([the plan](page-speed-plan.md)) | 1 | ✔ a page is drawn once and kept ready, the number formats made once ✔ 2026-12-31 ([record](../sessions/2026-12-31-ready-pages.md)); the three slow lists of the backend ✔ 2027-01-01 ([record](../sessions/2027-01-01-three-lists.md)); the pages of the sections of books about three to six times lighter ✔ 2027-01-01 ([record](../sessions/2027-01-01-lighter-pages.md)) |
| RT-21 | [The review of the code](review-2026-12-31.md), part A, before going online (backend, web) | 1 | ✔ the small repairs A4 – A9 2026-12-31 ([record](../sessions/2026-12-31-review-fixes.md)); ✔ A1, A2 2027-01-01: the books' tables renamed, with the last Flyway squash ([record](../sessions/2027-01-01-book-tables.md)) |
| RT-16 | The GitHub organisation with two owners, before the first images are published | 1 | ◐ [`tajweedforall`](https://github.com/tajweedforall) opened by the author, two-factor sign-in required ✔ 2027-01-01; ✔ the six repositories moved and their address changed in the files 2027-01-01 ([record](../sessions/2027-01-01-organisation.md)); ☐ the old address in six rows of `content_source`, which no page shows, with the next change of the catalogue; ⏸ the second owner: the author |
| RT-17 | One switch that removes the Quran Foundation's content everywhere if the access ends (backend) | 2 | ☐ his yes |
| RT-18 | The light copy of the Quran text on GitHub's free pages: the study | 2 | ⏸ the author |
| RT-19 | The guide for whoever continues, the empty private sheet, the rehearsal by the second person | 1 | ☐ after the server is up |
| RT-11 | The rights that must be closed before the public release | 1 | ✔ 2027-01-02, by the author: R13, R14, and R34 (`arabic_seraj`: IslamHouse's permission covers its content) |
| RT-12 | A student of knowledge reads the religious content | 1 | ⏸ the author finds him |
| RT-13 | Someone is told when the site stops (a free uptime service), and when a nightly copy or an update fails | 1 | ☐ needs the domain |
| RT-14 | The day's work before a release: QuranEnc's translations refreshed (IslamHouse's condition), the checks of the guide | 1 | ☐ at every release |
| RT-22 | [The review of the code](review-2026-12-31.md), parts B and C: what is better but not urgent, and the documents | 2 | ◐ B3, the five pages that said nothing when an answer did not come ✔ 2027-01-01 ([record](../sessions/2027-01-01-load-errors.md)); B1, B2, C1 – C3: one name for one thing, no circles, the SQL in one place, shorter guides ✔ the same day ([record](../sessions/2027-01-01-one-name-and-radio.md)); B4 – B7 ☐ when each part is next touched |
| RT-23 | The review of the design, page by page, before going online, by the session «design» ([its guide](../design/design-session.md)) | 1 | ◐ [reviewed](../design/design-review-2027-01.md) ✔ 2027-01-01, 27 findings; 1, 3, 4, 6, 10 ([record](../sessions/2027-01-01-design-first-five.md)) and 5, 9, 12, 13, 14, 16 ([record](../sessions/2027-01-02-design-first-group.md)) repaired; 26 refused; 7, 8, 11, 15, 17, 19, 20, 25 and «عن التطبيق» on the site ([record](../sessions/2027-01-02-design-second-group.md)); the home's shortcuts on the site, under the prayer times (the same record); 22, 23, 24, 27 on the site ([record](../sessions/2027-01-02-design-third-group.md)); 2 closed by R30; 21, the number of the ayah as on the mushaf, and two blessed days more, on the site (the same record); the number of the ayah after his own mushaf and the pages 3 – 604, design «أ» of [task 15](../handoff/copy/tasks/task-15.md), on the site ([record](../sessions/2027-01-02-mushaf-pages.md)); ⏸ 18 |
| RT-24 | [Independent product review](product-review-2027-01-02.md) (ChatGPT) | 1 | ✔ [Findings recorded](../sessions/2027-01-02-product-review.md) 2027-01-02 · ⏸ Claude and the author to triage the [proposals](product-roadmap-2027-01-02.md), starting with [restore safety](engineering-review-2027-01-02.md). [Claude's answer](product-review-response-2027-01-02.md) ✔ 2027-01-02: what is true, what is there already, the order and the owners; ✔ the author agreed to it and to the order (R30 – R33); ✔ [what a visitor keeps is not lost, the search says what did not answer and is half as heavy](../sessions/2027-01-02-kept-on-the-device.md) (2027-01-02); ☐ the same cases tried by «features» and ChatGPT, on Safari, Firefox and a phone; ⏸ a line in the notes and the memorisation that offers the file; ✔ [the terms](terms-plan.md) and [the tree of the scholars](scholars-tree-plan.md) built 2027-01-02 ([record](../sessions/2027-01-02-terms-tree.md)), ✔ on the site the same day; ✔ [the two dictionaries read whole, what is wrong in them hidden](../sessions/2027-01-02-dictionaries-read.md) (R36); ⏸ [the atlas](atlas-plan.md). |
| RT-05 | Google Play: the account, 12 testers for 14 days, the declarations | 2 | ☐ after Android |
| RT-06 | App Store: the programme, TestFlight, the review | 3 | ☐ after iPhone; needs a Mac |
| RT-07 | The store pages in the languages | 2 | ☐ |

**Done, 2026-12-31:** DOC-01 this backlog and [the releases with their commits](../history/releases.md) · RT-08 the private books on the server · RT-09 the two
weak packages of the web ([record](../sessions/2026-12-31-server-fixes.md)).

## 4. Phase 0 — Foundations

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P0-11 | The design: Design 7 on the whole web | 1 | ◐ ✔ built 2026-12-25; ⏸ the author's look at group 10C, then the changes he asks |
| P0-13 | The permission letters | 2 | ◐ [the table of every letter](../permissions/README.md); ⏸ the King Fahd Complex (01c, 01d), Dorar, Hisn al-Muslim, Ibn Uthaymeen, al-Badr, EveryAyah and others |
| P0-12 | The register of sources; the Quran's text, layout and fonts | 2 | ◐ on the backend and the web; ☐ Makki and Madani compared with the printed index |
| P0-15 | The review of phase 0 with the author | 2 | ☐ |
| P0-06 | Every version checked on its scaffold day | 2 | ◐ backend, web ✔; Android, iPhone on their days |
| P0-09 | The Android project | 2 | ◐ [the plan](android-plan.md) ✔ 2026-12-26; ⏸ the author's yes |
| P0-10 | The iPhone project | 3 | ☐ |
| P0-16 | The reason of every colour and icon | 3 | ◐ written; ⏸ the author reads it; ☐ the gradings and tafsir quotes from their sources |
| P0-17 | The icons and pictures exported for the phones and the stores | 2 | ☐ |

**Done:** P0-01 – P0-05 (2026-11-17) · P0-07 (2026-11-21) · P0-14 (2026-11-22) · P0-08 (2026-11-26).

## 5. Phase 1 — The Quran core

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P1-Q1 | Eight checks by hand ([the web's](../quality/p1-q1-web-2026-11-29.md)) | 1 | ◐ 1, 3, 6, 8 ✔; 2 ⏸ the author; ☐ 4 (the network off for two minutes) and 5 (a source blocked) by hand; 7 is Android's |
| P1-B11 | F34: «أسباب النزول», beside the meanings of the words | 2 | ✔ 2027-01-02: al-Suyuti and al-Wahidi, 912 ayahs; six reports hidden (R27) ([session](../sessions/2027-01-02-subjects-causes-books.md)) |
| P1-W12 | F28: listening offline | 2 | ⏸ the permission of each source |
| P1-D3 | The common spellings of the surahs' names, from a named source | 3 | ☐ |
| P1-B9 | The seek bar for EveryAyah's files too | 3 | ☐ |
| P1-B10 | The dictionary's open points ([list](../data-sources/books-requested-2026-12-26.md) §3) | 3 | ☐ |
| P1-A1 … A10 | Android: the reader, the playback, the markers, offline | 2 | ☐ after P0-09 |
| P1-I1 … I10 | iPhone: the same | 3 | ☐ after Android |

**Done on the backend and the web:** the text, the search, the reciters, the audio engine, the modes, About and Sources (2026-11-21 – 27) ·
the printed pages (2026-11-27) · markers and actions, P1-W10, W11 (2026-11-26) · F19, P1-W9 (2026-12-25) · the seek bar, P1-B9
(2026-12-25) · the constant page and the index, P1-W14 (2026-12-25) · the dictionary, 53 books, P1-B10 (2026-12-26) · the meanings
of the words and the guide, P1-B11 (2026-12-26) · the opening pages, 11B (2026-12-28).

## 6. Phase 2 — Prayer

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P2-D1 | The official method of each country ([list](../data-sources/prayer-methods.md)) | 2 | ◐ ten countries ✔; ☐ Jordan, Morocco, Bahrain, Libya, Kuwait (their timetables could not be read), and high cities |
| P2-D3 | Muezzins' recordings with a known origin and permission | 2 | ⏸ letter 14, and others |
| P2-W3 | F9: the adhan on the web | 2 | ⏸ P2-D3 |
| P2-D2 | A search for a city, for who does not share the location | 3 | ✖ refused by the author, 2027-01-02 (R30) |
| P2-Q1 | The times compared for ten cities and four dates with the official ones | 1 | ☐ |
| P2-A, P2-I | The phones: times, adhan, Qibla, Hijri date | 2 · 3 | ☐ |

**Done on the web:** the times and their settings, the Qibla, the Hijri date and the clock (2026-11-26).

## 7. Phase 3 — Radio

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P3-D1 | National stations from their broadcasters' own pages, the Saudi Quran radio first | 3 | ☐ |
| P3-A, P3-I | The phones | 2 · 3 | ☐ |

**Done:** 133 stations of mp3quran with a daily check (2026-11-23), the web (2026-11-26).

## 8. Phase 4 — Understanding

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P4-A, P4-I | The phones: the tafsirs of an ayah, the muallim mushaf | 2 · 3 | ☐ |

**Done on the backend and the web:** seven tafsirs beside every ayah (2026-11-26) · the muallim recitation, with F41 (2026-11-27).

## 9. Phase 5 — Tajweed

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P5-D1 … D4, P5-B1, P5-W1 | The lessons: the classical texts, the rules, the examples | 2 | ◐ «التجويد الميسر» may be used (R31) and is downloaded, 2027-01-02; ✔ read whole, compared with its print and ready as a file of ours; [the plan](tajweed-plan.md) and a private sample ✔; two reciters more and the books beside it in the plan (R35); ✔ the five books approved (R36); ✔ [the five are in the library](../sessions/2027-01-02-tajweed-books.md) (R38, R39); ✔ [the times of the words](../sessions/2027-01-02-word-times.md) in the database, three recitations (R37); ⏸ the look and the letters' table ([the plan](tajweed-plan.md) §4), then the pages |
| P5-A, P5-I | The phones | 3 | ☐ |

## 10. Phase 6 — Adhkar and duas

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P6-A, P6-I | The phones: adhkar, duas, ruqyah, misbaha | 2 · 3 | ☐ |

**Done on the backend and the web:** «حصن المسلم» (2026-12-08) and five books beside it (2026-12-27 – 29) · the duas and the ruqyah, with al-Bayhaqi,
al-Tabarani and «الطب النبوي» (2026-12-26 – 29) · the misbaha (2026-11-29).

## 11. Phase 7 — Hadith

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P7-B2 | Dorar: the rulings, and with it F49 and F50 | 2 | ⏸ Dorar's key (asked 2026-11-20) |
| P7-D1 | Musnad Ahmad whole, Ibn Khuzayma, al-Hakim: not whole in sunnah.com's API ([plan](many-books-plan.md) §1) | 3 | ☐ |
| P7-B3 | An explanation under every hadith of the six books ([plan](hadith-explanations-plan.md)) | 2 | ✔ 2027-01-01: 30,302 hadiths explained, 13,179 of them by two scholars or more, compared with printed editions ([session](../sessions/2027-01-01-second-commentaries-subjects.md)); ☐ a student of knowledge reads them before the release |
| P7-A, P7-I | The phones | 2 · 3 | ☐ |

**Done on the backend and the web:** HadeethEnc (2026-11-26) · sunnah.com's collections (2026-12-07, the six books whole 2026-12-26) · al-Muwatta
and al-Darimi (2026-12-27) · the virtues in several books (2026-12-08 – 29).

## 12. Phase 8 — Books and subjects

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P8-D1 | The next books, [batch by batch](many-books-plan.md) (§6): C the ayahs and the heart, then E the large ones | 2 | ◐ A, B ✔; ☐ C, E |
| P1-B12 | F54 «أبواب العلم»: the other subjects ([plan](topics-plan.md)) | 2 | ◐ sixty-six subjects ✔: the eight approved ([session](../sessions/2027-01-01-second-commentaries-subjects.md)), then purity, Friday and the Eids, night prayer ([session](../sessions/2027-01-01-purity-friday-night.md)), then clothing, marriage, divorce and freeing slaves ([session](../sessions/2027-01-01-clothing-family.md)), then children, sales, usury and debts ([session](../sessions/2027-01-01-children-sales-debts.md)), then faith, the prophets, the grave and the signs of the Hour ([session](../sessions/2027-01-01-faith-isaba.md)), then oaths, inheritance, judging, hire, gifts, rights, trust, neighbours, women, calling, days, weather and animals ([session](../sessions/2027-01-02-subjects-causes-books.md)), then his day and his description ﷺ, Madinah, the beginning of creation ([session](../sessions/2027-01-02-prophet-madinah.md)); ☐ «الرؤيا» on his word |
| P8-D2 | Two books the author wants: «دلائل الخيرات» (the names of the Prophet ﷺ) and al-Qahtani's ([note](../data-sources/books-requested-2026-12-26.md)) | 3 | ◐ al-Qahtani's duas and ruqyah ✔; ☐ «دلائل الخيرات» |
| P8-A, P8-I | The phones | 2 · 3 | ☐ |

**Done on the backend and the web:** the library (2026-12-29) · «زاد المعاد», Ibn Hisham, «قصص الأنبياء» (2026-12-30) · a station opens the text itself
(2026-12-30).

## 13. Phase 9 — Lives

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P9-D5 | F51: the scholars of the other sciences with their books ([plan](sciences-scholars-plan.md)) | 2 | ◐ the lives, four books and 84 entries of «معجم البلدان» ✔ (cleaned, no more for now); ⏸ «التيسير» [waits for a scanned copy](../sessions/2026-12-31-taysir-read.md); ☐ **next: the large books**, each read first for its author's sect, wine and indecent words (R22, R23) |
| Task 12 | al-Nasa'i's «المناقب» | 2 | ⏸ when the author says, by [the six points of the review](../handoff/copy/tasks/task-12-review.md) |
| P9-D3 | «الإصابة» for the Companions (R12: all of them) | 2 | ◐ 125 names have a page, in groups (Badr, Uhud and others: 2027-01-02, [session](../sessions/2027-01-02-prophet-madinah.md)), and 448 of the people of Badr ([session](../sessions/2027-01-02-subjects-causes-books.md)); ☐ the others, about 11,700 entries |
| P9-Q1 | A sample of each book compared with its printed edition | 1 | ☐ |
| P9-A, P9-I | The phones | 2 · 3 | ☐ |

**Done on the backend and the web:** «السير» in five parts, «تاريخ الخلفاء», the review «Sunni only» (2026-12-30).

## 14. Phase 10 — Study, worship tools, guides

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| P10-W7 | F40: the guides (wudu, prayer, Hajj and Umrah) | 2 | ⏸ a permission: Ibn Baz (letter 13), «رسالة الحرمين» (letter 12); al-Qahtani's own books may open it |
| P10-W6 | F48: the names of the Prophet ﷺ | 2 | ⏸ an edition |
| P10-W11 | F49 ethics, F50 manners | 2 | ⏸ Dorar's key (P7-B2) |
| P10-D1 | F39: more books of the Names | 3 | ◐ five books and lists ✔; ⏸ Ibn Uthaymeen, al-Badr |
| P10-W3 | F33: an ayah shared as a picture | 3 | ⏸ the font's permission (letter 01c) |
| P10-W12 | The screen read aloud ([plan](read-aloud-plan.md)) | 3 | ⏸ the voice |
| P10-A9, P10-I9 | F43 widgets, F44 watch, F45 car | 3 | ☐ |
| P10-W13 | The fonts of the web outside the Quran | 2 | ✔ 2026-12-31: his choice «نسخ المطابع», Amiri and Noto Naskh Arabic ([session](../sessions/2026-12-31-letters.md)) |
| TV-01 | The application on televisions ([plan](tv-plan.md)) | 3 | ◐ the repository is made; no code; ⏸ his word on the first version |
| P10-A, P10-I | The phones: everything above | 2 · 3 | ☐ |

**Done on the web:** F30, F31, F32, F33 as text, F37, F41, F42, F47 (2026-11-27) · F36 (2026-11-26) · F35, F46 (2026-11-29) · F39 (2026-12-26).

## 15. Languages

| Task | What | Priority | Status |
| --- | --- | --- | --- |
| LANG-03 | The translation of the meanings in each language | 2 | ◐ on the web with its source; Malay stays the Arabic with a note (48:10; no letter, R34) · Korean's empty surahs (§2, 9) |
| LANG-01, 02, 04 | The interface in 22 languages, the fonts and directions | 2 | ◐ complete on the web; mistakes are corrected from users' reports; ☐ the phones, the store pages |
