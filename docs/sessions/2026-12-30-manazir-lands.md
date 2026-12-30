# «المناظر» in the library, and the lands, the earth and trade in «أبواب العلم», 2026-12-30 (Claude)

The author: «تمام أبدأ في كتاب المناظر لأبن الهيثم», and of «نزهة المشتاق»: «ممكن نستفيد منه في أبواب العلم … الجغرافيا او البلاد أو التاريخ - أو الأرض - المعادن - الصناعات = التجارة - المدن … وكمان الخرائط
عاوزين نستفيد منها … ظبط أنت الدنيا باللي تشوفه مناسب». No table or endpoint changed.

## «المناظر» of ابن الهيثم

- **What is here**: books 1 – 3 of the seven, the whole of A. I. Sabra's edition (Kuwait, 1983). 39 chapters, 1,442 texts, 737,047 characters. `MANAZIR_HAYTHAM`, on the shelf of the sciences and on his page in «السير».
- **From where**: two copies in the OpenITI corpus (`0450AH`), the transcription of the University of Würzburg (1.38 MB) and the copy of al-Shamela (1.42 MB). They were compared word by word: 1,368 places
  corrected, listed in the file. The words Sabra supplied stay in his square brackets. Books 4 – 7 are not in either copy.
- **How it was read**: the whole vocabulary (8,700 forms), every place of a doubtful word, every correction, and two chapters whole (the eye, 1.5; beauty, 2.3). ⚠ The rest was not read word for word.
- **What was found**: nothing is hidden. «شراب» in 25 places is a coloured liquid in a clear glass, for an experiment with light; wine is named as a colour in 4. One sentence of the chapter on beauty says that dancing
  is found pleasing. No praise of wine.
- ⚠ **The drawing of the two eyes** that chapter 1.5 announces is in neither copy, so it is not drawn.
- **His creed**: no source found proves him a Shia. Most who name one say a Sunni, near the Ash'aris; Hodgson says a Mu'tazili; his list of books in «عيون الأنباء» has replies to the Mu'tazila. ⚠ Al-Safadi says he
  held «اعتقاد الأوائل», the philosophers. He stays, by the author's rule (R22), and the author is told.

## Three new subjects

| Subject | Group | Stations | Hadiths | Opens with |
| --- | --- | --- | --- | --- |
| الأرض والبحر والجبال (`earth`) | الخلق والكون | 9 | 72 | 65:12 |
| التجارة والصناعات والمعادن (`trade`) | المال والحقوق | 7 | 89 | 24:37 |
| البلاد والمدن (`lands`) | السيرة والتاريخ | 17 | 155 | 27:91 |

- The order is that of every subject: the ayahs with «التفسير الميسر», the hadiths, then the scholars, among them the parts of «نزهة المشتاق» that speak of the land. **This replaces the note of
  [the same day](2026-12-30-nuzhat-whole.md) that the book is not a source for «أبواب العلم»**: its parts stand under their own titles, never beside an ayah as its explanation, so its stories (ذو القرنين, the far
  islands) explain nothing.
- The hadiths of every chapter listed were read first. Every ayah that the words looked for in the tafsir bring was read. Six passages that al-Bukhari quotes without a mark
  are given by hand (`quoted`), each compared with his words.
- ⚠ **Stations 11 – 17 of the lands** (Khurasan, India and China, Ghana, the Maghrib, al-Andalus, Sicily and the Romans, the Franks) **have al-Idrisi alone**, against R17: no other book of geography is here yet. «معجم البلدان» would be the second. ✔ [It came the same day](2026-12-30-buldan-yaqut.md).
- ⚠ **His parts are whole parts.** Minerals, crafts and trade are scattered in them, and a station can point to a chapter only, not to a text in it. To point to the texts, `topic_station_chapter` needs two columns,
  the first and the last text; it waits for the author's yes. ✔ He said yes the same day: [done](2026-12-30-topic-texts.md).
- Left out: the prophecies of the ruin of towns (weak), the chapters of war and land tax.

## The maps

- In a station, the maps of the parts named stand under their titles, and a touch opens the part (`tj-book-maps`). On the book's page all 31 stand together after its parts.
- A line says that the south is at the top, and the manuscripts are named. No map is known for climates 4 – 7, so those parts have a title only.

## A fault found by the tests

The label of a hidden passage (`text.hidden`) had been written into the 22 files of the languages and not into their source, `tools/extra-texts.json`; the next `sync-design.mjs` took it away. A browser test caught it before anything was pushed. It is in the source now.

## Checks

- **The database**: after the restart the API equals the file of «المناظر», 39 chapters and 1,442 texts, no difference; every chapter listed in the three subjects was found, and the openings were accepted.
- **Backend**: 138 unit and 90 integration tests and the static checks. One test wanted a chapter of hadith in every station; it now allows the scholars' chapters alone.
- **Web**: types, lint, 178 unit tests, the production build and 62 browser tests. The three subjects were opened at phone width in the 22 languages: no broken word and nothing outside the page. Looked at: Arabic and German, wide and phone, day and night.
