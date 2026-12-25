# Task 10 — review (Claude)

## 10A · 2026-12-25 · approved

The nine screens belong to Design 7 now, and one shared style carries them. One correction by me.

| Check | Result |
| --- | --- |
| The whole code diff | Only the look changed; the bindings, texts, player and printed pages are as before. No file outside the brief |
| Lint · unit tests · build | Clean · 103 passed · 765.01 kB first load (+3.24 kB, for the shared style: accepted) |
| End-to-end on 4201 | 14 passed, and again after my correction |
| Eight pages in the 22 languages at 375, by day | 176 views: no page wider than the screen, none empty, no error, no clipped text found (Uzbek: width, content and errors only) |
| By eye | The nine screens in Arabic except notes, search with results, the ayah sheet and recitation at night, recitation in German on a phone, a surah in English |

Not repeated by me: 768 and 1440 in every language, all of the night views, the keyboard walk and the contrast figures (your report).

**Changed by me:** in recitation the names of the reciters in one row stood at different heights, because each item was centred in its cell.
They now start at the top.

**Next:** 10B, after the author has seen 10A. The author chose «١٢٣» for Arabic the same day; done by Claude (see `task-10.md`, «Decided»).

## 10B · 2026-12-25 · approved

The six pages belong to Design 7, and the tracker on a phone is better than it was. Three small corrections by me, all of them older than your work.

| Check | Result |
| --- | --- |
| The whole code diff | Only the look changed; conditions, loops, links and actions are as before. No file outside the brief |
| Lint · unit tests · build | Clean · 109 passed · 767.19 kB first load (+1.78 kB since the digits: accepted) |
| End-to-end on 4201 | 16 passed, after my corrections |
| Six pages in the 22 languages at 375, by day, with a place set | 132 views: none wider than the screen, none empty, no clipped text, no page error, no raw text key |
| By eye | The six in Arabic, at 1440 by day and 375 at night, with real mosques around Cairo |

Not repeated by me: 768 and 1440 in every language, all of the night views, the keyboard walk and the contrast figures (your report).

**Changed by me**

1. **A wrong date.** Chrome has no data for Hausa and Pashto, so the «Hijri» date of the header, the calendar and the blessed days came out Gregorian
   («December 25, 2026»). `intlLocale` now gives English with the same calendar as the second choice: «Rajab 16, 1448 AH».
2. The chapter «أحكام وآداب العيد» has no hadith and opened an empty page: an empty chapter is no longer offered under a blessed day.
3. The compass says «شمال» (and the word of each language) instead of «N». In the calendar on a phone the Gregorian day fits on one line in more languages.

**Next:** 10C, after the author has seen 10B. It has two additions, see `task-10.md`.

## 10C · 2026-12-25 · done by Claude

ChatGPT is paused until its quota renews (the author), so Claude wrote this group and checked it himself; there was no second reviewer.

- **Look:** the fourteen templates use the shared title, section, row, number, grid and chip. A box stays around a dhikr, a hadith, the result of Zakat and the
  letters. Texts, links, credits, licences and actions are as before.
- **Names:** `tools/date-names.mjs` copies the month and day names of Hausa, Pashto and Uzbek from Node's CLDR 48; `shared/utils/dates.ts` is the one door for
  dates. CLDR has two wrong Hijri months in Pashto («جماعه II»): it takes the Arabic names, from the same data.
- **Empty chapters:** the 26 have nothing under them either; they are not offered, and an address opened directly says «no results».
- **Older faults fixed:** the dhikr counter covered the button above it; the numbers of a hadith's benefits were «1. 2.» in Arabic.

| Check | Result |
| --- | --- |
| Lint · unit tests · build | Clean · 111 passed · 769.84 kB first load (+2.65 kB for the names and the date helper) |
| End-to-end on 4201 | 18 passed, two of them new |
| 18 pages in the 22 languages at 375, by day | 396 views, no finding: width, clipping, elements outside, raw keys, page errors |
| 11 pages in ar, de, ur, ja, ru at 768 and 1440, at night | 110 views, no finding, console errors included |
| By eye | Every page in Arabic at 1280 by day and 375 at night; the dates of the 22 languages; Pashto, Hausa, Uzbek, Urdu and German on a phone |

Not checked: a full keyboard walk, contrast (no new colours), a real phone, a screen reader, other browsers.
