# Task 08: Design 7 on the web — the base and the home

Owner: ChatGPT   Plan first: a short one (`task-08-plan.md`, one page) only if something below does not fit the code; otherwise start

## Goal

A visitor who opens the site sees Design 7: the painting of the chosen direction, continue reading, the real prayer times
and the sections as icons side by side, under a calm header with four links. The other pages keep working as they are until task 10.
The whole plan, approved by the author on 2026-12-24: `tajweed-docs/docs/plan/design-7-web-plan.md`.

## Now / after

`/ar` **now:** a row of 13 links that scrolls sideways, the logo, a «continue» card, boxes. **After:** the home of
`tajweed-docs/docs/design/prototypes/round-7.html`. It is the reference for look, spacing and every size: serve the
workspace folder (`workspace-files` in `.claude/launch.json`, port 8766) so that the paintings show.

## Decided by the author (2026-12-24)

- No Adhkar / Qibla / Misbaha shortcuts beside the next prayer; the time left (`prayer.in`) is there instead.
- **The home shows its sections as icons side by side, not in groups** (his second word, the same day): the 26 icons of the
  prototype in its order, then «all sections», then the Lives under their heading.
- **Only «all sections» is in groups**, as the web's `/sections` page already does; the look is Design 7's:
  a heading over a thin line, quiet rows, no boxes. The order: quran, listen, prayer, dhikr, hifz, know, guides, app, lives.
  In a group what is ready comes first; what is not says so (`sections.waiting`, `sections.phones`).
- **No large title on «all sections»**: the header already names the page. The `h1` stays for screen readers only.
- «Why this design?» will be shown (its page is task 09). The language button leaves the header (Settings and first launch keep it).

## What to do, in this order — a commit after each step whose checks passed

1. **The data.** `build_round7.py` also writes `docs/design/design-7.json`: the 29 directions (names' keys, colours by day and
   night, painting ids, points, notes' keys, ayah references, hadith numbers — **no ayah text**), the home's icons in
   their order. `tools/sync-design.mjs` reads it: `directions.ts`, `_directions.scss`, icons, the texts Design 7 adds (22
   languages), and `design-7/paintings/web/*.webp` → `public/paintings/`. Ṣinwān is new; a saved direction stays valid.
2. **`sections.ts` is the one source of the groups.** Change its group order to the one above. The home keeps its own
   flat list in `home.ts` (order and icons from `design-7.json`). `f19` stays `waiting` until task 09.
3. **The painting component** (`shared/component/business/painting`): `<img>` with `srcset` 384 / 768 / 1536 and `sizes`, day or
   night from the preferences, width and height set (no jump), drawn by the server, `alt=""` (the name stands beside it),
   high priority on the home only.
4. **The layout** (`shared/layout/main-layout`): the header (logo, four links with the current one marked, Hijri date, time,
   search, day / night, settings), the bottom bar at 720 px and below, the player bar above it with nothing hidden behind.
   The date and time are drawn in the browser only, so the server's page and the browser's agree.
5. **The home** (`component/home`): continue reading (first visit: start with Al-Fatihah, as now), the painting with its
   direction's name (→ Settings), the next prayer with the time left and the sun path, the icons, the Lives.
   Times come from `prayer-calc.ts` exactly as `prayer.ts` uses it — move the shared part to one service, do not copy it.
   **No place chosen → «choose your place» linking to `/prayer`; never an example time.** The time left updates every minute.
6. **`/sections`** in the same look: no visible title or subtitle, names only, no icons, no F numbers; every group and all 51 features.
7. The tests: unit tests for the new pieces; the home test of `e2e/main-paths.e2e.ts` rewritten (its first test says «design 3»).

## Files

`tajweed-frontend`: the files above and their tests; generated files only through `sync-design.mjs`. `tajweed-docs`: the builder,
`design-7.json`, the documents at the end. **Do not touch:** the reader and the printed pages, the player's logic, the search,
`tajweed-backend`, designs 1 – 6, the 56 old landscapes (first launch and the juz list still use them until task 09).

## Rules that matter here

`WORKING-RULES.md`, AGENTS.md §1, §6 and §8.10 (no cross shape, no pointed star, no person). TSDoc on everything. No text in only one
language. **The local port is now 24201** (Windows took 4201 – 4300): never commit ` --port 24201` in `package.json`. The backend must have
been restarted once since 2026-12-24 to accept that address.

## Done means

- `npm run lint` clean; `npm test`, `npm run e2e` and `npm run build` pass; the first load inside 850 kB (warning) and never above 1 MB; component style under 4 kB.
- `/`, `/<lang>`, `/<lang>/sections` in the 22 languages at 375, 768 and 1440, day and night: no overflow, no clipped or
  missing text, no console error, no hydration warning. German, Urdu and Korean looked at by eye.
- The keyboard reaches everything, the focus is visible, touch targets are 44 px; «Mountains» keeps 7 : 1.
- The home without a place, with a place, and after Isha (next = tomorrow's Fajr) checked.
- Every other page opened once in Arabic at 375 and 1440: nothing broken by the new header and bottom bar.
- The report lists the size of the first load before and after, and what was not checked.

## Questions

None open. If the prototype and the web disagree on something a visitor would notice, write it in the plan and ask.
