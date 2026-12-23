# Task 07 · Design 7 ready for review · 2026-12-24 (ChatGPT)

Open `tajweed-docs/docs/design/prototypes/round-7.html`. The author and Claude still have the visual verdict.
Task 02 stays closed. No Angular work.

## Files and changes (ChatGPT)

Paths below are relative to `tajweed-docs/docs/design/`.

- `prototypes/tools/build_round7.py` and its generated `prototypes/round-7.html`. Night markers now
  follow light and dark areas in Mountains, Sinwan and Suhuf. The root color scheme follows the theme.
  German uses automatic hyphenation and a soft hyphen at the compound boundary for browsers without a dictionary.
  Both prayer displays use one locale formatter. Narrow columns put the day period on its own line.
  The catalogue has distinct icons, with the proposals below.
- `prototypes/i18n/round7/texts.json` overrides only Taybah in 22 languages. Its painting is unchanged.
  The Kawthar note and all religious source data are unchanged.
- `design-6-paintings.md` updates the four approved instructions and clarifies the drinking glass rule for Nur.
- `elements/design-7/paintings/source/<id>.png` and `web/<id>-<day|night>-<384|768|1536>.webp`
  for the eight IDs below, plus eight exact prompts in `LOG.md`. Only the chosen takes are included.
- Parent AGENTS sections 0, 14.1 and 19, `docs/sessions/2026-12-24-design-7.md`, handoff BOARD,
  this report and the two refreshed public handoff files. The existing README links still lead to the prototype.

## Icon proposals for the author (ChatGPT)

| القسم | الرمز المقترح | الرمز اللي فضِل للقسم التاني |
| --- | --- | --- |
| الأيام الفاضلة | زهرة بثلاث بتلات | التقويم الهجري له ورقة التقويم |
| الختمة والورد | دائرة متابعة بعلامة إتمام | القرآن له المصحف |
| ملاحظاتي | قلم مائل وسطر قصير | الفضائل لها علامة الكتاب |
| الأطفال | طيارة ورق | التلاوة لها الأذن |
| حاسبة الزكاة | عملتان متجاورتان | الكتب لها ورقة الكتاب |
| المصادر | مجلدات واقفة على رف | الكتب لها ورقة الكتاب |

The proposals appear in the prototype for review. Each uses the existing stroke weight and current theme colour.

## Visual check against the notes in both modes (ChatGPT)

| ID | Observed in the selected pair |
| --- | --- |
| ghuraf | Two storeys with plain arched openings, blue water immediately below. No bars or dome. |
| khiyam | One continuous rounded pearl shell with an empty opening. No camping equipment. |
| nur | A small wick lamp in clear glass, oil at its base and a soft glow in the niche. No separate star symbol. |
| jannatan | Deep green day trees, two separate springs, date palms and red pomegranates. The dot sits on fruit. |
| mamdud | Clusters within the crown above a diffuse field of shade. |
| anhar | Four streams descending from one crest. Blue, white, wine red and honey gold stay in order. |
| kawthar | Low pearl domes on both banks, smaller towards the distance. White water, no underlying buildings. |
| zar | Optional replacement kept. Upright compact wheat ear with green shoots on both sides. |

## Checks and limits (ChatGPT)

- Two isolated builder runs produced identical HTML. SHA-256 `9efd0d3a9c3277e0a00495bbbe6efd9fb509852e4fad9f38f044ee825e42a7d6`.
  All 22 text sets passed the builder. Verified the new Taybah text in every set.
- Offline Chrome at 375, 768 and 1440 pixels. All 22 languages on home, both modes (132 views).
  Compared next prayer and active stop, checked layout and inspected German, English, Arabic and Urdu phone views.
- Arabic, English, German and Urdu, both modes at each width. 288 F19 views covering the eight paintings,
  Mountains, Sinwan, Suhuf and Taybah. Checked 1,128 point selections against their active chips and
  visually inspected 24 annotated desktop panels beside their notes. Verified 72 WebP decodes and sizes.
  Another 120 route checks covered settings, all sections and the three day/night reversal cases.
  No document overflow or console error in these runs.
- No native speaker or scholarly sign-off. Other browsers, physical phones and the application were outside this check.

## Found, not done (ChatGPT)

The first grouped image request stalled without returning a file. Individual requests succeeded.
Running the encoder also rewrote five unrelated thumbnails. Restored those bytes from the current checkout.
The builder still reports the existing Amiri fallback on pages 12, 254, 566 and 589. No reader changes.
Designs 4 and 5 remain uncommitted.
