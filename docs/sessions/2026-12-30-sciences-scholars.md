# The scholars of the other sciences: their lives, 2026-12-30 (Claude)

The author: «موافق علي كل شيء، الحاجات الناقصه حاول تلاقيها في نسخ تانية», his yes to [the list](../plan/sciences-scholars-plan.md). This is its first part, the
lives; the scholars' own books follow. No table or endpoint changed.

## The scholars

**35** joined the scholars' part of «السير» (F51), which now has 88 in 15 groups. The 31 of the list, and four found in the later books: ابن طفيل، ابن بطوطة، ابن خلدون،
ابن الشاطر. The six new groups: medicine, mathematics and the stars, optics and chemistry, philosophy, geography and travels, language and letters. The family of Ibn Zuhr is one
life. **Not found**: a life of ابن ماجد; his «الفوائد» is in the corpus.

## The books

Fifteen books of biographies, `KNOWLEDGE`, only the lives chosen, each life whole («تراجم مختارة» stands in every title). From the OpenITI corpus; the texts stay in the private folder
and in the database, never on GitHub.

| Code | Book | Edition | Chapters | Texts |
| --- | --- | --- | --- | --- |
| `FIHRIST_NADIM` | «الفهرست» | Flügel, Leipzig, 1871 – 1872 | 10 | 56 |
| `SIWAN_HIKMA` | «تتمة صوان الحكمة», Ibn Funduq | the Shamela copy; no editor or publisher named | 9 | 95 |
| `UDABA_YAQUT` | «معجم الأدباء» | Dar al-Kutub al-Ilmiyya, 1411 / 1991 | 4 | 105 |
| `HUKAMA_QIFTI` | «أخبار العلماء بأخيار الحكماء» | Ibrahim Shams al-Din, Dar al-Kutub al-Ilmiyya | 14 | 56 |
| `MUJIB_MARRAKUSHI` | «المعجب» | Salah al-Din al-Hawwari, al-Maktaba al-Asriyya | 2 | 11 |
| `UYUN_ANBA` | «عيون الأنباء» | Nizar Rida, Dar Maktabat al-Hayat | 14 | 1,627 |
| `WAFAYAT_AYAN` | «وفيات الأعيان» | Ihsan Abbas, Dar Sader | 11 | 171 |
| `SIYAR_NUBALA` | «سير أعلام النبلاء» | under Shu'ayb al-Arna'ut, al-Risala, 3rd, 1405 / 1985 | 17 | 241 |
| `TARIKH_ISLAM` | «تاريخ الإسلام» | Umar al-Tadmuri, Dar al-Kitab al-Arabi | 2 | 15 |
| `WAFI_SAFADI` | «الوافي بالوفيات» | al-Arna'ut and Mustafa, Dar Ihya' al-Turath, 1420 / 2000 | 15 | 117 |
| `FAWAT_WAFAYAT` | «فوات الوفيات» | Ihsan Abbas, Dar Sader | 4 | 25 |
| `IHATA_GHARNATA` | «الإحاطة في أخبار غرناطة» | Dar al-Kutub al-Ilmiyya, 1st, 1424 | 2 | 13 |
| `DURAR_KAMINA` | «الدرر الكامنة» | Hyderabad, 2nd, 1392 / 1972 | 2 | 2 |
| `INBA_GHUMR` | «إنباء الغمر» | Hasan Habashi, Cairo, 1389 / 1969 | 2 | 2 |
| `DAW_LAMI` | «الضوء اللامع» | Dar Maktabat al-Hayat | 1 | 8 |

**111 chapters, 2,544 texts.** The corrections, each written in its file, come from the other copies of the same book. The beginning of Ibn Khaldun's life in «الضوء اللامع», with his name,
is lost in the base and was taken from another copy.

**Four lives were left out whole** for obscene words in them, since a life is shown whole or not at all: Ibn Khaldun in «الإحاطة», al-Jahiz and al-Biruni in «معجم الأدباء», al-Biruni
in «الوافي». Other books tell of all three.

## What the author should know

- The books speak harshly of some: of Ibn Sina and al-Farabi, of al-Kindi, of al-Tusi. It is shown as it stands, with no word of ours (R15, R17, R20).
- **Short, because the books are short**: al-Khwarizmi, al-Farghani and al-Zahrawi have a few lines, al-Idrisi about a page, in one book.
- The year of a death is shown only where the books agree.

## Checks

- **The files against the downloads**: an independent script; every difference is a listed correction, an editor's metre name, a surah's name after its ayah or a heading. The beginning and
  the end of each life were read; not every sentence was. A mistake that all copies share cannot be seen.
- **The API against the files**: 111 chapters, no difference.
- **Backend**: 138 unit and 87 integration tests. One integration test failed at first: it counts the lives of the list, 205 before and 240 now; it passed after its two numbers were changed.
- **Web**: 175 unit tests, types, lint, the production build and 61 browser tests, none failed; Ibn Sina's page was looked at by night too.
- **Looked at**: Ibn Sina's page, a chapter of «عيون الأنباء», the scholars' index and the library's new shelf; narrow, by day.

⚠ A student of knowledge should read these pages before the public release.
