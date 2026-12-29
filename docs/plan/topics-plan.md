# The topics — «أبواب العلم» (proposal, 2026-12-29)

⏸ **A proposal under discussion. The author asked for the prototype (2026-12-29, «ممكن تبدأ تمام بالنموذج»); the rest is not approved, and no code of the applications and no table is changed.** The author, 2026-12-29: a new
section in which every subject (prayer, the heavens, the Day of Judgement, Paradise, the Fire …) gathers what the Quran, the
Sunnah, the Companions, the Caliphs and the scholars say of it, each with its source; subjects that meet are linked; every new
book adds to it in its right place. Also more books of more scholars, a start on the four Lives, and a design with diagrams
and charts that people of every age like to come back to.

## 1. What we hold (counted in the database, 2026-12-29)

| Source | Chapters or subjects | Texts |
| --- | --- | --- |
| The hadith collections of sunnah.com | 15,588 chapters | 45,350 hadiths |
| al-Muwatta and al-Darimi | 2,077 | 5,437 |
| The 16 books of adhkar, duas, ruqyah, virtues and Names | 2,856 | 10,267 |
| HadeethEnc | 493 subjects | 3,574 hadiths |
| Quran | — | 6,236 ayahs, with the root of each word, and 7 tafsirs |

A first search of the chapter titles alone: prayer 923 at sunnah.com, 155 in al-Muwatta and al-Darimi, 94 in the other books; the
Resurrection 106, 9, 1; Paradise 86, 19, 4; the Fire 87, 14, 3; the heavens 38, 6, 7. ⚠ Raw numbers: a title may have the word in
another meaning, and some collections repeat others.

## 2. The rule proposed: the scholar's own chapter decides, not a word search and not an AI model

- **Hadith and books:** a text enters a subject because its author put it in a chapter on that subject. We only say which chapters
  belong to which subject; that list is ours, it is written in a file, and it is reviewed.
- **Why not a word search:** Surat at-Takwir is about the Resurrection and has none of its usual names in it; and the root of
  «السماء» in our data is also the root of «اسم», so it brings the Basmala.
- **Quran:** the ayahs the scholars quote in the chapters of the subject, and a named printed index of the Quran's subjects (☐ to be
  found and its rights checked). Places of a word are shown apart, called what they are: places of the word.
- **Order inside a subject:** Quran · hadith · the Caliphs · the other Companions · their followers · the scholars by year of death.
- **Nothing is copied:** a text stays in its book and the subject points to it, so a text may stand in several subjects.
- **A new book:** sorting its chapters into the subjects becomes one more step of adding a book.

## 3. Order proposed

1. The plan in detail and a clickable prototype of one subject, the Day of Judgement, linked to Paradise and the Fire. No code.
2. After the author's yes, and his yes to the exact tables: that subject, then prayer (the largest), then the heavens.
3. The Lives beside it: the prophets first (Ibn Kathir's «قصص الأنبياء»), and al-Nasa'i's «المناقب» for the Companions.
4. Books chosen for the subjects that lack them.

## 4. Open for the author

The name of the section · which hadiths open first (proposed: the two Sahihs and what its source grades sahih or hasan, the rest
with its grade by a button) · the Seerah as a fifth part of the Lives · the first books.

## 5. The prototype (2026-12-29)

`python -X utf8 docs/design/prototypes/tools/build_topics.py` fills [`topics.template.html`](../design/prototypes/topics.template.html)
from the database. ⚠ The page holds the books' texts, so it is written to the private folder
`ai-agent-workspace\Tajweed\prototypes\topics.html` and never to GitHub.

Three subjects are real and linked: the Day of Judgement (13 stations, 153 hadiths), Paradise (35, 86) and the Fire (11, 74).

- **The list of subjects** in 11 groups, a search, and «باب اليوم», the same for everyone on a day.
- **A subject** is a path of stations. The Day of Judgement follows al-Bukhari's own order in «كتاب الرقاق», from «سكرات الموت» to
  «الحوض»; «الشفاعة» comes after them from al-Tirmidhi, who has a chapter on it. Beside the path: the linked subjects as a branch, the
  places of its names in the 114 surahs, and how much comes from each book.
- **A station**: the ayahs with «التفسير الميسر», then each book under its own chapter title, one text of each chapter (the shortest) or
  all of them. A hadith its source grades weak is folded away with its grade.
- Larger letters, night, and the place reached is kept on the device.
- Not in it: listening to a subject's ayahs, sharing, the children's form, English.

**What it showed.** The chapters alone give the Day of Judgement only 11 places of the Quran, though its names alone stand in many
more. The Quran part needs a printed index of its subjects by a known scholar (☐ to be found), or it stays thin.

Checked: all 59 stations open and hold texts, nothing moves sideways at 320 px, no error in the console; looked at on 1440 and
390 px, day and night.

## 6. Every subject the sources can cover (74 in 11 groups)

The number is that of the texts found by the names of the chapters and subjects, **raw, before any review**
([the rules](../design/prototypes/tools/topics_subjects.py), [counted by](../design/prototypes/tools/count_topics.py)).

| Group | Subjects |
| --- | --- |
| الإيمان | الله جل جلاله: أسماؤه وصفاته 437 · التوحيد 177 · الإيمان وشعبه 419 · الشرك والنفاق 184 · الملائكة 123 · الجن والشيطان 143 · الرسل والأنبياء 390 · القضاء والقدر 271 |
| الخلق والكون | بدء الخلق 142 · السماوات 139 · الشمس والقمر والنجوم 333 · المطر والريح 314 · الأرض والبحر والجبال 117 · الحيوان والنبات 615 · خلق الإنسان 33 |
| الموت والآخرة | الموت 155 · القبر والبرزخ 310 · علامات الساعة والفتن 556 · يوم القيامة 248 · الشفاعة 67 · الجنة 463 · النار 436 |
| العبادات | الطهارة والوضوء 1109 · الصلاة 3428 · الجمعة والعيدان 746 · قيام الليل 802 · الزكاة والصدقة 666 · الصيام ورمضان 980 · الحج والعمرة 1591 · الذكر والدعاء 2309 · الجنائز 937 |
| القرآن | فضل القرآن وأهله 938 · أسباب النزول 740 · قصص القرآن 100 · جمع القرآن والقراءات 509 |
| القلب والتزكية | التوبة والاستغفار 333 · الإخلاص والنية 132 · الصبر والشكر 137 · التوكل واليقين 20 · الخوف والرجاء 68 · الزهد والدنيا 485 · محبة الله ورسوله 46 · اللسان والغيبة 244 |
| الأخلاق والآداب | حسن الخلق 513 · الأخلاق المذمومة 226 · السلام والاستئذان 449 · الطعام والشراب 977 · اللباس والزينة 594 · النوم والرؤيا 530 · السفر 403 |
| الأسرة والناس | بر الوالدين وصلة الرحم 175 · الزواج 564 · الأولاد وتربيتهم 386 · المرأة 1181 · الجار 55 · اليتيم والمسكين 87 · الأخوة والصحبة 283 · عيادة المريض 255 |
| المال والحقوق | البيع والتجارة 1000 · الربا والدين 196 · الكسب والرزق 59 · الأيمان والنذور 430 · الميراث والوصية 499 · القضاء والشهادة 306 |
| السيرة والتاريخ | السيرة النبوية 1905 · الهجرة والغزوات 645 · الشمائل 60 · الصحابة 898 · آل البيت وأمهات المؤمنين 195 · مكة والمدينة والأقصى 440 |
| العلم والحياة | العلم 541 · الطب والرقية 298 · الأيام والشهور المباركة 172 · الدعوة والنصيحة 116 |

**Thin today, waiting for books:** التوكل واليقين, خلق الإنسان, محبة الله ورسوله, الجار, الكسب والرزق.

**Left for a qualified reviewer** (AGENTS §6.6, §8.11): the penalties, war and rule, the sects, the disputes between the Companions.
The subjects of worship and dealings show what the books say; they are not fatwas.

## 7. Tables — a draft for discussion, not a request yet

One place for the subjects and their stations, one for the links between subjects, and one that says which chapter of which book, or
which ayahs, belong to a station. No text is stored twice. The exact names and columns come with the request for the author's yes.
