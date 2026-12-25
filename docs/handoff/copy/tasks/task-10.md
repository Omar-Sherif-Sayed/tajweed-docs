# Task 10: Design 7 on the web — every other page

Owner: ChatGPT   Plan first: no, unless something below does not fit the code. **Start after the author has looked at task 09.**

## Goal

The pages still in boxes take the calm look of Design 7, so that a visitor never feels he has left it. Same content, same behaviour,
same words: only the look changes. The approved plan: `tajweed-docs/docs/plan/design-7-web-plan.md`, task 10.

## In three groups — the author sees each one before the next

| Group | Pages |
| --- | --- |
| **10A** | The Quran index, the surah reader, the ayah's sheet, search, recitation, radio, memorisation, khatma, notes |
| 10B | Prayer (and the place form), Qibla, Hijri calendar, blessed days, tracker, mosques |
| 10C | Adhkar and its chapters, misbaha, hadith (three pages), virtues, kids, Zakat, sources, about, privacy, a section not ready yet, 404 |

After each group: commit, push, write `task-10-report.md` (one part per group) and stop for the review.

## The look

- The prototype has a page for the index (`viewQuran`), listening (`viewListen`) and search (`viewSearch`) in `build_round7.py`: follow them.
  The rest have none: use the pieces of tasks 08 and 09 — the large title in the heading font, `h2` over a thin line, quiet rows, `design-chip`,
  the width of Settings, space instead of a box around every section.
- A box stays only where it groups something the visitor acts on or reads as one thing: a hadith, a tafsir, a dhikr, the misbaha's
  counter, the next prayer, a sheet or a dialog, a field.
- One shared style per piece (title, section, row), not the same classes repeated in 25 files; and one rule for the page width in
  `main-layout.scss` instead of a list of `:has(> tj-…)`.

## Added to 10C (Claude, 2026-12-25)

1. **Month and day names in Hausa, Pashto and Uzbek.** Chrome shows them in English, or as «M12 25» in Uzbek. Node's own data (CLDR) has all three: check it with
   `Intl.DateTimeFormat.supportedLocalesOf`. Take the Gregorian and Hijri month names and the weekday names from it with a small script, never by hand
   and never translated by you, and use them only where the browser lacks the language. Pashto also needs its own digits. Keep `intlLocale` the
   one door; the prayer times and calculations do not change. Check in Chrome that a date in the other 19 languages is the same before and after.
2. **Empty hadith chapters.** 26 of HadeethEnc's 493 categories have no hadith (`hadithCount` 0) and open an empty page. Do not offer them as a link, unless
   chapters under them do have hadiths. An address opened directly says that there is none.

## Must not be touched

The Quran text; the printed pages (15 lines, frame, fonts); the player's behaviour; the search's results; tashkeel rules; every credit, licence and
«report a mistake» link; the backend; the content; designs 4 and 5 (uncommitted); the author's local `--port`. AGENTS.md §6 and §8.10.

## Decided

- Digits (the author, 2026-12-25): «١٢٣» for every number in Arabic, already done. Use `localNumber`, `intlLocale` or the `localDigits` pipe of
  `shared/utils/digits.ts`; never `Intl` with a bare language code. Texts of the sources stay verbatim.
- No new texts unless one is truly missing, then in all 22 languages.

## Done means — for each group

- Lint, unit tests, build (first load not above 761.77 kB without a reason), every end-to-end test on 4201.
- Its pages in the 22 languages at 375, 768 and 1440, day and night: no overflow, no clipped text, no console error; keyboard; «Mountains» at 7 : 1.
- A list of what each page had before, ticked: nothing lost.
- The documents of `WORKING-RULES.md`, and what you did not check.

## Questions for the author

None before coding.
