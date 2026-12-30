# al-Khwarizmi's algebra and al-Idrisi's geography, 2026-12-30 (Claude)

The author: «موافق علي كل شيء، الحاجات الناقصه حاول تلاقيها في نسخ تانية». After [the lives](2026-12-30-sciences-scholars.md), the first two of the scholars' own books, whole, on the
shelf «كتب العلوم» of the library and on the page of each of the two scholars. No table or endpoint changed. The texts stay in the private folder and in the database, never on GitHub.

## The books

| Code | Book | Text and edition | Chapters | Texts | Corrections |
| --- | --- | --- | --- | --- | --- |
| `JABR_KHWARIZMI` | «المختصر في حساب الجبر والمقابلة» | Arabic Wikisource (CC BY-SA 4.0), corrected after the scan of the London printing of 1830 – 1831 (Rosen) | 17 | 241 | 230 |
| `NUZHAT_IDRISI` | «نزهة المشتاق في اختراق الآفاق» | OpenITI, the Shamela copy: عالم الكتب, Beirut, 1st, 1409 / 1989 | 71: the introduction, and 7 climates of 10 parts | 2,795 | 243 |

## What was missing, and where it was found

- **The rest of «الجبر والمقابلة»**: the corpus has two fifths of it; Wikisource has it whole.
- **Its 18 figures**: from the scan of the London printing (archive.org), out of copyright. Some have crossing lines: they are the figures of the book's own proofs.
- **31 maps of «نزهة المشتاق»**: the thirty parts of the first three climates, from the manuscript Greaves 42 of the Bodleian Library, Oxford, and the map of the world, from Arabe 2221 of the
  National Library of France. From Wikimedia Commons, where both are marked in the public domain; the manuscript is named under each map. ⚠ The library may state terms of its own for its
  photographs; they were not read, and are to be read before the public release.
- **Each map stands by what its own margin says** («الجزء الثامن من الإقليم الأول»), not by its file's name, which is often wrong. The thirty parts occur once each. The place names of the
  doubtful ones were compared with the text of their part.
- **Not found**: the maps of climates 4 – 7. They are in the Paris manuscript, whose site refuses automated access; it was not bypassed. No map is redrawn.

## Checks

- **«نزهة المشتاق» against its download**: 173,703 words; besides the listed corrections, only the headings «من الإقليم …», which are ours in form, differ. Two other copies were compared; one line lost
  in the base was taken from one of them. A mistake that all copies share cannot be seen.
- **The API against the files**: no difference in either book.
- **Backend**: all its checks passed (138 unit and 87 integration tests).
- **Web**: `ngc`, lint, 177 unit tests, the production build and 61 page tests passed.
- **Looked at**: parts of «نزهة المشتاق» with their maps, by day and by night, narrow; its contents.

«نزهة المشتاق» tells of the customs of some peoples, adultery and nakedness among them, in decent words; it is shown as it stands (R15).
