# A short meaning under the ayah's words — the plan (F34)

**Status: ✔ approved (all three questions, as recommended) and built 2026-12-26** ([session](../sessions/2026-12-26-word-meanings-and-guide.md); backend 1.13.0, web). He asked for it with «تمام جهزها», after [the way from an ayah to the dictionary](ayah-word-dictionary-plan.md)
was built. This is the first half of F34 (word meanings and asbab al-nuzul); asbab al-nuzul is not in it.

## 1. What the visitor gets

In the ayah's sheet, «معاني الكلمات», under the words that open the dictionary: the ayah's difficult words, each with its meaning in a line, and the book's name. For 6:94:

> خَوَّلْنَاكُمْ: مَلَّكْنَاكُمْ مِنْ مَتَاعِ الدُّنْيَا.
> تَّقَطَّعَ بَيْنَكُمْ: زَالَ تَوَاصُلُكُمْ.

Such books explain the difficult words, not every word. An ayah without any shows only the words, as today. The meanings are in Arabic in every language of the interface.

## 2. A better source than the one first proposed

The first idea was two short books of the dictionary, tied to the ayah by the root. Measured on 2026-12-26 on all 6,236 ayahs, **that would show wrong meanings**, and two sources that name
the ayah themselves were found.

| Book | How a meaning finds its ayah | Meanings | Ayahs | Verdict |
| --- | --- | --- | --- | --- |
| **«معاني الكلمات» of QuranEnc.com**, «من كتاب السراج في بيان غريب القرآن» (key `arabic_seraj`, version 1.0.1, updated 2026-12-19) | The source gives it under its ayah | 6,109 | 3,654 | ✔ **The main one.** The middle meaning is 27 characters. For 6,065 (99.3%) the phrase was also found in the ayah's text by a program; those seen among the other 44 differ in spelling (يؤوده) |
| **«غريب القرآن» of ابن قتيبة** (276 AH), in our database | 3,436 of its 3,653 entries carry the surah and the ayah's number | 3,253 found in their ayah | 2,248 | ✔ **The second one**, an early book: 344 ayahs more, 3,998 with the first. 183 entries are not found by a program (another spelling, another reading, or a number to check) and 217 have no number: not shown |
| «نزهة القلوب» of السجستاني | Only the word, in the order of the alphabet | 1,787 of 2,184 found by the word's letters and its root | – | ✘ Not under the ayah |
| «تحفة الأريب» of أبو حيان | Only the word, by root | 1,509 of 1,690, the same way | – | ✘ Not under the ayah |

**Why not the last two.** Even when the letters *and* the root are the same, the meaning may be another's:

- «بينكم: وصلكم» in السجستاني is said of 6:94; it would appear in 39 places, where the word is «between you».
- «{كل}: ثقل» in أبو حيان is said of 16:76; it would appear on «كُلّ», «every», among 259 places.
- «{الإمر}: العجب» would appear on «الأمر».

Only words found in one ayah of the whole Quran are safe (1,254 and 1,092 of them), and they would add 40 ayahs to the 3,998: little for the risk. Both books stay in the dictionary, as they are.

## 3. Rights

- **QuranEnc:** ✔ its owner's written answers of [2026-12-05](../permissions/answers/02-islamhouse-2026-12-05.md) (its content is free to use, with its source named, unchanged and free of charge) and
  [2026-12-15](../permissions/answers/18-islamhouse-2026-12-15.md) (copies in our database; from its API directly). Its page asks for the publisher, the source and **the version's number**.
  The text stays in the database, never in GitHub.
- ☐ The answers speak of translations and tafsirs and do not name this Arabic work, and its page does not name the book's author. One question to them, before the public release: is it covered, and who is named?
- **ابن قتيبة:** the text is old; the tashkeel of the edition is the open point of [the whole dictionary](dictionary-plan.md), §5.
- **A qualified reviewer before the public release** (§6.6, §6.10), first for the words on the attributes of Allah: the books word them differently. At 20:5 the first says «ارتفع، وعلا على العرش، استواء يليق
  بجلاله وعظمته»; ابن قتيبة quotes «علا», then others' «استقر». We show each book's words with its name, and choose nothing between them.

## 4. How it is built

| Step | What |
| --- | --- |
| 1 | **Table `ayah_word_meaning`** (new): `ayah_id` integer, key and → `ayah`; `text` text, not empty, exactly as received; `synced_at`, `created_at`, `updated_at` timestamptz. A row only for an ayah that has meanings |
| 2 | **Table `dictionary_entry_ayah`** (new): `entry_id` integer → `dictionary_entry` (deleted with it), `ayah_id` integer → `ayah`, `first_word` and `last_word` smallint (places in `text_uthmani`, as in `ayah_word_root`); key (`entry_id`, `ayah_id`), index on `ayah_id`. Positions only. **No existing table changes**; migration `V1_13_0` |
| 3 | The sync of «معاني الكلمات», beside QuranEnc's translations: 114 requests, one a second; replaced only when all 6,236 ayahs came. Its API does not list a version for it: the number is kept in our reviewed list, and when the text changes the log says the number must be looked at |
| 4 | The places of ابن قتيبة's entries, found by the program from the surah, the number and the phrase; what is not found is not shown, and is listed for a check by eye. Off by default, run once |
| 5 | `GET /v1/surahs/{surah}/ayahs/{ayah}/meanings`: the books in order, each with its name, version and link, and its meanings |
| 6 | The web: the list in the ayah's sheet; ابن قتيبة folded under his name; «report a mistake»; the credits on the sources page; the new interface texts in the 22 languages |
| 7 | Tests: counts; known ayahs (6:94, 16:76, 20:5); an ayah without meanings; a sync that stops half-way keeps the old rows; the text byte for byte as received; the page in 22 languages on a phone |

☐ The phones, later.

## 5. Questions for the author

1. **The books**: «معاني الكلمات» of QuranEnc first and ابن قتيبة folded under it — recommended — or the first alone?
2. **The place**: in the ayah's sheet, with «معاني الكلمات» — recommended, the mushaf page stays as it is — or also under each ayah in the page, by a switch in the settings?
3. **The two new tables** of §4: approved?
