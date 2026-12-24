# Task 08 — review (Claude, 2026-12-24)

**Verdict: approved.** Clean work that follows the brief: the shared layout, the home, the directory, one timetable for two pages.
Three small corrections made by me, listed below; nothing to send back.

## What I checked myself

| Check | Result |
| --- | --- |
| The whole diff, frontend and docs | Nothing outside the brief; `package.json` and designs 4 and 5 not committed |
| The 22 language files against the version before the task | 54 new texts, the same in every language. No existing text changed, except soft hyphens in two German words |
| The 174 paintings against their source | Identical |
| `design-7.json` | 29 directions, 27 tiles, 4 Lives; no Quran text |
| Lint · unit tests · build | Clean · 102 passed · 816.61 kB first load |
| End-to-end tests on 4201 with the real backend | 9 of 9, again after my corrections |
| Home and directory, 22 languages at 375, 768 and 1440 | 132 views, no overflow, no clipped text, no missing text |
| 28 other addresses in Arabic at 375 and 1440 | 56 views, no overflow, nothing hidden behind the bottom bar |
| The player on a phone | It sits exactly above the four links; the page ends above it |

## Corrected by me

1. **Two times for the same Fajr.** After Isha the panel said 6:21 (tomorrow) and the marked stop below it 6:20 (today); the prayer
   page did the same in its list. `PrayerSchedule.stops()` now gives both pages the six times, the next prayer with its own moment.
   Covered by the unit test and the end-to-end test.
2. **«ص / م» on the wrong side in Arabic.** `dir="ltr"` on the times of the home put it before the number for an Arabic reader,
   unlike the header and the prayer page. The direction now comes from the text itself.
3. **The port.** The author runs the web on 4201 again. The backend's default listed 4200 and 24201 only, so its next
   restart would have blocked his site. It now accepts 4200, 4201 and 24201. The end-to-end default is 4201.

## Next

`task-09.md`. NG0913 (the first launch's SVGs) ends there, when the paintings replace them.
