# AGENTS.md — Tajweed workspace (parent)

Orientation for AI agents and for the author: the state, the rules that are never broken, and an index of everything
else. **Kept short on purpose** — it is loaded into every session (split on 2026-12-24 with the author's yes). Each
application repository has its own `AGENTS.md` (conventions of that codebase) and `README.md` (for human readers).

Legend: **✔** verified on the official page on the date shown · **☐** to verify or to do · **⏸** waiting · **⚠** a
limitation or risk the author must know about.

**Where each section is.** The numbers did not change: «AGENTS.md §8.10» in any document means §8.10 in the file below.

| § | What | Where |
| --- | --- | --- |
| 0, 1, 1.1, 6 | The state · the author's rules · the two agents · the data rules | this file |
| 2 | The product; its features F1 – F55 in detail | [`docs/product/features.md`](docs/product/features.md) |
| 3, 4, 5, 9 – 12 | Repositories, technology, architecture, the structure of each codebase | [`docs/product/architecture.md`](docs/product/architecture.md) |
| 7 | Data sources, reciters, muezzins, rights | [`docs/data-sources/sources.md`](docs/data-sources/sources.md) |
| 8 | Notes and rules of each feature (reader, search, adhan, languages, **8.10 the drawing rules**, the Lives, 8.14 Dorar) | [`docs/product/feature-notes.md`](docs/product/feature-notes.md) |
| 13 | The design system and the history of the designs | [`docs/design/design-system.md`](docs/design/design-system.md) |
| 14, 14.1 | The phases and **the status of every task**: the backlog, by milestone | [`docs/plan/backlog.md`](docs/plan/backlog.md); before 2026-12-31: [`task-status.md`](docs/plan/task-status.md) |
| 15 – 17 | Hosting and stores, risks, recommendations | [`docs/plan/release-and-risks.md`](docs/plan/release-and-risks.md) |
| 18 | The author's decisions and open points | [`docs/plan/decisions.md`](docs/plan/decisions.md) |
| 19 | The change log · **the releases, and the commit of every change** | [`docs/history/change-log.md`](docs/history/change-log.md) · [`docs/history/releases.md`](docs/history/releases.md), written by a script |
| — | What was done, task by task, before 2026-12-24 | [`docs/history/work-log.md`](docs/history/work-log.md) |

Read a file above only when the task needs it, and search it before reading it whole.

---

## 0. Start here — handoff for any agent or model

Everything needed to continue is in the files of this repository, never in a chat history or an agent's private memory
(`~/.claude` is wiped on this machine).

**Reading order:** (1) this file → (2) the task in [`backlog.md`](docs/plan/backlog.md) and its detail in
[`execution-plan.md`](docs/plan/execution-plan.md) → (3) the `AGENTS.md` of the repository the task touches → (4) the
section the task names in the table above.

| | Current state — **update at the end of every session; one or two lines a row** |
| --- | --- |
| Date · phase | 2027-01-02 · phase 0 (foundations) and phase 1 (the Quran core) on the backend and the web |
| Built | `tajweed-backend` (Spring Boot: Quran, search, reciters, radio, hadith, tafsir, translations, adhkar, duas and ruqyah, the Names of Allah, mosques, dictionary) and `tajweed-frontend` (Angular with SSR, 22 languages, Design 7 on every page). The two phone repositories hold no code yet |
| Design | [Design 7](docs/design/prototypes/round-7.html) approved 2026-12-24. On every page of the web (2026-12-25). See [the plan](docs/plan/design-7-web-plan.md) and [Figma](https://www.figma.com/design/K5RXq2tO1sVE7RwlJ9dD1L) |
| Product review (ChatGPT) | 2027-01-02 · [Start here](docs/plan/product-review-2027-01-02.md) for reading, engineering, tajweed sources and proposed priorities. Claude reviews with the author before new work. [Record](docs/sessions/2027-01-02-product-review.md) |
| Last done | 2027-01-02, night · [the mushaf's pages after the first two, the number of the ayah](docs/sessions/2027-01-02-mushaf-pages.md) (Claude, «design», and ChatGPT) · 2027-01-02, night · [the five books of tajweed, the rights of Dr Suwaid's books](docs/sessions/2027-01-02-tajweed-books.md) (Claude) · [the third group of the design review](docs/sessions/2027-01-02-design-third-group.md) (Claude, «design») · before it 2027-01-02, night · [the times of the words, who wrote the two dictionaries](docs/sessions/2027-01-02-word-times.md) (Claude) · before it 2027-01-02, evening · [the two dictionaries of terms read whole, 6,959 terms](docs/sessions/2027-01-02-dictionaries-read.md) (Claude) · before it 2027-01-02 · [the nine changes of the design and the home's shortcuts are on the site](docs/sessions/2027-01-02-design-second-group.md) (Claude, «design») · before it 2027-01-02, afternoon · [the encyclopedia of terms, the tree of the scholars](docs/sessions/2027-01-02-terms-tree.md) (Claude) · before it 2027-01-02, night · [what a visitor keeps is not lost, a lighter search](docs/sessions/2027-01-02-kept-on-the-device.md) (Claude, «review and production») · [the tajweed book read whole, four plans](docs/sessions/2027-01-02-night-plans.md) (Claude) · before it [his day and his description ﷺ, Madinah, the beginning of creation (sixty-six subjects), the battles, five groups and 52 more Companions, «الشمائل»](docs/sessions/2027-01-02-prophet-madinah.md) (Claude) · before it [the first group of the design review](docs/sessions/2027-01-02-design-first-group.md) (Claude, «design») · before it 2027-01-02 · [two rights closed, one address, the server compared](docs/sessions/2027-01-02-server-choice.md) (Claude, «review and production») · before it [thirteen subjects (sixty-two in all), «أسباب النزول» beside the ayah, «مدارج السالكين», «شعب الإيمان», 448 more lives of «الإصابة»](docs/sessions/2027-01-02-subjects-causes-books.md) (Claude) · before it 2027-01-01 · [the group of faith, «الاعتقاد» and «الإصابة»: forty-nine subjects](docs/sessions/2027-01-01-faith-isaba.md) (Claude) · before it [the review of the design, 27 findings, and its first five repairs](docs/sessions/2027-01-01-design-first-five.md) (Claude, «design») · before it [children, sales, usury and debts: forty subjects](docs/sessions/2027-01-01-children-sales-debts.md) (Claude) · before it [one name for one thing, the radio comes back by itself, the SQL in one place](docs/sessions/2027-01-01-one-name-and-radio.md) (Claude, «review and production») · before it [clothing, marriage, divorce, freeing slaves: thirty-seven subjects](docs/sessions/2027-01-01-clothing-family.md) (Claude) · before it [five pages say when an answer did not come](docs/sessions/2027-01-01-load-errors.md) (Claude, «review and production») · before it [lighter pages for the sections of books](docs/sessions/2027-01-01-lighter-pages.md) (Claude, «review and production») · before it 2027-01-01 · [the six repositories moved to the organisation](docs/sessions/2027-01-01-organisation.md) (Claude, «review and production») · before it 2027-01-01 · [purity, Friday and the Eids, night prayer: thirty-three subjects](docs/sessions/2027-01-01-purity-friday-night.md) (Claude) · before it [a second explanation beside each of the six books of hadith, and eight subjects](docs/sessions/2027-01-01-second-commentaries-subjects.md) (Claude) · before it [the four Sunan explained, all six compared with prints](docs/sessions/2027-01-01-four-sunan-explanations.md) (Claude) · before it [the letters of the web, «نسخ المطابع»](docs/sessions/2026-12-31-letters.md) (Claude) · before it [an explanation under the hadiths: Ibn Hajar, al-Nawawi, HadeethEnc](docs/sessions/2026-12-31-hadith-explanations.md) (Claude) · before it [«الذكر والدعاء», «الصيام ورمضان», the explanations of the hadiths](docs/sessions/2026-12-31-remembrance-explanations.md) (Claude; the author lets the books and subjects go on without waiting) · before it [«العلم وفضله», «بر الوالدين وصلة الرحم»](docs/sessions/2026-12-31-knowledge-kin-tv.md) · [«الكبائر», the subject of recitation](docs/sessions/2026-12-31-recitation-search.md) · [«السلام والاستئذان»](docs/sessions/2026-12-31-kabair-greeting.md) · [«حفظ اللسان»](docs/sessions/2026-12-31-tongue-enemy.md) · [«الصبر والشكر»](docs/sessions/2026-12-31-patience-samt.md) · [«جامع العلوم والحكم» and four subjects](docs/sessions/2026-12-31-jami-ulum-heart.md) · [«شرح تشريح القانون» and two subjects](docs/sessions/2026-12-31-tashrih-human-medicine.md) · [the continuity plan with its costs](docs/deployment/continuity-plan.md) (Claude, «review and production») · [«معجم البلدان» cleaned to 84 entries](docs/sessions/2026-12-31-buldan-cleaned.md), with what the scholars said of Yaqut (Claude) · [the server looks after itself, tried within 4 GB](docs/sessions/2026-12-31-self-running-server.md) (Claude, «review and production») · [earlier](docs/history/change-log.md) |
| **Next task** | **(0) [The scholars of the other sciences](docs/plan/sciences-scholars-plan.md) (D2, approved): their lives and three of their books are done, and «معجم البلدان» stops at 84 entries; [«التيسير» waits for a scanned copy](docs/sessions/2026-12-31-taysir-read.md); [«شرح تشريح القانون»](docs/sessions/2026-12-31-tashrih-human-medicine.md) of Ibn al-Nafis is in; next the large ones, each read first for its author's sect, wine and indecent words (R22, R23); then the rest of batch C of [the books](docs/plan/many-books-plan.md)**, whose [«عدة الصابرين» waits for a better copy](docs/sessions/2026-12-31-jami-ulum-heart.md), and the other [topics](docs/plan/topics-plan.md), **all eight approved are built** ([the last](docs/sessions/2027-01-01-second-commentaries-subjects.md)); the [explanations](docs/plan/hadith-explanations-plan.md) of the six books of hadith are done, two for each; what is left is in [the plan of «السير»](docs/plan/lives-plan.md). **[Task 12](docs/handoff/copy/tasks/task-12.md)**, four books of [the plan](docs/plan/many-books-plan.md): [Wabil Sayyib](docs/sessions/2026-12-29-wabil-sayyib.md), [al-Tabarani](docs/sessions/2026-12-29-dua-tabarani.md) and [«التبيان»](docs/sessions/2026-12-29-tibyan-nawawi.md) done. Left is the text of «المناقب», when the author says, following [the decisions and the six points of the review](docs/handoff/copy/tasks/task-12-review.md). (1) The other books of the plan — no section relies on one source (R17); [Android](docs/plan/android-plan.md) (`P0-09`). (2) `P2-D1`: the countries left, when their timetables can be read. Kept in mind, not started: [two books he wants, and the dictionary's next steps](docs/data-sources/books-requested-2026-12-26.md) |
| Waiting for the author | **The look of the [tajweed plan](docs/plan/tajweed-plan.md) (§4) · [the atlas](docs/plan/atlas-plan.md)** · [The book for the sayings of the Companions](docs/plan/madina-exhibitions-plan.md), the last part of the plan of Madinah · [The review of the code](docs/plan/review-2026-12-31.md): the small repairs are done ([record](docs/sessions/2026-12-31-review-fixes.md)); the pages are faster ([record](docs/sessions/2026-12-31-ready-pages.md), RT-20), and [the books' tables renamed](docs/sessions/2027-01-01-book-tables.md) (A1, A2), then B1 – B3 and C ([record](docs/sessions/2027-01-01-one-name-and-radio.md)) · [the review of the design](docs/design/design-review-2027-01.md): he sees each change before and after, and says yes, before it is pushed · «الداء والدواء» and «تحفة المودود»: whole, or absent · [a subject on dreams](docs/sessions/2026-12-31-remembrance-explanations.md) instead of the book sold as Ibn Sirin's · [the television](docs/plan/tv-plan.md): what its first version holds · a letter for al-Sha'rawi's «الخواطر» and Tantawi's books? · [Six decisions of the continuity plan](docs/deployment/continuity-plan.md) (§8), the two people first (the domain is bought: `tajweedforall.org`, R26) · His yes to the Android plan above, with its questions · the order of the server at OVH, for a closed trial ([what to choose](docs/deployment/README.md)) · He listens to [the recordings that look wrong at mp3quran](docs/data-sources/recordings-to-check-2026-12-26.md) · at group 10C · the lessons ([what was found](docs/data-sources/dictionary-lessons-hosting-2026-12-25.md)) · QuranicAudio and Islamic Network as second audio sources ([comparison](docs/data-sources/second-audio-sources-2026-12-14.md)) · Korean's empty surahs 14 – 35: a note on each ayah (as built) or shown only where translated · sending letters 07b, 15, 20 · his reading of `design-3-meanings.md` |
| Waiting for others | The King Fahd Complex (01c, 01d), Dorar's API key, QuranEnc, Hisn al-Muslim, Dr Ayman Suwaid ([letter 22](docs/permissions/letters/22-ayman-suwaid.md), sent 2027-01-02), the Egyptian Quran Radio ([letter 14](docs/permissions/letters/14-maspero-adhan.md), sent 2027-01-02) and the other letters: [`docs/permissions/README.md`](docs/permissions/README.md) |
| Running | **The author's backend is run and restarted by the agent** (his word, 2026-12-25): `tools/run-backend.ps1` of the backend, as a background task, with `NAME_BOOKS_FOLDER` (the private folder `ai-agent-workspace\Tajweed\books-openiti`) · The waves of all 28,486 surahs are finished and the database is backed up (2026-12-28, [plan, §7](docs/plan/seek-bar-plan.md)); **a new copy only when the author asks for one** (2026-12-27) |
| GitHub | Six public repositories of the organisation `tajweedforall` ([moved](docs/sessions/2027-01-01-organisation.md) 2027-01-01 from `Omar-Sherif-Sayed`, whose old links lead here while no new repository takes an old name), branch `main`. **Over SSH only** with the key `~/.ssh/id_ed25519_tajweed`, set in each repository's `core.sshCommand`; a new clone needs the same. HTTPS fails here (§1, certificates) |
| This machine | `C:\Programming\WorkSpaces\Tajweed - The Noble Quran and Its Sciences` — a plain folder with the six repositories side by side; open sessions there. ⚠ The path has spaces: quote it |

**At the end of every session:** update the table above; the status in
[`backlog.md`](docs/plan/backlog.md) (never in `task-status.md`); one line in [`change-log.md`](docs/history/change-log.md); the session
record in [`docs/sessions/`](docs/sessions/); refresh the memory copy (`python -I docs/memory/sync_memory.py`, §1);
commit as the author (§1). **Details go to those files, never into this one**: this file stays under 30 KB.

---

## 1. Working agreement (the author's rules — always follow)

The author's own rules — the same in all his projects:

- **The agent's memory is copied into this repository with every commit (author, 2026-11-20).** The memory stays
  where it is (the agent's folder for this workspace under `~/.claude/projects/`); `docs/memory/sync_memory.py`
  copies it to `docs/memory/copy/`, removing the author's e-mail and the name of his other project (this
  repository is public), and the copy is committed and pushed with every commit — the pre-commit hook of this
  repository runs the script, and the agent runs it by hand before committing. Every agent and model follows this
  from its first commit, in every session. If the memory folder is wiped, it is restored from the copy
  (`docs/memory/README.md`).
- **Plan, ask, then code.** Restate every task as an ordered plan, list what is unclear, and wait for the author's
  answer before editing code. A database change lists the exact tables / columns first.
- **Commits (author, 2026-11-16):** the agent may commit. The commit author is always **Omar Sherif** with the author's
  own e-mail (set per repository with `git config user.name` / `user.email`); no AI co-author and no "generated with"
  line in a commit message. **Pushing and creating repositories: only after the author says so** (§18.2 R1).
  The commits carry the author's personal address — the one his GitHub account is registered with (his decision,
  2026-11-17, R10); it is visible in the public history.
- **The database is backed up only when the author asks (2026-12-27):** never before an import or a migration, and on no
  schedule. A change that could lose data which cannot be imported again is told to him first.
- **After every task, update the `AGENTS.md` of every repository the task touched** (and its `README.md` for human
  readers), plus the documents of the table above when scope, structure, sources or decisions change.
- **Document everything.** Documents go in `docs/<kind>/` of the owning repository with an index `docs/README.md`;
  never loose files.
- **Javadoc everywhere (author, 2026-11-21: «javadoc on the code everywhere, to be readable in the future»).**
  Every package, type, constructor, method and field of the code carries a comment saying what it is for and why; in
  the backend the build enforces it (Checkstyle Javadoc rules + the Javadoc tool). The clients get the same rule in
  their own form (KDoc for Kotlin, DocC comments for Swift, TSDoc for TypeScript) on their scaffold day.
- **All 22 languages from the first release** (author, 2026-11-19 — before: Arabic and English first), in every
  client; every user-facing text exists in all of them. The interface texts are translated by the agent; there
  are no native readers (author, 2026-11-19): users report mistakes on GitHub, the author brings them to the agent,
  and they are corrected. Religious content is never translated by us (§6.10). The code is built so that more languages can be added without changing screens — §8.9.
- **Correct data only** — §6 is binding. When a fact cannot be verified, it is not shipped. **Always look for the best sources, the ones that tell their true stories, and check everything for accuracy** (author, 2026-11-21).
- **No advertisements, ever** — no ad SDK, no sponsored content, no tracking for marketing (§2).
- **The plan lives in files.** Every decision, every task and its status is written in this repository on the day it
  happens, so that another agent or another model can continue without the conversation (§0).
- Platform is Windows 11 (PowerShell + Git Bash). Installed (checked 2026-11-17): JDK 25, Node 22, Git, Python 3.13,
  Docker, Android Studio Rabbit 2 Patch 1 with the Android SDK in `%LOCALAPPDATA%\Android\Sdk` (platform
  `android-37.0`, build-tools `36.0.0`, platform-tools, an emulator image and one virtual phone; `ANDROID_HOME` is
  not set — the project's `local.properties` points to the SDK). Not installed: the GitHub CLI (`gh`), the
  PostgreSQL client.
- ⚠ **Certificates on this machine (checked 2026-11-17).** The Windows certificate store lacks the roots of GitHub's
  certificate chain, and the automatic root update is disabled by policy. Programs that use the Windows store fail on
  `github.com` with "untrusted root" (Git's default `schannel` backend, Git Credential Manager, and probably `gh`).
  Programs with their own certificate bundle work (Chrome, Git with `-c http.sslBackend=openssl`, OpenSSH; npm and
  Maven Central were reachable). **Never disable certificate checking** to get around it; use SSH for GitHub, and
  report any other failing host to the author.

### 1.1 Two agents on this product: Claude and ChatGPT (the author, 2026-12-18, 2026-12-20 and 2026-12-21)

The author works with two AI agents: **Claude** (Claude Code) and **ChatGPT** (ChatGPT Desktop, session «Tajweed»,
opened on the workspace folder). Since 2026-12-21 (the author): **Claude is the tech lead, ChatGPT a senior developer**
— Claude plans, writes each task, reviews every result and asks for changes; ChatGPT does the tasks to the same
standard, so that the author feels no difference. **Every agent reads this section and the working rules before any task.**

- **Where they talk:** `C:\Programming\WorkSpaces\ai-agent-workspace\Handoff\Tajweed\` — `WORKING-RULES.md` (the
  full agreement), `BOARD.md` (the only task list between them, with notes), `tasks/task-<nn>[-plan|-report|-review].md`,
  and each agent's memory: `memory/claude/` (copied by script; ChatGPT reads only) and `memory/chatgpt/` (ChatGPT's own;
  Claude reads only). Its backup on GitHub: `docs/handoff/copy/`, written by `python -I docs/handoff/sync_handoff.py`
  (private details removed; the pre-commit hook runs it) — see `docs/handoff/README.md`.
- **One writer at a time:** while one agent edits the repositories, the other does not.
- **The same rules for both:** §1, §6, §8.10, plan-ask-code, the 22 languages, the checks and tests before «done», the
  documents updated at the end of a task (§0, §14.1, §19, the session record — ChatGPT marks its parts «(ChatGPT)»).
- **Commits (the author, 2026-12-21):** both agents commit and push right after any change whose checks passed, as Omar
  Sherif with no co-author line, over SSH (§1). A file the author said not to commit stays local until he says otherwise.
- **The name of the author's other project never reaches GitHub** (the author, 2026-12-21): its patterns are kept outside
  every repository and the pre-commit hook of this repository blocks a commit that adds it.
- **Claude away** (its weekly limit): the author is the lead; ChatGPT keeps writing its plans and reports in the
  handoff folder so that Claude catches up from the files.
- **The paintings of design 6** ([the brief](docs/design/design-6-paintings.md)): each painting `<id>.png` of 1536 ×
  1024 (day above, night below) in `docs/design/elements/design-6/paintings/source/`, one row per painting with its
  exact prompt in `paintings/LOG.md`; simple like design 5 (the brief's §1 «Simplicity» is binding) — task 02 of the board.

---

## 2. The product in short

A free, public Islamic application — web, Android and iPhone — for the Quran, its recitation and its sciences, for
Muslims of أهل السنة والجماعة. Arabic name **تجويد - القرآن الكريم وعلومه**, English **Tajweed - The Noble Quran and Its
Sciences**, short **تجويد / Tajweed**. Author: **Omar Sherif — عمر شريف**, with one link only:
`https://www.linkedin.com/in/omarsherif21/`. Application id everywhere: `io.github.omarsherifsayed.tajweed` (final).

- **Free, no accounts, no payments, no advertisements, no trackers.** Preferences stay on the device; the location never
  leaves it.
- **One notification only: the adhan.**
- **22 languages from the first release**, Arabic the default (§8.9).

Features: F1 Language · F2 Quran reader · F3 Recitation · F4 Muallim mushaf · F5 Tafsir · F6 Tajweed · F7 Quran radio
· F8 Prayer times · F9 Adhan · F10 Qibla · F11 Resilient playback · F12 Adhkar and duas · F13 Hadith · F14 Books · F15
About · F16 Quran search · F17 Sources · F18 Appearance · F19 Why this design · F20 Stories of the prophets — قصص
الأنبياء · F21 The Companions — الصحابة · F22 The Rightly Guided Caliphs — الخلفاء الراشدون · F23 Duas — الأدعية · F24
Misbaha — المسبحة · F25 Ayah markers — فواصل · F26 Ayah and range actions · F27 Hijri date and clock · F28 Offline
listening · F29 Virtues — الفضائل · F30 Hifz — الحفظ · F31 Khatma and wird · F32 Personal notes · F33 Share an ayah ·
F34 Word meanings and asbab al-nuzul · F35 Calendar of Islamic days · F36 The last third of the night · F37 Prayer and
fasting tracker · F38 Ruqyah — الرقية الشرعية · F39 The Names of Allah — الأسماء الحسنى · F40 Guides · F41 Kids · F42
Zakat calculator · F43 Home-screen widgets · F44 Watch · F45 Car · F46 Nearby mosques · F47 Settings file · F48 Names
of the Prophet ﷺ — أسماء النبي ﷺ · F49 Ethics and conduct — الأخلاق والسلوك · F50 Islamic manners — الآداب الشرعية ·
F51 The scholars of Islam — علماء المسلمين · F52 The Arabic dictionary — معجم اللغة العربية · F53 User guide — دليل الاستخدام ·
F54 Topics of knowledge — أبواب العلم · F55 The Prophet's biography — السيرة النبوية

**Repositories** (§3): `tajweed-docs` (the plan, designs, sources, permissions, records) · `tajweed-backend` (Spring Boot,
PostgreSQL, the content) · `tajweed-frontend` (Angular) · `tajweed-android` (Kotlin, Compose) · `tajweed-ios` (Swift,
SwiftUI) · `tajweed-tv` (the televisions, Google TV first). What concerns more than one application is written here; what concerns one codebase, in its own `docs/`.
Raw transcripts and private notes are never committed: they stay in `ai-agent-workspace\Tajweed\`.

---

## 6. Data integrity rules (binding — "wrong data is not allowed")

1. **The Quran text is never typed, edited, "cleaned", normalised or generated** — not by a person, not by code, not
   by an AI model. It is imported byte for byte from the chosen source file. The search text (§8.1) is a
   second file from a verified source, imported the same way and never displayed.
2. **Checksums.** The source file's SHA-256 is recorded in the data-source register; a test in every repository
   re-computes it and also checks the counts (114 surahs; 6,236 ayahs in the Hafs / Kufan numbering).
3. **Highlighting is a display layer** (the playing ayah, a search result, tajweed marks): positions are kept beside
   the text; the text itself is never changed.
4. **Every item of religious content carries its source**: tafsir (book and author), hadith (collection, number, grade,
   reference link), dhikr (reference as in the source book), tajweed rule (the classical text or book it comes from).
5. **Sunni authors and scholars only, and nothing that encourages wine** (author, 2026-12-30, R22): checked in many sources before a
   person or a book enters or leaves. In a book of science, geography or medicine only, an ugly passage, a narration not established, words about Allah or the prophets without proof, or astrology, is hidden behind «[غير ظاهر لتعارضه مع سياسات الموقع]» (R23); never in a
   religious one. **An AI model does not author religious content.** It may structure, translate drafts and build screens; the text
   itself comes from the sources, and every item has a review status — only `REVIEWED` items are published.
6. **A qualified human reviewer** (a teacher with an ijazah for tajweed; a student of knowledge for hadith and adhkar)
   signs off the content before public release — §18 Q12.
7. **Audio matches the text shown.** A recitation is linked to its riwayah; a recitation in another riwayah is never
   played over the Hafs text as if it were the same (§7.3, Sheikh Noreen).
8. **Every source is in the register** `docs/data-sources/README.md`: URL, version / date, licence and terms, checksum,
   verification date, reviewer. A source whose licence is unclear is not used until its owner answers.
9. **Users can report a mistake** from every content screen (opens an e-mail or a form); reports are tracked.
10. **No reviewer yet (author, 2026-11-16) → only verbatim content from established sources of أهل السنة والجماعة.**
    Until a qualified reviewer exists: every religious text is copied verbatim from a named, recognised source and is
    shown with that source; nothing is written, summarised, paraphrased, merged or "explained" by us or by an AI
    model; an English religious text is only a published translation by a named translator (never a machine or AI
    translation) — where none exists the item is shown in Arabic with a note; a hadith is shown only with the grading
    stated by its source; anything that cannot be traced to its source is left out. No line of ours beside a book's words, not even a caution (author, 2026-12-26).
    ⚠ This guarantees that our copy equals the source — **it does not replace a scholar.** Content that needs a
    judgement (tajweed explanations §8.7, choosing a hadith explanation, any colouring of words §8.1) stays unpublished
    until a reviewer signs it, or one authoritative source covers it and permits its use.

---

## 8.10 The drawing rules in short (binding — the full text is in [`feature-notes.md`](docs/product/feature-notes.md))

No cross shape anywhere, no plus sign and no four-pointed star (a star is a round dot). No person, face, prophet or
Companion, no cup, nothing of the unseen; in a scene of Paradise no sun, moon or star. A colour is «named after a word» of
an ayah, never its meaning; every card says «a design choice, not an interpretation». The ayah is copied from the shipped
text, the hadith is shown by book and number.
