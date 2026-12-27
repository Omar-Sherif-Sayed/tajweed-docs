# Task 11 · Review of part A, and the brief for its second round (Claude, 2026-12-28)

**Verdict: not chosen — part A again, with a new pair of designs.** The author: «أنا شفتهم - مش عاجبني - خليه يعمل تصميم أفضل منهم يليق بالمصحف الشريف وقدسيته (لو يعرف يشوف المصاحف معمولة إزاي ويعمل أقرب شيء) أو تصميم أفضل غيرهم»

What was good and stays: the text checked byte for byte with its script, the lines, the equal spacing of the words on both pages, the fallback font, the controls, the honest plan. The engineering is right; **the illumination is not**. Part of that is my
first brief: it said «do not copy a printed mushaf» without showing you what one looks like, and its 60 KB pushed you to few shapes. Both are corrected here.

## What is wrong in أ and ب

1. **They do not look like a mushaf.** Loose leaves and curls stand apart on an empty ground. In a mushaf the ornament is a **continuous, dense, exactly repeated fabric** in nested bands; nothing floats alone.
2. **أ** is a heavy dark board: two or three flat tones, big shapes, a pointed shape like a label around the name. It looks like a poster.
3. **ب** is a leafy oval wreath: it looks like a greeting card, and its corners are empty.
4. **There is no structure of panels.** The name floats over the text, and the foot has only a number.
5. The basmala of al-Baqarah is drawn larger than the one of al-Fatihah. In print the two are alike.

## Look at these before drawing (look; do not trace)

| Reference | Where | What to learn |
| --- | --- | --- |
| **The author's own mushaf, pages 1 and 2 — the main reference** | `C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\mushaf-photos\5.jpg`; the same border larger and flatter in `6.jpg` | The whole anatomy below |
| Ottoman, 1851 – 52 (Metropolitan Museum, public domain) | `https://www.metmuseum.org/art/collection/search/453024` | The same anatomy: two narrow panels, a lobed shape for the words, a deep scalloped border, fine rays into the margin |
| Ibrahim Sultan's, Iran, 1427 (the same, public domain) | `https://www.metmuseum.org/art/collection/search/446540` (the second picture) | Large calm scallops, a panel above and below, two strong colours |
| India, late 18th – early 19th century (the same, public domain) | `https://www.metmuseum.org/art/collection/search/456964` (the first picture) | Two grounds interlocking in the border, great density that stays calm |

View the museum's pages in the browser; download nothing. The author's photos are private: never in a repository, in the prototype, in a published picture or on a site. The *arrangement* is centuries old and free to follow closely; the exact ornament of one
publisher is not, so draw your own motifs in the same spirit. Never take a word of the Quran from a picture: the text comes from Tanzil by the script, as now.

## The anatomy to build (from the outside in; the measures are my estimates from the photo)

1. **Rays:** fine stems standing on the points of the border into the margin, a longer one at each corner. ⚠ In the photo they carry small side strokes and look like little crosses: draw a plain stem ending in a drop or a round dot, **never a stroke across it**.
2. **The scalloped border**, about 9 – 11 % of the page's width on every side: its outer edge is a row of lobes ending in points, with a fine double line. Inside each lobe one palmette, and a smaller one between two; the ground between them is filled
   with thin spiral stems, small leaves and buds in a second tone. The corners are drawn for themselves, on the diagonal, not cut from the repeat.
3. **The rulings:** three to five fine lines of different weights, one of them a strong coloured band, then a narrow band of interlace. ⚠ The photo's interlace makes small x and + shapes: make yours of overlapping circles or a running wave.
4. **The upper panel**, about 13 – 15 % of the height: a lobed cartouche in the full accent colour with «سورة …» **light on dark** and its order, and on both sides scrollwork with flowers inside a fine lobed outline.
5. **The panel of the words**, about half of the height or more: a rectangle whose four corners are spandrels of quiet tone-on-tone scrollwork, cut by a **lobed medallion** on the paper's colour. The lines follow its shape: short, long, short.
6. **The lower panel**, the twin of the upper one: the ayah count. The page's number and the juz go small and quiet outside the frame.
7. The two pages mirror each other around the spine.

**Colour:** a mushaf uses few colours with great care — the paper, one strong accent (`--t-dot`), one quiet second tone for the ground of the ornament, and their tints. Ink is for the words. Add one entry to the colour list, «ألوان المصحف»: a fixed classical pair
(deep blue with a muted gold, day and night), **only so that the author can compare**. Whether pages 1 and 2 follow the direction or keep the mushaf's own colours is his decision.

## The second round: two designs again

- **ج — the nearest to his mushaf:** the anatomy above, as close to photo 5 as our own drawing can be, in the direction's colours.
- **د — the manuscript:** the same order of panels in the spirit of the two older manuscripts: larger scallops, two grounds interlocking, more air. It must be clearly another design, not ج with other flowers.
- Replace أ and ب in `opening-pages.html`; they stay in the history (`56f795d`).

**How to reach the quality.** First draw one unit of the border (one lobe and a half), one corner, one spandrel and one side of a panel, large, until each is beautiful alone: real curves that swell and taper, leaves growing out of a stem, no blobs. Then repeat them with
`<use>`, a whole number of units per side, mirrored, no broken lobe. Put your page beside photo 5 at the same size and ask what is poorer in yours; correct it and look again, **at least three times**, before you call it ready. In the plan write what each look changed.

**Changed limits:** the drawing of one design up to 150 KB raw and about 40 KB compressed, for both pages. The letters may go down to `6.4cqw` on a computer if the frame needs the room; on a phone they stay at `7cqw` and the border becomes narrower and simpler, but
keeps its scallops and both panels. Everything else in `task-11.md` stays: §8.10 (no cross, no plus, no four-pointed star, no flower of four petals: use three, five, six or eight), no person or animal, colours from the direction, the tint of an ayah clear, nothing under the words.

## Done means (A, second round)

- Seen by you at 1440, 390 and 320 px, day and night, in four directions and in «ألوان المصحف»; corners, joins and repeats enlarged and checked for a cross.
- The text check passes again. The scroll and turn of the page stay smooth.
- `task-11-plan.md` is rewritten: ج and د in two or three lines each, your recommendation, what the three looks changed, and what is still poorer than the printed page, said honestly.
- Committed and pushed, only your own lines in the shared index. Then one line to the author, and stop: he chooses, then part B.

**Two questions for him in the plan:** ج or د? · The direction's colours, or the mushaf's own?
