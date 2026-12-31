# 2026-12-31 — A page is drawn once for everyone (Claude, «review and production»)

The author: «نفّذ وارفع», after [the measure and its plan](../plan/page-speed-plan.md) (`RT-20`). The web only: no table, no text and no design changed.

## What changed

| Now | Where (web) |
| --- | --- |
| The server draws a page once, keeps it pressed in its memory, and gives it to every visitor. After five minutes a new one is made behind the visitor's back; **one of ten minutes is never given**. 64 MB at most | `src/server/page-store.ts` |
| A page is made from a question that holds its address, the language, the design, day or night, and nothing else of the visitor but their address, for the backend's limit. So nothing of one visitor can be in a page that others see | `src/server/page-request.ts` |
| Not kept: a 404 or a 503; a page with an answer that failed; one whose books the backend is still loading (`no-store`); one with words searched for | `page-report.ts`, `query-client.ts`, `api.ts` |
| A hundred who ask for a page together wait for one drawing. When the first of them leaves, the others still get it; when his failed, each gets his own | `page-store.ts` |
| The browser takes the answers in a kept page as new, and does not ask the backend for them again | `query-client.ts` |
| The number formats are made once | `digits.ts`, `quran-text.ts`, `mushaf-page.ts` |

## Measured

The web alone in a container held to **one processor**, the backend outside it. Both ways on the same build, one after the other.

| Visitors at once | Drawn each time | Kept ready |
| --- | --- | --- |
| 10 | 10 pages a second, half within 1.1 s | 472 a second, half within 0.02 s |
| 40 | 17 pages a second, half within 2.7 s, 95% within 9.3 s | 614 a second, half within 0.06 s, 95% within 0.13 s |

No page failed. The web took 125 MB of memory. The server itself, with the backend and the database beside the web, is measured when it exists.

## Checked

- 218 unit tests, 18 of them new, one for each rule; lint; 70 tests in Chrome on the built site.
- By hand on the built site: 13 pages, the kept one the same as one drawn anew, and the same for two visitors; night, the first launch in two languages,
  404, a search, a browser without gzip, a first visitor who leaves.
- `stack.yml` now asks the whole server for a kept page and for a search that is not.

## For whoever changes the web

A page drawn on the server must be the same for all visitors. What is a visitor's own, or the time of day, is drawn in the browser
(`afterNextRender`), as it already was. `Age` in the answer says how old the page is, and `?now` after an address draws it anew.

## Limits

- The first time a page is opened, it is drawn as before.
- A correction of a text reaches everyone within ten minutes; `docker compose restart web` makes it at once.

## Left

- Step 3 of the plan: three lists of the backend take 0.15 – 0.25 s (the books of hadith, the topics, the books of duas). It waits until the
  other session, which works there, stands still.
