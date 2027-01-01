# The topics — «أبواب العلم» (proposal, 2026-12-29)

✔ **The first three subjects are built (2026-12-29, the author: «موافق، ابدأ»): the Day of Judgement, Paradise and the Fire, on the backend and the web ([session](../sessions/2026-12-29-topics.md)). The scholars' chapters joined them the same day ([session](../sessions/2026-12-29-books-of-the-hereafter.md)). ✔ Prayer, the same day ([session](../sessions/2026-12-29-prayer.md)). ✔ The heavens, the same day ([session](../sessions/2026-12-29-heavens.md)). ✔ The books of batch B, 2026-12-30: 42 of their chapters ([session](../sessions/2026-12-30-books-of-the-prophets.md)). ✔ Three more, 2026-12-30 (the author: «شوف ايه أقسام تمشي عندنا وحطها»): «الأرض والبحر والجبال», «التجارة والصناعات والمعادن», «البلاد والمدن», with the parts and the maps of «نزهة المشتاق» ([session](../sessions/2026-12-30-manazir-lands.md)). ☐ Next: the other subjects.** The author, 2026-12-29: a new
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
- **Where the scholars differ** (added with prayer, 2026-12-29), the chapters of every view are listed: look for the titles «من رأى», «من كره»,
  «الرخصة في», «ترك ذلك» in every book before a subject is finished. A list with one side only would say which is right.
- **The ayahs' marks are checked** (added with the heavens, 2026-12-29): sunnah.com's numbers are sometimes wrong. `tools/check-topic-marks.py` of
  the backend is run after every new subject, and what it finds goes into `marks` of `topics.json`. With `--twins` it lists the marks whose words stand in another ayah too; these are read by eye ([session](../sessions/2027-01-01-purity-friday-night.md)).
- **Quran:** the ayahs the scholars quote in the chapters of the subject, and a second shelf from the tafsir
  (§7; no usable printed index was found). Places of a word are shown apart, called what they are: places of the word.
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

- **The number in a key** (2026-12-31, [session](../sessions/2026-12-31-tashrih-human-medicine.md)): for «سنن الدارمي» and the «الموطأ» the second number is `hadith_section.number_in_book`,
  not `position`. Six keys had it wrong; every key of the two books is compared by the title of its chapter.

- **An ayah without a mark** (2026-12-31, [session](../sessions/2026-12-31-jami-ulum-heart.md)): the openings of al-Bukhari's chapters quote ayahs that the source does not mark, so nothing
  finds them. They are searched for by letters in every chapter of a new subject and listed in the station's `quoted`.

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

✔ Added 2026-12-31: «خلق الإنسان» and «الطب والمرض» ([session](../sessions/2026-12-31-tashrih-human-medicine.md)); «الإخلاص والنية», «التوبة والاستغفار», «الزهد والدنيا» and «حسن الخلق» ([session](../sessions/2026-12-31-jami-ulum-heart.md)); «الصبر والشكر» ([session](../sessions/2026-12-31-patience-samt.md)); «حفظ اللسان» ([session](../sessions/2026-12-31-tongue-enemy.md)); «السلام والاستئذان» ([session](../sessions/2026-12-31-kabair-greeting.md)); «تلاوة القرآن وتجويده» ([session](../sessions/2026-12-31-recitation-search.md)); «العلم وفضله» and «بر الوالدين وصلة الرحم» ([session](../sessions/2026-12-31-knowledge-kin-tv.md)); «الذكر والدعاء» and «الصيام ورمضان» ([session](../sessions/2026-12-31-remembrance-explanations.md)); the station «تحريم سب الصحابة» ([session](../sessions/2026-12-31-hadith-explanations.md)).

✔ Added 2027-01-01: «الزكاة والصدقة», «الحج والعمرة», «الموت والجنائز», «عيادة المريض», «الطعام والشراب», «النوم», «السفر», «أسباب النزول وعلوم القرآن» ([session](../sessions/2027-01-01-second-commentaries-subjects.md)).

✔ Added 2027-01-01 as well: «الطهارة والوضوء», «الجمعة والعيدان», «قيام الليل والوتر» ([session](../sessions/2027-01-01-purity-friday-night.md)); «اللباس والزينة», «الزواج والأسرة», «الطلاق والعدة», «العتق وحقوق المملوك» ([session](../sessions/2027-01-01-clothing-family.md)).

✔ Added 2027-01-01, third time: «الأولاد وتربيتهم», «البيوع», «الربا والديون» ([session](../sessions/2027-01-01-children-sales-debts.md)).

✔ Added 2027-01-01, fourth time: «التوحيد», «الإيمان والإسلام», «القضاء والقدر», «الاعتصام بالكتاب والسنة», «الملائكة», «الجن والشياطين», «الأنبياء», «القبر والبرزخ», «أشراط الساعة والفتن» ([session](../sessions/2027-01-01-faith-isaba.md)).

✔ Added 2027-01-02: «الأيمان والنذور», «الميراث والوصية», «القضاء والشهادة», «الإجارة والشركة», «الهبة والوقف», «المظالم واللقطة», «الخوف والرجاء والتوكل», «الجار والصحبة», «المرأة», «الدعوة», «الأيام والشهور», «الشمس والقمر والمطر», «الحيوان والطير» ([session](../sessions/2027-01-02-subjects-causes-books.md)).

**Thin today, waiting for books:** التوكل واليقين, محبة الله ورسوله, الجار, الكسب والرزق.

**Left for a qualified reviewer** (AGENTS §6.6, §8.11): the penalties, war and rule, the sects, the disputes between the Companions.
The subjects of worship and dealings show what the books say; they are not fatwas.

## 7. The Quran part: what was looked for (2026-12-29)

No printed index of the Quran's subjects by a known scholar, open to use, was found.

| Looked at | Result |
| --- | --- |
| [Quranpedia's index](https://quranpedia.net/topics), 1,521 subjects, a file to download | Free to use in applications, but no page says who sorted the ayahs: not usable under AGENTS §6.10 |
| [QUL's ayah topics](https://qul.tarteel.ai/resources/ayah-topics/45), CC BY 4.0 | The page names no source for the sorting: the same |
| «تفصيل آيات القرآن الحكيم», Jules La Beaume, translated by Muhammad Fuad Abd al-Baqi | A French author, and a review says he forced ayahs into subjects and missed many. Not proposed |
| «الفهرس الموضوعي لآيات القرآن الكريم» (Muhammad Mustafa Muhammad) and other modern ones | Their rights are not known to be open; a letter would be needed |

**Proposed instead, from what we hold, as two shelves that are never mixed:**

1. **The ayahs a scholar quotes in his chapter on the subject.** 512 chapter headings of al-Bukhari hold ayahs (793 different ones).
   Riyad as-Salihin opens many chapters with ayahs, but sunnah.com's copy does not give them: its text would come from another copy
   (☐ a download, when the author says).
2. **The ayahs whose explanation in «التفسير الميسر» names the subject**, called exactly that, each beside its explanation.
   Measured for the Day of Judgement: 587 ayahs in 82 surahs, among them 14 of at-Takwir, which a search of the Quran's own words misses.
   ⚠ Not a complete index and never called one: it misses al-Qari'ah, and some explanations name the day only in passing.

## 8. The tables (✔ approved and built 2026-12-29; one migration, `V1_21_0__topics.sql`)

Six new tables; no existing table changed, and no text is copied. Every table also has `created_at` and `updated_at`.

| Table | Columns |
| --- | --- |
| `topic_group` — the 11 groups | `pk_id` smallint, key · `code` varchar(40), unique · `position` smallint, unique · `name_ar` text |
| `topic` — a subject | `pk_id` smallint, key · `group_id` → `topic_group` · `code` varchar(60), unique · `position` smallint, unique in its group · `name_ar` text · `status` varchar(20): `DRAFT` or `REVIEWED`; only `REVIEWED` is shown |
| `topic_station` — a station of its path | `pk_id` serial, key · `topic_id` → `topic` · `position` smallint, unique in its topic · `title` text, from the words of the scholar's chapter title |
| `topic_station_chapter` — a book's chapter in a station | `pk_id` serial, key · `station_id` → `topic_station` · `position` smallint, unique in its station · exactly one of: `sunnah_chapter_id` → `sunnah_chapter`, `hadith_chapter_id` → `hadith_chapter`, `dua_chapter_id` → `dua_chapter`, `hadeethenc_category_id` → `hadeethenc_category` · since 1.24.0 (the author's yes, 2026-12-30, [session](../sessions/2026-12-30-topic-texts.md)) `item_from`, `item_to` smallint: the first and the last text meant of a scholar's chapter, both empty for the whole chapter |
| `topic_ayah` — a passage of the Quran in a subject | `pk_id` serial, key · `topic_id` → `topic` · `station_id` → `topic_station`, empty when it is of the whole subject · `surah_id` → `surah` · `ayah_from`, `ayah_to` smallint · `kind` varchar(20): `CHAPTER` (shelf 1) or `TAFSIR` (shelf 2) · `tafsir_id` → `tafsir`, filled only for `TAFSIR` |
| `topic_link` — a link between two subjects | `pk_id` serial, key · `topic_id` → `topic` · `station_id` → `topic_station`, empty when it is of the whole subject · `linked_topic_id` → `topic`, never the same one · `position` smallint |

- The rows come from one file of the backend holding keys only (collection, book, chapter number), so it can be on GitHub, and they
  can be written again at any time: nothing here can be lost.
- A chapter that sunnah.com removes takes its row of `topic_station_chapter` with it, and the import reports it.
- The names of the subjects in the 22 languages are texts of the interface, kept with the others; the books' titles stay as they are.

**Order inside a station** (the author asked, 2026-12-29): the ayahs first, each with its tafsir, then the hadiths, then the
Companions and the scholars. «The two Sahihs first» below orders the hadiths among themselves only.

**Approved with it (2026-12-29):** the name «أبواب العلم»; the two Sahihs and what its source grades sahih or
hasan open first, the rest with its grade by a button. First release of it: the Day of Judgement, Paradise and the Fire.
