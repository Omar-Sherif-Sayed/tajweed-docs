# The books' tables named after what they hold, and one last squash of Flyway (A1, A2 of [the review](review-2026-12-31.md))

2027-01-01, Claude, «review and production». **✔ Done the same day, with his yes ([record](../sessions/2027-01-01-book-tables.md)).** It was done once, before the first deployment and
before the phones use the API, while the other session stands still. No text, no row, no design and no page's address changed.

## 1. The tables (backend, PostgreSQL)

| Now | Then | Rows on 2027-01-01 |
| --- | --- | --- |
| `dua_book` | `book` | 46 |
| `dua_chapter` | `book_chapter` | 5,559 |
| `dua_item` | `book_item` | 56,507 |
| `dua_footnote` | `book_footnote` | 890 |
| `dua_quran_passage` | `book_quran_passage` | 8,967 |
| `dua_name` (the Names of Allah in a book) | `book_name_of_allah` | 298 |

## 2. The columns

| Table | Now | Then |
| --- | --- | --- |
| `life_book` | `dua_book_id` | `book_id` |
| `life_chapter` | `dua_chapter_id` | `book_chapter_id` |
| `topic_station_chapter` | `dua_chapter_id` | `book_chapter_id` |

Every other column keeps its name and its type. No table and no column is added or removed. What is named after these tables follows them: 42 keys and rules, 42 «not
null», 6 indexes, 5 sequences. None of the new names is taken.

## 3. The files of Flyway: 34 become 19

| Then | Made of |
| --- | --- |
| `V1_0_0` quran, and its three imports | as they are |
| `V1_1_0` reciter | 1.1, 1.9 |
| `V1_2_0` radio | 1.2 |
| `V1_3_0` hadith | 1.3 |
| `V1_4_0` tafsir and translation | 1.4, 1.8 |
| `V1_5_0` mosque | 1.5 |
| `V1_6_0` sunnah.com | 1.6, 1.16 |
| `V1_7_0` adhkar, and its import | as they are |
| `V1_8_0` dictionary | 1.10 – 1.13 |
| `V1_9_0` books, and its two imports (the duas and the ruqyah; the Names) | 1.14, 1.15, 1.17, 1.18, 1.20, 1.22 |
| `V1_10_0` hadith books and commentaries | 1.19, 1.25 |
| `V1_11_0` topics | 1.21, 1.24 |
| `V1_12_0` lives | 1.23 |

The two corrections (1.14.2, 1.14.3) leave: a new database already gets the corrected files. After the first deployment a file of Flyway is never edited.

## 4. The API and the code

| Now | Then |
| --- | --- |
| `/v1/duas/books` | `/v1/books` |
| `/v1/duas/books/{book}/chapters/{number}` | `/v1/books/{book}/chapters/{number}` |
| `/v1/duas/search` | `/v1/books/search` |

The backend's `business/dua` becomes `business/book`; the web's service follows. **The visitors' addresses stay**: `/ar/duas` is still the page of the duas.

## 5. How, and how it is proved

1. A copy of the database first: ✔ made on 2027-01-01 at the author's word (571 MB, 79 tables of 79, its SHA-256 compared).
2. The work is done and tested on a database apart, restored from that copy, not on his.
3. A new database built by the new files is compared with the renamed one, object by object: tables, columns, types, rules, indexes, sequences.
4. Every table's rows are counted and their contents hashed, before and after: both must be equal for all 79.
5. All the tests of the backend, the web and Chrome; the answers of the API compared, before and after.
6. Only then his database is renamed, in one transaction (all or nothing), and its Flyway history written again. The backend stops for that moment.
