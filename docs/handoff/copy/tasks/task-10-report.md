# Task 10 · Design 7 on the web

## 10A · Ready for review · 2026-12-25 (ChatGPT)

Frontend `4a1bc3d` on main. Open the paths below on the running web after the language, for example
`/ar/quran`, `/de/recitation` or `/ur/hifz`. Press Enter on an ayah at `/ar/quran/1` to open its sheet.
The author and Claude review this group before 10B. No work on 10B or 10C.

### Before and after by page (ChatGPT)

The checks below inventory the controls and content retained from the earlier templates. Runtime coverage is
listed separately. Each path is relative to the language.

- [x] **Quran index** · `quran` · The card grid now uses numbered rows, names with room to wrap, metadata and
  the page at the other end. Kept both surah and juz choices, meaning, Arabic name, revelation type, counts,
  starting reference, page links, jump form with limits, loading and error messages.
- [x] **Surah** · `quran/1` · A centred reading column between rules replaces the outer card. Kept the surah
  details, by-page link, sizes, listen, basmala, page and juz marks, ayah actions, marker and playback colours,
  translation switch, providers, absent translations, footnotes, attribution, previous and next, licence and report link.
- [x] **Ayah sheet** · Open from a surah or printed page. The sheet and individual tafsirs keep their frames.
  The headings divide the actions. Kept close, marker choices and removal, tint and storage notes, range, repeat,
  whole-surah notice, play, copy, share, note editor, tafsirs with ranges, text toolbar, tashkeel, sources and report link.
- [x] **Search** · `search` · The round field and rows follow the prototype. The full hint moves above a
  narrow input. Kept submit, the three hints, URL query, direct reference, surah matches, totals, matched words,
  tashkeel notice, grouping and counts, next page, empty and failure messages, credits and result links.
- [x] **Recitation** · `recitation` · One control panel followed by a searchable grid of reciters. Kept
  current reciter, style and riwayah, surah selector, all modes, ranges and repeats, play, streaming and
  listening-only notices, partial and per-ayah labels, choice and no-match state. Choices use the shared chip.
- [x] **Radio** · `radio` · Station rows replace cards. Kept search, note, station names, riwayah,
  start/stop, current station and live label, loading, error and credits.
- [x] **Memorisation** · `hifz` · The controls wrap above the reading area. Review has a ruled heading and rows.
  Kept progress, surah, endpoints, repeat, listen, hide, reveal, save, credit and licence, reminders disclaimer,
  review schedule, due state, completion, reviewed and remove actions.
- [x] **Khatma** · `khatma` · The day choices wrap without a surrounding card. Kept the device and notification
  note, preset days, start, active portion panel, page link, mark read, progress, completion and restart.
- [x] **Notes** · `notes` · Spaced rows replace individual cards. Kept the device note, empty state, surah and
  ayah reference, fragment link, multiline text and remove button.

### Files (ChatGPT)

All frontend paths below are relative to `tajweed-frontend`.

- `src/app/shared/layout/main-layout.scss` now has one width selector for a routed `.design-page`.
  `src/styles.scss` loads `src/styles/_design-page.scss` and supports two-line chips. The partial defines
  the title, section heading, row, number, name, metadata, adaptive grid, controls, focus and narrow search hint.
- Under `src/app/component/`, the following eight pairs of `.ts` and `.html` files add the static host class
  and apply those pieces to existing content. They are `quran/quran-index`, `quran/reader`, `search/search`,
  `recitation/recitation`, `radio/radio`, `hifz/hifz`, `khatma/khatma` and `notes/notes`.
  `quran/ayah-actions.html` styles the shared dialog. The reader keeps its scroll listener.
- In the same directory, `home/home.{ts,scss}` and `sections/sections.{ts,scss}` retain their narrower content
  under the same layout rule. `settings/settings.{ts,html,scss}` and `why/why.{ts,html,scss}` use the same
  width and title as 10A. Their section headings keep their earlier spacing.
- `e2e/main-paths.e2e.ts` adds a phone-width keyboard test from an ayah to a long note, its link and removal.
  `AGENTS.md` describes how to use the pieces. `README.md` lists the screens.
- In `tajweed-docs`, updated `AGENTS.md` §0, `docs/plan/task-status.md` §14.1, `docs/history/change-log.md` §19,
  `README.md`, `docs/README.md` and `docs/sessions/2026-12-25-design-7-10a.md`.
  The handoff sync copies `BOARD.md` and this report to `docs/handoff/copy/`.

### Checks (ChatGPT)

- Compared the nine templates to the starting commit `74eae8a`. The interpolations, conditions, loops, event,
  route and data bindings agree after accounting for the two repeated hint labels and the presentation-only
  `framed` option. No new translation keys, religious text, changes to digits, services, player or printed page files.
- Chrome on port 4201, Mountains, all 22 languages, day and night, 375, 768 and 1440 CSS pixels.
  The nine views give 1,188 combinations. The check opened the sheet with Enter, closed with Escape, waited for fonts,
  measured document and element bounds and clipping, checked the selected radio and monitored page and console errors.
  The first checks caught Urdu descenders, a short-lived duplicate hint and the selected choice losing
  its fill. Two resource errors appeared on Arabic recitation during a parallel run. Repeated all 264 search
  and recitation combinations after the fixes, checking HTTP failures too. Final results across the 1,188
  combinations had no detected overflow, clipped controls or page and console errors. The two errors did not recur.
  Reviewed screenshots including Arabic, German, French, Korean, Portuguese and Urdu.
- Additional keyboard checks in German at 375 covered the juz list, arrow keys for choices, starting and advancing
  a khatma, showing translations, adding and removing a note, hide/reveal and saving a range, recitation range
  mode and tabbing into a radio station. Isolated browser storage only.
- Mountains palette contrast using relative luminance of ink, text, muted, dot and primary against the page,
  surface and soft backgrounds had minima of 8.52 to 1 by day and 8.69 to 1 at night. On-primary against primary
  was 21 to 1. These are token checks, excluding decorative borders, disabled controls and personal marker colours.
- Lint passed, 103 unit tests in 25 files passed, and all 14 Playwright tests passed on port 4201.
- Production build passed. Initial load went from 761.77 to 765.01 kB (estimated transfer 186.16 to 186.79 kB).
  Shared CSS grew from 80.19 to 83.69 kB for the reusable layout, wrapping and keyboard states. Main JavaScript
  fell from 681.58 to 681.32 kB. Keeping one stylesheet avoids repeating the same rules in each page.

### Found, not done (ChatGPT)

- The earlier `mushaf.scss` warning remains at 5.62 kB against 4 kB. The printed layout and its budget were left alone.
- The matrix covers loaded views, a direct reference search, the initial sheet and fresh study states. It does
  not exercise every tafsir, translation, marker, saved state, stream or failure branch in every language.
  No real-device, screen-reader or cross-browser pass. External streams were not individually verified.
- The author's local port and the uncommitted Design 4 and 5 work remain outside the commits.
  Waiting for review. The next group needs a separate go-ahead.

## 10B · Ready for review · 2026-12-25 (ChatGPT)

Frontend `f30bc43` on main, starting from `4c68d78`. Group 10A and the author’s Arabic digit choice are
preserved. The routes below follow the language in the URL. Review 10B before starting 10C.

### Page inventory and files (ChatGPT)

Each item names both files under `tajweed-frontend/src/app/component/`. The TypeScript change on each
route is the static `design-page` host class. All six reuse the width, headings, rows and controls from 10A.

- [x] **Prayer** · `prayer/prayer.{ts,html}` · The next prayer and last third sit beside the six timed rows
  on wide screens and stack on phones. Kept the calculation note, location, next time and countdown, emphasis
  on the next stop, last-third start and limits, method, Asr school, fallback notice, source and loading state.
- [x] **Place form** · `src/app/shared/component/business/place-form/place-form.ts` · One responsive form
  above a rule on prayer, Qibla and mosques. Kept browser location, manual fields with labels, direction,
  step and limits, submit action, local storage and no-location status.
- [x] **Qibla** · `qibla/qibla.{ts,html}` · Centred the bearing and compass without the surrounding panel.
  Kept the calculation notice, place, compass geometry, north mark, rotation, accessible label, degrees,
  web guidance and loading state.
- [x] **Hijri calendar** · `hijri/hijri.{ts,html}` · The current date and time sit above a ruled month
  heading. Today alone has a filled background and is marked as the current date. Kept all seven weekday
  columns, leading blanks, both dates in every occupied cell, signed adjustment, note and loading state.
- [x] **Blessed days** · `islamic-days/islamic-days.{ts,html}` · Ruled headings replace the cards. Kept
  both notes, relative dates, today’s emphasis, dates, original language, category counts and links with
  their query parameters, and the source credit.
- [x] **Tracker** · `tracker/tracker.{ts,html}` · One seven-day table. On a phone each day heads two rows
  of three labelled choices. On a wider screen the column headings carry those labels. Kept the local-device
  and reminder notices, today’s emphasis, five prayers and fast, checked states, accessible names and actions.
- [x] **Nearby mosques** · `mosques/mosques.{ts,html}` · Names wrap in rows and the map link is a chip.
  Kept privacy, place, loading, unavailable, additional results and empty states, fallback name, distance,
  compass direction, map links, mapping note, attribution and ODbL link.

### Verification (ChatGPT)

- Lint passed, 108 unit tests in 26 files passed and all 16 Playwright tests passed on port 4201.
- Production build passed. First load was 765.41 kB before 10B and 767.11 kB afterwards. The 761.77 kB
  target predates the shared 10A stylesheet and the Arabic digit change. The 10B increase is from the
  responsive Tailwind rules for the table, grid and form. CSS grew from 83.69 to 85.38 kB and main
  JavaScript stayed at 681.72 kB. Estimated total transfer grew from 187.02 to 187.42 kB.
- In installed Chrome on 4201, all 792 combinations passed the layout checks. Six populated routes in
  22 languages at 375, 768 and 1440 CSS pixels in Mountains day and night. Checked bounds, clipped controls,
  focus targets, active choices, key element counts and page and console errors. Inspected screenshots in
  Arabic, German and Urdu, including the prayer timetable, tracker, calendar, compass and long mosque names.
- Keyboard checks in Arabic covered entering decimal coordinates with Arabic digits, location, selecting
  a method, closing the Asr list, adjusting the calendar in both directions, following a hadith category
  and tabbing to the mosque credit. An initial assertion read the calendar before the update. The repeat
  confirmed both the selected value and keyboard focus moved and returned. Also checked all three empty
  place forms and the empty mosque list.
- Mountains text contrast from palette luminance, checking ink, text, muted, primary and dot against
  the page, surface and soft backgrounds, was at least 8.52 to 1 by day and 8.69 to 1 at night.
  On-primary against primary was 21 to 1. These figures cover text colours, excluding decorative rules.
- Compared bindings with the starting templates. Conditions, loops, data, links and actions match after
  allowing for the extra mobile label and presentation attributes. No new wording or translation keys.
  No change to timing, Qibla or calendar logic, the backend, source content, numerals, the printed mushaf or audio.

### Tests and documentation files (ChatGPT)

- Frontend `e2e/main-paths.e2e.ts` checks the 42 choices and the phone width, toggles with Space, reloads at
  desktop width and clears the persisted choice with Enter. Updated frontend `AGENTS.md` and `README.md`.
- In `tajweed-docs`, updated `AGENTS.md` §0, `docs/plan/task-status.md` §14.1, `docs/history/change-log.md`
  §19, `README.md`, `docs/README.md` and `docs/sessions/2026-12-25-design-7-10b.md`.
  Synced the handoff board and this appended report to `docs/handoff/copy/`.

### Found, not done (ChatGPT)

- Browser tests used an isolated test location. The mosque endpoint was intercepted in the browser with
  synthetic long, missing and empty results. No live map fetch or verification of external listings,
  device positioning, network failures or every method and calendar date. No physical phone, screen-reader
  or cross-browser pass.
- The existing `mushaf.scss` warning remains at 5.62 kB against 4 kB. The local port and Design 4 and 5
  files stay outside the commits. Group 10C awaits review.
