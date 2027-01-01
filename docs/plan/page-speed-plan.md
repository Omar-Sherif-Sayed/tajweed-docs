# The pages when many visitors come at once (`RT-20`) — measured, and a plan

2026-12-31, Claude, «review and production». The author: «تمام أبدأ قياس سرعة الصفحات». What follows was tried
in a copy apart. **Steps 1, 2 and 4 are done** the same day, with his yes ([record](../sessions/2026-12-31-ready-pages.md)); step 3 on 2027-01-01 ([record](../sessions/2027-01-01-three-lists.md)). Step 5 the same day ([record](../sessions/2027-01-01-lighter-pages.md)).

## What was measured

On this computer, the built site, one process, the real texts; the computer was busy with other work, so the numbers move by about a third.

| Question | Answer |
| --- | --- |
| The processor's time for one page | 75 – 120 ms on average; al-Baqarah up to 180, the prayer times 28 |
| Where it goes | About half draws the components and is spread over all of them: no single slow part. **12% makes the same number format again for every number of an ayah.** 5% chooses the styles of the page |
| Is a page the same for every visitor? | Yes: 16 pages asked for by two visitors with another address, browser and language had the same content, and no address of a visitor in them. A page changes with its address, the design, and day or night; `/` also with the language of the browser |
| The backend, once warm | Surahs, reciters: 10 – 20 ms. **The books of hadith 0.23 s, the topics 0.18 s, the books of duas 0.15 s** |

## The trial: a ready copy of each page

The server keeps a page it has made, pressed, in its memory, and gives it to the next visitor.

| Visitors at once | Today | With ready copies |
| --- | --- | --- |
| 10 | 8 pages a second, half within 1.3 s | 466 pages a second, half within 0.02 s |
| 40 | 20 pages a second, half within 2.4 s | 451 pages a second, half within 0.07 s |
| 200 | not tried | 370 pages a second, half within 0.44 s |
| 20, each opening a page nobody opened before | 12 pages a second | 17, about the same: the first time is still made |

No page failed. **These are not the numbers of the server**: there two processors serve the web, the backend and the database together, and
gave about 3 pages a second before. It is measured again there, or within the same limits.

## The plan

| # | Step | Where |
| --- | --- | --- |
| 1 | The number formats are made once and used again | web: `quran-text.ts`, `digits.ts` |
| 2 | The ready copies, with the rules below | web: `src/server/page-store.ts` (new), `server.ts` |
| 3 | The three slow lists of the backend: find why, then repair | backend: hadith, topics, duas; after agreeing with the other session, which works there |
| 4 | Tests of each rule; the same measure within the server's limits, before and after | web, `stack.yml` |
| 5 | Added 2027-01-01: a page asks for the books of its own section only (`GET /v1/books?kind=DUA`), not for the index of all 46. The page of the duas weighs 918 KB, about 750 KB of it the other sections' books | backend: one optional question; web: six pages |

No table, no text and no design changes.

## The rules of the ready copies

1. **Ten minutes at most.** After five the visitor gets the copy at once and a new one is made behind it; after ten it is never given. So a
   correction of a text reaches everyone within ten minutes, or at once when the web is restarted.
2. **Nothing of a visitor is kept**: a page with words searched for (`?q=`), or any other question in its address, is always made anew, except `?list=`, which
   chooses a book.
3. **Only a whole page**: one with an answer that failed, a 404 or a 503 is not kept. The page says so to the server itself.
4. **One page is made once**: a hundred visitors who ask for it together wait for the same one.
5. **64 MB at most** (a page takes 10 – 75 KB); the one not asked for the longest leaves first.
6. The browser takes the answers inside the page as new when it arrives. Without this, a copy older than a minute would make every
   browser ask the backend again.

## Not proposed now

- **Several processes of the web.** It would help pages asked for the first time, but the server's two processors also serve the backend and the
  database. To be decided after step 4.
- **A store in front of the server** (a CDN): not needed for this, and one more thing to keep alive.
