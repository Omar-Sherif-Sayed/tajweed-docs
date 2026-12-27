# 2026-12-28 — Ibn al-Sunni's «عمل اليوم والليلة» among the adhkar

The author: «بعد الحاجتين دول ممكن تبدأ في (عمل اليوم والليلة» لابن السني)».

## Done

- **The text:** Ibn al-Sunni (d. 364), «عمل اليوم والليلة: سلوك النبي مع ربه عز وجل ومعاشرته مع العباد», ed. Kawthar al-Barni, Dar al-Qibla and Mu'assasat Ulum al-Quran, Jeddah / Beirut (OpenITI 2025.1.9, CC BY-NC-SA 4.0;
  Shamela 13132). 700 chapters, 772 texts, 63 passages of the Quran.
- **Backend:** `YAWM_SUNNI`, of the kind `ADHKAR`, read at the start from the private folder. No table changed; the database's version stays 1.20.0.
  The check of the numbers takes a text whose number the copies do not agree on: none is stored, and the count goes on.
- **Web:** the fifth book of the adhkar page (`/adhkar?list=sunni`), each hadith in a card; one search in the five books or in one. Two books have this title, so the author stands beside it on the buttons, over the
  chapters and in what is found. The guide of F12 in the 22 languages.

**Compared, word by word,** with the corpus's other copy (JK000943). Both name the same edition, yet they differ in many places, so one of them may have been typed from another print.

- **Corrected: 15 places, each supported by the other copy**, listed in the file: «الحمد الله» → «الحمد لله» (5), «وج النبي» → «زوج النبي», «بأي أنت» → «بأبي أنت», «إذ وقعت» → «إذا وقعت», «ابتلي ذرب لسانه» →
  «ابتلي بذرب لسانه», «أبت عمك» → «إيت عمك», «إن حلمت» → «إني حلمت», «بجزيرة» → «بخزيرة», «وأسعد بن عبادة» → «وسعد بن عبادة», «لابني باسمها» → «لبنى باسمها», «أثني مغرما» → «أثيبي مغرما».
- **Left as the first copy has it:** the names of narrators and the wordings in which the two differ and neither is plainly a slip; words the other copy has more or fewer of. The metres of the poems («البحر الرجز»),
  added by the library, are left out.
- **The numbers** are the print's, 1 – 773. The first copy lost or mistook some 60 of them and the other has them. 130 and 131 stand in one text. ⚠ 218 and 219 are not shown: the two copies put these two neighbouring hadiths in the
  opposite order.
- The page of one chapter is not known. The title «باب ثواب من قال ذلك» had no text under it before «نوع آخر»: the two are one title.

## Checks

| Check | Result |
| --- | --- |
| The file against its copy, word by word | the same 58,652 words in the same order, but for the corrections |
| The passages of the Quran against the mushaf | 63, no difference |
| Every text the API gives against the file | no difference |
| Backend: 138 unit tests, 74 integration tests | passed |
| Web: 156 unit tests, 48 browser tests, lint, the production build | passed |
| Seen | the books' buttons, the chapters and a chapter in Arabic; a chapter and the five books on a phone's width: nothing wider than the screen |

## What it does not prove

- That our copy equals the print: no page of the print was seen. It has no tashkeel, and the page is known for each chapter only.
- The book is shown whole, with its isnads and no grade of ours (R15, R19).
- A student of knowledge still has to read it before the public release (§6.6).

## Next

Ibn al-Qayyim's «الوابل الصيب» (F12) and al-Nasa'i's «المناقب» (F21). [The plan](../plan/many-books-plan.md), §5.
