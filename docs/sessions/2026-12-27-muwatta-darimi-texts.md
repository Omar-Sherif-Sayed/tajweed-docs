# 2026-12-27 — Malik's Muwatta and al-Darimi: the texts prepared

The author: «نزّلهم», then «نزّل الأربعة». Nothing changed in the application or its database: this is the text work before
the tables, which wait for his yes ([plan, §5, 3](../plan/many-books-plan.md)).

## The six files (OpenITI, private folder only, never GitHub)

| Book | Copy | Use |
| --- | --- | --- |
| Muwatta, narration of Yahya al-Laythi | Shamela 1699, numbers of Abd al-Baqi, Dar Ihya' al-Turath, 1406 / 1985 (`1402840d…`) | **the base**: the same edition as the first file, with its punctuation |
| | JK000466 (`2f9ccd97…`) · Shamela 28107, ed. al-A'zami (`1304b951…`) | comparison |
| al-Darimi | Shamela 21795, ed. Husayn Salim Asad, Dar al-Mughni, 1412 / 2000 (`d069cc74…`) | **the base** |
| | JK000842, ed. Zamarli and al-Alami (`9018a1a6…`) · Shamela 33961, ed. Dahman, 1349 AH (`2561272b…`) | comparison |

## Compared word by word

- Muwatta: 99.61 % of the base's words are matched in the first copy and 93.79 % in al-A'zami's edition. al-Darimi: 96.86 % and 95.42 %.
- **What was corrected:** only an evident slip, or words fallen out, where both other copies agree against the base. A reading that makes sense stays as its edition has it.
  - Muwatta: 26 places (among them a sentence fallen out of the hadith of fasting, and six openings of a chain), and three passages that stood twice.
  - al-Darimi: 7 places and one number printed wrong (672 for 699).
- **Taken out, not the author's words:** the editors' introductions, Asad's gradings (his own work), the names of poetic metres, page marks.
- al-Darimi's words that come after a grading (51 lines) were found and kept.
- Every change is written in the prepared file itself.

## The result

| | Books | Chapters | Texts | With a number | Passages of the Quran |
| --- | --- | --- | --- | --- | --- |
| Muwatta (`hadith-muwatta.json`, `70521bb4…`, since [the correction of its marks](2026-12-27-quotation-marks.md) `21533dc5…`, and [the second](2026-12-27-single-quotation-marks.md) `71a00653…`) | 61 | 703 | 1,891 | 1,832 | 133 |
| al-Darimi (`hadith-darimi.json`, `95fa2ff0…`, since [the correction of its marks](2026-12-27-single-quotation-marks.md) `b769a9ff…` since its code became `SUNAN_DARIMI`) | 24, the introduction with them | 1,374 | 3,546 | 3,545 | 168 |

- **Checked:** every word of the base is in the result, in order; the only differences are the corrections above and the references of the ayahs. Every passage marked as Quran was found in the mushaf; the marks that are short or without a reference were read one by one. The editor's reference was replaced in 17 places by the place found in the mushaf (it named one ayah of several, or the basmala for al-Fatiha 3).
- **Numbers as printed:** in the Muwatta they start again in every book. In al-Darimi ten numbers do not exist in the edition (589, 667, 688, 954, 959, 1696, 1707, 1868, 2088, 2149); no hadith was found missing there. Six numbers stand twice, and there are «1224 م», «1283 م», «2532 مكرر».
- «أقم الصلاة» is quoted in the Muwatta without the و of the ayah, in two places: left as printed.
- **What this does not prove:** it compares digital copies, not the printed page; no copy has tashkeel; a student of knowledge still has to read them.

Scripts, beside the files: `hadith_text.py`, `compare_hadith.py`, `hadith_fix.txt`, `hadith_quran.json`, `build_hadith.py`, `check_hadith.py`.
