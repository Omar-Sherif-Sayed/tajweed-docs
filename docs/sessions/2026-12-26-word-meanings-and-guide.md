# 2026-12-26 · The meanings of an ayah's words, and the user guide (Claude)

The author: «تمام الكتابين موافق تستخدمهم … اقتراحك انه يكون اوبشن لما تدوس علي الآيه … ماشي جدولين»; «لما تخلص اعمل قسم documentation لل system بيشرح كل feature وازاي
تستخدمها».

## The meanings of the words (F34, the first half; [the plan](../plan/ayah-short-meaning-plan.md))

- **In an ayah's sheet**, under «معاني الكلمات»: «معاني الكلمات — من كتاب السراج في بيان غريب القرآن» of QuranEnc with its version and link, then «غريب القرآن» of ابن قتيبة,
  folded; each of its phrases opens its entry in the dictionary. An ayah that neither book explains says so.
- **Backend 1.13.0:** `ayah_word_meaning` (3,654 ayahs, the text as received) and `dictionary_entry_ayah` (3,384 entries, places only); one address. Both filled by
  `WORD_MEANINGS_LOAD_ON_START=true`; QuranEnc is asked again when its text is 30 days old, and the version is shown only while the text is the reviewed one.
- **A mistake the check stopped:** the program first found 3,273 entries, not the 3,384 of the measurement: two lams that meet between two words («قِيلَ لَهُمْ») were
  taken for one. Nothing had been written; corrected, with a test.
- The section F34 is named «معاني الكلمات» until «أسباب النزول» has a book.

## The user guide (F53, new)

- **`/guide`, «دليل الاستخدام»**, in the 22 languages: the 35 sections that work on the web, by the groups of «كل الأقسام», each with what it offers, its steps and its link; then the
  18 that wait, each with its reason. Reached from «كل الأقسام», the settings and «عن التطبيق».
- **The buttons are never typed in the guide**: a step names a button by its key, and the page shows the interface's own words. A test fails when a working section has no guide
  in a language, or names a button that is gone.
- The texts are ours (how to use the application, no religious content), translated by the agent as all interface texts.

## Checks

| Check | Result |
| --- | --- |
| «معاني الكلمات» on the author's computer | 3,654 texts, each equal to the source; 400 ayahs asked: nothing left out |
| ابن قتيبة | 3,384 entries on 2,338 ayahs; the 159 found by another spelling were read one by one: all right. 52 are not found (a wrong number or another reading) and 217 have no number: not shown |
| Ayahs with a meaning | 4,008 of 6,236 |
| Speed | about 15 ms for an ayah |
| Backend | 134 unit and 59 integration tests, style and Javadoc. One older test could not reach its temporary database in the full run, and passed alone; after the correction of the two lams the unit tests and the meanings' own test were run again |
| Web | types, lint and the production build clean, 135 unit tests, 27 end-to-end tests on his own site |
| 22 languages on a phone of 360 px | the guide and the ayah's sheet: 44 views, no finding |

**Not checked:** the meanings by a qualified reviewer, first what concerns the attributes of Allah (20:5, 2:255); a real phone, a screen reader, the texts by native readers.
☐ **Before the public release:** ask IslamHouse whether their permission covers `arabic_seraj`, and who its author is.
