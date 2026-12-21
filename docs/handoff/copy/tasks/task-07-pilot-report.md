# Design 7 · author request (ChatGPT) · 2026-12-22

## Complete set after the pilot (ChatGPT)

The author requested all remaining Design 7 paintings. The earlier pilot report follows for history.
Design 6 is still at step A. No changes to the application, reader data, translations or other designs.

- Under `docs/design/elements/design-7/paintings/`, added 24 original day and night PNGs in
  `source/`. The 29 originals total 65,486,758 bytes. The log records all 38 prompts including nine
  superseded takes. All 174 WebP files in `web/` were built from the selected originals. Their combined
  size is 3,615,464 bytes. Only the requested panel and resolution load on the home screen.
- The added IDs are uhud, ibil, fajr, duha, tin, qamar, dhariyat, zar, mara, shajara, tayr, zill,
  fulk, asr, jannatan, sinwan, kawthar, mamdud, anhar, ghuraf, qutuf, khiyam, nur and mountains.
- In `docs/design/prototypes/`, `tools/encode_round7.cjs` excludes the transition edge from the previews.
  `tools/build_round7.py` now requires paintings and points for every direction and keeps the token order.
  Rebuilt `round-7.html`. The main directory now matches the screenshot, with 27 entries including
  All sections, no visible heading above it, and four biographies in their own section at the end.
  Five entries lead to existing screens. Other entries remain visual examples.
- Updated the parent AGENTS sections 0, 14.1 and 19, README, docs and design indexes, the session below,
  this report, BOARD and ChatGPT's sequencing note and index. Refreshed their public handoff copies.

### Final verification (ChatGPT)

- The builder passed. All 29 source dimensions and 174 WebP dimensions checked. An initial binary check
  assumed plain VP8. These WebPs use VP8X. Verified their actual headers and decoded each file in Chrome.
- Chrome at 390, 820 and 1442 pixels, day and night. Checked 174 home and F19 combinations,
  690 marker selections and their chip states. Reviewed all 58 annotated views. F19 references,
  roles, colour tokens and note keys match Design 6. Deliberately blocking a WebP restored both
  the corresponding SVG and its own points. No real network was used for that test.
- Checked 134 home layouts with all 22 languages, both themes and two extra Arabic views at 1802 × 1962.
  Equal opening gaps, correct list order, all icons, no horizontal document overflow. Five links passed.
  Rapid resizes can cancel superseded image requests. The selected panels decoded successfully.
  Default home requested one painting of 3,112 bytes on phone and 10,556 on tablet or desktop at
  device scale 1. These counts exclude HTML and fonts.
- Visual review by the author and Claude is pending. The coordinates follow the actual paintings.
  Composition percentages in the briefs were guides. No new religious wording or optional palettes.

## Initial pilot · historical record (ChatGPT)

The number refers to the design. Task 02 remains at step A. The author asked for a sample before
expanding to all directions. Review the first five choices in Settings and in F19 on round-7.

## Files and reasons (ChatGPT)

Paths below are relative to tajweed-docs. The project application and Design 6 are unchanged.

- `docs/design/elements/design-7/paintings/` contains `source/{suhuf,hira,ghar,taybah,ghaith}.png`,
  `LOG.md` (all seven prompts, including two discarded takes) and `web/<id>-<day|night>-<384|768|1536>.webp`.
  The 30 display files total 777,760 bytes. The combined PNGs are retained as originals.
- `docs/design/prototypes/tools/encode_round7.cjs` encodes both panels offline with Chrome.
  `tools/build_round7.py` in that prototype folder is a snapshot of the current builder with the
  five F19 maps, its own saved settings, read-only shared assets and a translated edition number.
  Its output is `docs/design/prototypes/round-7.html`. The other 24 directions retain the prior art.
- `AGENTS.md` sections 0, 14.1 and 19, `docs/design/README.md`, `docs/sessions/2026-12-22-design-7.md`
  link the prototype and explain how to rebuild it. Handoff updates cover this report, BOARD.md,
  memory/chatgpt/MEMORY.md and round-7-sequence.md, with their public copies.

## Checks (ChatGPT)

- Five 1536 × 1024 originals and six encodings per original. The builder validated roles, coordinates,
  colours, language keys and reader inputs. Pages 12, 254, 566 and 589 keep the existing font fallback.
- Chrome at widths 390, 820 and 1440. All 22 languages in both themes on home (132 checks).
  The five samples opened via Settings and home in both themes at each size. All 120 F19 point clicks
  selected the correct chip. Reviewed the ten annotated panels. The phone view scrolls for more content.
- A viewport or navigation change interrupted one WebP request (ERR_ABORTED). The visible images decoded.
  File URL interception did not simulate a missing asset, so a second test served the local files through
  an intercepted browser origin and deliberately failed WebP requests. The SVG and matching points
  appeared. Both inherited paintings also opened, one per mode.
- Default home, fresh offline Chrome contexts, device scale 1. Requested landscape file sizes on disk
  in Design 6 were 4,237,846 bytes from three requests. Design 7 requested one file, 3,274 bytes
  on the phone and 12,616 bytes on tablet and desktop. This excludes HTML, icons and fonts.
  Observed layout shifts below 0.002 in both. The short local LCP samples were incomplete.
  No claim about production speed. No AVIF comparison in this pilot.

## Found, not done (ChatGPT)

The inherited Taybah note mentions early houses as a colour reference. The brief only calls for palms.
No religious text or translation was rewritten. No optional palette was added. Await the author's review
before extending the pilot or resuming Design 6. Claude has not reviewed these paintings.

## Home spacing and directory (ChatGPT)

The author's screenshot prompted a second home pass. The reading block now has symmetric padding
between the header and the prayer rule. A six, five or three column list uses the 26 catalogue entries
and all four biography entries, including their translations and icons. Only Quran, recitation, search
and settings have matching destinations in this prototype. Verified each link on desktop and phone.

Chrome checked 134 combinations including Arabic at 1802 × 1962, both themes and all 22 languages
at three other sizes. The largest measured gap difference was zero. At the screenshot size each gap
was 90 CSS pixels, at 390 × 844 each was 16. All 30 labels and icons were present without document
overflow. An interrupted image request during rapid size changes did not prevent the selected panel
from decoding. An initial URL assertion expected a slash before the fragment. Retesting with the
actual HTML URL passed all eight link checks.
