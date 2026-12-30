# The large entries of «معجم البلدان», and its hadiths checked, 2026-12-31 (Claude)

The author, on [the first 60 entries](2026-12-30-buldan-yaqut.md): «يفضل» (Yaqut stays). He asked for every hidden sentence, for every hadith of the book left without a source, whether each is found and authentic, online and in our own books, «وبعدين أبدأ بقيت البلاد».

## What entered

- **23 entries**, so 83 now, 522 texts. No table changed. The first 60 are the same letter for letter.
- Compared with the two other copies; 10 more slips corrected where both agree (29 in all). 20 more ayahs marked (24 in all).

| Station of the lands | New entries |
| --- | --- |
| 1 · 4 · 6 | الطائف، نجد · حلب، دمشق · البحرين |
| 7 · 9 | مصر، الإسكندرية، بحر القلزم، القلزم، النيل · البصرة، الكوفة، الموصل، واسط |
| 10 · 12 | أصبهان، إصطخر، الري، السوس · بحر الهند، تبت |
| 14 · 16 | سوسة، المهدية · أنقرة |

## What is hidden (R23), and what stayed out

- **19 passages more** (33 in all), the places only: wine (حلب 2, النيل 2), indecent words (أصبهان 2, البصرة 1, حلب 1, دمشق 1, الكوفة 1, مصر 1, الموصل 1, واسط 2), an accusation against a Companion (البصرة 1), satire that insults a whole people (دمشق 1, مصر 1), and in الكوفة an extreme narration on its mosque and the verses of a Rafidi poet.
- **Left out whole**: رومية (Yaqut himself says that what he copies cannot be), ميورقة (almost all of it one man who likened Allah to His creation and insulted the imams), الأردن (the halves of its verses are out of place in all the copies), and two later sections of البصرة: its quarters, and what was said against it.

## The hadiths

Looked up in our 45,350 hadiths and the private books, and on the pages of Dorar. What each scholar said was told to the author by name; nothing of it stands in the application beside the book (R15).

| Place | What was found |
| --- | --- |
| أحد | Its first words are in the two Sahihs; the gate of Paradise and of the Fire is weak (al-Albani, al-Suyuti) |
| خراسان | The Dajjal: al-Tirmidhi 2237, Ibn Majah 4072. The banner that is not turned back: not found in these words |
| الشأم | The long hadith of Ibn Hawala is authentic (al-Albani); that of Abu Umama is very weak, and its meaning is in Abu Dawud 2483 |
| فارس | Its second half is in the two Sahihs in meaning (al-Bukhari 4897, Muslim 2546); the first was not found |
| الفسطاط | Found in the dictionaries of rare words only, without a chain |
| مرو | Ahmad and al-Dhahabi: rejected; Ibn Hajar alone: hasan |
| الإسكندرية | Not found |
| مصر · دمشق | The meaning is in Muslim 2543; Muslim 2937 |

**Seven entries are read and wait for the author**, because hadith scholars called a narration in them false or baseless: مكة (its heat: al-Uqayli), المدينة (the prayer on leaving Mecca: Ibn Abd al-Barr, Ibn Hazm), صنعاء (the cities of the Fire: Ibn al-Qayyim, Ibn al-Jawzi, al-Albani), تركستان (Ibn al-Jawzi, al-Albani), and المقدس، الكعبة، زمزم, which hold many narrations without a source. The question to him: hide such a narration behind the phrase of R23, or leave it as the book has it. R23 names ugly passages only, so it is his to widen.

## Left

- ✔ [The seven above](2026-12-31-buldan-false-narrations.md) came the same day («أخفيها»); then the rest of the book.

## Checks

- **The data**: all 83 chapters of the API equal the file, and the file equals the download but for the corrections and the hidden passages; all 157 stations answer as listed.
- **Backend**: 138 unit and 91 integration tests and the static checks.
- **Web**: types, lint, 178 unit tests. 63 browser tests: 62 passed; the test of playback through a broken source did not find the audio back within its minute. Alone it passed 3 times of 4; the audio servers were answering in 5 to 15 seconds at the time, and nothing of the player was changed. Looked at: the station of Egypt, the list and الكوفة, in Arabic.
