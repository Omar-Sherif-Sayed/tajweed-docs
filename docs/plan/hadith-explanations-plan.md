# An explanation under every hadith — the plan (2026-12-31)

**Status: ✔ built, all four steps (his yes, 2026-12-31): HadeethEnc's explanations, «فتح الباري» and «المنهاج» ([session](../sessions/2026-12-31-hadith-explanations.md)), the four Sunan ([session](../sessions/2027-01-01-four-sunan-explanations.md)), and a second commentary beside each ([session](../sessions/2027-01-01-second-commentaries-subjects.md)).** His idea: as every ayah has its tafsir, every hadith has its explanation by a scholar.

## 1. Before it

- HadeethEnc: 2,776 hadiths in Arabic, each with a short explanation, and in up to 21 languages; 1,930 of them are told from al-Bukhari or Muslim. They are in the encyclopedia's own section only: the pages of the six books do not show them.
- «جامع العلوم والحكم» explains fifty hadiths, in the library.
- sunnah.com, where the six books come from, gives the hadith and its grade, no explanation. That is why most hadiths have none.

## 2. The books

Old books whose authors died long ago; only the author's own words are taken, never an editor's notes. All six were found in the open collection OpenITI and downloaded to the private folder of this machine to be measured (about 72 MB; 110 MB with the second copies).

| Collection | Explanation | Author | Our numbers with an explanation of their own | Its first words fit the hadith of that number |
| --- | --- | --- | --- | --- |
| al-Bukhari | «فتح الباري» | Ibn Hajar (d. 852) | 4,990 of 7,252 (69%) | 92% |
| Muslim | «المنهاج» | al-Nawawi (d. 676) | 2,140 of 3,017 (71%) | 94% |
| at-Tirmidhi | «تحفة الأحوذي» | al-Mubarakfuri (d. 1353) | 3,320 of 3,952 (84%) | 95% |
| Abu Dawud | «عون المعبود» | al-Azimabadi (d. 1329) | 4,675 of 5,274 (89%) | 93% |
| an-Nasa'i | the notes of al-Sindi | al-Sindi (d. 1138) | 2,178 of 5,756 (38%) | 83% |
| Ibn Majah | the notes of al-Sindi | al-Sindi (d. 1138) | 2,084 of 4,337 (48%) | 100% |

The fit is an automatic comparison of the first words after a number with the hadith of that number, not a reading. A hadith without a number of its own is mostly one told again: its explanation stands at another place, or the scholar explains it with the one beside it.

## 3. The steps proposed

1. **HadeethEnc's explanation in the six books**, where the encyclopedia holds the same hadith: short, easy, and translated.
2. **al-Nawawi on Muslim** and **Ibn Hajar on al-Bukhari**.
3. at-Tirmidhi and Abu Dawud, then Ibn Majah and an-Nasa'i.
4. A second explanation beside each, since no section rests on one source (R17): al-Khattabi, Ibn Battal, al-Ayni, al-Qastallani, the Muwatta's by Ibn Abd al-Barr.

Under a hadith, a closed button «الشرح», as the tafsir is under an ayah, with the book and its author. A number whose text does not fit its hadith is not shown until it is corrected. A hadith without an explanation says nothing rather than borrowing another's. The books are long (the middle length in «فتح الباري» is 2,000 letters, the longest 72,500): the first lines are shown, then «المزيد».

## 4. The tables it needs (✔ his yes, 2026-12-31; migration 1.25.0)

| Table | Columns |
| --- | --- |
| `hadith_commentary` | `pk_id`, `code`, `collection_id` → `sunnah_collection`, `title`, `author`, `author_died`, `edition`, `source_url`, `sha256`, `created_at`, `updated_at` |
| `hadith_commentary_passage` | `pk_id`, `commentary_id` → `hadith_commentary`, `position`, `number_in_book`, `volume`, `page`, `text`, `created_at`, `updated_at` |
| `hadith_commentary_link` | `passage_id` → `hadith_commentary_passage`, `hadith_id` → `sunnah_hadith` (one passage may explain several hadiths) |

Nothing that exists is changed or deleted. The texts stay in the private folder and the database, as the other books, never on GitHub.

## 5. What is not known yet

- Whether each copy is whole and right: a second copy of each is compared before it enters, as with every book.
- Dorar has explanations too; its key was asked for on 2026-11-20 and has not come.
