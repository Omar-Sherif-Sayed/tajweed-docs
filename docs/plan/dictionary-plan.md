# The Arabic dictionary (F52) — the plan

**Status: ✔ 2026-12-25 — approved by the author and built on the backend (1.10.0) and the web.** His words: «موافق على المعجم - وموافق انها
تنزل وتستخدم بالتشكيل». ⚠ The tashkeel's rights (§5) are settled before the public release. He asked for «معجم اللغة العربية كاملاً ب search بكل شيء» and
chose to start with it («أبدأ بالمعجم»). Sources and rights: [the record](../data-sources/dictionary-lessons-hosting-2026-12-25.md), §1.

## 1. What was checked

The files come from [khizanat-almaajim](https://github.com/samt-qa/khizanat-almaajim) 1.1.0, commit `16bd039` of 2026-12-25. Eight books to start with:

| Book | Author (d.) | Entries | Ayahs quoted, found in our Quran text | Fifteen roots beside a second site |
| --- | --- | --- | --- | --- |
| لسان العرب | ابن منظور (711) | 9,372 | ☐ other brackets | 96.8% the same |
| القاموس المحيط | الفيروزآبادي (817) | 10,372 | 390 of 416 | ☐ the site's search does not show it |
| الصحاح | الجوهري (393) | 5,655 | 193 of 208 | 99.8% |
| مقاييس اللغة | ابن فارس (395) | 4,792 | 541 of 546 | ☐ the site's search does not show it |
| المصباح المنير | الفيومي (770) | 2,978 | 371 of 373 | 100% |
| مختار الصحاح | الرازي (666) | 3,486 | 649 of 661 | 100% |
| المفردات في غريب القرآن | الراغب (502) | 1,624 | ☐ other brackets | 100% |
| النهاية في غريب الحديث | ابن الأثير (606) | 4,294 | ☐ other brackets | 76.2% — ☐ the cause is not settled; in the one entry looked at, 99% of its words are there |

- 42,573 entries, 43.6 million characters. The second site is `arabiclexicon.hawramani.com`; thirteen of the fifteen pages opened. The measure is runs of eight words.
- Of the ayahs not found, those looked at (four a book) are other readings («وقتت», «بالوادي», «بسطان») or other spellings, not mistakes of the copy.
- The project states its own limits ([`QUALITY.md`](https://github.com/samt-qa/khizanat-almaajim/blob/main/docs/QUALITY.md)): the roots of القاموس are inferred, by the tool, and some are wrong.
- These were samples; the whole books follow.

### 1.1 The whole books beside OpenITI's copies (2026-12-25)

Runs of four words, without tashkeel: how much of our copy is found in one or in either of two other copies.

| Book | One copy | Either of two | Entries under half |
| --- | --- | --- | --- |
| لسان العرب | 91.75% | 99.79% | 3 (14 words) |
| القاموس المحيط | 98.42% | 99.86% | 2 (9 words) |
| الصحاح | 99.66% | – | 0 |
| مقاييس اللغة | 99.03% | – | 2 (83 words) |
| المصباح المنير | 79.94% | 90.88% | 23 (434 words): the other copies' brackets and spelling differ |
| مختار الصحاح | 96.39% | 97.81% | 13 (143 words), mostly cross references |
| المفردات | 90.64% | 91.36% | 8 (118 words): references of ayahs written into one copy |
| النهاية | 94.74% | 99.76% | 0 — the 76.2% above was the comparison site's edition, not our copy |

- Equal to another digital copy is **not** checked against the printed book; copies may share a mistake.
- لسان العرب 1193 (هرث) has no text in the source: left out. **42,572 entries** are kept, every stored text equal to its file.

## 2. The tables (backend 1.10.0)

| Table | Columns |
| --- | --- |
| `dictionary` | `pk_id`, `code` (unique), `title`, `author`, `death_year_hijri`, `edition`, `publisher`, `source_url`, `entry_count`, `position`, `created_at`, `updated_at` |
| `dictionary_entry` | `pk_id`, `dictionary_id` → `dictionary`, `source_number` (the project's stable number), `position` (the book's order), `head`, `text`, `volume`, `page`, `chapter`, `is_section`, `root_inferred`, `search_vector` (the words without tashkeel, for the search), `created_at`, `updated_at`; unique (`dictionary_id`, `source_number`) and (`dictionary_id`, `position`) |
| `dictionary_entry_root` | `entry_id` → `dictionary_entry`, `root`; key (`entry_id`, `root`), index on `root` |

The text is kept as the file has it. It is read once from the project's release, its SHA-256 and the counts checked, by a switch that is off by
default, as with the translations; nothing of it goes into GitHub.

## 3. The search and the page

- One box: a root, a word, a sentence, with or without tashkeel, in all the books or chosen ones. Order: the root, then the entry's
  title, then inside the text with the words tinted; there, the entries of the root the word may come from are first (2026-12-25). «ال», the hamza's shapes and ة/ه do not matter.
- An entry: the whole text, the book, its author, volume and page; the same root in the other books as tabs; copy with its source;
  the entry before and after; report a mistake. An inferred root says so.
- Browsing by letter, then root. The interface in the 22 languages; the books in Arabic.
- An ayah inside an entry is shown as the book has it, not dressed as the mushaf, with a note that a book may quote another reading.
- Later: from a word of an ayah to its root. A source was found on 2026-12-25: the [Quranic Arabic Corpus](https://corpus.quran.com/download/)
  (Kais Dukes), corrected in [quran-morphology](https://github.com/mustafa0x/quran-morphology). ☐ Its licence is the GNU GPL with terms of its own: to be read
  before it is used.

## 4. The steps

1. ✔ The full comparison (§1.1). 2. ✔ Backend. 3. ✔ Web. 4. ☐ The other 45 books, a few at a time. ☐ The phones.

**To load the books:** start the backend once with `DICTIONARY_IMPORT_ON_START=true`. It downloads the 25 files, checks them and writes them in the
background: one to three minutes, about 160 MB in the database. Until then the page says the books are not loaded.

## 5. What the author was asked (approved 2026-12-25)

1. **The tables and the plan.** 2. **The eight books**, or others among the [53](https://github.com/samt-qa/khizanat-almaajim/blob/main/docs/SOURCES.md).
3. ⚠ **The tashkeel.** The project says the tashkeel and page numbers of a modern edition belong to its editor or publisher, and gives no
   right to them; our rule §6.8 does not use a source whose rights are unclear. A dictionary without tashkeel loses much of its use. Proposed:
   build it with the tashkeel on his machine, and settle this (a letter, or an old printing) **before it is public**.
