# Purity, Friday and the two Eids, night prayer, 2027-01-01 (Claude)

After [the last eight approved](2027-01-01-second-commentaries-subjects.md). He lets subjects be added without asking first, when they suit; asked whether to begin with purity and wudu: «كمّل».

| Subject | Code | Stations | Chapters | Hadiths shown |
| --- | --- | --- | --- | --- |
| «الطهارة والوضوء» | `purification` | 88 | 972 | 2,299 |
| «الجمعة والعيدان» | `friday` | 54 | 341 | 699 |
| «قيام الليل والوتر» | `night-prayer` | 39 | 228 | 719 |

Every title of the books on these subjects was read and placed, or left out for a reason. Where the scholars differ the chapters of each view stand together: wudu after touching, after camel meat and after what fire has cooked; the three ways of the woman with lasting bleeding; qunut before and after the bow; the ghusl of Friday as a duty and as an allowance.

**Left out:** chapters whose hadiths are all graded weak; wudu with nabidh (R22), except al-Bukhari's own «لا يجوز الوضوء بالنبيذ ولا المسكر»; the chapters of al-Darimi that are about marriage, not purity, and those on the shortest and longest days of the menses, which are fatwas on single cases.

## Found while checking

- **Ayahs that begin with the same words.** `tools/check-topic-marks.py` compares the words, so it cannot see a wrong mark between two ayahs that share them: the night hadith of Ibn Abbas says «إن في خلق السموات والأرض … حتى ختم السورة» (3:190) and sunnah.com marks 2:164. `--twins` lists such marks. 91 were read in their hadiths and 12 corrected in `marks`, eight of them in the older subjects.
- **Hadiths under a neighbour's title.** The subjects of the same day had been placed by their titles alone. A private script (`topic_misplaced.py`) lists the chapters whose title shares no word with their hadiths: 155 in the new subjects and 429 in the thirty older ones were read by the title and the first hadith. None was in a wrong place. It cannot show a chapter of which only a part is misplaced.
- Muslim's first hadiths of Friday and of the Eids have an empty title at sunnah.com, «باب { ... }». The web leaves the empty braces out (`chosenTitle`).

## Checks

- Backend: the whole run passes, 141 unit and 95 integration tests; two chapters of Friday were moved to another station after it began, and the subjects' tests passed again on the final list. Import: 33 subjects, 923 stations, 7,446 chapters, no warning; 1,583 marks of ayahs, none left to correct.
- Web: types, lint, 220 unit tests, 70 page tests (the count of subjects, 30 to 33).
- Every one of the 181 new stations opened through the API; the largest is 269 KB. Three pages were looked at in the browser.
- Not proved: no student of knowledge has read the subjects.
