# 2026-12-26 · From a word of an ayah to the dictionary, and back (Claude)

The author: «موافق، ابدأ», to [the plan](../plan/ayah-word-dictionary-plan.md) with its recommended choices.

- **In an ayah's sheet**, «معاني الكلمات»: the ayah as it is in our text; a word that has a root opens it in the dictionary, المفردات first, then لسان العرب, then the others.
- **In an entry**, «في القرآن»: how many ayahs have its root, ten at a time, the words tinted; an ayah opens in the reader.
- **Backend 1.12.0:** the table `ayah_word_root`, 49,968 rows, positions only; two addresses; the file read once after its SHA-256, the letters of every word and its counts.
- **The source is named with its link** in both places, with «وقد يكون في بعضها خطأ», and on the credits page.

| Check | Result |
| --- | --- |
| The file | three public copies the same, byte for byte |
| On the author's computer | 49,968 rows, equal to the file; the ayahs still 6,236 |
| The entry a root opens | 1,641 roots: 1,479 in المفردات, 150 in لسان العرب, 12 in others; every title has the root's letters |
| Speed | about 25 ms for an ayah, 65 ms for 2:282 |
| Backend | 130 unit and 58 integration tests, style and Javadoc. A first run failed on one older test (a sound file, timed out) with the waves being read at the same time; with them paused all passed |
| Web | types and lint clean, 133 unit tests, 25 end-to-end tests on his own site |
| 22 languages on a phone | the sheet and the entry: 44 views, no finding |

**Not checked:** the roots by a reviewer (the corpus gives its own accuracy as 99%), a real phone, a screen reader, the texts by native readers.
