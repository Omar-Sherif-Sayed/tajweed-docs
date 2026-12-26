# 2026-12-26 — the six books complete, the hadith page, the reciter of the memorisation, the Names in several books

The author asked for four things: his Drive, more than one source in every section, the six books with a search everywhere,
and a choice of the reciter in the memorisation. Seeing the books he asked: «دي كامله؟».

## Done

- **The six books are complete** (backend 1.16.0, the change of `sunnah_hadith` approved by him the same day). 139 hadiths were missing: 131 of
  al-Tirmidhi (the 78 of «كتاب الأطعمة», answered empty on 2026-12-07, and second narrations that carry the number of the first), four of Ibn Majah,
  three of al-Nasa'i, one of Muslim. After the sync every book holds what sunnah.com counts in it:

  | al-Bukhari | Muslim | Abu Dawud | al-Tirmidhi | al-Nasa'i | Ibn Majah |
  | --- | --- | --- | --- | --- | --- |
  | 7,277 | 7,459 | 5,276 | 4,053 | 5,768 | 4,345 |

  Not complete at sunnah.com itself: Musnad Ahmad (1,359 only), Bulugh al-Maram (5 of its books); Malik, al-Darimi and others: none.
- **One hadith page:** a search in everything; «كتب الحديث», the six first; «موسوعة الأحاديث» with its categories as they were. Each part, each book, each
  chapter and each category has its own search, by words, a phrase or a number.
- **The grade is shown under the Arabic.** sunnah.com writes it beside the English text only in al-Tirmidhi, al-Nasa'i, Ibn Majah and Ahmad: the Arabic
  interface showed those hadiths without it. Found today, and corrected.
- **The memorisation:** the reciter is chosen on its page, among 192 recitations that can play from an ayah to an ayah, and kept apart from the listening choice.
- **The Names of Allah in three books:** al-Qahtani's, the list of al-Tirmidhi (the one known in Egypt) and that of Ibn Majah, one or all together, with one search.
- **[The plan of several books in every section](../plan/many-books-plan.md)**, with the first two books proposed.
- **The Drive:** a private folder made in his Drive, seen by him alone. The connector refuses a file of 8 MB already, so he uploads the copy and it is checked after.

## Checks

| Check | Result |
| --- | --- |
| Backend | all the checks, 138 unit tests and 66 integration tests |
| Web | types, lint, 147 unit tests, the production build, the 34 browser tests; looked at on a desktop and a phone, in Arabic, English and Urdu |
| The author's database | backed up before 1.16.0 and after the sync |

- **Found by the tests:** a run that passed a quarter past the hour ran the real sync into the tests' database, because the key is in this computer's environment.
  The integration tests now get no key and no schedule (`build.gradle`).
- **Found, not done:** the sync of the Quran Foundation's translations has failed since 2026-12-25 (its token no longer fits the list of translations asked for).

## What it does not prove

The counts are sunnah.com's own; the texts were not compared with the printed books.
