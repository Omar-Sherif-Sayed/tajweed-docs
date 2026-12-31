# «جامع العلوم والحكم», and four subjects of the heart and of character, 2026-12-31 (Claude)

The second part of the author's word before sleeping ([first part](2026-12-31-tashrih-human-medicine.md)): the books and the subjects go on without waiting for him.

## The book (Ibn Rajab al-Hanbali, d. 795)

- **The author** is one of the great scholars of hadith and of the Hanbali school; two of his books were here already. The book explains fifty hadiths: the forty-two of al-Nawawi and eight he added.
- **In the application:** the author's foreword and the 50 hadiths, 51 chapters, 3,673 texts, 186,090 words, 742 passages of the Quran linked. On a new shelf of the library, «شروح الحديث», and on his page in «السير». Code `JAMI_ULUM`, file `jami-ulum.json` in the private folder. Edition: al-Arna'ut and Bajis, al-Risala, seventh printing 1422.
- **The text:** four copies of the OpenITI corpus compared; 175 corrections, each written in the file. An independent script read the downloaded base and the finished file and met no other difference. The editors' notes and takhrij are not in it.
- It is a religious book: whole, nothing hidden, nothing of ours beside it (R19).
- **Not proved:** it was read by its differences, its odd places and searches, not page by page.

## The four subjects

| Subject | Group | Stations | Hadiths shown |
| --- | --- | --- | --- |
| «الإخلاص والنية» (`intention`) | «القلب والتزكية» (new on the page) | 7 | 83 |
| «التوبة والاستغفار» (`repentance`) | the same | 11 | 132 |
| «الزهد والدنيا» (`zuhd`) | the same | 12 | 219 |
| «حسن الخلق» (`character`) | «الأخلاق والآداب» (new on the page) | 17 | 287 |

- The chapters are the scholars' own; their hadiths were read against the chapter's title, and what did not belong was taken out.
- **The ayahs al-Bukhari and others quote in a chapter's title or opening words, or in its hadiths, often have no mark in the source.** They were searched for by letters in every chapter of the four subjects and listed in `quoted` (`17:84` opens «الإخلاص والنية»). A wrong mark of Ibn Majah (74:55 for 74:56) stands in `marks`.
- The second shelf comes from «التفسير الميسر» by its words; every ayah found was read, and the wrong ones left out.
- «قبول توبة القاتل» shows the chapters of both views, as the sources have them; none is preferred.
- Ibn Rajab's fourth hadith also stands in «خلق الإنسان», and his forty-seventh in «الطب والمرض».
- The page shows 14 subjects, 236 stations and 1,968 chapters. `tools/check-topic-marks.py`: 352 marks in 1,141 chapters, none left to correct.

## Looked at, and not taken in

- **Ibn al-Qayyim «عدة الصابرين»**: the clean copies all go back to one old printing without hamzas or punctuation, and two of them dropped the prayer on the Prophet ﷺ nearly everywhere; the copy of the critical edition is a machine reading of a scan that says itself it is not final. It waits for a better copy.
- **«الداء والدواء» and «تحفة المودود»** (Ibn al-Qayyim): each has chapters in explicit words, and a religious book is whole or absent. They wait for the author.
- **«رياض الصالحين»** is here already, from sunnah.com.

## Checks

Backend 138 unit and 91 integration tests; web 178 unit tests, lint, and 63 page tests: 61 passed in the full run, made while the backend's tests ran; the other two (the seek bar, an early search) failed there and passed alone afterwards, and touch nothing changed here; the book's API against its file; the pages at a phone's width.
