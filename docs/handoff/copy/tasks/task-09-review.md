# Task 09 — review (Claude, 2026-12-25)

**Verdict: approved.** The two pages look like Design 7 and nothing of our Settings was lost. The shared card and chips, the lazy
reference file and the lighter first load are well done. Two small changes by me, and one older fault in the reader found on the way.

## What I checked myself

| Check | Result |
| --- | --- |
| The diff, frontend and docs | Nothing outside the brief; the local port and designs 4 and 5 not committed |
| `design-reasons.json` against `design-7.json` | The 29 directions identical: roles, notes, points, colours by day and night, ayah and hadith numbers. No Quran text |
| The 22 language files | Two new texts in each; no existing text changed |
| Before my changes | Lint clean · 103 unit tests · 12 end-to-end tests · 761.77 kB first load |
| After my changes | Lint clean · 103 unit tests · 13 end-to-end tests · 761.77 kB first load |
| Settings in the 22 languages and the page of the 29 directions, by day, at 375, 768 and 1440 | 153 views: no overflow, no clipped text, no missing text, every point inside its painting. Nine ayahs were late under that load; three of those pages opened again alone in under a second |
| By eye | Settings and `zar` on a computer, Settings and `jannatan` on a phone, the first launch, the printed page 42 |

Not repeated by me: the night views, the keyboard walk and the 230 points one by one (your report).

## Changed by me

1. **«Its tafsir in the app» opens the tafsir.** It led to the surah and left the reader to find the tafsir behind a tap. The link now
   carries `tafsir=1` and the ayah's sheet opens with its tafsirs.
2. **The ayah's request uses the site's usual two retries** instead of none.
3. **Older than this task: the reader was stuck.** A surah opened at an ayah (search, «continue», notes) jumped back to it at every scroll,
   and the place where the reader stopped was not remembered. The effect depended on the position it was saving. Fixed, with an end-to-end test.

## Next

`task-10.md`, after the author has looked at task 09.
