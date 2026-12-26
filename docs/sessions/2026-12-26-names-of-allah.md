# 2026-12-26 — the Names of Allah (F39)

The author said yes to the two tables' changes and to the four official PDFs, and asked for the backend to be started again after the laptop's restart.

## Done

- **The PDFs of the Sheikh's official site** read and compared with our texts: [the plan, §3](../plan/names-of-allah-plan.md). Nothing had to be corrected in the Names or in the ruqyah.
- **Backend 1.15.0 and 1.15.1:** `dua_name`, the kind `NAMES`, the import with its checks, and the 99 Names in `GET /v1/duas/books`.
- **Web:** `/names` (the 99 Names in the book's order, a search by a word or the number, then the rest of the book) and `/names/{chapter}`; each paragraph's ayahs open in the reader. The home page, «كل الأقسام», Sources and the
  guide name it, in the 22 languages.
- **Found by the import's own check:** the numbers under «الجبار» begin at 2. The official PDF prints them so, with «المعنى الأول» unnumbered: the text stayed, and the check now knows such a list.

- **Asked during the work:** a full copy of the database every day to his private Google Drive ([decisions](../plan/decisions.md), R16). Looked into, not set up: it needs a program, his yes and his sign-in.

## Checks

| Check | Result |
| --- | --- |
| Backend | all the checks and the 66 integration tests; two of them count the sources and were brought from 24 to 25 |
| The author's database | backed up before the change; its 564 items are the file's, letter by letter |
| Web | types, lint, 142 unit tests, the production build, the four browser tests of the sections touched; looked at on a desktop and a phone, in Arabic, Urdu and English, by day and by night |

## What it does not prove

The comparison is of letters and digits, not of every vowel; and it shows that the copy is the Sheikh's book, not that a scholar has read it for this application (`AGENTS.md` §6.6).
