# 2026-12-27 — al-Nasa'i's «فضائل القرآن», from his «السنن الكبرى»

The author, on the download of «السنن الكبرى»: «نزّلها». And during the work: «بس مش كل شوية تاخد نسخة backup من ال database، خدها بس لما اطلب منك».

## Done

- «السنن الكبرى» (OpenITI 2025.1.9, CC BY-NC-SA 4.0; Shamela 8361, ed. Hasan Abd al-Mun'im Shalabi, al-Risala, Beirut, 1st ed., 1421 / 2001; 7.7 MB) was downloaded to the private folder. Its book 47 is
  «كتاب فضائل القرآن»: the same book as the two separate copies held back [this morning](2026-12-27-kalim-dawat.md), with the same 62 chapters and 126 hadiths. **It writes «صلى الله عليه وسلم» in every place.**
- **Backend:** `FADAIL_NASAI`, of the kind `VIRTUES`, read at the start from the private folder. No table changed; the database's version stays 1.20.0. A book taken from a larger one may now begin at a number
  other than 1 (its hadiths keep the numbers of the edition, 7922 – 8047).
- **Web:** the book stands on the virtues page beside Ibn Kathir's, each hadith in a card with its number, copy, share and print, and links to its ayahs in the reader. The guide of F29 in the 22 languages.
- **Two things seen on the way and corrected:** the texts a search found stood inside each book, so two books would have shown them twice: they are now one list, each text with its book and its author (two
  books here have one title). A number of four digits widens its circle.
- **A rule:** the database is backed up only when the author asks (AGENTS.md §1). None was made before this import.

| | al-Nasa'i «فضائل القرآن» |
| --- | --- |
| Compared with | the two separate copies (ed. Faruq Hamada, 2nd ed., 1413 / 1992), which are one text typed twice: they differ from each other only in spelling |
| Corrected | four words in five places, where the separate book is right: «المعني», «أن أؤلف», «الآخرتان», «أتيت» (twice); listed in the file |
| Punctuation | the colon the edition writes after «صلى الله عليه وسلم» in the middle of a sentence was taken out in ten places, and seven colons that stood in the wrong place were set right. No word is touched by it |
| Passages of the Quran | 18, from the Tanzil text |
| File | `fadail-nasai.json`, `f683dea1…` |

- **Left as this edition has it**, though the separate book differs: the narrators' names (this edition is right in those looked at: «محمود بن الربيع», «عبد الله بن بريدة», «ربعي بن حراش»), and a line in hadith 8020
  that the separate book repeats.
- **Left out:** the surah and number the editor writes after an ayah: the page shows its own link.

## Checks

| Check | Result |
| --- | --- |
| The copy against the split book, word by word | the same words in the same order, but for the corrections above and the title of the book |
| «صلى الله عليه وسلم» | the 177 of the copy are all in the file |
| The passages of the Quran against the mushaf | no difference |
| Every text the API gives against the file | no difference |
| Backend: 138 unit tests, 74 integration tests | passed |
| Web: 154 unit tests, 45 browser tests, lint, build | passed. In the last whole run one browser test of the dictionary failed: it counted the paragraphs before the page had them. It now waits, and passed when run again |
| Seen | the virtues page, a chapter and a search, in Arabic; a chapter and a search in English on a phone's width: nothing wider than the screen, no error in the console |

## What it does not prove

- That our copy equals the print: no page of the print was seen. It has no tashkeel, and the page is known for each chapter only.
- al-Nasa'i names the narrators and gives no grade, and not everything he narrates is authentic; the book is shown whole, as R15 and R19 decide, and «only authentic» is said of HadeethEnc's part alone.
- A student of knowledge still has to read it before the public release (§6.6).

## Found, not done

Empty or doubled quotation marks left in the punctuation of three books already shown: al-Nawawi's «الأذكار» (about eight places), Ibn Kathir's «فضائل القرآن» (six) and the Muwatta (three). No word is wrong. Done the same day: [the session](2026-12-27-quotation-marks.md).

## Next

The same file holds al-Nasa'i's «عمل اليوم والليلة» (F12) and his «المناقب» with the virtues of the Companions (F21): [the plan](../plan/many-books-plan.md), §5.
