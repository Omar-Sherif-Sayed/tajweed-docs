# The Arabic dictionary (F52) — the plan

**Status: ✔ approved by the author and built on the backend and the web: eight books on 2026-12-25 (1.10.0), all 53 on 2026-12-26 (1.11.0).** His words: «موافق على المعجم - وموافق انها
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

### 1.2 The other 45 books (2026-12-25)

The author: «أضيف الـ 45 كلهم», the five books of terms included, in their own group. The same measure as §1.1: how much of our copy is found in another
copy, the better one where two were read. All together: **53 books, 256,051 entries**, 112 files. 73 entries have no text in the source and are left out.

| Kind | Book | Author (d.) | Entries | In another copy | Note |
| --- | --- | --- | --- | --- | --- |
| Language | كتاب العين | الخليل بن أحمد الفراهيدي (170) | 5,864 | 98.78% |  |
| Language | الجيم | أبو عمرو الشيباني (206) | 9,800 | 99.98% |  |
| Language | جمهرة اللغة | ابن دريد الأزدي (321) | 5,168 | 99.99% |  |
| Language | معجم ديوان الأدب | أبو إبراهيم الفارابي (350) | 24,038 | 99.96% |  |
| Language | البارع في اللغة | أبو علي القالي (356) | 746 | 99.99% |  |
| Language | تهذيب اللغة | أبو منصور الأزهري (370) | 7,331 | 99.76% |  |
| Language | المحيط في اللغة | الصاحب بن عباد (385) | 5,919 | 98.56% | taken out on 2026-12-30: its author was a Shia ([review](../sessions/2026-12-30-sunni-only-review.md)); 52 books and 250,132 entries are left |
| Language | مجمل اللغة | أحمد بن فارس (395) | 5,253 | 99.90% |  |
| Language | المحكم والمحيط الأعظم | ابن سيده (458) | 6,699 | 99.51% |  |
| Language | كتاب الأفعال | ابن القطاع الصقلي (515) | 6,070 | 97.13% |  |
| Language | أساس البلاغة | جار الله الزمخشري (538) | 3,738 | 97.96% |  |
| Language | شمس العلوم ودواء كلام العرب من الكلوم | نشوان الحميري (573) | 30,297 | 99.37% |  |
| Language | التكملة والذيل والصلة لكتاب تاج اللغة وصحاح العربية | رضي الدين الصغاني (650) | 8,828 | 100.00% |  |
| Language | العباب الزاخر واللباب الفاخر | رضي الدين الصغاني (650) | 1,580 | 99.98% | the source has only part of the book |
| Language | تاج العروس من جواهر القاموس | مرتضى الزبيدي (1205) | 11,959 | 99.56% |  |
| Rare words of the Quran and the hadith | غريب الحديث لأبي عبيد | أبو عبيد القاسم بن سلام (224) | 1,626 | 99.17% |  |
| Rare words of the Quran and the hadith | غريب الحديث لابن قتيبة | ابن قتيبة (276) | 1,695 | 99.39% |  |
| Rare words of the Quran and the hadith | غريب القرآن | ابن قتيبة (276) | 3,653 | 97.85% |  |
| Rare words of the Quran and the hadith | غريب الحديث للحربي | إبراهيم الحربي (285) | 384 | 98.03% |  |
| Rare words of the Quran and the hadith | غريب القرآن المسمى بنزهة القلوب | أبو بكر السجستاني (330) | 2,184 | 99.79% |  |
| Rare words of the Quran and the hadith | غريب الحديث للخطابي | أبو سليمان الخطابي (388) | 1,773 | 98.32% |  |
| Rare words of the Quran and the hadith | الغريبين في القرآن والحديث | أبو عبيد الهروي (401) | 2,964 | 99.99% |  |
| Rare words of the Quran and the hadith | مجمع الغرائب ومنبع الرغائب | عبد الغافر الفارسي (529) | 3,132 | – | ☐ no second copy found |
| Rare words of the Quran and the hadith | الفائق في غريب الحديث والأثر | جار الله الزمخشري (538) | 3,867 | 97.67% |  |
| Rare words of the Quran and the hadith | مشارق الأنوار على صحاح الآثار | القاضي عياض (544) | 3,805 | 92.62% | two copies; ☐ the cause of the difference is not settled |
| Rare words of the Quran and the hadith | المجموع المغيث في غريبي القرآن والحديث | أبو موسى المديني (581) | 2,555 | 100.00% |  |
| Rare words of the Quran and the hadith | غريب الحديث لابن الجوزي | ابن الجوزي (597) | 6,337 | 98.57% |  |
| Rare words of the Quran and the hadith | تحفة الأريب بما في القرآن من الغريب | أبو حيان الأندلسي (745) | 1,136 | 76.79% | the other copies are arranged differently, in very short pieces |
| Rare words of the Quran and the hadith | عمدة الحفاظ في تفسير أشرف الألفاظ | السمين الحلبي (756) | 1,711 | 100.00% |  |
| Rare words of the Quran and the hadith | بصائر ذوي التمييز في لطائف الكتاب العزيز | مجد الدين الفيروزآبادي (817) | 1,047 | 99.91% |  |
| Rare words of the Quran and the hadith | مجمع بحار الأنوار في غرائب التنزيل ولطائف الأخبار | محمد طاهر الفتني (986) | 6,003 | 99.99% |  |
| Terms | طلبة الطلبة | أبو حفص النسفي (537) | 1,702 | 98.52% |  |
| Terms | المغرب في ترتيب المعرب | ناصر الدين المطرزي (610) | 2,353 | 99.66% |  |
| Terms | المطلع على ألفاظ المقنع | شمس الدين البعلي (709) | 2,579 | 99.51% |  |
| Terms | التعريفات | الشريف الجرجاني (816) | 2,077 | 95.68% |  |
| Terms | التوقيف على مهمات التعاريف | عبد الرؤوف المناوي (1031) | 2,943 | 98.81% |  |
| Terms | الكليات | أبو البقاء الكفوي (1094) | 2,084 | – | ☐ no second copy found |
| Terms | كشاف اصطلاحات الفنون والعلوم | محمد علي التهانوي (1158) | 3,216 | 89.07% | the other copy translates the Persian passages |
| Terms | دستور العلماء | عبد النبي الأحمد نكري (1173) | 2,823 | – | ☐ no second copy found; three volumes only in the source |
| Topics and distinctions | الغريب المصنف | أبو عبيد القاسم بن سلام (224) | 7,198 | – | ☐ the other copy is only a small part of the book: not compared |
| Topics and distinctions | الأضداد | أبو بكر ابن الأنباري (328) | 356 | 99.72% |  |
| Topics and distinctions | الفروق اللغوية | أبو هلال العسكري (395) | 945 | 98.33% |  |
| Topics and distinctions | فقه اللغة وسر العربية | أبو منصور الثعالبي (429) | 2,218 | 99.83% |  |
| Topics and distinctions | المخصص | ابن سيده (458) | 1,942 | 99.61% |  |
| Colloquial | معجم تيمور الكبير في الألفاظ العامية | أحمد تيمور باشا (1348) | 3,881 | 96.76% |  |

**Known limits, most of them stated by the source** ([`QUALITY.md`](https://github.com/samt-qa/khizanat-almaajim/blob/main/docs/QUALITY.md)): العباب and دستور العلماء are not whole · كشاف
has 1,017 paragraphs in Persian · المخصص has no roots, being arranged by subject · in volumes 16 – 25 of تاج العروس a vowel sign often stands on the neighbouring letter · the
roots of several books are inferred · 31 entries of الجيم have no page. In two or three very long entries a sentence is not found beyond the 16,383rd word (PostgreSQL's limit).

⚠ The books of terms define words of creed as their authors saw them: a note by the reviewer (§18 Q12) before the public release.

## 2. The tables (backend 1.10.0, 1.11.0)

| Table | Columns |
| --- | --- |
| `dictionary` | `pk_id`, `code` (unique), `title`, `author`, `death_year_hijri`, `edition`, `publisher`, `source_url`, `entry_count`, `position`, `created_at`, `updated_at` |
| `dictionary_entry` | `pk_id`, `dictionary_id` → `dictionary`, `source_number` (the project's stable number), `position` (the book's order), `head`, `text`, `volume`, `page`, `chapter`, `is_section`, `root_inferred`, `search_vector` (the words without tashkeel, for the search), `created_at`, `updated_at`; unique (`dictionary_id`, `source_number`) and (`dictionary_id`, `position`) |
| `dictionary_entry_root` | `entry_id` → `dictionary_entry`, `root`; key (`entry_id`, `root`), index on `root` |

**1.11.0 (approved 2026-12-25):** `dictionary.category` (`LANGUAGE`, `GHARIB`, `TERMS`, `TOPICS`, `COLLOQUIAL`); `head` 200 → 300 and `chapter` 300 → 400 characters; `page` may
be empty. Added while building, for speed, and told to the author: the index `ix_dictionary_entry_place`.

The text is kept as the file has it. It is read once from the project's release, its SHA-256 and the counts checked, by a switch that is off by
default, as with the translations; nothing of it goes into GitHub.

## 3. The search and the page

- One box: a root, a word, a sentence, with or without tashkeel, in all the books or chosen ones. Order: the root, then the entry's
  title, then inside the text with the words tinted; there, the entries of the root the word may come from are first (2026-12-25). «ال», the hamza's shapes and ة/ه do not matter.
- An entry: the whole text, the book, its author, volume and page; the same root in the other books as tabs; copy with its source;
  the entry before and after; report a mistake. An inferred root says so.
- Browsing by letter, then root. The interface in the 22 languages; the books in Arabic.
- An ayah inside an entry is shown as the book has it, not dressed as the mushaf, with a note that a book may quote another reading.
- **With 53 books (2026-12-26):** the kinds are chips with their counts; «اختيار كتب» opens the books that have results, by kind; an entry shows eight books and
  «كل الكتب». Without a page the volume alone is shown.
- **A long entry is shown in paragraphs** (the author, 2026-12-25): a new line at the source's own line ends and after «.», «؟», «!» once a paragraph has 80 letters, both edges
  even. It is a display only: the text is not touched, and copying gives it as it is. «…» between the halves of a verse is in the source itself.
- From a word of an ayah to its root: [its own plan](ayah-word-dictionary-plan.md), built on 2026-12-26 (1.12.0).

## 4. The steps

1. ✔ The full comparison (§1.1). 2. ✔ Backend. 3. ✔ Web. 4. ✔ The other 45 books. ☐ The phones.

**To load the books:** start the backend once with `DICTIONARY_IMPORT_ON_START=true`. It downloads the 112 files, checks them and writes them in the
background: about five minutes, about 620 MB in the database; books already there are kept. Until then the page says the books are not loaded.

## 5. What the author was asked (approved 2026-12-25)

1. **The tables and the plan.** 2. **The eight books**, or others among the [53](https://github.com/samt-qa/khizanat-almaajim/blob/main/docs/SOURCES.md).
3. ⚠ **The tashkeel.** The project says the tashkeel and page numbers of a modern edition belong to its editor or publisher, and gives no
   right to them; our rule §6.8 does not use a source whose rights are unclear. A dictionary without tashkeel loses much of its use. Proposed:
   build it with the tashkeel on his machine, and settle this (a letter, or an old printing) **before it is public**. ✔ 2027-01-02: he asks for no permission (R13).
