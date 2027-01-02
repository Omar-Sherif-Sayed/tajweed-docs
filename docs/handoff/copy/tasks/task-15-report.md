# Task 15 — A number for the ayah and two frames for the reading pages (ChatGPT)

**Ready for the author and Claude to compare.** Open `Tajweed/mushaf-design/mushaf-design.html` under the local agent workspace. Keep the files together. The first spread is 1–2, the next 3–4. The controls choose the border and the number independently. Choose «الحالي» twice to compare with the existing treatment. «انتقل إلى» also takes you to the sizes at the foot of the file. «التظليل» simulates one playing ayah and three marked ayahs per page, with no audio or saved changes.

## Recommendation

**أ with ١** for the closest transition from the opening spread. Try **ب with ٢** on a phone, especially on 545 and 604. I would use ٢ for 20–24 px in running text and ١ from 32 px up if two sizes are acceptable. If one number must serve everywhere, I would choose ١. Compare الضحى (the supplied screenshots) with الجبال (the red and ink contrast of the printed example). This is a prototype pending a choice.

- **أ** keeps the pointed scallop, a three-leaf bud, small curling stems and fine parallel rulings. The corner opens diagonally. The band has a pale centre for the name and two lobed fields for the figures. The opening leaves keep the broad, more elaborate illumination.
- **ب** has an open ground, a thin ink rule, a fine outer arch and a tinted bud. The tabs and folio interrupt the border itself. More of the width is left for the line. The band uses returning stems around two small labels.
- **١** has full double walls and curved lobes. **٢** carries a single stronger wall through the middle with short inner strokes only at the ends. The caps have a separate dot and inclined dashes. The digits remain separate ink text. Three digits get a wider field. No embedded IDs in either number. All new contours were drawn by hand in SVG after viewing the references. No photograph enters the page or the review images.

## Measurements

| Drawing | Raw bytes | gzip bytes |
| --- | ---: | ---: |
| أ including the expanded list of uses | 5,633 | 1,438 |
| ب including the expanded list of uses | 6,529 | 1,287 |
| ١ | 688 | 398 |
| ٢ | 601 | 350 |

Measured with Node on the actual definition strings and both standalone SVGs. Each frame has 14 full units across and 21 down, mirrored with four corner placements. The measurements exclude the shared existing opening drawing, CSS, page data and fonts.

## Three reviews

1. Enlarged each unit, join, corner and band before assembling pages. The first droplet in ب collided with the diagonal corner. Moved droplets to interior joins, narrowed the corner sprigs and removed a redundant pair of intersecting strokes in the band.
2. Compared the whole spread with the opening screenshots and the photographed page. Restored inherited colour variables for the shared opening patterns. Reduced and lowered the surah name to clear the rulings, moved the digits down optically, and widened the field for three digits.
3. Checked the two edges of the book, 545 and the three bands on 604, the markers in day and night, and the small and enlarged numbers. Joined the tint between words of one ayah. Narrowed the outer tab in ب. Corrected overflow at the last line of page 6 by reducing minimum spacing and fitting a full line from its right edge. Removed the opaque backing behind digits in forced colours and print.

## Verification

- `collect.py` read the local application API. The first even page with a nonempty quarter list is **14**. Included both leaves for each request, giving **1–8, 13–14, 49–52, 545–546, 603–604**. There are **139 ayahs and 2,108 space-delimited words**. All 18 payloads matched fresh API responses. Reassembling the line segments and basmalas produced an exact string match per ayah. The same check passed for the rendered transcript and for visible Arabic in fallback mode.
- Separate check of all **2,094 page glyph records** including number slots against the ordered glyph, ayah ID and end flag from each source line. Every ayah ends once. Eight regular-page surah bands, three on 604. Five quarter labels at their own lines, including 14 on the left and 51 on the right. Seven reading rows on each opening leaf and fifteen rows including bands on each later one.
- `verify.cjs` uses the installed Playwright and Chrome. Ran at 1440, 1024, 390 and 320 CSS px, day and night, in duha, mountains, suhuf, taybah, qamar and sinwan. 144 frame/width/direction/mode checks passed for the three paired presets. No horizontal viewport overflow. The contact sheet has the 96 views of the two new frames. I also checked the large drawings, 20/24/32/48 px samples, three digit lengths, markers, hover, playing tint and Amiri Quran example. All 58 palette/mode combinations exposed the required colour variables. The 29 palettes use the site's variables. Marker swatches follow the application's three marker colours.
- Print and forced-colour emulation retained the words. Tested the fallback by disabling page faces in the prototype. Real page fonts were available in normal use. No font binary was copied. The local web server did not allow browser font requests from the disk origin, so the prototype uses read-only relative font URLs to the installed app assets. Keep the present workspace layout.

## Suggested Angular integration after approval

1. Under `src/app/component/quran/`, keep `opening-page.ts` and its existing drawing. Put the chosen frame definitions once per spread in a small standalone component beside it. Use a frame and band instance in `mushaf.ts` and its template and adapt `mushaf.scss`. Retain the current line builder, page navigation, quarter calculation, hit areas, sources and accessible names. Leave the existing local font service in charge of loading.
2. Give the shared number component a numeric input, a colour inherited from the marker or direction and a size. Reuse it in ordinary Arabic text, the reader, memorisation, adhkar, topics and search. The SVG is decorative. Keep the accessible ayah number and the same action as today.
3. For page fonts, replace only the visible end glyph. Reserve the original glyph’s advance in that exact loaded face. The prototype measures at 100 px and divides by 100 for em. In these pages I measured approximately **0.938–1.314 em**, including about **1.244 em** for the first end on page 3. Centre the mark inside this slot. An Angular alternative is to keep the original glyph invisible in flow and absolutely position the number over it. Keep the same spacing on either side and rerun the existing fit after the face loads. No change to source words, glyph IDs, API or database.

## Files and limits

- In the private design folder, `mushaf-design.html`, `book.css` and `book.js` provide the comparison. `ornaments.js` contains the new drawings and repeat construction. `ayah-1.svg` and `ayah-2.svg` are reusable originals. `opening.js` holds the existing opening definitions from the running page. `collect.py` generates `pages.js` and `directions.css`. `verify.cjs` checks the result. `checks/` holds local visual proofs, including earlier passes. The references were only read.
- Updated only this report and the task row of `BOARD.md` in the handoff. No repository writes, sync, commit, push, database work or service restarts.
- Checked a Chrome desktop browser at simulated viewport sizes. No physical phone, printout, other browser engine, external font distribution or all-page verification. The current option recreates the present visual treatment in the same comparison harness. It does not reproduce Angular navigation, playback, user data or the surrounding site layout.

## Found, not done

The two backend representations are different. The typeface can combine several text tokens in a single glyph. On 545, the first glyph of row 10 is the preceding ayah’s number even though the Arabic word range starts with the next ayah. The prototype uses each representation’s own boundaries. I did not move that glyph or infer a new word map. The author and Claude still need to choose the border and number before any application work.
