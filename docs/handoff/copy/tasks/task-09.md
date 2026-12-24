# Task 09: Design 7 on the web — Settings, «Why this design?» and the first launch

Owner: ChatGPT   Plan first: a short one (`task-09-plan.md`, one page) only if something below does not fit the code; otherwise start

## Goal

The author opens Settings and «Why this design?» on the web and sees the two pages of Design 7, **with everything the web already has
and the design lacks**. His words (2026-12-24): both pages change to look like Design 7; Settings also keeps the texts (the tashkeel switch and
the words under it) and the settings file; «Why this design?» is reached from Settings as in the design; everything of both sides ends up here.
The approved plan: `tajweed-docs/docs/plan/design-7-web-plan.md`, task 09. Settings moves here from task 10.

## Reference

`round-7.html#settings` and `#why/zar` (`workspace-files` in `.claude/launch.json`, port 8766). In the builder: `viewSettings`,
`viewWhy`, `pointsOf`, and the CSS from «F19» to «search, settings». Look, spacing and sizes come from there.

## 1. Settings (`/<lang>/settings`)

One column in the open look of the design: headings and space, **no bordered boxes around the sections**. In this order:

| Section | Content | From |
| --- | --- | --- |
| Title | The large `h1` «الإعدادات» | design |
| Language | The 22 languages as chips in their own names, each with its `lang`, `dir` and font; the current one filled. A click opens the same page in that language, as today. It replaces the button and its dialog on this page only | design |
| Appearance | «Day» and «Night» chips with their icons, then the chip «Why this design?» to `/<lang>/why/<current direction>`. They replace the switch | design |
| Colours | The heading, «29 directions, each with its day and night» (`d6_dirs_sub`), then 29 cards: painting, name, four swatches (`bg`, `primary`, `dot`, `card`) **of the current day or night** | design |
| Texts | The tashkeel switch and the note under it, word for word | **ours — keep** |
| Links | Prayer method · Hijri adjustment · Privacy | **ours — keep** |
| Settings file | The note, save to a file, load from a file, the «bad file» message | **ours — keep** |

The behaviour of the last three does not change: a file saved before this task still loads after it.

## 2. «Why this design?» (`/<lang>/why/<direction>`)

- Everything of `viewWhy`: the title and its line, the strip of 29 chips, the name and role with the colour and its code, the reason, the
  disclaimer, the painting with its points, the role chips, «touch a point», the ayahs, the hadiths, the logo and its note.
- **The ayah comes from the backend** (`/v1/surahs/{n}/ayahs/{m}`), as received, in the reader's Quran font. Never in the code, the manifest or a
  test. While it loads or if it fails, show the reference and the usual message, never another text. Under it the surah's name and number, and
  «its tafsir in the app», which opens the reader at that ayah.
- The hadith by book and number, with its subject where the design has one. No hadith text.
- Points by day and by night from `design-7.json`. They are real buttons: name, pressed state, focus ring, Enter and Space; the
  target is at least 24 px on a phone, and the role chips below do the same job at 44 px.
- Looking at another direction does not change the visitor's colours; Settings does that.
- `/<lang>/why` opens the visitor's own direction. An unknown direction gives the 404 page.
- The strip of chips: the current one scrolled into view, and a thin scrollbar in the theme's colours (the author's screenshot shows a white track).
- F19 in `sections.ts` becomes ready with this path; the home's caption and `/sections/f19` lead here. Update the tests that expect «waiting».
- The points and references load with this page only, not with the first load.

## 3. First launch and the reader's list

- The first launch: the 29 paintings instead of the SVGs, and the «Day» and «Night» chips. The searchable language list, the example of
  Al-Fatihah and «Start» stay.
- `mushaf-juz-list` shows the painting of the direction.
- Then remove `public/landscapes/` and its part of `sync-design.mjs`, after a search shows that nothing uses it. NG0913 must be gone.

## Shared pieces

One card component for a direction (Settings and first launch) and one style of chip. `tj-painting` gets a plain variant (rounded, no
fading edges, lazy) with `sizes` for the card, so a phone downloads the 384 px files only. `sync-design.mjs` writes four swatches for
day and four for night; add `d6_dirs_sub` to the texts the builder exports.

## Must not be touched

The Quran text, the printed pages' lines, the player, the search, the backend, the content, `round-7.html`'s look, designs 4 and 5 (uncommitted), the
author's local ` --port 4201` in `package.json` (never commit any `--port`). AGENTS.md §6 and §8.10 apply in full.

## Decided

- Digits stay as the web writes them now. The author is being asked whether Arabic should use «١٢٣» as in the design; do not change it here.
- Notes in the 22 languages are final; new texts only if one is truly missing, in all 22.

## Done means — a commit after each part whose checks passed

- Lint, unit tests, build (first load stays under 1 MB; report before and after), all end-to-end tests on 4201, plus new ones: Settings changes
  language, day / night and direction and keeps them after a reload; the tashkeel switch and the file still work; `/ar/why/zar` shows 48:29 from the
  backend, a point changes the role, the tafsir link opens the ayah.
- Settings, why and first launch in the 22 languages at 375, 768 and 1440, day and night: no overflow, no clipped text, no console error.
- `/why` for all 29 directions, day and night: every point sits on its thing in the painting; every reference loads.
- «Mountains» keeps 7 : 1. Everything works with the keyboard.
- The documents of `WORKING-RULES.md`, and `task-09-report.md` with what you did not check.

## Questions for the author

None before coding.
