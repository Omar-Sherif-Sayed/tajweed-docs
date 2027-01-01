# 2027-01-01 — One name for one thing, the radio comes back, the SQL in one place (Claude, «review and production»)

The author asked, in one message: why a file is called `dua-items` when it is of the books, and that a subject carry the same name in the database, the backend and the web; that the radio and the Quran go on by themselves when the
network returns («المفروض أذاعة أو قرأن لو النت قطع وجه تاني يشتغلوا لوحديهم من غير أي تدخل من ال end user»); and the repairs left of [the review](../plan/review-2026-12-31.md): the long `AGENTS.md`, the
old numbers, the SQL and the circles (`RT-22`, B1, B2, C1 – C3). No table, no address, no text and no design changed.

## 1. One name for one thing

The tables and the addresses were right since [the same morning](2027-01-01-book-tables.md). Inside the code what serves **every** book was still named after the first one that needed it.

| Before | Now |
| --- | --- |
| Web: the folder `component/duas` with `dua-items`, `dua-chapter`, `book-found` … | `component/books` (`book-items`, `book-chapter` …), `component/names` for the Names of Allah; `component/duas` keeps the page of the duas and the ruqyah |
| Web: `tj-adhkar-text`, which draws any book and the hadiths | `tj-book-text` |
| The answer of `/v1/books/search`: `DtoAdhkarSearch`; a text of any book: `DtoAdhkarText`, `DtoAdhkarQuran` … | `DtoBookSearch`, `DtoBookText`, `DtoQuranPassage` …, in backend and web |
| Backend: the tools of every text inside the module `adhkar` | the module `text` |
| Backend module `study`, web `StudyContentService`: the meanings of words; while the web's `StudyService` is memorising and notes | the module `meaning`, `MeaningService` |
| Web: the radio asked through `ReciterService` | `RadioService` |
| Two different answers named `DtoWordMeaning`: the contract for the clients showed one of them for both, **which was wrong for the hadith** | `DtoHadithWordMeaning` beside it |

Left as they are, on purpose: `hisn_*` and `osm_*`, named after their source; «commentary» (a scholar's book) beside «explanation» (what is shown under a hadith, HadeethEnc's too); `V1_9_1__ImportDuas`, a migration already applied.

**No circles.** `hadith`, `adhkar` and `book` used each other. What they share is in `text` now; the client of the Quran Foundation moved from `tafsir` to `source`, because the mushaf and the translations ask it too; two jobs no
longer use classes of the migrations. Three new rules of `ArchitectureTest` keep it so.

## 2. The radio and the recitation come back by themselves (F11)

The player tried again only when the browser reported an **error**. A browser reports none when a live stream falls silent, and calls one that is cut «ended». Tried in Chrome on the site as it was, with a stream of our own
whose network was cut in eight ways:

| | Before | Now |
| --- | --- | --- |
| The radio: silence · closed · broken · offline · offline and closed | came back in 1 of 5 | 5 of 5, in 1.6 to 7.4 s |
| A surah: silence · broken · offline | 2 of 3 | 3 of 3, in 5.3 to 8.2 s, from the second it stopped at |

A failure is now also a stream that ends, a surah file that ends before its last ayah, and 10 s without sound or data (`StallWatch`); when the network returns and nothing has come for a moment, it asks at once. What the visitor or the
device paused (a call, the earphones) is never started again. Two faults were found on the way: a surah paused after a failure could not be resumed, and the timings that could not be fetched were not asked for again. The client guide (§5)
says it for the phones. ⚠ An iPhone may stop a page whose sound has stopped while its screen is off: not tried here.

## 3. The SQL has one place

What is read from the database stands in `repository/` of each module: 19 classes of 11 modules were divided. An import or a sync keeps its writing beside its checks, like a migration. A rule of `ArchitectureTest` refuses SQL anywhere
else.

## 4. The guides

`tajweed-backend/AGENTS.md` went from 58 KB to 27, `tajweed-frontend/AGENTS.md` from 55 to 22: they hold the rules, and every session reads them. What they held besides was moved word for word, line by line compared:
`docs/history.md` and `docs/setup/settings.md` of the backend, `docs/features.md` and `docs/history.md` of the web. «Five repositories» is six, «F1 – F51» is 55, and twelve documents came into the index.

## 5. The design session

[Its guide](../design/design-session.md): what it reads, what it never changes, the review of every page (`RT-23`), how sure is sure, the tools, ChatGPT.

## How it was proved

- **The same answers:** 2,800 questions to the backend of before and of now, on the author's own data, in Arabic, English and Urdu: 0 differ. The speed is the same.
- **The tests:** the backend's 239 (four new rules among them); lint and 236 of the web (nine are new); the 70 in Chrome on the built site with the new backend.
- The interface's texts in the 22 languages are the same, compared one by one.
