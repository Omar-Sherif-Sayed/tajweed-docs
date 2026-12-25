# 2026-12-25 · The Arabic dictionary, F52 (Claude)

The author approved [the plan](../plan/dictionary-plan.md): its three tables, the eight books, the download, the tashkeel. Built the same day.

- **Compared first:** the eight whole books beside one or two of OpenITI's copies ([§1.1](../plan/dictionary-plan.md)).
- **Backend 1.10.0:** the tables, the import (25 files, each SHA-256 and each count checked), the search and four addresses under `/v1/dictionaries`.
  No text of a book is in GitHub.
- **Web:** `/dictionary` — one search box, the books with their counts, browsing by letter and root; an entry with the same root in the other books as
  tabs, the text's size, copy with its source, sharing, printing, the entry before and after. Twenty new texts in the 22 languages; a tile and an icon.
- **Made faster on the way:** the counts by book were read eight times over; a common word went from about 0.9 to 0.5 s, a usual one to 20 – 90 ms.
- **Found by the end-to-end tests:** three texts of the seek bar and the index, and the Arabic digits of six others, had been written straight into the
  generated `src/i18n`, so generating them again removed them. They are in `tools/extra-texts.json` now, and nothing older differs.

| Check | Result |
| --- | --- |
| The stored texts beside the files | 42,572 of 42,572 the same |
| Backend | 111 unit tests; 55 integration tests, one corrected (it counts the migrations) and passed again; style and Javadoc clean |
| Web | lint clean, 127 unit tests, build 782.58 kB first load |
| End-to-end | 23 tests, all passed; two are new. The seek bar's test failed at first, for the lost texts above |
| 22 languages on a phone | the search and an entry, 44 views; browsing, 44 views: no finding after a one-pixel overflow was fixed |

Tried on a private database and a private copy of both applications, removed afterwards.

**On the author's computer the same evening:** he restarted his backend with the switch on; the eight books were in after 1 minute 51 seconds, every count
right, and the three end-to-end tests passed on his own site. He first saw «the books are not loaded»: the page was opened during the import, and the
answer was allowed to stay in the browser for an hour. Now nothing is kept until every book is there, and the web asks for the books again after a minute.
The switch is off again in `application.properties`; the books stay.

**After his look, the same night («ابدأ بالإصلاح»):** «غفار» showed «أزر» first and «غفر» fourth; «رحمن» had its root at place 158. Among the entries
that have the word in their text, those of the root it may come from are first now: the three roots found in the most entries. No table changed.
Measured on 164 words and the roots expected for them, 80 of them added after its first draft: the expected root first in 139 (31 before), on the
first page in 153 (84 before); the other 11 words are in no entry of their root. One moved down, from 7 to 8. Middle time 35 ms, longest 339 ms. The
editions' years are in Arabic digits, and the credit reads in order. 125 unit and 56 integration tests, 127 unit and 24 end-to-end tests of the web: passed.

**His new rule that night:** the agent runs and restarts his backend, by `tools/run-backend.ps1` of the backend; tried twice, the waves went on by themselves.

**Not checked:** the texts beside the printed books, a real phone, a screen reader, the texts by native readers.
