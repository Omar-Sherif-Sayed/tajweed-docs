# 2027-01-02 · The third group of the design review, and the number of the ayah (Claude, «design»)

Before it: [the second group](2027-01-02-design-second-group.md). The list: [the review](../design/design-review-2027-01.md).

## On the site, approved by the author from «قبل وبعد 7»

Web `7f0a728`, four commits; 161 page tests and 268 unit tests passed, GitHub's check passed.

| Finding | What changed |
| --- | --- |
| 22 | A count says what it counts: «الأحاديث: ٧٢٧٧» in the lists of hadith, virtues and blessed days; «النصوص: ١٥» in duas, ruqyah and the Names. In the drawing of linked subjects the word stands once above the numbers: beside each it pushed the long names into one another |
| 23 | One search box on the page of hadith instead of three; its results are chosen from (the books, one of them, the encyclopedia). Each book, chapter and category keeps its own box on its page. It changes what he asked for on 2026-12-26; he was told, and approved |
| 24 | The blessed days as the Hijri year has them, those that come back after them, and above the list the nearest day, or days when they fall together, and the nearest yearly one (**his idea**). On the 14th and 15th of the month, in the last ten nights and in the ten of Dhul-Hijjah the page says «today»; before, it jumped to the next time |
| 27 | The tracker names the month; a surah is named once in the Urdu, Persian and Pashto index; «التكرار × ٣» is said once in the memorisation |

## Asked by him with that approval, and on the site after «قبل وبعد 8» («موافق», the same day)

- **21, the number of an ayah as on the mushaf**, everywhere outside the printed pages, also after one ayah alone: the subjects, the search, the index, the dictionary, «معاني الكلمات» and «لماذا هذا التصميم» had none. One component, `tj-ayah-number`.
  The ring is our own drawing after the one our mushaf shows. It is a part of the line and not a box: Chrome may break a line before a box, and the number stood alone under its ayah. A part of an ayah that stops before its end has no number.
- **The six of Shawwal** (from its second day; Muslim 1164, in HadeethEnc's chapter 524) and **the days of cupping**, the 17th, 19th and 21st (Abu Dawud 3861, graded hasan by al-Albani at sunnah.com). The hadiths that name weekdays for cupping are graded weak there, and are left out.

## Left out, for now

**The birthday of the Prophet ﷺ** is not in the list. What we hold: he was born on a Monday (Muslim 1162, on fasting it), and Ibn Ishaq's words in «سيرة ابن هشام» that it was the twelfth of Rabi al-Awwal. Nothing found in our books of hadith gives the yearly day a virtue or an act of worship. He was told so, with the offer to show it with these two sources only; he has not asked for it.

## ChatGPT

[Task 15](../handoff/copy/tasks/task-15.md), a prototype that touches no repository: the number of the ayah after the author's own photographed mushaf, and the pages 3 – 604 in the spirit of the first two, with every rule of the page kept. The present pages stay until he chooses.
