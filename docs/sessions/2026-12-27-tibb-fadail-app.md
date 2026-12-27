# 2026-12-27 — «الطب النبوي» and Ibn Kathir's «فضائل القرآن» in the application

The author, on the two books and the change of one table: «تمام موافق علي الكتابين».

## Done

- **Backend 1.20.0** (backed up before: `tajweed-2026-12-27-032324.dump`, 523 MB). One change of the tables, as approved: `dua_book.kind` also allows `VIRTUES`. Both books are read at the start from the
  private folder, never from the repository.
- `GET /v1/duas/search?kind=…&q=…&book=…` searches the texts of the books of one kind, in one of them or in all; the adhkar's search stays as it was. `GET /v1/hadiths/search` takes several categories.
- **Web, the ruqyah**: al-Qahtani's book, «الطب النبوي» with its chapters under its parts, or both; a search in the titles, then in the texts (before: in al-Qahtani's titles only).
- **Web, the virtues**: HadeethEnc, Ibn Kathir's book (31 chapters, each on its page), «حصن المسلم», one or all, with one search in those shown. Ibn Kathir's book is whole, in his words. The line «only
  authentic hadiths» moved under HadeethEnc's title, since it is true of that part only.
- The guide of both sections (F29, F38) and the search's label, in the 22 languages.

## Checks

| Check | Result |
| --- | --- |
| Every text the API gives against the two files: titles, pages, texts, passages | no difference: 195 chapters, 484 texts, 115 passages; 31 chapters, 238 texts, 103 passages |
| Backend: 138 unit tests, 74 integration tests | passed |
| Web: 152 unit tests, 40 browser tests, lint, build | passed |
| Seen | the virtues and the ruqyah in Arabic, wide and on a phone's width, a search, a chapter; the virtues in English on a phone's width |

## Found on the way

- **Repaired:** a book with a Quran passage in a chapter's own text could not be replaced by a corrected file (its passages were not deleted first). A new test found it.
- **Repaired:** what was typed in the search of the adhkar before the page had finished loading was sometimes lost (1 time in 6 in the browser test); 10 times in a row now without a failure.
- ✔ **Repaired afterwards ([the next session](2026-12-27-server-pages.md)); older than this work:** many pages came from the server with «جارٍ التحميل…» in place of their content (the ruqyah, the duas, the Names, the radio, the sources, a chapter of the adhkar); the browser
  then draws it at once from the data that came with the page. Visitors see a short wait; a search engine may not see the text. Seen on the development server only; the released build was not tried.

## What it does not prove

That the texts equal the print: see [the session of the texts](2026-12-27-tibb-fadail-texts.md). A student of knowledge still has to read both before the public release (§6.6).
