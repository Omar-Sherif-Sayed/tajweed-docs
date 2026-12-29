# Al-Tabarani's «الدعاء», 2026-12-29 (Claude)

The author: «كمّل أنت». Book 2 of [task 12](../handoff/copy/tasks/task-12.md), done by Claude; ChatGPT waited.

## The text

Dar al-Kutub al-Ilmiyya, Beirut, first edition 1413, edited by Mustafa Abd al-Qadir Ata ([shamela.ws/book/13016](https://shamela.ws/book/13016)), from the OpenITI corpus. The book stays in the private folder, never on GitHub.

`dua-tabarani.json`: 1837433 bytes, SHA-256 `1f524160e7bd9f5a042224344c1554732589606c0ae7bf4db57bf4292d3ad8b6`. 346 chapters (the first is al-Tabarani's own preface), 2,251 hadiths numbered 1 – 2251 as printed, 303 Quran passages, 47 corrections.

| Copy | What it is |
| --- | --- |
| Shamela0013016 | the base |
| JK000675, Shia002067 | two typings of the same print; they share faults, so together they count as one witness |
| ShamAY0033982 | another edition (Muhammad Sa'id al-Bukhari, 1407) |

## How it was compared

- Every place where the three copies differ from the base was read with its context, and weak letters, ة/ه and ى/ي in lists of their own.
- The base is the best of the four. Where its wording can stand, it stays, even when another copy has a word more. A correction needs a base that cannot stand, or a word or a prayer on the Prophet ﷺ plainly dropped, and a copy that has it at that very place.
- 21 numbers are missing in the base and some stand beside the wrong hadith; the texts are all there. Each number's place comes from the other copies, at least two agreeing.

## The corrections (47)

- **Words joined or broken**: «صلى الله» in 293, 294, 749, 2138, 2141; «أبو غسان» 579, 789; «وأبو عوانة» 1842; «حزبه» 1034, 1039; «دار أم سلمة» 1115; «تجامعنا» 2144; «صلى الله» 1382.
- **«صلى الله عليه وسلم» dropped by the typing** (the author's approval of 2026-12-28): 1432, 1442, 1450, 1649, 1848, 2032, 2139.
- **The word «الله»** in «رسول الله»: 113, 144, 146; out of its place in 1794.
- **Dropped words**: «وزيد» 241, «أن» 289, «مسلما» 500, «مثله» 719, «روح» 1337, «وسبحان الله ملء ما خلق» 1743.
- **Names and letters**: «رأيت» in the preface; «سهيل» 348; «ثابت» in three places; «ونخشى» 750; «عفير» 837; «عبيد» 952, 953; «ومجده» 1307; «ما غمه» 1874; «فإني» 1894; «قريبة» 2099; «بأرواقها» 2180; «ابن أبي ذئب» 2199.
- **One hadith written twice** at 429: once.
- **1122**: all four copies have «ولو يولد». The words are those of Surat al-Ikhlas, so the mushaf is the witness: they are placed as a passage of it.

Also gone from the base, without being a correction of a word: a stray number in 2018, the page marks and the sentences they cut in two, the names of the metres of two poems, and the editor's references after ayahs (the application shows its own).

## Left out

The ten chains through which the *copy* came down to its owner, at the start and at the beginning of its parts. They are not al-Tabarani's words. His preface begins at «هذا كتاب ألفته». Copyists' notes at the ends of parts are not in the base and were not added.

## Kept as the base has it, and doubtful

- Another copy has more or another word, and the base can stand: the sign «ح» in four chains (as at 241 and 271), 235 «قال», 494 and 496 – 498 «مسلما», 1220 «له» and «الأرض», 1331 «مني», 1465 «هذه», 1776 «يا», 197, 219, 325, 422, 1107, 1277, 1346, 1786, 2162, 2165, 2180, 2193.
- Names in which the copies differ: 129 الشيباني/السيباني, 138 الشامي/السامي, 356 الذراع/الذارع, 793 المهاجر/المهاصر, 1126, 1263 عمران/حمران, 1951 نجية/نجبة, 478, 697, 1668.
- Strange in all the copies, so nothing proves another reading: 131, 298, 1037, 1568 «مساعا», 1627, 1689 – 1690, 2130.

## Chapters

Five headings of the book are followed at once by another heading. Each is shown as a group over the chapters after it: «باب القول في الركوع» (2), «جامع أبواب القول في أدبار الصلوات» (21), «باب التسبيح في أدبار الصلوات» (5), «جامع أبواب الاستسقاء» twice (9 and 14). ⚠ Where a group ends is our arrangement, from the titles: the book does not say. 32 chapters are titled «باب منه»; the list shows each one's page.

## The Quran

Every passage is stored as positions in the shipped mushaf, and the words agree. In six places (122, 782, 784, 1044, 2018, 2019) the base closed the ayah's marks too early; they go to its end. An ayah said as part of a dua, without marks in the book, stays plain text.

## In the application

Backend: `DUA_TABARANI`, kind `DUA`, read at the start; no table changed, no database copy (none was asked for). Web: `/duas?list=tabarani`, alone, with the other two books, and in their one search; the guide's text in the 22 languages; the credits.

## Checks

- **The file against the base**, by a script that does not use the builder: the same words in the same order but for the 47 corrections, the ten chains and the editor's references. The numbers 1 – 2251 stand once each, in order. The prayer on the Prophet ﷺ: 2,287 times in the base, 2,299 in the file (7 added from another copy, 5 joined words and 1 broken word mended, 1 gone with the repeated hadith).
- **The API against the file**, after the restart: all 346 chapters, 2,251 texts and 303 passages, no difference.
- **Backend**: `check` and `integrationTest`, 138 unit and 76 integration tests, none failed.
- **Web**: 55 browser tests (one new, for this book), 157 unit tests, types, lint and the production build. The browser tests ran before the last change of the file, which only took the editor's references out of the chapter titles.
- **Looked at**: the list, the groups, the preface, an ayah, the poems, a search in all the books; Arabic and English, day and night, 1440, 390 and 320 px. Nothing moves sideways, no error in the console.

## What it does not prove

No paper copy was looked at. That the file equals a typed copy does not prove the typing equal to the print, and says nothing of how strong a narration is. The book gives no grades, and none was added.
