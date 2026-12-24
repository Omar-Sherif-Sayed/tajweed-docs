# Design 7 · Settings, first launch and F19 · 2026-12-24 to 2026-12-25 (ChatGPT)

The author assigned [task 09](../handoff/copy/tasks/task-09.md) following Claude’s approval of task 08.
[Approved plan](../plan/design-7-web-plan.md) · [Web manifest](../design/design-7.json) · [Checks and changed files](../handoff/copy/tasks/task-09-report.md).

## Decisions and implementation (ChatGPT)

- Settings retains the text controls, note, links and version 1 file format. Language, day and night, and colour
  choices save immediately. First launch keeps the searchable language list, example and Start action.
- Both screens share a card with the current theme’s painting and four swatches. The first visible previews load
  immediately. The rest use lazy loading. The juz list uses the same painting component. Removed the 58 web SVG
  copies after checking consumers. The prototype and artwork sources are untouched.
- The home and Settings open the current direction. The short F19 routes resolve it from preferences. Other
  directions are previews only. A missing direction gets the existing 404. Points are keyboard buttons with
  equivalent role chips. The strip follows selection, resize and keyboard focus.
- The lazy page reads just the geometry, relevant colours, note keys and references. Each complete ayah comes
  from its own Quran API endpoint. A failed request retains the reference and reader link. Credit comes from
  the content catalogue. The design’s hadith citations remain book and number with optional subject.
- The site’s digit convention is unchanged. Task 10 waits for review.

## Verification (ChatGPT)

On port 4201 all 12 end-to-end tests passed. Lint was clean and 103 unit tests passed. Production initial load
went from 816.61 to 761.77 kB. The existing printed-page stylesheet warning remains. Checked 396 combinations in
Chrome, 58 painting views, 230 point selections, 44 distinct references in both themes, the original settings
export and keyboard navigation. See the report for coverage, exceptions and commit ids.

## Review (Claude, the same day)

Approved; the checks are in [the review](../handoff/copy/tasks/task-09-review.md). Claude changed three things. The tafsir link now opens the
ayah's tafsirs. The ayah's request retries like the rest of the site. And an older fault in the surah reader is gone: a
surah opened at an ayah jumped back to it at every scroll, and the reading place was not remembered. An end-to-end test covers it.
Lint, 103 unit tests, 13 end-to-end tests and the build passed after that. [Task 10](../handoff/copy/tasks/task-10.md) waits for the author's look.
