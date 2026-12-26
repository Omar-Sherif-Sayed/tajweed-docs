# F39 the Names of Allah — the plan (2026-12-26)

**Status: ✔ built on the backend (1.15.0, 1.15.1) and the web, 2026-12-26**, after the author's «موافق علي الأثنين» to §3 and §4. ☐ The phones; ☐ a student of
knowledge reads it before the public release (`AGENTS.md` §6.6).

## 1. The book

**«شرح أسماء الله الحسنى في ضوء الكتاب والسنة»**, سعيد بن علي بن وهف القحطاني رحمه الله (مطبعة سفير، الرياض، توزيع مؤسسة الجريسي،
264 pages): the author of «حصن المسلم» and of the two books already in the application, and one of the three books named for F39. It
has 99 Names with the evidence of each, fifteen chapters before them on the rules of the Names and Attributes, and at the end
fatwas of the Permanent Committee.

| | |
| --- | --- |
| Where the text comes from | [shamela.ws/book/96493](https://shamela.ws/book/96493), the same library as the two books before it |
| The second copy it was compared with | [«الثمر المجتنى»](https://shamela.ws/book/96460), the Sheikh's own abridgement |
| The rights | the Sheikh's printed notice, followed for his other books: free printing and distribution, nothing removed, added or changed, «وقف لله تعالى». The official PDF of this very book has no rights page; the notice was read again in the volume [703](https://binwahaf.com/ar/book/703/) of his site, page 3 (1436H) |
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
  «النساء ٤٣» for 4:149, and «البقرة ٢٦٤» for 16:107. The Sheikh's official PDF has the same numbers: they are the book's own words, and stay as they are.
- **Against the Sheikh's official PDF** (§3): below.

## 3. The official PDFs (downloaded with his yes, 2026-12-26)

| File of `binwahaf.com` | Bytes · SHA-256 | What it showed |
| --- | --- | --- |
| [705](https://binwahaf.com/ar/book/705/) «شرح أسماء الله الحسنى», 205 pages | 1,730,761 · `8c0dbe8e…32b` | **the whole book compared letter by letter, both ways (136,851 letters): no word is missing here, and none of the PDF's text is missing here.** 589 of the 592 footnotes have the same digits one by one; the other three only begin their page differently. No new correction |
| [1359](https://binwahaf.com/ar/book/1359/) «العلاج بالرقى», 91 pages | 2,422,684 · `7b7adc1a…d24` | the ruqyah already in the application, the same edition page for page: its 5,900 words outside the ayahs were compared (5,734 by the program, the others by eye on 53 pages). **No difference** |
| [669](https://binwahaf.com/ar/book/669/) «الثمر المجتنى» | 1,182,953 · `9bbccfdc…ae4` | not compared: the full book's own PDF was enough |
| [703](https://binwahaf.com/ar/book/703/) the three books in one volume, 321 pages | 88,798,781 · `8e110510…1ae` | pictures without text; its page 3 has the Sheikh's notice |

⚠ The comparison is of letters and digits; vowels were compared with the abridgement and the database (§2), and by eye on part of the pages. It proves that the
copy here is the Sheikh's book, and does not take the place of a scholar's reading. They stay on the computer, outside every repository.

## 4. The tables — migration 1.15.0 (✔ his yes, 2026-12-26)

The five `dua_*` tables fit this book as they are. Two changes only:

| Change | Exactly |
| --- | --- |
| `dua_book`, the check `ck_dua_book_kind` | allows `NAMES` beside `DUA` and `RUQYAH` |
| a new table `dua_name` | `pk_id` serial PK · `book_id` smallint NOT NULL FK `dua_book` · `chapter_id` integer NOT NULL FK `dua_chapter` · `number` smallint NOT NULL (1 – 99) · `name` text NOT NULL (verbatim) · `created_at`, `updated_at` · unique (`book_id`, `number`) |

Several Names can share one entry in the book (65 entries for 99 Names): that is why the name points to its chapter. The file is
imported by a migration that checks its SHA-256 and counts, as for the duas (1.15.1).

## 5. The page (design 7, 22 languages) — ✔ `/names` and `/names/{chapter}`

- **«أسماء الله الحسنى»**: the 99 Names in the book's order and numbers, with a search; a Name opens its entry with its ayahs (each opens
  in the reader), its hadiths and its footnotes.
- **The rest of the book** below them: the introduction, the fifteen chapters, the fatwas, whole and in order. The fifteenth is only the heading of the
  entries, so the list leaves it out.
- Only the book's words; no line of ours beside them (his decision R15). No drawing of any Name's meaning. The text is Arabic in
  every language, with the note that no translation is licensed yet.
- Sources, the guide, and «كل الأقسام» name it.

## 6. Done means (✔ 2026-12-26)

The backend's checks and integration tests; the web's lint, tests and build; the pages seen at phone and desktop width, in an RTL and an LTR
language, by day and by night; the records.
