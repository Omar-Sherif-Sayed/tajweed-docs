# The five books on death and the hereafter, 2026-12-29 (Claude)

The author: «موافق، ابدأ», then, on one more kind of book in the table of books, «كتب العلم»: «ضيفه وابدأ». Batch A of
[the next books](../plan/many-books-plan.md) (§6), put into [the topics](../plan/topics-plan.md).

## The books

All from the OpenITI corpus. The texts stay in the private folder and in the database, never on GitHub.

| Book | Edition | Chapters | Texts | Quran passages | Corrections |
| --- | --- | --- | --- | --- | --- |
| «البعث والنشور», al-Bayhaqi (d. 458), `BATH_NUSHUR` | Abu Asim al-Shawami, Dar al-Hijaz, Riyadh, 1436 ([Shamela](https://shamela.ws/book/147811)) | 74 | 3,014 | 841 | 28 |
| «التذكرة», al-Qurtubi (d. 671), `TADHKIRA` | al-Sadiq ibn Muhammad, Dar al-Minhaj, Riyadh, 1425 ([Shamela](https://shamela.ws/book/21536)) | 296 | 6,144 | 1,282 | 1,507 |
| «حادي الأرواح», Ibn al-Qayyim (d. 751), `HADI_ARWAH` | Matba'at al-Madani, Cairo ([Shamela](https://shamela.ws/book/11147)) | 137 | 1,084 | 571 | 99 |
| «التخويف من النار», Ibn Rajab (d. 795), `TAKHWIF_NAR` | al-Mu'ayyad and Dar al-Bayan, 2nd, 1409 / 1988 ([Shamela](https://shamela.ws/book/4033)) | 86 | 1,870 | 471 | 575 |
| «أهوال القبور», Ibn Rajab (d. 795), `AHWAL_QUBUR` | Dar al-Ghad al-Jadid, Mansoura, 1426 / 2005 ([Shamela](https://shamela.ws/book/10900)) | 30 | 985 | 90 | 622 |

Al-Bayhaqi's hadiths carry the book's own numbers, 1 – 1192, none missing or doubled. The other four have none. The editors'
prefaces, notes, takhrij and grades are not taken. Each correction is written in its file.

## Compared, and what that does not prove

An independent script compared each file with its base. The differences are the corrections, the titles, and what was left out. Every
Quran passage of the base is in its file.

- **«البعث والنشور»**: its first 63,070 words are in no other copy of the corpus. There only rare words were looked at; four were
  corrected on the evidence of three copies, and joined words were split.
- **«التذكرة»**: about 1,431 differences of spelling, and about 1,450 small ones that a single copy has alone, were not read one by one.
  The base was left as it is there. 129 differences did not match a correction one to one; the longest of them were read.
- Eight quotations of ayahs in «التذكرة» and six in «البعث والنشور» are not spelt as the shipped mushaf: they stay as plain text in «».
- These scholars quote weak narrations too, often with their own word on them. The books are shown whole, with nothing of ours beside
  them (R15, R19). ☐ A student of knowledge reads the three subjects before the public release.

## In the application

- **Backend 1.22.0**: the kind `KNOWLEDGE` in `dua_book.kind`; no new table or column. A key of two parts in `topics.json`
  (`TADHKIRA/114`) is a chapter of a scholar's book. 196 chapters stand in 57 of the 59 stations (none was found for «من يود رؤية النبي ﷺ» and «أقوام أفئدتهم مثل أفئدة الطير»), by the years their authors died in.
  A station gives them by title (`scholars`); a chapter is read whole at `/v1/duas/books/{code}/chapters/{number}`.
- **The ayahs quoted in the scholars' chapters are not added** to a station's ayahs: they are read in their place in the chapter.
- **«أهوال القبور»** has one chapter in a station, «سكرات الموت»: the grave is a subject of its own, not built yet.
- **Web**: `/books`, the first step of the library (F14): the five books, their chapters, one search in one or all. The section «من كتب
  العلماء» closes a station. Three new texts and one changed in the 22 languages. F14 is now ready in «كل الأقسام», the home and the guide.
- **Left of F14**: the other books held, each also in its own section, and «كمّل من حيث وقفت» — ✔ done the same day ([session](2026-12-29-library.md)).

## Checks

- **The API against the files**: 623 chapters, 13,097 texts, 3,255 passages, no difference.
- **Backend**: `check` and `integrationTest`, 138 unit and 82 integration tests, none failed.
- **Web**: 162 unit tests, types, lint and the production build. 58 browser tests: 56 passed in the full run; the two that count the
  ready sections (home and guide) expected one less, since F14 is ready now. Their counts were raised and they passed.
- **Looked at**: the list, a search, a long chapter and a station's end; Arabic and English, 1,010 and 375 px. Nothing moves sideways.
