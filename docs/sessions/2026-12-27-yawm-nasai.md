# 2026-12-27 — al-Nasa'i's «عمل اليوم والليلة» among the adhkar

The author: «ابدأ فيه». On the downloads this work needs: «نزل كل اللي عاوز تنزل مافيش مانع».

## Done

- **The text:** «كتاب عمل اليوم والليلة» of al-Nasa'i's «السنن الكبرى» (OpenITI 2025.1.9, CC BY-NC-SA 4.0; Shamela 8361, ed. Hasan Abd al-Mun'im Shalabi, al-Risala, Beirut, 1st ed., 1421 / 2001), volume 9,
  pages 5 – 419: the file downloaded for [his «فضائل القرآن»](2026-12-27-fadail-nasai.md). 380 chapters, 1,175 texts, 71 passages of the Quran.
- **Backend:** `YAWM_NASAI`, of the kind `ADHKAR`, read at the start from the private folder. No table changed; the database's version stays 1.20.0. The check of the numbers takes one text under two numbers
  («9775/ 9776»).
- **Web:** the fourth book of the adhkar page (`/adhkar?list=yawm`), each hadith in a card with its number, copy, share and print; one search in the four books or in one. The guide of F12 in the 22 languages.

| Compared with, word by word | |
| --- | --- |
| The separate book, ed. Faruq Hamada, 2nd ed., 1406 | two copies of one text (Shamela 6772, JK000735), full of slips of typing |
| «السنن الكبرى», Dar al-Kutub al-Ilmiyya, 1411 / 1991 | two copies of one text (JK000475, ShamAY0033958); the first was compared |
| «السنن الكبرى», Dar al-Ta'sil, on eleven manuscripts | one copy (ShamAY0033997) ⚠ it shares some slips of typing with ours («اعفر لي», «كذالك»): it is not wholly independent |

- **Corrected: 19 places, each supported by another edition**, listed in the file. The one that matters most: «يا محمد بن عبد المطلب» → «يا محمد عبد المطلب» (10764). Four of them take out «البحر الرجز», which the editor
  put between brackets inside the hadith.
- **Left as this edition has it:** where the editions differ and none is plainly a slip («سلمان بن بريدة» 9931, «علي بن الربيعة» 10175, «بحير بن سعيد» 10482, «فقالت (قال)» 10798), and the texts it takes from
  al-Mizzi's «تحفة الأشراف», which the other editions do not have.
- **The order of the book:** 43 chapters are titled «نوع آخر» only. They are shown in their order and are not put under the chapter before them: some of them are about another dhikr, and the choice would be ours.
- **A new line, no word added:** al-Nasa'i's remark on the isnad («خالفه…», «قال أبو عبد الرحمن…») begins its own line in 108 places, where the copy closes the hadith with a quotation mark, which the pages do not show.
- Five texts have no number in the edition and have none here. The page of one chapter is not known. «عونك يا رب على ما بقي», before the first chapter, is left out.

## Checks

| Check | Result |
| --- | --- |
| The file against its copy, word by word | the same words in the same order, but for the corrections and that opening line |
| The passages of the Quran against the mushaf | 71, no difference |
| Every text the API gives against the file | no difference |
| Backend: 138 unit tests, 74 integration tests | passed |
| Web: 154 unit tests, 46 browser tests, lint | passed; the production build too |
| Seen | the book's chapters and a chapter, in Arabic; the search in the four books and a chapter on a phone's width: nothing wider than the screen; the guide in Chinese |

## What it does not prove

- That our copy equals the print: no page of the print was seen. It has no tashkeel, and the page is known for each chapter only.
- al-Nasa'i narrates with isnads and speaks of the weakness of some of them himself; the book is shown whole, with his words and no grade of ours (R15, R19).
- A student of knowledge still has to read it before the public release (§6.6).

## Next

Ibn al-Sunni's «عمل اليوم والليلة» (F12): its two copies are in the private folder already (Shamela 13132, JK000943). al-Nasa'i's «المناقب» (F21) is in the files of «السنن الكبرى». [The plan](../plan/many-books-plan.md), §5.
