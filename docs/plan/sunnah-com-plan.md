# Sunnah.com: the hadith collections in the backend (proposal, 2026-12-07)

Status: **✔ approved by the author and built (2026-12-07)** — «ضيف كل الكتب اللي تقدر تضيفها دلوقتي - الانجليزي منهم عادي
جيبة ولو لغات تانية مش مشكلة … موافق علي الجداول طالما أنت شايف ان ده ال best practice». Built in `tajweed-backend`
(migration 1.6.0, `SunnahComSync`, `/v1/hadith-collections`) and `tajweed-frontend` (`/hadith/collections`). The
answers and the changes from this proposal are in §7. ⏸ The first sync waits for `SUNNAH_API_KEY` in the backend's
environment (the author).

Why: sunnah.com gave the API key on 2026-12-07 ([`../permissions/answers/19-sunnah-com-2026-12-07.md`](../permissions/answers/19-sunnah-com-2026-12-07.md)).
Its terms require our own copy, refreshed at least monthly, at no more than 5 requests a second and 5,000 a day. This
covers the full collections of F13 (`AGENTS.md` §8.8: al-Nawawi's Forty, then al-Bukhari and Muslim, then the Sunan).
HadeethEnc stays as it is (selected hadiths with explanations). Dorar's rulings still wait for its key.

## 1. What the API gives (`spec.v1.yml`, read 2026-12-07)

| Call | Gives |
| --- | --- |
| `GET /collections` | `name`, `hasBooks`, `hasChapters`, `totalHadith`, `totalAvailableHadith`, `collection[]` (`lang`, `title`, `shortIntro`) |
| `GET /collections/{name}/books` | `bookNumber`, `book[]` (`lang`, `name`), `hadithStartNumber`, `hadithEndNumber`, `numberOfHadith` |
| `GET /collections/{name}/books/{n}/chapters` | `bookNumber`, `chapterId`, `chapter[]` (`lang`, `chapterNumber`, `chapterTitle`, `intro`, `ending`) |
| `GET /collections/{name}/books/{n}/hadiths` | `collection`, `bookNumber`, `chapterId`, `hadithNumber`, `hadith[]` (`lang`, `chapterNumber`, `chapterTitle`, `urn`, `body`, `grades[]` (`graded_by`, `grade`)) |

Every list has pages of at most 100 items (`limit`, `page`, `next`). The key goes in the `X-API-Key` header. One hadith
carries all its languages (Arabic and English) in one item.

## 2. The sync (like HadeethEnc's)

- `SunnahComSync` in the `hadith` module, using a Spring HTTP interface client (`@HttpExchange`). The key is read from
  `SUNNAH_API_KEY` only. With no key, the sync is off and says so in the log.
- **The collections to fetch** come from a reviewed list, `content/reviewed/sunnah-collections.csv` (name, order,
  reason). It is not every collection the API has (§6, question 1).
- **The rate:** a limiter of 4 requests a second and 4,500 a day. The day's count is kept in `content_sync`. When the
  limit is reached, the sync stops and goes on the next day from where it stopped, book by book.
- **Refresh:** every 25 days, below their "at least monthly". A text that changed is updated, and its `sha256` shows
  it. A hadith that disappeared from the API is deleted.
- **The first fill:** the six books and the Forty come to about 34,000 hadiths, or 340 pages of 100, plus the books and
  chapters. That is about 600 calls, done in one night. The SQL dump is not needed.
- Database only, never in GitHub (the same rule as HadeethEnc).

## 3. Tables (migration `V1_6_0__sunnah_com.sql`) — for approval

Every table has `pk_id`, `created_at` and `updated_at`, and every constraint is named, as in the other modules. The
texts are kept exactly as received.

| Table | Columns | Keys |
| --- | --- | --- |
| `sunnah_collection` | `pk_id` serial, `name` varchar(40) (e.g. `bukhari`), `has_books` boolean, `has_chapters` boolean, `total_hadith` integer, `total_available_hadith` integer, `fetched_at` timestamptz | unique (`name`) |
| `sunnah_collection_text` | `pk_id`, `collection_id` → `sunnah_collection`, `language` varchar(5), `title` text, `short_intro` text | unique (`collection_id`, `language`) |
| `sunnah_book` | `pk_id`, `collection_id` → `sunnah_collection`, `book_number` varchar(20) (a string in the API), `position` integer (the API's order), `hadith_start_number` integer, `hadith_end_number` integer, `number_of_hadith` integer, `fetched_at` | unique (`collection_id`, `book_number`) |
| `sunnah_book_text` | `pk_id`, `book_id` → `sunnah_book`, `language`, `name` text | unique (`book_id`, `language`) |
| `sunnah_chapter` | `pk_id`, `book_id` → `sunnah_book`, `chapter_key` varchar(20) (the API's `chapterId`, e.g. `1.00`) | unique (`book_id`, `chapter_key`) |
| `sunnah_chapter_text` | `pk_id`, `chapter_id` → `sunnah_chapter`, `language`, `chapter_number` varchar(20), `chapter_title` text, `intro` text, `ending` text | unique (`chapter_id`, `language`) |
| `sunnah_hadith` | `pk_id`, `collection_id` → `sunnah_collection`, `book_id` → `sunnah_book`, `chapter_id` → `sunnah_chapter` (null when the collection has no chapters), `hadith_number` varchar(20) (e.g. `1`, `24a`), `position` integer, `fetched_at` | unique (`collection_id`, `hadith_number`) |
| `sunnah_hadith_text` | `pk_id`, `hadith_id` → `sunnah_hadith`, `language`, `urn` integer, `body` text, `sha256` varchar(64) | unique (`hadith_id`, `language`), unique (`urn`) |
| `sunnah_hadith_grade` | `pk_id`, `hadith_text_id` → `sunnah_hadith_text`, `position` smallint, `graded_by` text, `grade` text | unique (`hadith_text_id`, `position`) |

Deleting a collection, book, chapter or hadith deletes the rows under it (`ON DELETE CASCADE`). Indexes go on
`sunnah_hadith (book_id)` and `sunnah_hadith (chapter_id)`.

## 4. Endpoints (read-only, `BaseResponse`, ETag)

| Path | Gives |
| --- | --- |
| `GET /v1/hadith-collections` | the collections we have, each with its title and number of hadiths |
| `GET /v1/hadith-collections/{name}/books` | its books |
| `GET /v1/hadith-collections/{name}/books/{book}/hadiths?page=` | the hadiths of a book, with their chapters, grades and the link `https://sunnah.com/{name}:{number}` |
| `GET /v1/hadith-collections/{name}/hadiths/{number}` | one hadith |

Every answer carries the credit «sunnah.com» and the link to the hadith's page.

## 5. Web

The hadith section (`/hadith`) gets a second tab, «كتب الحديث» (the collections), beside HadeethEnc's encyclopedia:
collection → book → hadiths. Each hadith shows its Arabic text, every grade with who gave it, its number and the link
to sunnah.com. Search inside the collections comes later.

## 6. Questions for the author

1. **Which collections?** Proposed for now: al-Nawawi's Forty, al-Bukhari, Muslim, Abu Dawud, al-Tirmidhi, al-Nasa'i and
   Ibn Majah (the first ask of `AGENTS.md` §8.8), then Malik's Muwatta, Riyad al-Salihin and al-Adab al-Mufrad. Is that
   right, or all the collections the API has?
2. **English:** stored, but shown only after each collection's translator is recorded from sunnah.com's pages (§6.10).
   Is that right?
3. **The tables of §3:** approved as they are?

## 7. The author's answers and what was built (2026-12-07)

1. ✔ **Every collection the API has** — the sync reads `/collections` and takes all of them.
2. ✔ **English and every other language the API gives are shown**, credited to sunnah.com — the author: sunnah.com is the
   official, trusted source, and its name is shown with each text. This replaces the rule proposed in §6.2 and in
   `docs/permissions/answers/19-sunnah-com-2026-12-07.md`. An Arabic interface shows the Arabic text; any other
   interface shows every language received.
3. ✔ **The tables approved**, with four changes found while building: a `position` column on collections, books,
   chapters and hadiths (their order kept); a hadith unique in its **book**, not its collection (Malik's Muwatta numbers
   every book from 1); `urn` indexed but not unique and `graded_by` nullable (as the API gives them); `content_sync`
   gains the status `PAUSED` (the day's limit reached). Every column: `tajweed-backend/docs/database/README.md`.
4. The sync: 4 requests a second, at most 4,500 a UTC day (the count kept in `content_sync`), it pauses and goes on the
   next hour of the next day from the first book not fetched; a book refreshed after 25 days (their rule: monthly); a
   404 for a collection without books read as empty; nothing deleted unless the new list holds 90 % of the stored one.
   Every hadith links to `https://sunnah.com/urn/{urn}` (checked in the browser: it opens the hadith's page).
