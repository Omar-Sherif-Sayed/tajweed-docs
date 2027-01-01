# Clothing, marriage, divorce, freeing slaves, 2027-01-01 (Claude)

After [purity, Friday and night prayer](2027-01-01-purity-friday-night.md). Clothing and marriage were the next subjects of [the plan](../plan/topics-plan.md). Divorce, the rulings of slaves and the marrying of the young were to be left out and told to the author; he answered in the middle of the work that they be left to its end but added and not forgotten («ماشي سيبهم لأخر الشغل - بس ضيفهم»).

| Subject | Code | Stations | Chapters | Hadiths shown |
| --- | --- | --- | --- | --- |
| «اللباس والزينة» | `clothing` | 86 | 565 | 1,438 |
| «الزواج والأسرة», with the marrying of the young | `marriage` | 85 | 475 | 1,117 |
| «الطلاق والعدة» | `divorce` | 43 | 269 | 709 |
| «العتق وحقوق المملوك» | `emancipation` | 35 | 206 | 510 |

The titles of every book on these subjects in the six collections, Malik and al-Darimi were read and placed, or left out for a reason. The chapters of the later scholars stand last in each station: al-Nawawi, Ibn al-Qayyim, al-Dhahabi, Ibn Rajab. Where the scholars differ the chapters of each view stand together: the red garment, tanned skins, the iron ring, marrying in ihram, how many feeds of milk forbid, the one who is divorced for good and her home and spending.

**Left out**

- Chapters whose hadiths are all graded weak.
- Chapters about punishments (R24), such as the one who marries his father's wife.
- «نشوز المرأة» of al-Dhahabi, which holds a narration he himself gives with «ويروى»; Ibn al-Qayyim's chapters on a wife's service and others of his that were not read to their end.
- Al-Bukhari's chapter on steeped dates at a wedding (R22).

## Found while checking

- Six marks of ayahs corrected: «وإن خفتم أن لا تقسطوا في اليتامى» is 4:3 (marked 4:1, twice), «إن كنتن تردن الله ورسوله» 33:29, the wedding sermon's «وقولوا قولا سديدا» 33:70 (twice), «إنما أموالكم وأولادكم فتنة» 64:15. The last two ayahs share their words but for one vowel, so only `--twins` shows it.
- **Ayahs that stand in braces without a mark.** Al-Bukhari opens many chapters with an ayah, and sunnah.com marks only some of them, so a station could quote an ayah and not show it. A private script (`tajweed-unmarked.py`) lists them. The ayah was added to 15 new stations and to six older ones: «صلاة الخوف», «أرذل العمر», «التجارة», «كلوا من طيبات ما رزقناكم», «حسن الصوت والتغني بالقرآن», «في كم يقرأ القرآن». An ayah of which a chapter only explains a word was left as it is.
- 179 chapters whose title shares no word with their hadiths were read by title and first hadith. None was in a wrong place.

## Checks

- Backend: the whole run passes, 141 unit and 95 integration tests; the ayahs of 21 stations were written after it, and the subjects' tests passed again on the final list. Import: 37 subjects, 1,172 stations, 8,961 chapters, no warning; 1,764 marks of ayahs, none left to correct.
- Web: types, lint, 221 unit tests, 70 page tests (the count of subjects, 33 to 37).
- Every one of the 1,172 stations of the 37 subjects opened through the API. Five pages were looked at in the browser.
- Not proved: no student of knowledge has read the subjects. Divorce, slaves and the marrying of the young need one most.
