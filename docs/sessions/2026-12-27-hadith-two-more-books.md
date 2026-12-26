# 2026-12-27 — two more books of hadith: Malik's Muwatta and the Sunan of al-Darimi

The author, on the five tables proposed: «موافق، اعملهم». How the two texts were compared, corrected and split:
[the session before](2026-12-27-muwatta-darimi-texts.md).

## Done

- **Both books are on the hadith page** (`/hadith`), after sunnah.com's 19 collections: the Muwatta in the narration of Yahya al-Laythi (61 books, 1,891 texts) and al-Darimi (an introduction and 23 books,
  3,546 texts). They are browsed as the others are: the book, its «كتاب», then its texts, each with its «باب», its number and its page in the print. The ayahs are drawn from the mushaf's text.
- **The search** finds them with all the others, in one book alone, or in one «كتاب» of it, with the number of results of each book on its button.
- Each page ends with the edition, a link to its copy and the licence line. No grade is shown: the grades printed with al-Darimi are the modern editor's work. Nothing of ours stands beside the text.
- The guide says it in the 22 languages; the sources page names the two books.
- **Tables (backend 1.19.0), as approved:** `hadith_book`, `hadith_section`, `hadith_chapter`, `hadith_item`, `hadith_quran_passage`. The `sunnah_*` tables did not change. `HadithBookImport` reads the two files
  from the private folder at the start, after their SHA-256 and every count. **The texts are in the database only.**
- al-Darimi's code became `SUNAN_DARIMI`: sunnah.com's API has a collection named `darimi`, empty today. Its file's SHA-256 is now `95fa2ff0…`; the text did not change.

## Checks

| | |
| --- | --- |
| What the backend answers against the two files | 5,437 texts with their numbers, pages and chapters, and the places of their 301 Quran passages: no difference |
| Backend | all the checks, 138 unit tests and 73 integration tests (three new, with a made-up book) |
| Web | types, lint, 151 unit tests (two new), the production build, the 38 browser tests (one new); looked at in Arabic on a desktop and a phone, and in English on a phone |
| His database | backed up before 1.19.0 (`tajweed-2026-12-27-015650.dump`, in the private folder) |

⚠ The browser tests were not green at the first run: two failed while the backend's tests ran beside them, and on the second run one of the three parts stopped at its fourth test. Each passed when run again.

## What it does not prove

- That our copy equals the digital copies compared, not that it equals the print: no page of the print was seen. No copy has tashkeel.
- The punctuation is the copy's: its quotation marks do not always close (one text of the Muwatta, page 301, ends with a mark turned the wrong way). The comparison was of words.
- A student of knowledge still has to read both before the public release (§6.6). The words of the guide have no native readers.
