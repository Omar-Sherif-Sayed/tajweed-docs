# Documents — index

Everything here belongs to the whole product. Documents about one codebase live in that repository's own `docs/`.
Rule: no loose files — every document is in `docs/<kind>/` and listed here.

| Folder | What it holds | State |
| --- | --- | --- |
| [`product/`](product/) | [`features.md`](product/features.md) — F1 – F51; [`feature-notes.md`](product/feature-notes.md) — the rules and limits of each; [`architecture.md`](product/architecture.md) — repositories, technology, structure. | split from `AGENTS.md`, 2026-12-24 |
| [`history/`](history/) | [`change-log.md`](history/change-log.md) — one line per update; [`work-log.md`](history/work-log.md) — what was done until 2026-12-24. | |
| [`plan/`](plan/) | [`execution-plan.md`](plan/execution-plan.md) — every task of every phase in detail; [`web-plan.md`](plan/web-plan.md) — the web scaffold (`P0-08`). Task status: [`task-status.md`](plan/task-status.md); the author's decisions: [`decisions.md`](plan/decisions.md); [`release-and-risks.md`](plan/release-and-risks.md); [`design-7-web-plan.md`](plan/design-7-web-plan.md) — Design 7 on the web. [`backend-plan.md`](plan/backend-plan.md) — the detailed plan of the backend scaffold (2026-11-21). [`review-2026-12-01.md`](plan/review-2026-12-01.md) — the review of the backend, database and web, and the Flyway reorganisation proposal (for the author's decision). [`read-aloud-plan.md`](plan/read-aloud-plan.md) — reading a screen aloud: the Quran in al-Minshawi's voice, other text in a man's voice (for the author's decision). [`sunnah-com-plan.md`](plan/sunnah-com-plan.md) — the hadith collections from sunnah.com: sync, tables, endpoints (for the author's approval). [`adhkar-hisn-plan.md`](plan/adhkar-hisn-plan.md) — F12 from «حصن المسلم»: the book's text taken from the official PDF, compared with sunnah.com, its virtues for F29, the tables (for the author's approval). [`seek-bar-plan.md`](plan/seek-bar-plan.md) — the seek bar: a waveform cut by the ayahs, its table and endpoint (for the author's approval). ; [`translations-quranenc-plan.md`](plan/translations-quranenc-plan.md) — the translations from QuranEnc and the Quran Foundation side by side: the columns, the sync, the endpoint| written 2026-11-17 |
| [`sessions/`](sessions/) | The session memory: one record per working session (the author's messages, what was done, decisions, sources) and a conversation copy beside it. | [2026-11-16 planning — record](sessions/2026-11-16-planning.md) · [conversation copy](sessions/2026-11-16-planning-conversation.md) · [2026-11-20 design 3 and sources — record](sessions/2026-11-20-design-3-and-sources.md) · [2026-12-19 design 6](sessions/2026-12-19-design-6.md) · [2026-12-22 design 7](sessions/2026-12-22-design-7.md) · [2026-12-25 web group 10A](sessions/2026-12-25-design-7-10a.md) · [2026-12-25 web group 10B](sessions/2026-12-25-design-7-10b.md) |
| [`data-sources/`](data-sources/) | The register of every content source (task P0-12); [`numerals-2026-12-25.md`](data-sources/numerals-2026-12-25.md) — how numbers were written in the Prophet's time ﷺ; [`prayer-methods.md`](data-sources/prayer-methods.md) — the default prayer-time method of each country, read from the official timetables (`P2-D1`), with its script in `tools/`; [`candidates-2026-11-27.md`](data-sources/candidates-2026-11-27.md) — the sources researched for the waiting features, and F46 compared; [`reciters-and-ibtihalat-2026-12-06.md`](data-sources/reciters-and-ibtihalat-2026-12-06.md) — the mp3quran reciters not yet in the app, and the ibtihalat. [`rare-recordings-2026-12-07.md`](data-sources/rare-recordings-2026-12-07.md) — rare recordings, concerts and ibtihalat: the Egyptian Quran Radio's archive (`misrquran.gov.eg`) and its owner. [`audio-storage-2026-12-11.md`](data-sources/audio-storage-2026-12-11.md) — keeping the recitations on our own server: what the sources allow, the size, the difficulties, the options (dropped 2026-12-14). [`second-audio-sources-2026-12-14.md`](data-sources/second-audio-sources-2026-12-14.md) — a second free source of the same recordings: QuranicAudio, Islamic Network, compared file by file. |
| [`legal/`](legal/) | [`privacy-policy.md`](legal/privacy-policy.md) — the privacy policy, Arabic and English (draft, `RT-04`). |
| [`permissions/`](permissions/README.md) | How every pending source is cleared (read the licence / ask in writing / check the content), the status table, and later the letters and answers. | task P0-13 — started 2026-11-20 |
| [`design/`](design/) | [`README.md`](design/README.md), `tokens.json`, HTML prototypes (`prototypes/`), later screenshots and the link to the Figma file. | HTML reviews — [design 1](design/prototypes/round-1.html), [design 2](design/prototypes/round-2.html), [design 3](design/prototypes/round-3.html); elements in [`design/elements/`](design/elements/) · [design 6 for review](design/prototypes/round-6.html) ([what changed](design/design-6.md)) · [design 7 for review](design/prototypes/round-7.html) |
| [`handoff/`](handoff/) | [Working agreement and task handoff](handoff/README.md) | [Board](handoff/copy/BOARD.md) |
| [`memory/`](memory/) | A copy of the agent's memory (the author's rule, 2026-11-20): refreshed by `sync_memory.py` and committed with every commit; private facts removed. | [README](memory/README.md) |
| `deployment/` | Step-by-step guides: hosting, domain, Google Play, App Store. | release track |
| `quality/` | Checklists used across the applications (acceptance runs, iPhone test sessions on the Mac). | from phase 1; [`p1-q1-web-2026-11-29.md`](quality/p1-q1-web-2026-11-29.md) — phase 1 acceptance on the web |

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
