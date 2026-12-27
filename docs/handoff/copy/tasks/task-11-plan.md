# Task 11 · Part A · 2026-12-28 (ChatGPT)

## تجربة الصفحتين

افتح `tajweed-docs/docs/design/prototypes/opening-pages.html` من الجهاز، وبدّل بين **أ** و**ب** من فوق.
جرّب الصُّحُف، والغيث، وصِنوان، والجبال نهار وليل. على الموبايل اختار الصفحة من فوق، أو استخدم السهمين.
من تحت تقدر تقارن خط المصحف بـ Amiri Quran وتغيّر لغة الأدوات. التظليل مثال ثابت، مفيش صوت شغّال.

**أ · القوس**

اسم السورة جوّه إطار مستقل فوق قوس متدرّج. الزخرفة بتتجمّع في الأركان وعند رقم الصفحة.
الحافتين المستقيمتين بيدّوا السطور الطويلة مساحة أكبر، واللون عند طيّة الكتاب بيربط الصفحتين ببعض.

**ب · الغصنين**

الاسم والسطور جوّه شكل بيضاوي واحد. غصنين على الجانبين بيتبعوا منحنى الإطار والورق ظاهر حواليهم.
رقم الصفحة منفصل تحت، واللون أقل حوالين الكتابة، خصوصًا في الوضع الليلي.

### رأيي والقرارين اللي محتاجهم منك

1. **تختار أ ولا ب؟** برشّح **ب**. الفراغ حوالي العنوان بيخلّي العين تبدأ منه وتنزل لأول سطر، والزخرفة أخف على شاشة الموبايل.
2. **نحتفظ بالبيضاوي ولا ممكن نغيّره؟** برشّح نحتفظ بالبيضاوي الواسع بتاع **ب**. لو حابب نغيّره، القوس في **أ** بيدي السطور الطويلة مساحة جانبية أكبر.

## Evidence and limits (ChatGPT)

- The prototype opens from disk. The only product files for A are the HTML, its generator under
  `docs/design/prototypes/tools/build_opening_pages.py` and a row in `docs/design/README.md`.
  The two facing leaves share a single SVG library. All lettering is live type. The order and ayah count
  appear once per page. When the pair is visible, 1:2 illustrates recitation and 2:5 the reflection marker.
  On a single leaf the second example is brought onto that leaf too. Solid and dotted edges distinguish them.
- Run `python -I docs/design/prototypes/tools/build_opening_pages.py --check` in `tajweed-docs`.
  The generator checks the backend Tanzil file against the registered SHA-256 and uses the existing
  round 7 verifier for the old Madinah 1405H lines. It reads back the generated file, joins the original
  text slices, including spaces and the heading prefix of 2:1, and compares their UTF-8 bytes to the
  source. All 12 ayahs matched. The first basmala ends with an ayah number. The second is a separate
  unnumbered heading. All 14 QCF line strings matched the running web at `/ar/quran/page/1`.
- Chrome blocked cross-origin fonts from port 4201 for a file opened from disk. The disk version links
  directly to the web checkout’s existing `public/qf-fonts/` through relative URLs. No font file is copied,
  embedded or committed. With QCF unavailable the page uses local Amiri Quran and the title uses Amiri.
  Verified the fallback with all three font loads rejected and checked page switching with the keyboard.
- Chrome on disk passed 1,160 layout cases. Two frames × 29 directions × day and night × two fonts ×
  five views (a spread at 1440 and each single page at 390 and 320). Seven rows per page, two sample
  highlights, no horizontal overflow, no console errors and positive line clearance against the frame
  geometry. Switched through all 22 control languages at the three widths. Inspected both designs by eye
  and enlarged corners and repeats at 2.6× to check §8.10. The vector motifs are original.
- Across the 58 palettes the lowest calculated ink contrast was 13.78 to 1 on paper, 9.17 on the
  recitation tint and 12.33 on the marker. Juz labels reached at least 5.37 to 1 and exceeded 7 on
  Mountains. This is a desktop Chrome check with simulated phone widths. Physical devices, other
  engines and a scholar’s review of a printed copy remain outside A.
- Both frames together use 8,887 bytes of shared SVG before compression. The entire preview is 63,323
  bytes (21,770 gzip) including both frames, the text, the data for all palettes and the language picker.
  The 60 KB limit applies to the SVG. The Angular estimates below count only the selected drawing.

## Part B after the author's choice (ChatGPT)

1. Take baseline screenshots of pages 3 and 50 with fixed time, theme, fonts, viewport and browser.
   Add `opening-page.ts`, `opening-page.html` and `opening-page.scss` inside
   `tajweed-frontend/src/app/component/quran/`. One standalone OnPush component takes metadata and
   projects the existing line list. Use inline SVG with page-specific IDs for the selected art and CSS
   container units for the type. Keep the SVG hidden from assistive technology and pointer events.
   Per leaf, including the shared shapes, allow about 6,050 bytes for A or 4,763 for B before compression
   (about 1,892 or 1,544 gzip). Two instances would still be under 13 KB raw. These estimates exclude
   Angular compilation and styling. Measure the production bundle in B.
2. In `mushaf.ts` import the component. In `mushaf.html` branch inside the existing page shell for
   pages 1 and 2 only. Pass the current juz, title, font readiness, surah order, count and folio.
   Keep the existing `line` template, `.mlines`, `.fit`, `data-ayah`, SSR data and events in the parent.
   Preserve the existing header, band, frame, footer and line path for every page from 3 onward.
   Remove only superseded opening rules from `mushaf.scss`. Keep the desktop spread, mobile page
   choice, arrow keys, juz list and sizing observer in the parent.
3. For the opening lines only, retain 7cqw QCF, 1.3em for the separate heading and 4.8cqw Amiri
   Quran. At a 70 px font the native spaces measured about 21 px and 3 px. The prototype uses
   −0.11em on the page-one face and 0.145em on page two, for nearly equal 13 px spaces. Apply
   the former to the heading drawn in the page-one face. Preserve `fitLines()` as the guard. Use
   the existing selected, hovered, recited, found and marked ayah state for real backgrounds. Keep
   the marker number colour, credits and report link. No preview controls, hard-coded example state,
   additional requests, copies of Quran text or alternate frame in the application.
4. Add Playwright coverage under `e2e/` for the pair, first ayah and heading, keyboard turn, single
   leaf, ayah focus and actions. Compare the two baseline pages pixel for pixel. Run lint, unit tests,
   production build and the three-worker Playwright suite. Check Arabic and a left-to-right language,
   four or more directions, both modes and the five requested widths. Record results, limits and
   updated project documentation in the task report.

**Stopped at A.** No Angular, backend, database, other reader pages or unpublished designs changed.
