# 2026-12-27 — the Quran Foundation's sync, and the Names of Allah in two more books

The author: «تمام صلح المشكله وأبدأ بالكتابين».

## His answers

- **The tables:** «موافق، عدّل» — `dua_chapter.page` and `dua_item.page` may be empty, `dua_name.number` goes to 100. Nothing else changed.
- **How the two books are shown:** «ضيفهم من غير شرط» — like the other books, and released with them. He was told before that their words on the Attributes differ in places from
  al-Qahtani's (al-Zajjaj on «العلي»). No line of ours beside them ([decisions](../plan/decisions.md), R18).

## Done

- **The sync of the Quran Foundation's translations works again.** Its token was of 19 translations and the list asked for has 18: such an answer now asks for everything anew. Seen on
  his database: 112,248 rows, 18 translations of 6,236 ayahs.
- **«تفسير أسماء الله الحسنى» of al-Zajjaj** (d. 311): 99 Names, whole. **«شأن الدعاء» of al-Khattabi** (d. 388): 100 numbers, only the part that explains the Names (pages 21 – 113); the part on
  the duas themselves is not taken.
- On the web: two more buttons above the Names; each book in its own order and numbers; «كل الكتب» shows all three, then the two lists of the hadith; one search. The licence is under every page of
  the two books and on the sources page; the guide says it in the 22 languages.
- Backend 1.17.0: `NameBookImport` reads the two files from a private folder. **Their text is in the database only.** A server without the folder does not show them.
- **Found by a test and corrected:** Enter pressed less than 0.3 s after typing in the index's search could cancel the page being opened.

## The two texts

From the OpenITI corpus 2025.1.9 (CC BY-NC-SA 4.0: named, not for sale, what was changed is said). Left out: the editor's introduction, notes and numbers. The ayahs are shown from the mushaf's text.

| Check | Result |
| --- | --- |
| al-Zajjaj against OpenITI's second copy, word by word | only the spacing of «و» differs |
| al-Khattabi | no second copy was found: its text was read whole |
| The 157 passages of the Quran against the mushaf | one differs, in the rasm only («ويبصط», al-Baqarah 245) |
| What the backend answers against the two files | 556 texts, 157 passages, 199 Names: no difference |
| Corrected in the files (listed in each, `corrections`) | 13: brackets, a surah's name or number, a letter («اليمن» for «اليمين») |

- Small slips of the digital text stay as the source has them, where no second copy or printed book was at hand.
- al-Zajjaj's text names almost no printed page: none is shown, none is guessed.

## Checks

| | |
| --- | --- |
| Backend | all the checks, 138 unit tests and 68 integration tests |
| Web | types, lint, 148 unit tests, the production build, the 35 browser tests (one failed at first: the race above; corrected, then twelve times right); looked at on a desktop and a phone, in Arabic and English |
| His database | backed up before 1.17.0 |

## What it does not prove

That our copy equals the source, not more. A student of knowledge still has to read it before the public release (§6.6).
