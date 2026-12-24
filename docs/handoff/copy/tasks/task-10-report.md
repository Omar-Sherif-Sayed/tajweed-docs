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
