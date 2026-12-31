# A second explanation beside each, and eight subjects, 2027-01-01 (Claude)

After [the explanations of the six books](2027-01-01-four-sunan-explanations.md), in the order he asked for: the letters, then all the books of hadith, then the subjects.

## The second commentaries (step 4 of [the plan](../plan/hadith-explanations-plan.md))

| Collection | Book | Author | Passages | Hadiths it explains | Words a print confirms, before the corrections |
| --- | --- | --- | --- | --- | --- |
| al-Bukhari | «التوشيح شرح الجامع الصحيح» | al-Suyuti (d. 911) | 3,649 | 3,591 | 92.1% (two scans) |
| Muslim | «الديباج على صحيح مسلم» | al-Suyuti | 2,110 | 5,416 | 89.0% (three scans) |
| at-Tirmidhi | «قوت المغتذي» | al-Suyuti | 1,105 | 1,135 | 94.1% (three scans) |
| Abu Dawud | his notes on the Sunan, «تهذيب السنن» | Ibn al-Qayyim (d. 751) | 431 | 484 | 97.5% (four scans of «عون المعبود» and another copy) |
| Ibn Majah | «مصباح الزجاجة», «إنجاح الحاجة», «ما يليق من حل اللغات», each note marked | al-Suyuti, Abd al-Ghani al-Mujaddidi, Fakhr al-Hasan al-Kankuhi (d. 1315) | 2,078 | 2,064 | 85.6% (three scans, one of them the lithograph) |
| an-Nasa'i | «زهر الربى على المجتبى» | al-Suyuti | 1,010 | 991 | 97.2% (three scans) |

30,302 hadiths of the six books have an explanation now, 13,179 of them two or more. The two stand under each other by the years their authors died.

**Found and put right**

- «زهر الربى»: the digital copy joined the notes to the wrong hadith at about seventy cuts of a page, and wrote some of them twice. Each piece was put where the prints have it (`sharh_zahr.py`). A whole page on the first hadith of the book of Jumu'ah (1367) was missing: it was read from two prints.
- «التوشيح»: al-Bukhari's own words under his chapter titles were taken for al-Suyuti's; they are out. The copy drops the mim of the letters' names («الهملة» for «المهملة»): put back.
- «الديباج», «قوت المغتذي»: numbers of pages, ayahs and hadiths the editors put into the text, the title pages, the editors' own closing words and the copyists' are out. A leaf is lost from «قوت المغتذي» itself at hadiths 2154 – 2156, in every scan of it: the place is marked «...».
- About ninety notes whose number is wrong in the copies were joined to the hadith whose words they explain, one by one.

## The subjects

| Subject | Code | Stations | Chapters |
| --- | --- | --- | --- |
| «الزكاة والصدقة» | `charity` | 56 | 401 |
| «الحج والعمرة» | `hajj` | 85 | 997 |
| «الموت والجنائز» | `funerals` | 54 | 463 |
| «عيادة المريض» | `sickness` | 16 | 60 |
| «الطعام والشراب» | `food` | 40 | 395 |
| «النوم» | `sleep` | 21 | 88 |
| «السفر» | `travel` | 24 | 149 |
| «أسباب النزول وعلوم القرآن» | `revelation` | 18 | 193 |

Every chapter of the books on each subject was read by its title and either put in a station or left out for a reason. The eighth approved item was food, sleep and travel together; each has its own books and chapters, so they are three subjects.

**Left out:** every chapter whose hadiths are all graded weak; the Kharijites (Muslim 12/47 – 49), the jizya and the tithe of non-Muslims, and the prayer over those killed by a penalty (R24); the chapters on nabidh and its vessels, which a reader today may take for wine (R22): the prohibition of wine is in, whole; narrations their own author calls weak (al-Bayhaqi on what is said when paying zakat). Dreams wait for his word on the subject «الرؤيا».

38 marks of ayahs in 19 chapters named a neighbour of the ayah written beside them, most in at-Tirmidhi's book of tafsir: corrected in `marks`.

## Checks

- Backend: 141 unit tests and 95 integration tests. One failed at first (a scholar's book must come last in its station); the list was put in order and the subjects' tests passed with the whole check. Import: every link of the twelve commentaries joined, 30 subjects, 742 stations, 5,905 chapters, no warning; 1,359 marks of ayahs, none left to correct. `pack-books.py --check`: 57 books, 120 MB, all there and right.
- Web: types, lint, 218 unit tests, 70 page tests (one counts the subjects: 22 became 30, corrected and passed). Every one of the 314 new stations opened through the API; four pages looked at at the width of a phone (390), nothing moves sideways.
- Not proved: the scans' own reading is imperfect, and a word none of them confirms was judged from its sentence and by whether the other books of hadith know it. The two commentaries with the lowest numbers, «شرح سنن ابن ماجه» and «الديباج», deserve a student of knowledge's reading first. None has read these explanations or subjects.
