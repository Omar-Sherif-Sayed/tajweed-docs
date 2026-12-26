# 2026-12-27 — the adhkar in a second book: al-Nawawi's «الأذكار»

The author: «تمام نزله وكمل», then «موافق، عدّل» for the tables.

## Done

- **«الأذكار» of al-Nawawi** (d. 676) beside «حصن المسلم»: 359 chapters, 327 of them in 23 parts, 1,507 texts, the hadiths numbered 1 – 1091 (162 twice, as in the copy). «حصن المسلم», its tables and
  its counter did not change.
- **On the web** (`/adhkar`): one book, the other, or «كل الكتب». The new book's chapters stand under their parts, with their page. Each numbered hadith has its card with copy, share and print.
- **A search in the texts**, not only in the chapters' titles: in one book or in both, with the number of results of each. «حصن المسلم» had no such search before.
- The tashkeel switch is hidden where a book has no tashkeel: this one, al-Zajjaj and al-Khattabi.
- The guide says it in the 22 languages.
- **Tables (backend 1.18.0), as approved:** `dua_book.kind` also allows `ADHKAR`; the new column `dua_chapter.part`. Nothing else. `NameBookImport` is now `PrivateBookImport`: it reads the three books of
  the private folder. **The text is in the database only.**

## The text

OpenITI 2025.1.9 (CC BY-NC-SA 4.0), Shamela 13566, ed. Muhyi al-Din Mistu, Dar Ibn Kathir, 1410 / 1990. The six copies of the corpus were compared ([plan](../plan/many-books-plan.md), §5, 2).

| Check | Result |
| --- | --- |
| The corrected copy against the split book, word by word | the same words in the same order; 8 known differences (restored headings, one corrected reference) |
| The 298 passages of the Quran against the mushaf | no difference |
| What the backend answers against the file | 359 chapters, 1,507 texts, 298 passages: no difference |
| Corrected in the file (listed in it, `corrections`) | 254: 242 slips of the copy, each only where other copies agree against it, and 12 places in or around an ayah |

## Checks

| | |
| --- | --- |
| Backend | all the checks, 138 unit tests and 70 integration tests |
| Web | types, lint, 149 unit tests, the production build, the 37 browser tests (two new); looked at in Arabic on a desktop and a phone, and in English on a desktop |
| His database | backed up before 1.18.0 (`tajweed-2026-12-27-010041.dump`, in the private folder) |

## What it does not prove

- That our copy equals the digital copy, not that it equals the print: no page of the print was seen. No copy has tashkeel.
- A student of knowledge still has to read it before the public release (§6.6). The words of the guide have no native readers.
