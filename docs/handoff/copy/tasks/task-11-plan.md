# Task 11 · Part A, second round · 2026-12-28 (ChatGPT)

## جرّب الصفحتين

افتح `tajweed-docs/docs/design/prototypes/opening-pages.html` واعمل تحديث لو الصفحة مفتوحة من قبل كده.
ابدأ بـ **ج** على «الجنّتان»، وبدّل لـ **د** بنفس الألوان. بعد كده جرّب «ألوان المصحف» من آخر القائمة بالنهار والليل.
على الموبايل اختار الصفحة من فوق أو استخدم السهمين. التظليل مثال للتلاوة والتدبّر، ومفيش صوت شغّال.

**ج · أقرب للمصحف اللي عندك**

فصوص صغيرة متتابعة، وبين كل اتنين ورقة أصغر. في كل ركن فرع مايل بيكمّل الحاشية وهو بيلف.
اسم السورة وترتيبها في اللوحة اللي فوق، وعدد الآيات في لوحة زيّها تحت. الزخرفة بتنسحب عند السطور الطويلة.

**د · المخطوط**

الفصوص أكبر، ولون الحاشية داخل في لون الأرضية على شكل موجة عريضة. على الجانبين وردتين جوّه إطارين مفصّصين.
العنوان أوسع وطرفه مدبّب، والتفاصيل حوالين الورد أقل عشان العين تشوف توزيع اللون من بعيد.

### القرارين اللي محتاجهم منك

1. **تختار ج ولا د؟** برشّح **ج**. الحاشية متصلة، والورد الصغير أخف جنب أول سطر وآخر سطر، والصفحتين أقرب لصورة مصحفك.
2. **ألوان الاتجاه ولا ألوان المصحف الخاصة؟** برشّح **ألوان الاتجاه**. كده لون الورق وتظليل التلاوة يفضلوا مألوفين لما تقلّب للصفحة التالتة. لو عاوز للافتتاحية لون ثابت، جرّب الأزرق والذهبي مع **د** قبل ما تختار.

### إيه اللي اتغيّر لما حطّيت النموذج جنب صورة ٥ بحجم متقارب؟

1. لوحة الاسم كانت عريضة والرقم قريب من الشعاع. ضيّقت اللوحة في ج، كبّرت خط الاسم، وقصّرت الأشعة العادية وسيبت أشعة الأركان أطول.
2. الأركان الداخلية وخلفية الورد كانوا فاضيين جنب المطبوع. مدّيت الفصوص ناحية السطرين القصيرين وضفت فروع لولبية خفيفة جوّه الأركان واللوحتين.
3. النقشة بقت واضحة زيادة، وعلى الموبايل تخفيف الحاشية ساب فراغات. صغّرت النقشة وخفّفت لونها ورجّعت الفروع مع تقليل الورد الصغير والأشعة. في التكبير عدّلت التقاء جناح ج بالعنوان وشلت وردة كان طرف عنوان د بيغطّي جزء منها.

**فين المطبوع لسه أحلى؟** خط عدد الآيات فيه متداخل وبيملا اللوحة. هنا العدد مكتوب بخط مقروء، والفراغ حواليه أكبر، خصوصًا في الفاتحة.
تفاصيل الفروع في المطبوع أوضح من الشاشة الصغيرة، وفي ج أجزاء من الخطوط الرفيعة بتندمج عند عرض ٣٢٠ بكسل.

## Checks and limits (ChatGPT)

- The private photographs stayed local. I inspected the full opening and the flatter detail, then the
  [Ottoman opening](https://www.metmuseum.org/art/collection/search/453024),
  [Ibrahim Sultan, second image](https://www.metmuseum.org/art/collection/search/446540) and
  [Indian manuscript, first image](https://www.metmuseum.org/art/collection/search/456964) in the browser.
  All curves are original. I enlarged a lobe with its valley, diagonal corner, panel wing and spandrel
  before repeating them. I inspected the assembled corners, stems and joins at 4× for §8.10.
  The small flowers have five petals. Rays end in a drop. The narrow ruling uses parallel waves.
- Run `python -I docs/design/prototypes/tools/build_opening_pages.py --check` in `tajweed-docs`.
  The backend Tanzil SHA-256 check, 1405H layout and independent byte comparison of all 12 ayahs
  passed, including spaces and the heading prefix of 2:1. Both leaves have seven rows. The 14 QCF
  strings matched the local web sample. Both basmalas use PageOne at 1em. Only the first is numbered.
  Fonts are linked from the existing local assets. With the three QCF loads blocked, Amiri Quran and
  the Amiri title appeared and the keyboard switched pages.
- Chrome from disk passed 1,200 layout cases during development across 29 directions and the comparison
  palette, two designs, two modes, two fonts and five views. After changing the SVG repeats I rechecked
  200 cases on the four requested sample directions and the comparison palette. Seven rows, positive
  clearance, both tints and no horizontal overflow or console errors. Checked all 22 control languages.
  Inspected both designs at 1440 and each leaf at 390 and 320 in Jannatan, Ghaith, Fajr, Mountains
  and Mushaf colours in both modes. The minimum calculated contrast ratios over all 60 colour sets
  were 13.78 on paper, 8.93 on recitation, 12.33 on the marker and 5.48 on the coloured panels.
- The selected frame uses a shared SVG definition, tiled lobes and whole repeat counts. There is no
  animation. At 390 px, 30 scroll steps and 30 alternating turns per run in headless Chrome gave median
  frame intervals of 16.7–16.8 ms. One interval reached 217 ms in the first ج turn run. The repeat
  peaked at 33.5 ms. These are animation-frame samples, not input latency measurements. Check cold
  turns on real devices in B. Other engines and physical phones have not been tested.
- The selected SVG definitions for both widths and leaves cost **22,590 bytes (2,966 gzip) for ج** or
  **20,790 (2,886 gzip) for د** including common motifs. The whole preview with both drawings, controls
  and all data costs 97,347 bytes (23,955 gzip). The fixed pair is only a preview option.
  The previous pair remains in `56f795d`.

## Part B after the author chooses (ChatGPT)

1. Capture pages 3 and 50 at a fixed time, viewport, theme and font state. In
   `tajweed-frontend/src/app/component/quran/` add `opening-page.ts`, `opening-page.html` and
   `opening-page.scss`. Use a standalone OnPush component with metadata inputs and projected lines.
   Share only the chosen SVG definitions once per spread, scope IDs to the reader, hide decorative SVG
   from assistive technology and disable its pointer events. Use the chosen tokens locally. No review
   controls, example state, font copies or new network requests. Measure the compiled size separately.
2. Import in `mushaf.ts`. In `mushaf.html` branch only for pages 1 and 2, preserving the existing
   `line` template, `.mlines`, `.fit`, `data-ayah`, SSR, actions and scroll target. Retain the sizing
   observer, `fitLines()`, keyboard turns and all hover, recitation, search and marker states.
   Remove only obsolete opening styles from `mushaf.scss`. Keep all other pages on their existing path.
3. Use 6.4cqw QCF on wide leaves and 7cqw through 640 px. Keep the page-one space adjustment of
   −0.11em including the separate heading, and 0.145em on the second page body. Use 4.45cqw and
   4.8cqw respectively for the Amiri Quran fallback. Verify the heading against the first line again.
4. Add Playwright coverage under `e2e/` for the opening, single-leaf turns, keyboard, ayah actions,
   fonts and tints. Compare pages 3 and 50 pixel for pixel. Run Angular lint, unit tests, production
   build and the three-worker Playwright suite. Check Arabic and an LTR language at 1440, 1024, 800,
   390 and 320 across at least four directions in both modes. Document results and limitations in B.

**Stopped at A.** No application, backend, data, pages 3–604 or unpublished designs changed.
