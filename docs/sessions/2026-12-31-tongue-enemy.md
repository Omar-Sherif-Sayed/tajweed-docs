# «حفظ اللسان» in place of the book «الصمت», and patience when meeting an enemy, 2026-12-31 (Claude)

After [the reading of «الصمت»](2026-12-31-patience-samt.md). The author's word: only what is established of it may enter, the doubtful may not; is there another scholar's book in its place; add the station of meeting an enemy, and tell him of the unjust rulers, which will most likely stay out.

## «الصمت وآداب اللسان» stays out

A religious book enters whole or not at all (AGENTS §6.10, R23), so its weak narrations could not be taken out of it. What is established of its hadiths is in the hadith books of the application, with a source and a grade, and is shown from there.

## The new subject «حفظ اللسان» (`tongue`, group «الأخلاق والآداب»)

- 19 stations, 96 chapters, opened by 50:18. Six stations were moved out of «حسن الخلق» (guarding the tongue, truth and lying, what does not concern one, backbiting, the two-faced, insult and curse); thirteen are new: good words, making sure before telling, keeping a promise, mocking people, who calls his brother a disbeliever, insulting the dead, indecent speech, false witness, praise to the face, quarrelling, affected speech, keeping a secret, joking.
- «حسن الخلق» is now 12 stations: eleven it had and «إصلاح ذات البين», new. Each of the two leads to the other.
- **The rule of its choice:** a chapter was read before it was listed, and one that rests on weak hadiths was left out (Abu Dawud's on promises and on telling what was said; al-Tirmidhi's on quarrelling; Ibn Majah's, which have no grade here).
- **Grades of the 171 hadith entries** shown from the hadith collections (routes of one hadith counted apart): 105 of the two Sahihs, 35 graded sahih or hasan, 25 called sahih or hasan by al-Tirmidhi, 2 weak (behind their button, in chapters whose other hadiths are established), 4 without a grade. The hadiths inside the scholars' books, the Muwatta and al-Darimi are not in this count.

## «الصبر عند لقاء العدو», in «الصبر والشكر»

Five chapters of al-Bukhari, Muslim, Abu Dawud and al-Darimi, and seven ayahs whose tafsir speaks of patience then. The ayahs that give rulings of fighting (such as 8:65-66) are not in it. The subject now has 16 stations.

## Unjust rulers: not added

Read for the author: the chapters of al-Bukhari (92/2, 93/4) and Muslim (33/8, 33/11, 33/12), al-Nawawi's «شرح مسلم» (vol. 12, pp. 222 – 243) and Ibn Hajar's «فتح الباري» (vol. 13, pp. 7 – 8). The hadiths are authentic; the scholars add conditions and report a difference. It stays with a qualified reviewer, as the plan says.

## Books looked at in place of «الصمت»

| Book | What was seen |
| --- | --- |
| al-Nawawi, «الأذكار», its chapters on guarding the tongue | In the application already; 13 of its chapters are in the new subject. He names the source of a hadith and says when it is weak |
| al-Dhahabi, «الكبائر», the short text (ed. Mashhur Hasan) | 76 great sins, among them lying, tale-bearing, cursing, false witness and quarrelling. Of about 344 narrations, some 123 are given to one or both of the two Sahihs, and he says of a few that they are weak. A count by words, not a judgement. The long printed text is another one |
| Ibn Hibban, «روضة العقلاء» | Sayings and nearly 400 pieces of verse; about 71 mentions of the Prophet ﷺ |
| Ibn Abd al-Barr, «أدب المجالسة وحمد اللسان» | About 6,400 words, mostly sayings on eloquence |

None was added. The files, and the two commentaries (40 MB), came from OpenITI on GitHub and stay on this machine.

## Checks

- Backend: `check integrationTest`, 138 unit and 91 integration tests, none failed. In a first run one test failed: a station listed a scholar's book before the hadith books. The order was corrected and everything was run again.
- Web: types and lint clean, 178 unit tests, 63 page tests, all passed.
- `check-topic-marks.py`: 357 marks in 1,230 chapters, none left to correct. The ayahs quoted without a mark in the new stations were searched for by letters and listed in `quoted` (2:283, 4:114, 8:1, 19:54, 25:72, 49:9, 49:11).
- The import wrote 16 subjects, 266 stations and 2,083 chapters. The page of «حفظ اللسان» and the station of the enemy were looked at on a phone's width (390 px).
- Not proved: that each hadith is authentic beyond the grade its source gives; a student of knowledge has not read the subject.
