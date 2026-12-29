# The three books on the Prophet ﷺ and the prophets, 2026-12-30 (Claude)

The author: «أبدأ السماوات والكتب الجديدة بعدها». After [the heavens](2026-12-29-heavens.md), batch B of
[the next books](../plan/many-books-plan.md) (§6), put into [the topics](../plan/topics-plan.md). No table or endpoint changed.

## The books

All from the OpenITI corpus. The texts stay in the private folder and in the database, never on GitHub.

| Book | Edition | Chapters | Texts | Quran passages | Corrections |
| --- | --- | --- | --- | --- | --- |
| «السيرة النبوية», Ibn Hisham (d. 213), `SIRA_IBN_HISHAM` | al-Saqqa, al-Abyari and Shalabi, al-Babi al-Halabi, 2nd, 1375 / 1955 ([Shamela](https://shamela.ws/book/23833)) | 264 | 5,844 | 875 | 371 |
| «زاد المعاد», Ibn al-Qayyim (d. 751), `ZAD_MAAD` | al-Risala and al-Manar, 27th, 1415 / 1994 ([Shamela](https://shamela.ws/book/21713)) | 1,037, in the edition's five volumes | 10,149 | 1,012 | 177 |
| «قصص الأنبياء», Ibn Kathir (d. 774), `QISAS_ANBIYA` | from his «البداية والنهاية», Dar Hajar, 1st, 1417 / 1997 ([Shamela](https://shamela.ws/book/4445)) | 86 | 1,177 | 867 | 99 |

The page numbers are not shown. The editors' prefaces, notes, takhrij and added headings are not taken. Each correction is
written in its file.

## Compared, and what that does not prove

Each base was compared word by word with other copies: the Seerah and the stories with three, «زاد المعاد» with one, the only other in the
corpus. An independent script then compared each file with its download: the differences left are the corrections, the chapter titles, and
what was left out (headings of the site, references, ends of volumes).

- **«زاد المعاد»**: the site's file had 83 names of foods and medicines only as headings, and headings had cut four words in two. They are back
  in the text, from the second copy. On reading the chapters, 6 headings were found repeated as paragraphs, and 32 titles split from their word
  «فصل»; they were put right before the import.
- With one other copy only, a mistake that both copies share cannot be seen.
- These scholars quote weak narrations and tales of the People of the Book too, often with their own word on them. The books are shown whole,
  with nothing of ours beside them (R15, R19).

## In the application

- **Backend**: three lines in `PrivateBookImport`, of the kind `KNOWLEDGE` that is there already.
- **Web**: a ninth shelf in [the library](2026-12-29-library.md), «السِّيَر», with the three books; «زاد المعاد» opens in its five volumes.
- **The subjects**: 42 chapters in 24 stations, each read whole before it was listed: 36 in 22 stations of prayer, 5 in «المعراج», 1 in «غرف
  الجنة». They stand by the years their authors died in.
- **Not taken**: `ZAD_MAAD/71`, a long chapter on several matters of the prayer; `ZAD_MAAD/78`, on lying down after the two rak'ahs of dawn, which
  no station is about; `QISAS_ANBIYA/80`, whose title names the tree of Tuba and whose text is mostly on Jesus, peace be upon him.
- **F20 and F55 stay «waiting»** in «كل الأقسام»: the pages of «السير» are shown to the author first. The names of the Prophet ﷺ (F48) have two
  chapters here, `ZAD_MAAD/14` and `/15`, for its own step.

## Checks

- **The API against the files**: 1,387 chapters, 17,170 texts, 2,754 passages, no difference. Every station gives exactly the chapters listed;
  the ayah marks: 0 left to correct.
- **Backend**: `check` and `integrationTest`, 138 unit and 82 integration tests, none failed.
- **Web**: 167 unit tests, 59 browser tests, types, lint and the production build, all passed.
- **Looked at**: the shelf, the three books, long chapters, a search and the end of the station «المعراج»; 1,280 and 375 px, in Arabic, and
  the Seerah in English too. Nothing moves sideways.

⚠ The choice of chapters is ours. A student of knowledge should read the subjects before the public release.
