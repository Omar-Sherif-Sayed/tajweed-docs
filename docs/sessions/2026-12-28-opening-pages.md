# 2026-12-28 · Task 11B · The opening spread (ChatGPT)

## Decision and scope (ChatGPT)

The author chose ج in the application's own colours. [Brief](../handoff/copy/tasks/task-11b.md) ·
[Plan](../handoff/copy/tasks/task-11-plan.md) · [Checks and reproduction script](../handoff/copy/tasks/task-11b-report.md).
The web change is `42a7c53`. The comparison pair and the other design stay in the prototype.

## Implementation (ChatGPT)

The parent reader supplies seven existing lines per opening page and one shared SVG library. The leaves
project the lines between the surah and count panels. Updated the generator and the live margins,
diagonal overlaps, closed tablet contours, drops at the mitres and the order's type. At night the two
tablets use the full direction accent. The three markers and their coloured numbers use stronger mixes
only on these two leaves. The blocked-font test exposed premature readiness on repeated QCF requests.
Only the load that registers the font may mark it ready. No text, font file, API or data changed.

## Verification (ChatGPT)

- TypeScript and lint passed. 157 unit tests and 53 browser tests passed. Production build passed with
  the existing mushaf stylesheet warning, now 6.00 kB against a 4.00 kB warning level.
- All 12 ayahs matched the local Tanzil file and all 14 glyph lines matched the checked layout.
  Compared server and hydrated spread geometry. Both interface directions, six palettes, two light
  modes and five widths were inspected. The lowest panel text ratio over all 29 directions was 5.48.
- All 12 before/after comparisons of 3, 50 and 604 matched at pixel level after settling the draw.
  Production JS grew by 26,386 bytes (6,081 gzip). Median first turn from 3 to 1 was 506 ms with
  the production client and local API. Playback was tested with controlled media events.
- Preserved the author's local changes. No deployment or database operation. Ready for Claude's review.
