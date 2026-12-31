# «الكبائر» in, the subject of recitation, the missing scholars, the search of the application, 2026-12-31 (Claude)

After [«السلام والاستئذان»](2026-12-31-kabair-greeting.md). The author asked for: the passages on greeting others, whole; «الكبائر» whole; no more of rulers; the penalties and the hard words of «الكبائر»; the copyright pages of the two sheikhs' own books; Ibn al-Jawzi and whoever else is missing; a search on every page and a clear search icon; a television application, discussed first; a prototype of Islamic fonts; and which books speak of tajweed, the ten readings and the melodies, with new subjects proposed.

## «الكبائر», al-Dhahabi

- `KABAIR_DHAHABI`, 78 chapters, 732 texts, whole, in the library's new shelf. Its chapters on rulers stand in no subject.
- Eleven slips of the copy corrected from a second copy of the same edition, each listed in the file's `corrections`.
- The edition's own numbers jump over 292 and 317, and no text is missing there. The check of the numbers in `DuaBooks` now allows one number skipped, for every book.

## The subject «تلاوة القرآن وتجويده» (`recitation`, group «القرآن»)

21 stations, 202 entries of chapters, opened by 73:4: the seven ahruf and the readings, the reciters among the Companions, tartil, madd, tarji', the beautiful voice, **reading with melodies, with the chapters of both views** (al-Darimi's «كراهية الألحان», «زاد المعاد» 99), the manners of the reciter, weeping, listening, how long a khatma takes, forgetting.

**What the books here hold:** no book of the rules of tajweed (F6 waits for «التجويد الميسر»). Chapters on tartil, the readings and the voice: «فضائل القرآن» of al-Nasa'i and of Ibn Kathir, «التبيان» and «الأذكار» of al-Nawawi, «زاد المعاد», al-Darimi, and the hadith books. «المقامات» is a modern word; the scholars wrote «الألحان», «التطريب», «التغني بالقرآن».

**Read and not added:** the poems «الجزرية» and «تحفة الأطفال». Their OpenITI copies have visible slips in the verses, and no second copy was found. Also downloaded from OpenITI, not read whole: «التمهيد» of Ibn al-Jazari, «التحديد» of al-Dani, «أخلاق حملة القرآن» of al-Ajurri, «فنون الأفنان» of Ibn al-Jawzi, «معرفة القراء الكبار» of al-Dhahabi. Each needs a scan or a second copy first.

## The scholars

169 names, 53 of them with a life; before, 86. Ibn al-Jawzi (d. 597) with two lives, from «وفيات الأعيان» and «سير أعلام النبلاء»; the ten readers and their narrators; the authors of the books here. Not added, for the author to know: 'Abd al-Razzaq (mild tashayyu' is said of him), al-Shawkani (Zaydi in origin), Ibn Manzur (tashayyu' is said of him; his «لسان العرب» is in the dictionary), Zahir al-Din al-Bayhaqi, al-Raghib. Khalaf ibn Hisham stands by name only: both of his lives tell of nabidh and of his repentance.

## The search

- The icon of the header now has its word, and opens one search of the whole application: names (sections, subjects, prophets, events, Companions, scholars, reciters), the number of texts in the hadiths, the books and the dictionary, each opening its own search, and the Quran as before.
- A search box was added to the scholars, the prophets, the Seerah, «السير», the sections, the guide, the sources and the stations of a subject.

## The two sheikhs' copyright pages

No permission to publish freely was found in any scan read. Tantawi's tafsir (Dar al-Ma'arif, 1992) opens with an introduction signed by him, and the page has no line of rights at all, neither reserved nor given. The first volume of al-Sha'rawi's «خواطري» (Akhbar al-Yawm) opens with a page in his own handwriting; its text is written down from his lessons. The law protects both for fifty years after death, so silence is not a permission: a letter to the publisher and the heirs is needed.

## Shown to the author privately, not in any repository

A reading file of the passages (greeting; the penalties and groups of «الكبائر») and a prototype of fonts: the present ones and four pairs, all under the OFL licence. Nothing changes on the site before he chooses. The television: [a draft to discuss](../plan/tv-plan.md).

## Checks

- Backend: `check` clean, 138 unit tests; integration 91, of which one held the old number of lives (238, now 321), corrected and passed when run again.
- Web: type check and lint clean, 183 unit tests (three new, the search); 64 page tests (one new), of which two held an old number or an old rule (17 subjects, no icon in the sections), corrected and passed when run again.
- Seen in the browser: the search on a phone's width in Arabic and Russian and on a wide screen, the search of the scholars, the subject, the library's shelf.
- `check-topic-marks.py`: 443 marks in 1,429 chapters, 0 left to correct.
- Not proved: that each hadith is authentic beyond the grade its source gives; a student of knowledge has not read the subject.
