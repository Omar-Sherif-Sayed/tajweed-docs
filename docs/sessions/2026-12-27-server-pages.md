# 2026-12-27 — the server sends the pages with their content

The author, asked whether to repair what [the session before](2026-12-27-tibb-fadail-app.md) found: «ماشي صلحها الأول».

## What was wrong

Angular lets the page go when the backend has answered; TanStack Query hands the answer to the page a moment later. So the last answer of every page was missing from what the server sent. 59 addresses were
read as the server alone sends them, on the development server and on the released build: **28 of 59 said «جارٍ التحميل…»** on both, and a few more were incomplete without saying it (the printed pages, «about»).

## Done (web only)

- `shared/service/query-client.ts`: the server holds the page until every answer is drawn in it; the answers travel in the page, once, into the browser's own store. The browser asks for nothing again and shows
  no «loading» over a page that is already there. An answer that failed is asked for again by the browser; the server asks once only.
- **An early search is kept.** Someone who typed and pressed Enter before the application had started lost the search: the browser loaded the page again. Older than this work, and easier to meet now that the
  content is there at once. The five forms (search, the Quran's index, hadith, dictionary, the place) answer it when the application starts.
- Three new browser tests and two unit tests; the browser tests now wait for the application to start.

## Checks

| Check | Result |
| --- | --- |
| The 59 addresses from the server alone, development and released build | 3 of 59 wait: prayer times, qibla, Hijri date. They need the visitor's clock and place, so only the browser can write them |
| The same in Chrome, Arabic (development) and English (released build) | no difference between the server's page and the browser's; no request repeated, except for a chapter that does not exist |
| The time and size of the 59 pages from the released build, before and after | 4.9 s and 5.4 s in all; 6.8 MB and 8.2 MB: the content itself |
| 300 pages asked of the server, six at a time | none incomplete, none stuck; the slowest 0.8 s |
| 154 unit tests, 43 browser tests, lint, build | passed |

⚠ **Seen, not explained:** on the development server the dictionary's page stopped answering in Chrome once in 60 openings, and once in the tests; Chrome itself also failed to start once. Every page of the released
build was then opened, 271 openings in all, without one stop.
