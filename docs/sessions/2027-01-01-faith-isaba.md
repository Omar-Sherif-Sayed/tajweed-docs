# The group of faith, the grave and the signs of the Hour, «الاعتقاد» and seventy-five lives of «الإصابة», 2027-01-01 (Claude)

The author: «كمل الأبواب ونزل الكتب اللازمة». Nine subjects, and the two books they and the Companions needed.

| Subject | Code | Group | Stations | Chapters |
| --- | --- | --- | --- | --- |
| «التوحيد» | `tawhid` | faith | 27 | 125 |
| «الإيمان والإسلام» | `belief` | faith | 30 | 158 |
| «القضاء والقدر» | `destiny` | faith | 19 | 62 |
| «الاعتصام بالكتاب والسنة» | `sunnah` | faith | 14 | 42 |
| «الملائكة» | `angels` | faith | 19 | 46 |
| «الجن والشياطين» | `jinn` | faith | 21 | 61 |
| «الأنبياء عليهم السلام» | `prophets` | faith | 30 | 127 |
| «القبر والبرزخ» | `grave` | the hereafter | 14 | 50 |
| «أشراط الساعة والفتن» | `hour` | the hereafter | 35 | 146 |

## The two books

Both come from the OpenITI corpus. Their texts stay in the private folder and the database, never on GitHub.

| Book | Code | Downloaded | What is in the application |
| --- | --- | --- | --- |
| al-Bayhaqi (d. 458) «الاعتقاد والهداية إلى سبيل الرشاد» | `ITIQAD_BAYHAQI` | 3 typings, about 0.6 MB each | Whole: 41 chapters, 1,149 texts, 429 passages of the Quran linked |
| Ibn Hajar (d. 852) «الإصابة في تمييز الصحابة» | `ISABA_IBN_HAJAR` | 4 typings, 9.6 – 10.8 MB each | 75 lives: every one of the 73 names of «الصحابة», al-Hasan and al-Husayn apart, and Umm Salamah in the two entries the book gives her |

- **«الاعتقاد»**: the base typing had lost many hamzas; 153 were put back from the two others. 162 corrections are written in the file.
- **«الإصابة»**: the base is the edition of Dar Hajar, compared word by word with the printings of Dar al-Jil and Dar al-Kutub al-Ilmiyyah. All 75 lives were then read from their first word to their last, and the reading found what the comparison of rare words could not: common words in the wrong place («لحوقا بن» for «بي», «وبني بن» for «بي»), and the beginning of the next man's entry at the end of three lives. 525 corrections are written in the file.
- Two omissions of the typing were filled from both other printings (a passage in the life of Fatima, one in that of Abdullah ibn Salam).
- Six words were corrected by the book itself or by the known text, **against all the typings**: «وثمانين» to «وثلاثين» for the year of Siffin in the life of Ammar (the life of Ali gives 37), «أبي بكر» to «أبي بكرة» (al-Bukhari 2704), «علي بن الحسن» to «الحسين» (al-Baqir), «وحمزة بنت عمرو» to «بن», «أمية» to «أميمة» (the mother of Zaynab, as in the life of Zayd), and a missing «الله» in «رسول الله».
- The typist's commas before «عن» were taken out: they cut the sentences. Signs only, no word.

## Left out, each for its reason

| What | Reason |
| --- | --- |
| The hadith of the seventy-three sects, and the chapters on named sects | For a qualified reviewer (AGENTS §6.6) |
| Ibn Majah, introduction 7 – 9 | Hold narrations graded fabricated |
| Muslim 1/88 and Abu Dawud 42/18, on those who died before Islam | Sensitive: the author is asked |
| al-Bayhaqi's chapters 6 – 10 and 12, on the attributes and the rising over the Throne | The scholars of Ahl al-Sunnah differ on their explanation. They stand in the book, in no subject |
| al-Bayhaqi's 27 and 28, and the other chapters on rulers | His word: no subject on rulers |
| al-Dhahabi's 2 and 4 | Punishments (R24) |
| 17 chapters of «التذكرة», 7 of «أهوال القبور», and chapters whose hadiths are all weak | Tales or weak narrations |

The lives of «الإصابة» speak of the killing of Uthman, the Camel and Siffin in Ibn Hajar's own words. They are shown as they are, in the lives only.

## Found while checking

- Nine marks of ayahs that sunnah.com numbers wrongly were corrected (2:127, 4:40, 4:166, 6:103, 6:110, 17:57, 18:67-68, 43:1-4).
- Ayahs that al-Bukhari writes without a mark were added to 55 stations.
- Each station that «التفسير الميسر» names has its own words to look for; what they gave was read ayah by ayah, and the words that named another matter were taken out.
- The chapter of al-Tirmidhi on the whole of Al Imran was taken out of «أرواح الشهداء», and two chapters of al-Bukhari's tafsir out of «موسى والخضر»: they showed ayahs of other matters.

## Checks

- Backend: the whole run passes, 144 unit and 95 integration tests. Import: 49 subjects, 1,498 stations, 10,770 chapters, no warning; 2,088 marks of ayahs, none left to correct. Afterwards the order of the books of seven Companions was changed (Ibn Hajar before al-Suyuti); the import was read again and GitHub runs the tests on it.
- Every word of both books was compared with the downloaded files by a script that does not read the builder; each difference is a correction written in the file, or stands beside one.
- Web: types, lint, 239 unit tests, 132 page tests. 129 passed at once; the count of the shelves and the order of the books of Abu Bakr were put right and pass. The third, the keyboard in an ayah's sheet, is of the design review and failed in some of its runs and passed in others; six runs on a quiet machine all passed, so it is the load, not this change.
- Each of the 209 new stations opened through the API. Ten pages were looked at in the browser, one in Japanese.
- Not proved: no student of knowledge has read the subjects or the lives.
