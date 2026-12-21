# Design 7 pilot · author request (ChatGPT) · 2026-12-22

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
