# Many books in every section — plan (2026-12-26)

The author, 2026-12-26: «عاوز في كل الأقسام أني أعتمد علي كتب كتير» — no section relies on one source. Several books beside
each other, each with its own words, order and numbers; a search in one book or in all of them. Nothing is merged, and no
line of ours says which is right (AGENTS §6.10).

Legend: **✔** done · **◐** partly · **☐** waits for the author's yes · **⏸** waits for an answer to a letter.

## 1. Where every section stands

| Section | Books today | Books that can be added |
| --- | --- | --- |
| Hadith (F13) | ✔ 19 collections of sunnah.com with the six books first, and HadeethEnc's encyclopedia; a search everywhere · ✔ Malik's Muwatta (Yahya al-Laythi) · ✔ Sunan al-Darimi (2026-12-27) | ☐ Musnad Ahmad whole, Sahih Ibn Khuzayma, al-Hakim's Mustadrak: sunnah.com's API gives none of their hadiths, or only some (Ahmad: 1,359) |
| Names of Allah (F39) | ✔ al-Qahtani's explanation · ✔ the list in al-Tirmidhi 3507 · ✔ the list in Ibn Majah 3861 · ✔ al-Zajjaj (d. 311) «تفسير أسماء الله الحسنى» · ✔ al-Khattabi (d. 388) «شأن الدعاء», its part on the Names (2026-12-27) | later al-Bayhaqi «الأسماء والصفات» · ⏸ Ibn Uthaymin, al-Sa'di, al-Badr |
| Adhkar (F12) | «حصن المسلم» · ✔ al-Nawawi (d. 676) «الأذكار» · ✔ Ibn Taymiyya (d. 728) «الكلم الطيب» · ✔ al-Nasa'i (d. 303) «عمل اليوم والليلة» (2026-12-27) · ✔ Ibn al-Sunni (d. 364) «عمل اليوم والليلة» (2026-12-28) · ✔ Ibn al-Qayyim «الوابل الصيب» (2026-12-29) | — |
| Duas (F23) | «الدعاء من الكتاب والسنة» · ✔ al-Bayhaqi (d. 458) «الدعوات الكبير» (2026-12-27) · ✔ al-Tabarani (d. 360) «الدعاء» (2026-12-29) | — |
| Ruqyah (F38) | «العلاج بالرقى من الكتاب والسنة» | ✔ Ibn al-Qayyim (d. 751) «الطب النبوي» |
| Virtues (F29) | «حصن المسلم», «الجامع المختصر لفضائل الآيات والسور», HadeethEnc | ✔ Ibn Kathir (d. 774) «فضائل القرآن» · ✔ al-Nasa'i (d. 303) «فضائل القرآن» (2026-12-27) · ✔ al-Nawawi (d. 676) «التبيان في آداب حملة القرآن» (2026-12-29) |
| Stories of the prophets (F20), the Seerah (F55), Companions (F21, F22) | ✔ Ibn Hisham (d. 213) «السيرة النبوية» · ✔ Ibn al-Qayyim (d. 751) «زاد المعاد» · ✔ Ibn Kathir (d. 774) «قصص الأنبياء» (2026-12-30), ✔ al-Suyuti (d. 911) «تاريخ الخلفاء» (2026-12-30), all in the library and in the Lives | ⏸ al-Nasa'i «المناقب» (parallel «فضائل الصحابة») · ◐ Ibn Hajar «الإصابة», 75 lives (2027-01-01, [session](../sessions/2027-01-01-faith-isaba.md)) |
| Tafsir (F5), translations, dictionary (F52), reciters (F3) | ✔ several each | — |

## 2. What was read and checked

- **The three lists of the Names differ, as the author said.** al-Tirmidhi's (99) is the one recited in Egypt; 29 of its
  entries are not written so in al-Qahtani's 99, and four of these are the same Name in another form («المتعالي» /
  «المتعال», «الجامع», «النور», «البديع»). Ibn Majah's has 101 entries, «الصمد» and «الرحيم» twice; it is shown as written.
- **What the sources say of the two narrations** is shown with them: al-Tirmidhi's own words after the hadith, and the grade
  sunnah.com gives (Darussalam: weak, both; al-Albani: weak, in Mishkat 2288). The grade stood only beside the English
  text; the Arabic interface now shows it too, for every collection.
- **Where the texts are.** Every book of §1 marked ☐ is in the OpenITI corpus (github.com/OpenITI) as a text file, most of
  them from al-Shamela; the file's head names the editor and the publisher (al-Zajjaj and al-Khattabi: edited by Ahmad
  Yusuf al-Daqqaq, Dar al-Thaqafa al-Arabiyya). These two were read whole and checked ([session](../sessions/2026-12-27-names-two-more-books.md)).

## 3. Rights

The books are centuries old. The editor's introduction, notes and tashkeel may not be free: only the author's own text is taken,
without the editor's notes, into the database only, never to GitHub — as with the dictionaries (decision R13, closed by
the author on 2027-01-02). OpenITI 2025.1.9 is CC BY-NC-SA 4.0 (read
2026-12-26): it is named under every page of the two books, with what was left out; the application is free and sells nothing.

## 4. How a book is added

1. The author's yes to the download (name, source, size), and to the exact tables.
2. The text is compared, word by word, with a second copy; what differs is looked up in the printed book.
3. Its chapters and Names are cut by a script with counts that must match, and its SHA-256 is recorded.
4. The web shows it as one more button above the same page; the search covers it with the others.

**Tables.** For the Names, the duas, the ruqyah: the `dua_*` tables hold a book already; al-Zajjaj and al-Khattabi are two more rows
of `dua_book` with their chapters and Names, no new table. The adhkar have tables of their own (`hisn_*`): a second book
is in the `dua_*` tables with the kind `ADHKAR` (since 1.18.0). The hadith books without grades need a
decision: the `sunnah_*` tables belong to sunnah.com's sync, so they would get their own.

## 5. Order proposed

2026-12-28 (ChatGPT) · [Task 12 source review](../sessions/2026-12-28-task-12-sources.md). The author approved [Claude’s decisions](../handoff/copy/tasks/task-12-review.md). Resume in the same order.

1. ✔ **al-Zajjaj and al-Khattabi**, 2026-12-27: `dua_*` tables, a private folder read at start (`PrivateBookImport`), never GitHub.
2. ✔ al-Nawawi's «الأذكار» beside «حصن المسلم» (his yes to the download, 2026-12-27). Built 2026-12-27 [(session)](../sessions/2026-12-27-adhkar-nawawi.md).
   - *Edition:* the six copies at OpenITI were compared; the base is Shamela 13566 (ed. Muhyi al-Din Mistu, Dar Ibn Kathir, 1410 / 1990; 1.4 MB, SHA-256 `e46e7e59…`), whose pages match the print. No copy has tashkeel.
   - *Corrected:* 242 slips of the copy (broken words, wrong names, words fallen out of a hadith or dua), each only where other copies agree against it, and 12 places in or around an ayah. A reading that makes sense stays as this edition has it. Every change is written in the file. Left out: the editor's preface, notes and takhrij.
   - *Result:* `adhkar-nawawi.json`, 359 chapters in 23 parts, 1,507 passages, the hadiths numbered 1 – 1091 (162 twice, as in the copy), 298 passages of the Quran, each found in the mushaf. Scripts: `tools/adhkar_fix.*`, `adhkar_quran.json`, `build_adhkar.py`, `check_adhkar.py` there.
   - *Tables* (his yes, 2026-12-27): `dua_book.kind` also allows `ADHKAR`; the new nullable column `dua_chapter.part`. «حصن المسلم» keeps its own tables.
3. ✔ Malik's Muwatta and al-Darimi (his yes to the six downloads, 2026-12-27). [The texts](../sessions/2026-12-27-muwatta-darimi-texts.md), then [the tables, the API and the web](../sessions/2026-12-27-hadith-two-more-books.md), the same day.
   - *Editions:* the Muwatta in the narration of Yahya al-Laythi, numbers of Muhammad Fu'ad Abd al-Baqi (Shamela 1699); al-Darimi, ed. Husayn Salim Asad (Shamela 21795). Each compared with two other copies.
   - *Result:* the Muwatta 61 books, 703 chapters, 1,891 texts; al-Darimi 24, 1,374 and 3,546. No tashkeel in any copy.
   - *Grades:* those of a modern editor (Asad on al-Darimi) are his work: not taken. The page shows the book without a grade.
   - *Tables* (his yes, 2026-12-27), new and apart from the `sunnah_*` tables of the sync (all with `created_at`, `updated_at`; they serve any later hadith book):
     - `hadith_book`: `pk_id` smallint, `code` varchar(30) unique, `title`, `author`, `narrator` (nullable), `edition`, `source_url` text, `sha256` char(64)
     - `hadith_section` (a كتاب): `pk_id`, `book_id`, `position`, `number_in_book` smallint (nullable: the introduction), `title` text, `page` smallint (nullable)
     - `hadith_chapter` (a باب): `pk_id`, `section_id`, `position`, `title` text (nullable: one is untitled), `page` smallint (nullable)
     - `hadith_item`: `pk_id`, `chapter_id`, `position`, `number_in_book` varchar(20) (nullable; «1224 م»), `text`, `page` smallint (nullable)
     - `hadith_quran_passage`: `pk_id`, `item_id`, `occurrence`, `surah_id`, `ayah_from`, `ayah_to` smallint, `word_from`, `word_to` smallint (nullable)
   - *Other narrations of the Muwatta* at OpenITI (al-Shaybani, Abu Mus'ab, Ibn al-Qasim, Suwayd, Ibn Ziyad): books of their own, never mixed with this one; later.
4. ✔ Ibn al-Qayyim's «الطب النبوي» and Ibn Kathir's «فضائل القرآن» (his yes to the eight downloads and to the table, 2026-12-27): [the texts](../sessions/2026-12-27-tibb-fadail-texts.md), then [the application](../sessions/2026-12-27-tibb-fadail-app.md), backend 1.20.0 and web.
   - *Where:* «الطب النبوي» on the ruqyah page beside al-Qahtani's book; «فضائل القرآن» on the virtues page beside the three sources there.
   - *Table, approved 2026-12-27:* `dua_book.kind` also allows `VIRTUES`. No new table, no new column: the chapters, texts and passages fit `dua_chapter`, `dua_item` and `dua_quran_passage`. «الطب النبوي» needs no change (`RUQYAH`).
   - *To decide:* Ibn Kathir's book quotes weak narrations too, while F29 was planned for authentic hadiths only.
5. ✔ Ibn Taymiyya's «الكلم الطيب» and al-Bayhaqi's «الدعوات الكبير» (his yes to the seven downloads, 2026-12-27): [the session](../sessions/2026-12-27-kalim-dawat.md). No table changed.
   - ✔ *al-Nasa'i's «فضائل القرآن»* (the same day): the copies of the separate book do not write the prayer upon the Prophet ﷺ, so it was taken from his «السنن الكبرى» after his yes to the download: [the session](../sessions/2026-12-27-fadail-nasai.md). The same file holds his «عمل اليوم والليلة» and his «المناقب».
   - ✔ *al-Nasa'i's «عمل اليوم والليلة»* (the same day), from that file, compared with three other editions: [the session](../sessions/2026-12-27-yawm-nasai.md).
   - ✔ *Ibn al-Sunni's «عمل اليوم والليلة»*, 2026-12-28, from its two copies: [the session](../sessions/2026-12-28-yawm-sunni.md).
   - ✔ *Ibn al-Qayyim’s «الوابل الصيب»*, 2026-12-29 (ChatGPT), 160 chapters and 1033 paragraphs, including the treatise. [Source checks and results](../sessions/2026-12-29-wabil-sayyib.md).
   - ✔ *al-Tabarani's «الدعاء»*, 2026-12-29 (Claude), 346 chapters and 2,251 hadiths. [Source checks and results](../sessions/2026-12-29-dua-tabarani.md).
   - ✔ *al-Nawawi's «التبيان في آداب حملة القرآن»*, 2026-12-29 (Claude), 122 chapters. [Source checks and results](../sessions/2026-12-29-tibyan-nawawi.md).
6. Then the rest: the batches of §6.

A student of knowledge still has to read what is shown before the public release: a comparison proves that our copy equals
the book, not more.

## 6. The next books (the author, 2026-12-29: «زاد المعاد» added by his word, «وعاوز تضيف كتب كتييير»)

✔ The order was approved on 2026-12-29 («موافق، ابدأ»), and ✔ batch A is in the application (2026-12-29, [session](../sessions/2026-12-29-books-of-the-hereafter.md)), then ✔ batch B (2026-12-30, [session](../sessions/2026-12-30-books-of-the-prophets.md)). **Since 2026-12-30 a book is downloaded without waiting for his yes** («نزل كتب تانية ماتستناش موافقتي», [R21](decisions.md)); the batches go on in this order. All were found in the OpenITI corpus on 2026-12-29; the number
is the size of one copy's text in MB, then how many copies there are. Their editions are not chosen and nothing in them is checked yet.

| Batch | Books | For |
| --- | --- | --- |
| A · the Hereafter | al-Qurtubi «التذكرة» 2.2, 3 · Ibn al-Qayyim «حادي الأرواح» 1.0, 3 · Ibn Rajab «التخويف من النار» 0.5, 3 · Ibn Rajab «أهوال القبور» 0.4, 3 · al-Bayhaqi «البعث والنشور» 0.6, 5 | the first three subjects |
| B · the Prophet ﷺ and the prophets | **Ibn al-Qayyim «زاد المعاد»** 5.5, 2 · Ibn Kathir «قصص الأنبياء» 1.7, 2 · Ibn Hisham «السيرة النبوية» 2.7, 6 | F20, the Seerah, F48, prayer, fasting, Hajj, medicine |
| C · the ayahs and the heart | al-Nawawi «رياض الصالحين» 1.3, 5, whose chapters open with ayahs · al-Marwazi «تعظيم قدر الصلاة» 1.2, 2 · Ibn al-Qayyim «عدة الصابرين» 0.7, 4 ([waits for a better copy](../sessions/2026-12-31-jami-ulum-heart.md)), «الداء والدواء» 0.7, 5, «الفوائد» 0.5, 2 · ✔ Ibn Rajab «جامع العلوم والحكم» (2026-12-31, [session](../sessions/2026-12-31-jami-ulum-heart.md)) · ✘ Ibn Abi al-Dunya «الصمت وآداب اللسان», [left out by the author](../sessions/2026-12-31-tongue-enemy.md) · ✔ al-Dhahabi «الكبائر», [whole](../sessions/2026-12-31-recitation-search.md) | the thin subjects, prayer |
| D · the Companions and the Caliphs | al-Nasa'i «المناقب» (held) · ✔ al-Suyuti «تاريخ الخلفاء» (2026-12-30, [session](../sessions/2026-12-30-tarikh-khulafa.md)) | F21, F22 |
| D2 · the scholars of the other sciences (his word, 2026-12-30) | the books of biographies, and the books of Ibn Sina, al-Khwarizmi, al-Idrisi and others: ✔ [35 lives from 15 books of biographies](../sessions/2026-12-30-sciences-scholars.md); their own books: ✔ [«الجبر والمقابلة», «نزهة المشتاق»](../sessions/2026-12-30-khwarizmi-idrisi.md), ✔ [«المناظر»](../sessions/2026-12-30-manazir-lands.md), ✔ [84 entries of «معجم البلدان»](../sessions/2026-12-31-buldan-cleaned.md), ☐ [the others](sciences-scholars-plan.md) | F51 |
| E · the large ones | ✔ al-Bayhaqi «الاعتقاد» 0.6 ([2027-01-01](../sessions/2027-01-01-faith-isaba.md)) · ✔ al-Bayhaqi «شعب الإيمان» and ✔ Ibn al-Qayyim «مدارج السالكين» ([2027-01-02](../sessions/2027-01-02-subjects-causes-books.md)) · ◐ Ibn Hajar «الإصابة» 10, 6 (523 lives) · al-Dhahabi «سير أعلام النبلاء» 22, 9 · Ibn Kathir «البداية والنهاية» 21, 16 | every subject, F21, F22, F51 |
