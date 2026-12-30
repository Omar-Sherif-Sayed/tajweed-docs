# «تاريخ الخلفاء», 2026-12-30 (Claude)

The author: «أبدأ بتاريخ الخلفاء». Batch D of [the next books](../plan/many-books-plan.md) (§6), for the part of the Caliphs in
[«السير»](2026-12-30-lives.md). No table or endpoint changed.

## The book

«تاريخ الخلفاء», Jalal al-Din al-Suyuti (d. 911), `TARIKH_KHULAFA`: edited by Hamdi al-Demerdash, Maktabat Nizar Mustafa al-Baz, 1st, 1425 / 2004
([Shamela](https://shamela.ws/book/11997)), from the OpenITI corpus. **154 chapters, 2,953 texts, 103 Quran passages, 958 corrections**, each written in the
file. The text stays in the private folder and in the database, never on GitHub. The editor's notes, takhrij and repeated headings are not taken, and the
page numbers are not shown.

## Compared, and what that does not prove

The base was compared word by word with two other copies, then an independent script compared the finished file with the download. The differences left are the
corrections, the headings and what was left out. The first and last words of every chapter were read too; the comparison had not shown three faults
found then or beside it:

- the chapter of Ali, may Allah be pleased with him, opened without his name, which the base has only on a heading line;
- two years written in digits (304 and 345) had been removed with the numbers of the notes;
- a caliph's name was misspelled in a heading («المسنتصر»).

Not every sentence of the book was read. A mistake that all three copies share cannot be seen.

## In the application

- **Library**: the last book of the shelf «السِّيَر».
- **«السير»**: 68 chapters in seven lives, after those of Ibn Hisham: Abu Bakr 34, Umar 16, Uthman 7, Ali 7, al-Hasan 1, Mu'awiyah 2, Ibn al-Zubayr 1. The book also
  stands on al-Suyuti's own page. The other caliphs, to the Abbasids in Egypt, are read in the library: they have no page in «السير».
- What the book tells of the disputes between the Companions is shown whole, with no word of ours (R15, R20).
- **The subjects**: none of its chapters is, by its title, about one of the five built, so none was added.
- **The guide** (F22) names the book, in the 22 languages.

## Checks

- **The API against the file**: 154 chapters, 2,953 texts, 103 passages, no difference.
- **Backend**: 138 unit and 87 integration tests, none failed; the checks were repeated after the last correction of the book.
- **Web**: 175 unit tests, types, lint and the production build. Browser tests: 60 of 61 passed at first; the one that failed counted 24 books in the library,
  now 25, and passed after the number was changed.
- **Looked at**: the library, the book's contents, the chapter of Ali and the page of Abu Bakr; wide and narrow, by day, and Abu Bakr's by night too.

⚠ A student of knowledge should read these pages before the public release.
