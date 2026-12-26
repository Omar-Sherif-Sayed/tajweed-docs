# F23 duas and F38 ruqyah — the plan (2026-12-26)

**Status: ✔ built 2026-12-26 on the backend and the web (§9). ☐ The author's sample against his printed copy.** The author approved
using al-Qahtani's book on 2026-12-26, asked for this plan, and then said «نزلهم» to the download.

## 1. The book, and where its text can come from

The author's printed copy is «الدعاء، ويليه العلاج بالرقى من الكتاب والسنة», سعيد بن علي بن وهف القحطاني رحمه الله, the
22nd printing, Shawwal 1434H, 160 pages. The Sheikh's official site was read on 2026-12-26 (its 13 pages of books): **it
does not list a book by this name.** It has:

| On [binwahaf.com](https://binwahaf.com/ar/book/) | What the site says | File |
| --- | --- | --- |
| [«الدعاء من الكتاب والسنة»](https://binwahaf.com/ar/book/733/) | The Sheikh's abridgement of the part on duas of the book below, with duas and notes he added | one PDF, 4.2 MB |
| [«الذكر والدعاء والعلاج بالرقى من الكتاب والسنة»](https://binwahaf.com/ar/book/691/) | The whole original: dhikr, duas and the ruqyah | four PDFs, 73 MB together |
| [«حصن المسلم»](https://binwahaf.com/ar/book/854/) | Already in the application (F12) | — |

So the duas have an official digital text. **The ruqyah's official text is in the original book**, not in an abridgement.
☐ Whether the ruqyah of his printed copy is the same text, shortened, is known only by comparing.

`archive.org` item `lis_adh08` holds the Arabic book too (`lis_adh0807.pdf`, the 1408H edition; corrected 2026-12-26): an older, shorter edition, used only to
compare with. Copies on other book sites do not say where they come from.

## 2. The rights

- His printed copy carries the same notice as [حصن المسلم](../permissions/answers/04-hisn-almuslim-printed-notice-2026-12-07.md):
  anyone may print and distribute it free, with nothing removed, added or changed, with «وقف لله تعالى» on the cover.
- ☐ **The rights page of each PDF must be read before anything is taken from it.** The site's footer says «جميع الحقوق محفوظة»,
  as it did for حصن المسلم, where the book's own notice was followed.
- What the notice asks shapes the screens: the book is shown whole and in its order, with its footnotes, and «وقف لله تعالى».
- The Arabic only. A translation has its own translator and needs its own permission.

## 3. How the text is taken — as for حصن المسلم, nothing typed

1. Read the PDF's rights page and edition; record its SHA-256.
2. See whether its text layer is sound. If not, the decoder made for حصن المسلم (glyph names) is tried. ⚠ If the pages are
   pictures, **stop and come back to the author**: a text read by a machine from pictures is not shipped without a full human check.
3. Compare with a second source: the duas that are also in حصن المسلم, and the hadiths in the sunnah.com collections of the database.
4. The author compares a sample with his printed copy (proposed: 20 duas and the whole ruqyah).
5. **The ayahs come from the shipped Tanzil text**, by surah and ayah, never from the book's copy (§6.1).

## 4. The tables — proposed (migration 1.14.0, module `dua`)

The shape of the `hisn_*` tables, with a book above them, so that one set serves both. No existing table changes.

| Table | Columns |
| --- | --- |
| `dua_book` | `pk_id` smallint PK · `code` varchar(30) NOT NULL UNIQUE · `kind` varchar(10) NOT NULL (`DUA`, `RUQYAH` — named check) · `title` text NOT NULL · `author` text NOT NULL · `edition` text NOT NULL · `source_url` text NOT NULL · `sha256` char(64) NOT NULL · `created_at`, `updated_at` |
| `dua_chapter` | `pk_id` serial PK · `book_id` smallint NOT NULL FK `dua_book` · `position` smallint NOT NULL · `title` text NOT NULL (verbatim) · `text` text NULL (a chapter that is prose: the virtue of dua, its manners) · `page` smallint NOT NULL · `created_at`, `updated_at` · unique (`book_id`, `position`) |
| `dua_item` | `pk_id` serial PK · `chapter_id` integer NOT NULL FK `dua_chapter` · `position` smallint NOT NULL · `number_in_book` smallint NULL · `text` text NOT NULL (verbatim) · `repeat_count` smallint NULL · `repeat_text` text NULL (the book's own words) · `page` smallint NOT NULL · `created_at`, `updated_at` · unique (`chapter_id`, `position`) |
| `dua_footnote` | `pk_id` serial PK · `chapter_id` integer NULL FK · `item_id` integer NULL FK (one of the two — named check) · `position` smallint NOT NULL · `text` text NOT NULL (verbatim: the takhrij and the grade) · `page` smallint NOT NULL · `created_at`, `updated_at` |
| `dua_quran_passage` | `pk_id` serial PK · `chapter_id` / `item_id` integer NULL FK (one of the two — named check) · `occurrence` smallint NOT NULL · `surah_id` smallint NOT NULL FK `surah` · `ayah_from`, `ayah_to` smallint NOT NULL · `word_from`, `word_to` smallint NULL · `created_at`, `updated_at` |

⚠ A proposal until the PDF is read: a book divided in another way changes the columns, and then he is asked again.

## 5. The screens (design 7, 22 languages)

- **«الأدعية»**: the book's chapters, searchable; a chapter's duas one under another, each with its takhrij, copy and counter as in the
  adhkar. A filter «من القرآن / من السنة» (his word, 2026-11-20). An ayah's dua opens the ayah in the reader.
- **«الرقية الشرعية»**: the book's chapters in its order; an ayah can be heard in the reciter the user chose; the counter where the book states a count.
- On both: the book, its author, its edition, «وقف لله تعالى», and the report-a-mistake link.
- On the ruqyah page, only the book's words: no line of ours that ruqyah does not replace a doctor (**the author, 2026-12-26**).
- The home's «كل الأقسام», the user guide (F53) and the Sources page get their rows.

## 6. The steps, and what is checked

| # | Step | Needs |
| --- | --- | --- |
| 1 | Download the PDFs, read the rights pages, say what the text layer gives | his yes (§7, 1) |
| 2 | The text as a file with its counts, the comparison report, the sample for his printed copy | step 1 |
| 3 | The tables and the import with checksum and counts; `GET /v1/duas/books`, `/books/{code}/chapters`, `/chapters/{id}` | his yes to §4 |
| 4 | The two screens, 22 languages, the tests, the guide | step 3 |

**The reviewer (§6.6):** the hadiths' grades are the book's own. The ruqyah is the part a student of knowledge should read first,
before the public release.

**What is possible without any of this:** حصن المسلم, already in the application, has chapters of the same subject: 45 (طرد الشيطان),
48 (ما يعوذ به الأولاد), 49 (الدعاء للمريض), 124 (من أحس وجعًا), 125 (من خشي أن يصيب شيئًا بعينه), 128 (رد كيد مردة الشياطين). A «الرقية» page could open
them from their place in that book. They are few, so this is not a substitute for the book.

## 7. Questions for the author

1. May the agent download the five PDFs from the Sheikh's official site: «الدعاء من الكتاب والسنة» (4.2 MB) and the original's four (73 MB)?
2. The ruqyah from the original book, on the official site, though it is longer than his printed copy (recommended: it is the only official digital text found)?
3. The five tables of §4?
4. The text in the public `tajweed-backend`, as for حصن المسلم, if the rights page allows it (recommended), or in the database only?
5. The line about the doctor on the ruqyah page? ✔ No (the author, 2026-12-26: «لا بلاش خلينا بكلام الكتاب، مش عاوز إضافات من مزاجنا»).

## 8. What the PDFs gave (step 1, 2026-12-26; the author: «نزلهم»)

Downloaded from `cdn.binwahaf.com` over HTTPS into the private folder `ai-agent-workspace\Tajweed\books\qahtani-2026-12-26` (never into a repository).

| File | Pages | SHA-256 | Its text | Its rights page |
| --- | --- | --- | --- | --- |
| «الدعاء من الكتاب والسنة» | 105 | `42b6dcafb19f46c7d0d5870db0afc77f96ca8dc683f786b38d5a42a9e8967c96` | **Real text with fonts**; its letters are coded, so a decoder is needed, as for حصن المسلم | ⚠ **It has none.** It was made by «رئاسة الشؤون الدينية بالمسجد الحرام والمسجد النبوي», its publications department |
| The original, volume 1 | 468 | `5d246a849c15ae1583e16472883e944b0d31bd86bcd7a12a51d6efabf27c6df5` | Pictures of pages | 3rd printing, Shaban 1422H: «حقوق الطبع محفوظة للمؤلف، إلا لمن أراد طبعه وتوزيعه مجانًا، بدون حذف أو إضافة أو تغيير، فله ذلك وجزاه الله خيرًا» |
| volume 2 | 404 | `652f6bc620f71047bb53d80b03fb75bbcc232c4851144369dd545a725b0eeef7` | Pictures | not opened |
| volume 3 (the duas) | 362 | `f8afb57796526ea57fd831ded55262302a562063ba909ed5499de5d5b78184c3` | Pictures | not opened |
| volume 4 (**the ruqyah**, pages 1215 – 1338, then the indexes) | 291 | `ca3c0b0b46885f0cb01ca914ef729c7b195977824bbedf5acd56aead578360b2` | **Pictures**; the text behind them is a machine's reading in Latin letters, of no use | the same notice as volume 1 |

- **The duas can be taken without typing.** The Sheikh's introduction says the book is his abridgement of the original's part on duas. Its parts: فضل الدعاء · آداب الدعاء وأسباب
  الإجابة · أوقات وأحوال وأماكن يُستجاب فيها الدعاء · الدعاء من الكتاب والسنة. The ayahs in it are drawn with the King Fahd Complex's page fonts; ours come from Tanzil in any case (§3, 5).
- **The ruqyah cannot, yet.** §3 says to stop at pictures and ask. The original's list of the Sheikh's books names a separate «العلاج بالرقى من الكتاب والسنة»;
  the official site's list does not have it.

**Questions:**

1. The duas first: the text decoded from this PDF, with the five tables of §4, in the public backend as for حصن المسلم? The PDF is silent on rights; the permission followed would be the Sheikh's own
   notice, printed in the original it abridges and in the author's copy (recommended). The page would name the edition, and the Presidency as its publisher.
2. The ruqyah: ask the Sheikh's site for the digital text of «العلاج بالرقى» and wait (recommended), or read the 124 pages by machine and have every page compared by a person before it is shown?
3. The line about the doctor: ✔ decided, none (§7, 5).

## 9. The texts found and built (2026-12-26; the author: «ابدأ», and another copy with the whole text rather than pictures or a letter)

**Both books have a whole digital text** in al-Maktaba al-Shamela, page for page as the print: the duas ([30900](https://shamela.ws/book/30900), the 21st edition, 1430H)
and the ruqyah ([96469](https://shamela.ws/book/96469), «العلاج بالرقى من الكتاب والسنة», مطبعة سفير، الرياض). No letter and no reading of pictures is needed. The permission followed is the
Sheikh's own notice (§2, §8). The saved pages stay in the private folder.

| | Duas | Ruqyah |
| --- | --- | --- |
| Chapters · items · footnotes | 6 · 215 (149 numbered duas: 48 from the Quran, 101 from the Sunnah) · 165 | 19 · 170 · 133 |
| Quran passages (shown from Tanzil) · counts | 53 · 1 | 29 · 2 |
| Compared with | the official PDF: duas 49 – 149 letter for letter, the references of 7 – 48 by eye | the 1408H edition and the scans of the original, word by word |
| Vowels against حصن المسلم | 761 shared words, 2 differ | 449 shared words, none differs |

- **Corrections of the digital text** — a wrong vowel, a missing letter, a stray bracket: each is listed in the file's `corrections` with its page. One is a number: the footnote of 25:74 has
  84 in the digital text and 74 in the official PDF.
- **The three duas that the 1430H edition and the PDF of 2025 word differently**, checked on 2026-12-26 at the author's request:

  | Dua | 1430H (ours) | PDF of 2025 | The hadith books, and the original book | Result |
  | --- | --- | --- | --- | --- |
  | 80 | has «وأعوذ بك من الشر كله…» | drops it | Ibn Majah 3846 and al-Adab al-Mufrad 639 have it; the original, page 1135, too | ours is right, unchanged |
  | 104 | «السموات» | «السماوات» | the same word, two spellings; Abu Dawud 1495, Ibn Majah 3858, Nasa'i 1300; the original, page 1164 | unchanged |
  | 127 | «قاتل كفرة الذين أوتوا الكتاب» | «قاتل الكفرة الذين…» | Musnad Ahmad 15492 (whose wording the book says it gives), al-Adab al-Mufrad 699 and the original, page 1198: «الكفرة الذين» | **ours was a slip, corrected** |

  Al-Hakim's own text of 127 was not found online; the book cites it for «آمين» only.
- **Slips of the vowels found on the way:** every phrase that also stands in the hadith books of sunnah.com was compared with them (2,648 words of the duas, 1,449 of the ruqyah), and
  marks no word can carry were searched for. 42 words more were corrected («دُعُيَ» → «دُعِيَ», «عُفُوٌّ» → «عَفُوٌّ»), each in its file's `corrections`. 1.14.2 brings an existing database to the
  corrected files.
- **Every word, later the same day** (the author: «هاعتمد عليك في المراجعة»): all the words of both books, and every pair of neighbouring words, were compared with the hadith, tafsir and
  dictionary texts of the database, and what was met nowhere was read in its place. The duas: nothing more. The ruqyah: **five vowels corrected** (pages 17, 34, 53, 79, 80), brought to an existing
  database by 1.14.3; the author's database was then compared with the files: every item and footnote is the same.
- ⚠ **What this does not prove:** a word that is itself possible but is not the print's. The official site has the ruqyah as a PDF after all
  ([1359](https://binwahaf.com/ar/book/1359/), 2.4 MB; §8 said it does not) and one volume shaped like his printed copy ([703](https://binwahaf.com/ar/book/703/), 88.8 MB).
- ✔ **The ruqyah against that PDF** (downloaded with his yes, 2026-12-26): the same edition page for page; the letters of its 5,900 words outside the ayahs compared, 5,734 by a program and the others by
  eye: no difference. The vowels were compared by eye only on those 53 pages.
- A count is given to a text only when the book states one count for it.
- Built: the five tables of §4 as approved, migrations 1.14.0 and 1.14.1, `GET /v1/duas/books` and `/v1/duas/books/{code}/chapters/{number}`; the web's `/duas` and `/ruqyah` in the 22 languages.

**☐ Left:** a student of knowledge reads the ruqyah before the public release.
