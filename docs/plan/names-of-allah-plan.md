# F39 the Names of Allah — the plan (2026-12-26)

**Status: ☐ waiting for the author's yes to §4 (the tables) and §3 (four PDFs).** He said «أبدأ ب أسماء الله الحسني» on 2026-12-26. The text is
taken, checked and ready on the computer; no code is written.

## 1. The book

**«شرح أسماء الله الحسنى في ضوء الكتاب والسنة»**, سعيد بن علي بن وهف القحطاني رحمه الله (مطبعة سفير، الرياض، توزيع مؤسسة الجريسي،
264 pages): the author of «حصن المسلم» and of the two books already in the application, and one of the three books named for F39. It
has 99 Names with the evidence of each, fifteen chapters before them on the rules of the Names and Attributes, and at the end
fatwas of the Permanent Committee.

| | |
| --- | --- |
| Where the text comes from | [shamela.ws/book/96493](https://shamela.ws/book/96493), the same library as the two books before it |
| The second copy it was compared with | [«الثمر المجتنى»](https://shamela.ws/book/96460), the Sheikh's own abridgement |
| The rights | the Sheikh's printed notice, followed for his other books: free printing and distribution, nothing removed, added or changed, «وقف لله تعالى». ☐ The rights page of this very book is read in its PDF (§3) |
| Not needed | a letter. The other two books of F39 (al-Sa'di / Ibn Uthaymeen, al-Badr) still wait for their owners and can be added later beside it |

## 2. What was checked (2026-12-26)

- **Against the abridgement:** 16,401 of its 16,416 words are the same words in the full book, and 3,403 of the 3,404 of its footnotes. The
  others are slips of typing on one side or the other.
- **Every word** (28,201) against the hadith, tafsir and dictionary texts of the database: 181 are met nowhere else; each was read
  in its place.
- **373 passages of the Quran** were found in the Tanzil text by their letters; what is shown is Tanzil's. Ten ayahs the site typed
  inside footnotes are Tanzil's words now too.
- **Eleven corrections**, each written in the file with its page and its reason. Two unusual wordings are left as the book has them.
- 83 chapters, 564 paragraphs, all 592 footnotes in their places, 99 Names each with its entry.
- ⚠ In four places the ayah's number in the footnote is not the one of the Tanzil text: twice in al-Fatihah (the basmala is counted otherwise),
  «النساء ٤٣» for 4:149, and «البقرة ٢٦٤» for 16:107. The book's words stay as they are; ☐ they are looked up in the PDF.

## 3. ☐ To download, with the author's yes — from the Sheikh's official site

| File | Size | What for |
| --- | --- | --- |
| [«شرح أسماء الله الحسنى»](https://binwahaf.com/ar/book/705/) | 1.7 MB | the rights page; the strongest check of this book |
| [«الثمر المجتنى»](https://binwahaf.com/ar/book/669/) | 1.2 MB | the same, for the abridgement |
| [«العلاج بالرقى من الكتاب والسنة»](https://binwahaf.com/ar/book/1359/) | 2.4 MB | the check the ruqyah did not have: the plan of F38 said, wrongly, that the site does not have it |
| [«حصن المسلم مع كتاب الدعاء ويليه العلاج بالرقى»](https://binwahaf.com/ar/book/703/) | 88.8 MB | one volume shaped like his printed copy: it can stand for the comparison he was to make by hand |

They stay on the computer, outside every repository.

## 4. ☐ The tables — migration 1.15.0

The five `dua_*` tables fit this book as they are. Two changes only:

| Change | Exactly |
| --- | --- |
| `dua_book`, the check `ck_dua_book_kind` | allows `NAMES` beside `DUA` and `RUQYAH` |
| a new table `dua_name` | `pk_id` serial PK · `book_id` smallint NOT NULL FK `dua_book` · `chapter_id` integer NOT NULL FK `dua_chapter` · `number` smallint NOT NULL (1 – 99) · `name` text NOT NULL (verbatim) · `created_at`, `updated_at` · unique (`book_id`, `number`) |

Several Names can share one entry in the book (65 entries for 99 Names): that is why the name points to its chapter. The file is
imported by a migration that checks its SHA-256 and counts, as for the duas.

## 5. The page (design 7, 22 languages)

- **«أسماء الله الحسنى»**: the 99 Names in the book's order and numbers, with a search; a Name opens its entry with its ayahs (each opens
  in the reader), its hadiths and its footnotes.
- **The rest of the book** below them: the introduction, the fifteen chapters, the fatwas, whole and in order.
- Only the book's words; no line of ours beside them (his decision R15). No drawing of any Name's meaning. The text is Arabic in
  every language, with the note that no translation is licensed yet.
- Sources, the guide, and «كل الأقسام» name it.

## 6. Done means

The backend's checks and integration tests; the web's lint, tests and build; the pages seen at phone and desktop width, in an RTL and an LTR
language, by day and by night; the records.
