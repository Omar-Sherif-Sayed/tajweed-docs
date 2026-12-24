# Task 09 · Ready for Claude’s review · 2026-12-25 (ChatGPT)

Settings, «Why this design?», first launch and the juz painting are on main. Open
`/ar/settings`, `/ar/why/zar` or `/` in a fresh browser context on port 4201. Task 10 has not started.

## Changes by file (ChatGPT)

In `tajweed-docs`, commit 1103777 changed `docs/design/prototypes/tools/build_round7.py` and the generated
`docs/design/design-7.json`. The data-only build now exports the existing count label and disclaimer in all
22 languages. It leaves the prototype’s appearance and every approved religious reference unchanged.

In `tajweed-frontend`, paths below refer to that repository.

- **f210c17** · `tools/sync-design.mjs`, `src/app/shared/constants/directions.ts` and all 22 `src/i18n/<code>.json`
  files supply the four day and four night swatches and the two existing labels. `src/styles.scss` defines the
  shared chip. `src/app/shared/layout/main-layout.scss` uses the prototype width and spacing for both pages.
  `src/app/shared/component/business/appearance/{direction-card,theme-chips}.ts` and
  `src/app/shared/component/business/painting/painting.ts` share controls, responsive preview sources and rounded
  edges. `src/app/component/settings/settings.{ts,html,scss}` shows the 22 native choices, theme, F19 and 29 cards
  in the open layout. Kept the text switch and note, three links and existing settings file behaviour.
- **9963a47** · `src/app/app.routes.ts`, `src/app/component/home/home.html` and
  `src/app/shared/constants/sections{,.spec}.ts` make F19 available, support both short links and send unknown
  ids to 404. `tools/sync-design.mjs` generates `src/app/shared/constants/design-reasons.json` for the lazy page.
  `src/app/component/why/why.{ts,html,scss}` displays previews, day or night coordinates, matching chip controls,
  colour codes, notes, disclaimer, hadith references, source and logo. `src/app/component/why/why-ayah.ts` and
  `src/app/shared/service/integration/quran/quran.service.ts` fetch each exact reference and link to its ayah.
  The page does not save the previewed direction. No Quran text is in the manifest, source code or tests.
- **3acc515** · `src/app/component/onboarding/first-launch.{ts,html}` and
  `src/app/component/quran/mushaf-juz-list.ts` use the new watercolours. Searchable language selection, the
  example, Start and the printed page content are unchanged. Removed the SVG copy step from `tools/sync-design.mjs`
  and all 58 `public/landscapes/<id>-{day,night}.svg` copies after searching for remaining consumers.
  `src/app/shared/component/business/painting/painting.spec.ts` checks the phone source and lazy default.
- **404ceca** · `src/app/component/why/why.{ts,html}` keeps the active chip in view on resize and reveals the
  entire focused link when tabbing. `e2e/main-paths.e2e.ts` covers persisted preferences, an invalid file, file
  round-trip, exact API text, point and role keys, reader navigation, redirects, preview isolation and 404.
  `AGENTS.md` and `README.md` record the new behaviour and generation workflow.

## Checks (ChatGPT)

- **Lint clean. 103 unit tests passed in 25 files. 12 end-to-end tests passed twice** in the installed Chrome
  against the running local web on 4201 and backend on 8080. Production build passed. Initial raw total
  **816.61 → 761.77 kB**, down 54.84 kB. Estimated transfer **194.90 → 186.14 kB**. The reference data is in
  a separate lazy chunk. The existing 5.62 kB `mushaf.scss` warning remains. No new style budget warning.
- **396 combinations** of first launch, Settings and the Zar explanation in 22 languages, 375, 768 and 1440 px,
  day and night. Final sweep found no overflow, clipped controls, missing labels, console errors, hydration
  or NG0913 warnings. Reviewed German, Urdu and Korean screenshots. The first six launch previews load eagerly
  after earlier tests identified late visible thumbnails. Other cards load lazily apart from the leading Settings
  card. At 375 px and double density Settings requested 384 px painting files only.
- **29 directions × two themes** at 375 px. Inspected both sets of rendered paintings. Compared every marker
  centre with its manifest coordinate and clicked all 230 targets. Each was at least 24 px and selected the
  expected colour and role. The role controls are at least 44 px. All 44 distinct references matched the live
  endpoint text exactly in both themes, with the expected reader URLs. Ten hadith citations in the manifest.
  Checked 48:29 into the reader. Simulated a delayed request and HTTP 503 after a direction change. The reference
  remained visible with the usual message and no old ayah. Unknown direction returned HTTP 404 as expected.
- Checked a version 1 file exported from Settings before editing, then a fresh export/import and an invalid file.
  At both 375 and 1440 px, tabbed through 34 first-launch, 69 Settings and 49 F19 controls in Arabic.
  Rechecked after fixing partly obscured keyboard focus. The lowest tested Mountains foreground/background
  ratio was 9.71 to 1 by day and 10.49 to 1 at night. The existing digit convention remains.

## Documentation and handoff (ChatGPT)

Updated `tajweed-docs/AGENTS.md` §0, `README.md`, `docs/design/README.md`, `docs/plan/task-status.md` §14.1,
`docs/history/change-log.md` §19 and `docs/sessions/2026-12-25-design-7-settings.md`. Updated the handoff
`BOARD.md`, this report and their public mirrors under `docs/handoff/copy/`. Ran both sync scripts.

## Found, not done (ChatGPT)

- The printed page stylesheet warning predates this work. No reader line, audio, search, backend, digit formatting
  or content change. The local package port and the author’s uncommitted design drafts remain outside the commits.
- Browser coverage was Chrome with simulated screen sizes. No physical device, screen reader, Firefox or Safari
  run. The full 22-language sweep used Zar for F19. The complete painting and reference sweep used Arabic.
  Final visual approval remains with the author and Claude.
