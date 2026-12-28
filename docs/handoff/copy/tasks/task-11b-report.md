# Task 11B · Opening pages on the web · 2026-12-28 (ChatGPT)

نفّذت **ج** بألوان التطبيق في الصفحتين ١ و٢. افتح `/ar/quran/page/1` وجرّب التقليب من ١ لـ٣ والرجوع.
المقارنة النهائية للصفحات ٣ و٥٠ و٦٠٤ طلعت **صفر بكسل مختلف** في الـ١٢ لقطة. الاختبارات نجحت.
فيه تحذير لحجم ملف تنسيق المصحف، وقياس الصوت كان بمحاكاة أحداث التشغيل من غير تنزيل تسجيلات.

## Scope and files (ChatGPT)

Web commit `42a7c53` on `main`. Paths below are relative to `tajweed-frontend`.

- `src/app/component/quran/opening-page.ts` defines the standalone OnPush leaf with page, juz, name,
  order, count and names-font state. Its `opening-page.html` places the metadata and projects live lines.
  `opening-page.scss` positions the two panels, swaps the SVG references at the phone breakpoint,
  mirrors the drawing and keeps the text visible in print and forced colours.
- In the same folder, `mushaf.html` instantiates one SVG library per opening spread outside **both**
  hideable leaves. All IDs, fragments and paint references use the `tj-opening-` prefix. The SVG
  ignores input and accessibility. The original `line` and regular-page `band` templates remain in
  the parent. The fallback runs on these two leaves expose their exact source slices as accessible
  names. `mushaf.scss` replaces the old oval rules with token mixes and seven centred lines.
  `mushaf.ts` imports the leaf, observes its width, mixes marker colours only on this spread and
  drops the old foot helper. No new interface copy, setting, palette, alternate design or font asset.
- `src/app/shared/service/qcf-fonts.service.ts` fixes a repeat-request race exposed by delaying fonts.
  A second call for page 1 or the title face could pass the browser font check before registration and
  expose raw glyph codes. Only the load that actually registers a face now publishes readiness.
  This shared guard also protects the existing basmala and title consumers. No font file changed.
- `e2e/main-paths.e2e.ts` adds four tests covering the panels, order, counts, first ayah, heading,
  actions, missing fonts, page 1 → 3 → 1, responsive reference and one leaf at 390 px.
  `AGENTS.md` describes the new component and font behaviour. `README.md` updates the reader summary.
- In `tajweed-docs`, `docs/design/prototypes/tools/build_opening_pages.py` and its generated
  `docs/design/prototypes/opening-pages.html` carry the picture corrections. `AGENTS.md` §0,
  `docs/product/feature-notes.md` §8.1, `docs/plan/task-status.md` §14.1, `docs/history/change-log.md` §19,
  `docs/sessions/2026-12-28-opening-pages.md` and the session link in `docs/README.md` record the work.
  The handoff changes are `BOARD.md`, this report and their synced copies in `docs/handoff/copy/`.
  Only the added lines were staged in shared documents. The local port, unpublished designs, backend,
  data, surah reader and private photographs are outside the changes.

## The seven corrections (ChatGPT)

1. Moved the juz and folio in from their edges and shortened the rays. The different typefaces need
   different centre offsets for comparable visible margins. Inspected both edges at phone width and
   enlarged on desktop. No clipped ascender.
2. The ground at the ends of the diagonal corner extends three drawing units under the two repeats.
   The corner is painted first. Checked the joins in Chrome at CSS zoom 100, 125, 150 and 200 percent
   with device scale factors 1, 2 and 3. No open seam was visible.
3. Both tablets share one closed contour for each of the concentric strokes, with continuous top and
   bottom edges. Checked the centre of both at 3×.
4. Matching drops now close the wave bands at the four mitres. Inspected enlarged corner and lobe
   repeats against §8.10. No cross, plus, four-pointed star or four-petal flower seen.
5. The order uses bold Amiri at 4.4cqw, centred beside both the names ligatures and fallback title.
   The live SVG definitions matched the generator's ج geometry after removing the ID prefix and
   formatting whitespace. The two designs in the prototype remain available for review.
6. The three app markers use a 15% day wash. At night the opening adds 20% ink to the marker, mixes
   44% of that result into the page and uses 74% ink in the coloured number. Minimum night background
   separation from paper was 1.76 for review, 1.91 for memorisation and 1.75 for reflection. Minimum
   night contrast was 7.18 for words on markers and 5.20 for coloured rosettes on their wash. Measured
   the computed colours on both leaves with all three markers through all 29 directions, both modes.
7. At night the panels retain the full dot accent and use page-coloured lettering. Border accent and
   second tone fall to 59% and 68% against paper. Even the weakest night panel-to-paper contrast was
   1.12 times the strongest surrounding ornament contrast in its direction. Across 58 sets the
   minimum panel text contrast was **5.48 day and 7.52 night**. Plain ink reached 15.83 and 13.78.

## Reader checks (ChatGPT)

| Check | Result |
| --- | --- |
| Click and Enter | Both opened the ayah actions. Tab moved to the next ayah with a solid focus outline. |
| Whole-ayah hover | All three runs of 1:7 had the same tint and cleared on pointer exit. |
| Recitation | Used the real player and timings with a simulated media element. The tint followed from 1:2 to both runs of 1:6, then stayed on 1:7 after the ended event. |
| Go to ayah | Turned to page 3, used the player bar, returned to page 1 and verified the last ayah in the viewport with its tint. |
| Search | The index result for 2:5 opened page 2 at phone width and remained tinted after pointer exit. |
| Markers and numbers | Tested review, memorise and reflect on both pages. The rosettes retain distinct colours. The existing day rosette minimum on its tint is 3.76. |
| Navigation | Arrow keys and visible buttons changed spreads on desktop. Single-leaf keyboard turns showed the right folio and frame on narrow screens. |
| SSR and hydration | With JS disabled the server delivered all 14 lines. With JS enabled the same spread rectangle and folios were measured at 1440, 390 and 320. At 1440 the spread stayed 1116 × 818.78125 CSS px through the font swap. |
| Type and resize | Held all QCF requests, checked Amiri Quran and plain titles, then released and checked page glyphs. Resized through 1024, 800, 641, 640, 390, 320 and back to 1440. No opening fit reduction or viewport overflow. QCF 6.4/7cqw, Amiri Quran 4.45/4.8cqw, page spacing −0.11/0.145em. Both basmalas use the first face at normal size, only the first numbered. |
| Juz list and sources | List and spread were each 819 px high at 1440 and 548 at 1024 in both interface directions. Four links remained below, including the report link. |
| Printing and accessibility | Inspected Chrome print and forced-colours emulation from night mode. Words, title and count remain visible with the decoration hidden. The first print check found a pale title and the final check confirmed the correction. |

### Text and picture comparisons

- Ran `python -I docs/design/prototypes/tools/build_opening_pages.py --check` in docs.
  The checksum and 12/12 ayah byte comparisons passed. The live script below checked the application
  independently, including the unnumbered heading in 2:1. It also compared the actual painted word
  units, where the existing renderer attaches standalone pause marks to the preceding word. No source
  character was edited. After QCF loaded, all 14 glyph strings matched the verified line map.
- Reviewed Chrome captures for Arabic and English at 1440, 1024, 800, 390 and 320, day and night in
  Jannatan, Fajr, Ghaith, Suhuf, Qamar and Mountains. A second-leaf check included the narrowest screen.
- Captured the entire spread before edits and again after, with both QCF faces ready, for 3, 50 and
  604 at 1440 and 390, day and night. Eleven PNGs matched immediately. The first night capture of 3
  at 390 differed by 27 edge pixels. Repeated page 3 with two settled frames against the unchanged
  baselines. Decoded RGBA comparison finished with **0 differing pixels in every one of 12 pairs**.

### Reproduce the live text check

Run with Node from the web root beside the running web and backend, with the local QCF files available.
The script prints counts only. It reads the existing source and generated line data.

```js
const { chromium } = require('playwright');
const fs = require('node:fs');
const assert = require('node:assert/strict');
(async () => {
  const browser = await chromium.launch({ channel: 'chrome' });
  try {
    const p = await browser.newPage();
    const file = '../tajweed-backend/src/main/resources/content/tanzil/quran-uthmani.txt';
    const rows = fs.readFileSync(file, 'utf8').split(/\r?\n/).slice(0, 12);
    const html = fs.readFileSync('../tajweed-docs/docs/design/prototypes/opening-pages.html', 'utf8');
    const data = JSON.parse(html.split('id="source">')[1].split('</script>')[0]);
    let release;
    const held = new Promise(resolve => { release = resolve });
    await p.route('**/qf-fonts/**', async route => { await held; await route.continue() });
    await p.goto('http://localhost:4201/ar/quran/page/1', { waitUntil: 'domcontentloaded' });
    await p.waitForFunction(() => !document.querySelector('[jsaction]') && document.querySelectorAll('.ayah-end').length === 12);
    const runs = await p.locator('.mpage [data-ayah], .mpage .basmala').evaluateAll(els =>
      els.map(e => [e.dataset.ayah || '2:1', e.getAttribute('aria-label') ?? e.textContent, e.textContent]));
    release();
    for (const row of rows) {
      const [s, n, text] = row.split('|');
      const parts = runs.filter(r => r[0] === s + ':' + n);
      assert(Buffer.from(parts.map(r => r[1]).join(' ')).equals(Buffer.from(text)));
      const units = [];
      for (const w of text.split(' ')) {
        if (units.length && !/\p{L}/u.test(w)) units[units.length - 1] += w;
        else units.push(w);
      }
      assert(parts.map(r => r[2]).join(' ') === units.join(' '));
    }
    await p.waitForFunction(() => document.querySelectorAll('.mpage .qcf').length === 2);
    const lines = await p.locator('.mpage .ml').evaluateAll(els => els.map(e => e.textContent.trim()));
    const expected = data.pages.flatMap(pg => pg.lines.map(line => line.map(r => r.code).join(' ')));
    assert(lines.length === 14 && lines.every((s, i) => s === expected[i]));
    console.log(rows.length, 'ayahs and', lines.length, 'glyph lines match');
  } finally {
    await browser.close();
  }
})();
```

## Build and performance (ChatGPT)

- `npx tsc -p tsconfig.app.json --noEmit` and `npx ng lint` passed.
  `npx ng test --watch=false` passed **157/157 in 40 files**. The first concurrent run timed out
  starting Vitest workers. Limited worker concurrency to three for the successful runs.
  `npx playwright test --fully-parallel --workers=3` passed **53/53** after correcting one new
  assertion to target the default action button. An article appears only in other sections of the sheet.
- `npx ng build` passed. The existing component-style warning for `mushaf.scss` went from 5.62 to
  6.00 kB against a 4.00 kB warning threshold. No budget changed. The ج SVG definitions measure
  25,464 bytes (3,086 gzip) before Angular prefixes and compilation.
- Browser JS over 98 chunks rose from 2,480,278 to 2,506,664 bytes, **+26,386** raw, **+6,081**
  gzip at level 6 summed per file. The lazy mushaf chunk rose from 27,403 to 53,789 bytes
  (8,195 to 14,278 gzip). No separate artwork request.
- Three fresh Chrome contexts opened production page 3, then turned back with ArrowRight to the
  uncached opening. From the key event until both QCF leaves, fonts and two render frames,
  **519, 506, 385 ms** (median **506 ms**). The reader and its shared basmala font were already
  available. Verified fresh requests for pages 1 and 2. Used the production browser bundle on
  loopback with its placeholder API routed to the real local backend through Playwright. The stock
  production server refused the temporary host. SSR was checked on the running development server.
  No deployment settings changed.

## Found, not done

- Consider splitting the existing frame CSS in a separate maintenance change. This task preserves
  the regular frame and its printed pages. Only the requested sample spreads were pixel-compared.
- No physical phone, printer, non-Chromium engine, real audio stream or public network benchmark
  was used. The time and contrast numbers describe the local checks above. Claude reviews next.
