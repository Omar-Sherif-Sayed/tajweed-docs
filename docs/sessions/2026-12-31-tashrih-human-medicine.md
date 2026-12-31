# «شرح تشريح القانون», and two subjects: «خلق الإنسان», «الطب والمرض», 2026-12-31 (Claude)

The author, before sleeping: «أبدأ بالكتب وراجع نفسك ولو الدنيا تمام نزل الكتب … وظبط أبواب العلم، ولو عاوز تزود أبواب زود حتي لو مش متفقين عليها». So the books and the subjects go on without waiting for him; tables and columns still need his yes.

## The book (Ibn al-Nafis, d. 687)

| Question | Found |
| --- | --- |
| The author | a leading physician and a jurist who taught; wrote in defence of the prophethood and the resurrection of the body; refused wine as a medicine in his last illness. The kalam wording of his school stays as it is (R18) |
| Wine, astrology | none found |
| Hadiths, ayahs | none in it |
| Left out whole | 6 chapters on the organs of reproduction, the womb and the forming of the embryo |
| Hidden behind «[غير ظاهر لتعارضه مع سياسات الموقع]» | 5 passages, in chapters 58, 59, 79, 90 and 94 |

- **In the application:** 95 chapters, 1,575 texts, 90,442 words, on the shelf of the sciences and on his page in «السير». Code `TASHRIH_NAFIS`, file `tashrih-nafis.json` in the private folder.
- **The text:** three copies of the OpenITI corpus compared word by word; 330 corrections, each written in the file. An independent script read the downloaded base and the finished file and met no other difference.
- **Not proved:** the three copies come from one printed edition, so a mistake of that edition stays. The figures the text speaks of are not in the copies and were not drawn. The book was read by searches and chosen chapters, not page by page.

## The two subjects

| Subject | Stations | Hadiths shown | Its scholars |
| --- | --- | --- | --- |
| «خلق الإنسان» (`human`), group «الخلق والكون» | 15 | 106 | Ibn al-Nafis among them |
| «الطب والمرض» (`medicine`), group «العلم والحياة» | 17 | 291 | Ibn al-Qayyim, Ibn al-Nafis |

Every hadith of their chapters was read against its chapter's title. `tools/check-topic-marks.py`: 319 marks in 962 chapters, none left to correct. The page shows 10 subjects, 189 stations and 1,714 chapters.

## Two mistakes of ours, corrected

- **Six chapters of al-Darimi pointed to the wrong place** in the published «الأرض والبحر والجبال» (four) and «التجارة والصناعات والمعادن» (two) since 2026-12-30: they showed chapters on other matters. For «سنن الدارمي» and the «الموطأ» the second number of a key is `hadith_section.number_in_book`, not `position`. All keys of the two books were compared again by title.
- **A station without a hadith said «الأحاديث: ٠ ·»**; now only what it has is counted.

## Checks

Backend 138 unit and 91 integration tests; web 178 unit and 63 page tests, lint; the book's API against its file; the pages at a phone's width in Arabic and German.
