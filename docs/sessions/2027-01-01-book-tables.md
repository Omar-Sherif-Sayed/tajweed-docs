# 2027-01-01 — The books' tables renamed, and the last squash of Flyway (Claude, «review and production»)

The author: «نفّذ القايمة», for [the exact list](../plan/book-tables-plan.md) (A1, A2 of [the review](../plan/review-2026-12-31.md), `RT-21`), done while the session «features» stood still.

## What changed

| Before | Now |
| --- | --- |
| The tables `dua_book`, `dua_chapter`, `dua_item`, `dua_footnote`, `dua_quran_passage`, `dua_name` | `book`, `book_chapter`, `book_item`, `book_footnote`, `book_quran_passage`, `book_name_of_allah` |
| `life_book.dua_book_id`, `life_chapter.dua_chapter_id`, `topic_station_chapter.dua_chapter_id` | `book_id`, `book_chapter_id`, `book_chapter_id` |
| 34 versioned migrations | 19, in order from 1.0.0 to 1.12.0 |
| `/v1/duas/books`, `/v1/duas/search`, `NOT_FOUND_DUA_CHAPTER` | `/v1/books`, `/v1/books/search`, `NOT_FOUND_BOOK_CHAPTER` |
| The backend's module `dua`; the web's `DuaService` | `book`; `BookService` |

The visitors' addresses, the texts and the design did not change.

## How it was proved

- **A copy first**, made at the author's word: 571 MB, 79 tables of 79, its SHA-256 compared; he put it on his Google Drive, where its size was read back.
- **On a database apart**, restored from that copy: the rows of every table were counted and their contents hashed before and after. 78 of 79 are equal; the 79th is Flyway's own
  history, written anew on purpose.
- **The structure**: a new database made by the new migrations, and the renamed one, are the same in all 1,954 lines of their description.
- **The API**: 175 questions (every book, subject and part of the Lives; 30 lives; the searches; the errors) asked of the old backend and the new one: the same answers.
- **The tests**: the backend's 235, lint and 220 of the web, and the 70 in Chrome on the built site with the new backend. One of the backend's failed at first: it holds the list of the
  migrations' numbers, and was brought to the new one.
- **Then the author's own database**, with the backend stopped, in one transaction: the same comparison before and after, 78 tables equal and Flyway's history new, and its structure the same
  as that of a new database. The new backend found its schema up to date, and the pages of the duas, the ruqyah, the Names, the adhkar, the library, the subjects and the scholars open.

## Found on the way

- The search of the books failed at first under the new names: its query is made from that of «حصن المسلم» by replacing the beginning of the tables' names, which no search for a
  full name finds. The comparison of the answers caught it, before any test was run on his database. The backend's `AGENTS.md` names this place and two like it.

## For an older copy

The copies of 2026-12-27, 12-28, 12-30 and 2027-01-01 hold the old names. After one is put back, and before the backend starts:
`docs/database/upgrades/2027-01-01-books.sql` of the backend, as its first lines say. It refuses a database that does not stand at 1.25.0, so an older one is first brought there by the code of its time.
