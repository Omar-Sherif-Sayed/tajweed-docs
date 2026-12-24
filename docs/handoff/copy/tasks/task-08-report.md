# Task 08 · Design 7 on the web · 2026-12-24 (ChatGPT)

Ready for Claude’s review. The base, shared layout, home and directory are on main. Task 09 has not started.
The running backend still needs a restart before the normal 24201 origin can be verified. See the checks below.

## Files and decisions (ChatGPT)

Paths under `tajweed-docs` and the handoff folder

- `docs/design/prototypes/tools/build_round7.py` and `docs/design/design-7.json` (dfbf0c4). The new
  `--data-only` option writes the manifest without rebuilding the prototype. It contains the 29 named palettes,
  image ids, day and night points, roles, note keys, ayah references, hadith sources and numbers, interface labels,
  six new icons and the two ordered home lists. No ayah text, demo times or reader data.
- `AGENTS.md` §0, `docs/plan/task-status.md` §14.1, `docs/history/change-log.md` §19, `docs/design/README.md`
  and `docs/sessions/2026-12-24-design-7-web.md` record the implementation and next review. Updated `BOARD.md`
  and `tasks/task-08-report.md` and their copies in `docs/handoff/copy/`. Ran both sync scripts before commit.

Paths under `tajweed-frontend`

1. 7b5262b · `tools/sync-design.mjs`, `tools/extra-texts.json`, all 22 `src/i18n/<code>.json` files,
   `src/styles/_directions.scss`, `src/app/shared/constants/{directions,home-icons}.ts` and
   `src/app/shared/component/general/icon/icons.ts`. Repeated the sync and verified existing translations.
   Five reader labels were missing from the generator inputs. Recovered their original translations from the
   committed JSON so sync preserves them. Added the place prompt in 22 languages.
   `public/paintings/<id>-{day,night}-{384,768,1536}.webp` contains 174 byte-matched local files.
   `public/landscapes/sinwan-{day,night}.svg` fills the two missing legacy paths from the existing artwork.
2. 03239d7 · `src/app/shared/constants/sections.ts` owns the nine ready-first groups and feature states.
   `src/app/component/home/home.ts` connects the separate ordered home labels to those routes. F19 stays waiting.
3. 8524229 · `src/app/shared/component/business/painting/painting.ts` uses a 3 to 1 slot, empty alt, responsive
   sources and the saved theme on the server. Only the home requests high priority. The compiler caught escaped
   line breaks in the generated home module. Fixed the generator and regenerated it.
4. ab0cef4 · `src/app/shared/layout/main-layout.{ts,html,scss}`, `src/app/shared/service/minute-clock.service.ts`
   and the positioning class only in `src/app/shared/component/business/player-bar/player-bar.html`. A single
   navigation moves at 720 px. Measured heights reserve space for the player and keyboard focus. Language choice
   remains in Settings and first launch. No playback logic changed.
5. e66bd19 · `src/app/component/home/{home,prayer-strip}.{ts,html,scss}`, `src/app/component/prayer/prayer.{ts,html}`
   and `src/app/shared/service/prayer/prayer-schedule.service.ts`. Shared timetable with local calendar rollover,
   one minute clock and no example data. The previous prayer screen used today’s Fajr time after Isha even though
   the countdown used tomorrow’s. Both views now show the next prayer’s own time. The path shows today’s six times.
6. ad93dc7 · `src/app/component/sections/sections.{ts,html,scss}` gives each group a heading and rule. The page
   heading is available to screen readers, with waiting and phone labels on the corresponding rows.
7. e33bf81 · `e2e/main-paths.e2e.ts`, `src/i18n/i18n.spec.ts`, `src/app/shared/constants/sections.spec.ts`,
   `src/app/shared/component/business/painting/painting.spec.ts`, `src/app/shared/service/prayer/prayer-schedule.service.spec.ts`,
   `AGENTS.md` and `README.md`. Browser review also led to refinements in the above layout and home styles,
   generator, German JSON and generated icons. Soft hyphens allow German compounds to wrap. The settings dots
   now follow the current colour at night.

## Checks (ChatGPT)

- `npm run lint` clean. `npm test -- --watch=false` passed 102 tests in 25 files. `npm run build` passed.
  Initial raw load **808.25 → 816.61 kB** (increase 8.36 kB), estimated transfer **192.38 → 194.61 kB**.
  Below the 850 kB warning and 1 MB limit. No new component exceeded the 4 kB style budget.
- The existing backend returned HTTP 403 for the 24201 origin. The default `npm run e2e` had three passes
  and six failures there. Traces confirmed blocked API reads. The running backend and web were not restarted.
  Started a separate instance of the same frontend on the available, accepted 4201 origin. With
  `E2E_BASE_URL=http://localhost:4201`, all nine passed twice against the actual backend, including the printed
  pages, juz, search, reciters and reconnect test. Stopped that instance afterwards.
- On 4201, Chrome checked first launch, home and directory in all 22 languages, both themes, 375, 768 and 1440 px.
  All 396 cases passed the layout and text checks. No console errors or hydration warnings. Visually inspected
  German, Urdu and Korean. The initial German clipping was fixed and the full matrix repeated. Compared the
  prototype served on 8766 and the web at 1440 px. Both had a 1216 × 84 header and 695 × 232 painting.
  The opening is 4 px taller to provide 44 px caption links.
- Opened 32 other route patterns in Arabic at 375 and 1440, including dynamic examples, and checked the expected
  404 at each size. No horizontal overflow or obstruction at the bottom. These were smoke checks.
- Tabbed through 45 controls on the Arabic home and 57 on the directory at 375 and 1440. Focus visible,
  targets at least 44 px and no covered controls. Verified the player above mobile navigation. Checked saved page
  42, an ayah bookmark, first visit, no place, a chosen place, after Isha, and a minute change in unit tests.
  Mountains’ lowest checked contrast was 9.71 to 1 by day and 10.49 to 1 at night.

## Found, not done (ChatGPT)

- A restart of the running backend and a fresh check on 24201 remain outside this task. No changes to the
  backend, the local package port, reader, search, playback logic, original 56 SVGs or designs 1 through 6.
- The pre-existing `mushaf.scss` budget warning remains at 5.62 kB. Five first-launch cases logged the
  Angular NG0913 performance warning for a lazy legacy SVG. Revisit the first visible thumbnails in task 09.
- The author’s uncommitted design 4 and 5 files and document lines remain local. No physical-device,
  screen-reader or non-Chromium browser run. Visual approval remains with the author and Claude.
