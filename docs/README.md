# Documents — index

Everything here belongs to the whole product. Documents about one codebase live in that repository's own `docs/`.
Rule: no loose files — every document is in `docs/<kind>/` and listed here.

| Folder | What it holds | State |
| --- | --- | --- |
| [`product/`](product/) | [`features.md`](product/features.md) — F1 – F55; [`feature-notes.md`](product/feature-notes.md) — the rules and limits of each; [`architecture.md`](product/architecture.md) — repositories, technology, structure. | split from `AGENTS.md`, 2026-12-24 |
| [`history/`](history/) | [`releases.md`](history/releases.md) — the releases and the commit of every change, by a script (what is left: [the backlog](plan/backlog.md), the only place of status); [`change-log.md`](history/change-log.md) — one line per update; [`work-log.md`](history/work-log.md) — what was done until 2026-12-24. | |
| [`plan/`](plan/) | [`execution-plan.md`](plan/execution-plan.md) — every task of every phase in detail; [`web-plan.md`](plan/web-plan.md) — the web scaffold (`P0-08`). Task status: [`task-status.md`](plan/task-status.md); the author's decisions: [`decisions.md`](plan/decisions.md); [`release-and-risks.md`](plan/release-and-risks.md); [`design-7-web-plan.md`](plan/design-7-web-plan.md) — Design 7 on the web. [`backend-plan.md`](plan/backend-plan.md) — the detailed plan of the backend scaffold (2026-11-21). [`review-2026-12-01.md`](plan/review-2026-12-01.md) — the review of the backend, database and web, and the Flyway reorganisation proposal (for the author's decision). [`review-2026-12-31.md`](plan/review-2026-12-31.md) — the review of the whole code and the documents before going online. [`book-tables-plan.md`](plan/book-tables-plan.md) — the books' tables renamed and the last squash of Flyway, the exact list. [`page-speed-plan.md`](plan/page-speed-plan.md) — the pages when many visitors come at once: measured, and the plan of the ready copies (`RT-20`). [`read-aloud-plan.md`](plan/read-aloud-plan.md) — reading a screen aloud: the Quran in al-Minshawi's voice, other text in a man's voice (for the author's decision). [`sunnah-com-plan.md`](plan/sunnah-com-plan.md) — the hadith collections from sunnah.com: sync, tables, endpoints (for the author's approval). [`adhkar-hisn-plan.md`](plan/adhkar-hisn-plan.md) — F12 from «حصن المسلم»: the book's text taken from the official PDF, compared with sunnah.com, its virtues for F29, the tables (for the author's approval). [`dictionary-plan.md`](plan/dictionary-plan.md) — the Arabic dictionary: books, tables, search ; [`ayah-word-dictionary-plan.md`](plan/ayah-word-dictionary-plan.md) — from a word of an ayah to its root in the dictionary, and back (built 2026-12-26) ; [`ayah-short-meaning-plan.md`](plan/ayah-short-meaning-plan.md) — a short meaning under the ayah's words (built 2026-12-26) ; [`sciences-scholars-plan.md`](plan/sciences-scholars-plan.md) — the scholars of the other sciences: names, sources, books (for the author's decision) ; [`duas-ruqyah-plan.md`](plan/duas-ruqyah-plan.md) — F23 and F38 from the books of al-Qahtani: sources, rights, tables, screens (for the author's decision) ; [`many-books-plan.md`](plan/many-books-plan.md) — several books in every section: what is there, what can be added, rights, order (for the author's decision) ; [`seek-bar-plan.md`](plan/seek-bar-plan.md) — the seek bar: a waveform cut by the ayahs, its table and endpoint (for the author's approval). ; [`translations-quranenc-plan.md`](plan/translations-quranenc-plan.md) — the translations from QuranEnc and the Quran Foundation side by side: the columns, the sync, the endpoint| written 2026-11-17 |
| [`sessions/`](sessions/) | The session memory: one record per working session (the author's messages, what was done, decisions, sources) and a conversation copy beside it. | [2026-11-16 planning — record](sessions/2026-11-16-planning.md) · [conversation copy](sessions/2026-11-16-planning-conversation.md) · [2026-11-20 design 3 and sources — record](sessions/2026-11-20-design-3-and-sources.md) · [2026-12-19 design 6](sessions/2026-12-19-design-6.md) · [2026-12-22 design 7](sessions/2026-12-22-design-7.md) · [2026-12-25 web group 10A](sessions/2026-12-25-design-7-10a.md) · [2026-12-25 web group 10B](sessions/2026-12-25-design-7-10b.md) |
| [Opening pages](sessions/2026-12-28-opening-pages.md) | F2, design ج on the web (ChatGPT) | 2026-12-28 · [Task 11B](handoff/copy/tasks/task-11b-report.md) |
| [`data-sources/`](data-sources/) | The register of every content source (task P0-12); [`numerals-2026-12-25.md`](data-sources/numerals-2026-12-25.md) — how numbers were written in the Prophet's time ﷺ; [`prayer-methods.md`](data-sources/prayer-methods.md) — the default prayer-time method of each country, read from the official timetables (`P2-D1`), with its script in `tools/`; [`candidates-2026-11-27.md`](data-sources/candidates-2026-11-27.md) — the sources researched for the waiting features, and F46 compared; [`reciters-and-ibtihalat-2026-12-06.md`](data-sources/reciters-and-ibtihalat-2026-12-06.md) — the mp3quran reciters not yet in the app, and the ibtihalat. [`rare-recordings-2026-12-07.md`](data-sources/rare-recordings-2026-12-07.md) — rare recordings, concerts and ibtihalat: the Egyptian Quran Radio's archive (`misrquran.gov.eg`) and its owner. [`audio-storage-2026-12-11.md`](data-sources/audio-storage-2026-12-11.md) — keeping the recitations on our own server: what the sources allow, the size, the difficulties, the options (dropped 2026-12-14). [`second-audio-sources-2026-12-14.md`](data-sources/second-audio-sources-2026-12-14.md) — a second free source of the same recordings: QuranicAudio, Islamic Network, compared file by file. [`dictionary-lessons-hosting-2026-12-25.md`](data-sources/dictionary-lessons-hosting-2026-12-25.md) — an Arabic dictionary, free lessons on the web, going online: sources, rights, prices; waiting for the author. [`recordings-to-check-2026-12-26.md`](data-sources/recordings-to-check-2026-12-26.md) — recordings at mp3quran that are silent, cut short or under the wrong name. |
| [Product review and handoff](sessions/2027-01-02-product-review.md) | Six repositories, design and teaching (ChatGPT) | 2027-01-02 · [Start here](plan/product-review-2027-01-02.md) |
| [What a visitor keeps, the lighter search](sessions/2027-01-02-kept-on-the-device.md) | the web, three addresses of the backend (Claude) | 2027-01-02 |
| [The server, two rights, one address](sessions/2027-01-02-server-choice.md) | going online (Claude) | 2027-01-02 |
| [One name for one thing, the radio](sessions/2027-01-01-one-name-and-radio.md) | backend and web (Claude) | 2027-01-01 |
| [When an answer does not come](sessions/2027-01-01-load-errors.md) | five pages of the web (Claude) | 2027-01-01 |
| [Lighter pages](sessions/2027-01-01-lighter-pages.md) | the sections of books (Claude) | 2027-01-01 |
| [The three slow lists](sessions/2027-01-01-three-lists.md) | the lists of hadith, subjects and books (Claude) | 2027-01-01 |
| [The organisation on GitHub](sessions/2027-01-01-organisation.md) | the six repositories moved (Claude) | 2027-01-01 |
| [`legal/`](legal/) | [`privacy-policy.md`](legal/privacy-policy.md) — the privacy policy, Arabic and English (draft, `RT-04`). |
| [`permissions/`](permissions/README.md) | How every pending source is cleared (read the licence / ask in writing / check the content), the status table, and later the letters and answers. | task P0-13 — started 2026-11-20 |
| [`design/`](design/) | [`README.md`](design/README.md), `tokens.json`, HTML prototypes (`prototypes/`), later screenshots and the link to the Figma file. | HTML reviews — [design 1](design/prototypes/round-1.html), [design 2](design/prototypes/round-2.html), [design 3](design/prototypes/round-3.html); elements in [`design/elements/`](design/elements/) · [design 6 for review](design/prototypes/round-6.html) ([what changed](design/design-6.md)) · [design 7 for review](design/prototypes/round-7.html) |
| [`handoff/`](handoff/) | [Working agreement and task handoff](handoff/README.md) | [Board](handoff/copy/BOARD.md) |
| [`memory/`](memory/) | A copy of the agent's memory (the author's rule, 2026-11-20): refreshed by `sync_memory.py` and committed with every commit; private facts removed. | [README](memory/README.md) |
| [`deployment/`](deployment/README.md) | Step-by-step guides: hosting, domain, Google Play, App Store. [`continuity-plan.md`](deployment/continuity-plan.md) — the product goes on without its author: seven layers, costs, decisions (2026-12-31). | release track |
| `quality/` | Checklists used across the applications (acceptance runs, iPhone test sessions on the Mac). | from phase 1; [`p1-q1-web-2026-11-29.md`](quality/p1-q1-web-2026-11-29.md) — phase 1 acceptance on the web |

## The plans and the designs, one line each

What the long rows above do not name.

| Document | What |
| --- | --- |
| [Product review](plan/product-review-2027-01-02.md) | Scope, findings and questions for Claude and the author (ChatGPT) |
| [Reading experience](plan/reading-experience-2027-01-02.md) | Design 7, RT-23, type and page-by-page notes |
| [Claude's answer to the review](plan/product-review-response-2027-01-02.md) | What was proved, what exists already, the order and the owners (Claude) |
| [The tajweed section](plan/tajweed-plan.md) · [the terms](plan/terms-plan.md) · [the tree of the scholars](plan/scholars-tree-plan.md) · [the atlas](plan/atlas-plan.md) | Four plans of 2027-01-02 that wait for the author's yes |
| [Engineering review](plan/engineering-review-2027-01-02.md) | Local restore, location, search and release checks |
| [Learning tajweed](plan/tajweed-learning-plan.md) | Teacher recordings, sources and review requirements for F6 |
| [Proposed roadmap](plan/product-roadmap-2027-01-02.md) | Priorities, candidate sections and coordination |
| [`plan/android-plan.md`](plan/android-plan.md) | The Android application |
| [`plan/tv-plan.md`](plan/tv-plan.md) | The application on televisions |
| [`plan/topics-plan.md`](plan/topics-plan.md) | «أبواب العلم» |
| [`plan/lives-plan.md`](plan/lives-plan.md) | «السير» |
| [`plan/names-of-allah-plan.md`](plan/names-of-allah-plan.md) | The Names of Allah |
| [`plan/hadith-explanations-plan.md`](plan/hadith-explanations-plan.md) | An explanation under every hadith |
| [`design/design-session.md`](design/design-session.md) | The session «design»: its work, rules and tools |
| [`design/design-review-2027-01.md`](design/design-review-2027-01.md) | The review of every page of the web: 27 findings, measured, with what was repaired |
| [`design/design-system.md`](design/design-system.md) | The design system and the history of the designs |
| [`design/design-2-meanings.md`](design/design-2-meanings.md) · [`design-3-meanings.md`](design/design-3-meanings.md) | Why each colour and drawing of designs 2 and 3 was chosen |
| [`design/design-6-paintings.md`](design/design-6-paintings.md) | The brief of the paintings |
| [`data-sources/sources.md`](data-sources/sources.md) | The sources, reciters, muezzins and rights |
| [`data-sources/books-requested-2026-12-26.md`](data-sources/books-requested-2026-12-26.md) | Two books the author wants, and the dictionary's next steps |
| [`data-sources/books-compared-2027-01-02.md`](data-sources/books-compared-2027-01-02.md) | The books of four scholars of al-Azhar and of the author's pictures, compared with ours |

## Session records — how to write one

File name `YYYY-MM-DD-<topic>.md`. Content: date, who, result, the author's messages quoted exactly, what was done,
decisions, findings, sources, real command output for anything claimed as "passing". No raw transcript, no e-mail
address, no secret, no text copied from another project.

## Conversation copies — how they are made

File name `YYYY-MM-DD-<topic>-conversation.md`, beside the record. A script reads the session log and keeps only
what the author typed and what the agent answered in text; tool calls, tool output, file contents and system
messages are left out, and e-mail addresses and the names of other projects are replaced. The script and the raw log
are in the author's private notes folder (`ai-agent-workspace\Tajweed\`, see the parent `AGENTS.md` §3) — the raw log
is never committed. A copy is made at the end of a session; the answer being written at that moment is added by the
next run. **A conversation copy is history: the current decisions are always in the parent `AGENTS.md` and [`decisions.md`](plan/decisions.md).**
