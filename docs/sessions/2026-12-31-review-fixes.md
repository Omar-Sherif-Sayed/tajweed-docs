# 2026-12-31 — The small repairs of the review (Claude, «review and production»)

The author: «ابدأ الإصلاحات», for the small points of [the review](../plan/review-2026-12-31.md) (RT-21, A4 – A10).

## What changed

| Point | Now | Where |
| --- | --- | --- |
| A4 a damaged cookie | It is ignored: the visitor chooses again. Before, the whole site was closed to them | `preferences.ts` |
| A5 search engines | Every page has its title (its own name, its section, the application) and a description in the guide's words, in the 22 languages without a new text; its one address (`canonical`), which keeps the book chosen (`?list=`); `robots.txt`; `sitemap.xml` with the sections and the 114 surahs | `page-head.service.ts`, `server/search-engines.ts` |
| A6 an address that does not exist | 404. When the backend does not answer, 503, so that a search engine does not keep the empty page | `number-match.ts`, `describePage` in the eleven detail pages |
| A7 the protection of the pages | `Content-Security-Policy`: only our own scripts run, the page speaks to our backend only. A script that found its way into a text is refused | `server/security-policy.ts` |
| A8 files kept by browsers | A year only for a file whose name changes with its content; a day for the paintings, the figures and the fonts of the mushaf | `server/file-age.ts` |
| A9 the basmala | The question names page 1, so the index of the pages answers it: 0.09 ms in place of 12. **No migration** | `QfMushafWordRepository` |
| A10 the hadith search | **Nothing to repair.** The index is already built at the start; the review measured during a restart | — |

## For whoever adds a page

A detail page calls `describePage({ name, error })` in its constructor: its title, and 404 when its content does not exist. A page
of a section needs nothing: its title comes from `constants/page-sections.ts`. A new outside address that the *browser* calls must be
added to the policy in `server/security-policy.ts`, or the browser refuses it.

## Checked

- The web: lint, 200 unit tests, and the 69 tests in Chrome on the built site with its protection on, together with the explanations
  of the hadiths added the same day. In the first of the two rounds two tests failed: a new one asked for a heading that a page does
  not have (the test was corrected), and the one of the interrupted recitation, which passed twice alone and in the second round.
- The backend: `check` and the integration tests on PostgreSQL 18, 230 tests, before the newest work was merged; after it, the
  build and the tests of the mushaf's pages. In a first round run in parallel, the test that decodes a sound failed on a busy
  machine; it passed in the next round.
- By hand on the built site: 24 addresses, for their status, title, description and `canonical`; two damaged cookies; the header of
  the policy; `https` addresses behind a proxy.
- On this machine Gradle needs `JAVA_TOOL_OPTIONS=-Djdk.net.unixdomain.tmpdir=C:/Users/<user>` when it is started from the Claude
  application: Java cannot open its local connection in the short form of the temporary folder's path.

## Limits

- The protection works on the built site only, not under `ng serve`, whose tools write scripts into the page. The test of the whole
  server (`stack.yml`) now checks it, with the 404, `robots.txt` and `sitemap.xml`.
- The styles written inside the page stay allowed (`'unsafe-inline'` for styles): Angular needs them.
- The chapters of the books are not in `sitemap.xml`; a search engine reaches them by the links. Until RT-20, that is also kinder to
  the server.
