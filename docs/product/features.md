# The product and its features

The scope: the hard rules and the features F1 – F55.
Section numbers are those of the parent [`AGENTS.md`](../../AGENTS.md), where this text stood until 2026-12-24. A path in
`code` is relative to the repository.

---

## 2. The product

A free, public Islamic application — web, Android and iPhone — for the Quran, its recitation and its sciences, for
Muslims of أهل السنة والجماعة (every content source is an established Sunni source — §6.10).

| Name (accepted by the author, 2026-11-17) | Arabic | English |
| --- | --- | --- |
| Full name — About page, website, store description | **تجويد - القرآن الكريم وعلومه** | **Tajweed - The Noble Quran and Its Sciences** (confirmed by the author, 2026-11-17; written with a plain hyphen) |
| Short name — under the icon, in code, folders and repositories | **تجويد** | **Tajweed** |

⚠ Stores: the App Store requires a name that no other application uses, and both stores limit the length of the
title (☐ check availability and the limits when the listings are written, task RT-07). If the English full name is
too long for a store title, the store shows "Tajweed" with the rest as the subtitle.

| Hard rule | Meaning |
| --- | --- |
| Free and public | No registration, no login, no accounts, no payments. Preferences live on the device only. |
| No ads | No advertising of any kind, in any client, at any time. |
| One notification only | The only notification of the application is the adhan (F9): per prayer the user chooses the muezzin, the full or the short adhan, or no adhan (author, 2026-11-20). No reminder of any other kind — adhkar, khatma, fasting, night prayer, an ayah of the day. |
| Languages | **22 languages, all available from the first release** (author, 2026-11-18 and 2026-11-19, §8.9): Arabic (default, right-to-left), English, Russian, Spanish, German, Italian, French, Urdu, Hindi, Korean, Indonesian, Japanese, Chinese, Turkish, Bengali, Persian, Malay, Swahili, Hausa, Portuguese, Pashto, Uzbek. The user chooses on first launch, from a searchable list, and can change it later. |
| Correct data | Every text, audio link, time and reference comes from a named, verified source (§6, §7). |
| Author | **Omar Sherif — عمر شريف**, shown on the About page with one link only: `https://www.linkedin.com/in/omarsherif21/` |

### Features (the author's request, numbered for reference)

| # | Feature | Summary |
| --- | --- | --- |
| F1 | Language | Chosen on first launch (mobile and web) from a searchable list of the 22 languages, each written in its own script; the device's language is suggested first. **All 22 are available from the first release** (author, 2026-11-19), each with its own font, direction and number format (§8.9). |
| F2 | Quran reader | The full Quran text with complete tashkeel, **laid out exactly like the printed Madinah mushaf**: 604 pages of 15 lines, every page starting and every line ending on the same word as the printed copy, surah headers, basmala, juz / hizb / quarter marks in their places — one text colour (§8.1). Each surah shows whether it is Makki or Madani, its number of ayahs and its order; the mushaf has an index (فهرس) of the 114 surahs and 30 juz with their pages (author, 2026-11-18). |
| F3 | Recitation | Choose a reciter and a recitation style (murattal / mujawwad / muallim). Play a surah, an ayah range, or from a start point to the end of the Quran, then restart from Al-Fatiha, forever. |
| F4 | Muallim mushaf | Teaching recitation per ayah from a reciter who has one (Al-Husary, Al-Minshawi, Ayman Suwayd). |
| F5 | Tafsir | Select an ayah and read its tafsirs and explanations. |
| F6 | Tajweed | The complete tajweed rules, explained, with the scholars' memory words (يرملون، قطب جد، …) and audio examples in a chosen reciter's voice. |
| F7 | Quran radio | Quran radio stations of Arab and non-Arab countries, when the station is free and publicly available. |
| F8 | Prayer times | Times for the user's location, with a background that fits the time of day. |
| F9 | Adhan | Per prayer: on/off, the muezzin, full or short adhan. The user can also listen to a muezzin's full adhan. This is the application's only notification (author, 2026-11-20). |
| F10 | Qibla | Direction of the Qibla. |
| F11 | Resilient playback | Radio and recitation keep playing through network loss: automatic reconnect, automatic switch between sources, retry without limit, no user action. |
| F12 | Adhkar and duas | All supplications with their repeat counts (morning, evening, travel, entering the mosque, leaving home, …), like Hisn Al-Muslim. Presented like the Hisn al-Muslim application (author, 2026-11-20): all the book's chapters, «فضل الذكر» first; one dhikr per page with how many times, its source (surah and ayah, or the hadith's book and number) and a counter at the bottom right. No reminders. |
| F13 | Hadith | The noble hadiths, each with its reference (e.g. a link to الدرر السنية) and its explanation. **Gradings (author, 2026-11-20): every scholar's ruling is shown, each with who said it and where** — never one ruling chosen by us; online from Dorar's API (its terms), offline the rulings printed in the edition we ship. **Under a hadith (2026-12-31):** a closed button «الشرح» with what the scholars said of it, each book apart; nothing where no book here explains it. |
| F14 | Books | Religious books (الأم للشافعي، صحيح البخاري، صحيح مسلم), **and the books of the scholars of F51** (author, 2026-11-21 — e.g. «زاد المعاد» by Ibn al-Qayyim), each from a chosen edition with its rights — ✔ the list approved by the author (2026-11-21), who added «الداء والدواء» by Ibn al-Qayyim and asked for more such books; the library is ordered by subject. ✔ 2026-12-29: `/books` holds all 50 books held, by subject, with one search and «تابع القراءة» ([session](../sessions/2026-12-29-library.md)); ☐ the books to come. |
| F15 | About | Author name and LinkedIn link; privacy statement; a link to F17. |
| F17 | Sources | A section listing **every** source the application uses — Quran text and its layout, fonts, audio and timings, tafsir, hadith, adhkar, books, prayer-time method, radio streams, icons, software libraries — each with its owner, link, licence and verification date; built from the register `docs/data-sources/README.md`, so it is never out of step (author, 2026-11-17). |
| F18 | Appearance | Three colour directions (A emerald and gold, B teal and sand, C mushaf), each with a light and a dark theme; chosen on first launch after the language, changeable in settings; the Quran font is a reader setting (author, 2026-11-17 — §13). A second design, "early Islam" (round 3), and a third, "the first era" (round 4), were made on the author's request to compare; he chooses one design for all clients. |
| F19 | Why this design | A section inside the application that explains every colour direction, icon and the logo — the ayah (copied, never typed), the hadith reference, a design note — asked by the author, 2026-11-17 (§8.10). |
| F23 | Duas — الأدعية | Duas from the Quran (copied from the shipped text, with surah and ayah) and from the authentic Sunnah (verbatim, with collection, number and grade), grouped by occasion (§8.12) — added by the author, 2026-11-20. Grouped by category, each category with its Quran and its Sunnah duas; the categories and the place of each dua follow the chapters of a named book, and a dua can be in more than one (author, 2026-11-20). |
| F24 | Misbaha — المسبحة | A tasbeeh counter: choose a dhikr, a count (33, 100 or open), tap to count, a short vibration at the end of a round, rounds and the day's total on the device (§8.12) — added by the author, 2026-11-20. The adhkar (F12) get the same counter: it counts down each dhikr's number (3, 100, …) and opens the next dhikr by itself. |
| F25 | Ayah markers — فواصل | Like the Ayah application: the user puts coloured markers (red, green, blue, gold …, each with a name) on any ayah; several at once; saved on the device only; the Quran text keeps one colour (§8.12) — added by the author, 2026-11-20. The look (author, 2026-11-20, after seeing both): a light tint over the ayah **and its number**, the number in the marker's colour; the ribbon look was removed. |
| F26 | Ayah and range actions | Select an ayah or a range (from … to …): add a marker; listen in a reciter of the user's choice, with repeat — the ayah only, from an ayah to an ayah, to the end of the surah or to the end of the mushaf (2026-12-28); read **all** the tafsirs of the selection; download; its virtue if one exists (§8.12) — added by the author, 2026-11-20. |
| F27 | Hijri date and clock | The Hijri date (Umm al-Qura calendar, with a setting of −2 … +2 days to match the country's announcement — the author's choice, 2026-11-20) and the current time for the user's location, on a calendar screen and beside the prayer times (§8.12). Also at the top of the home screen (author, 2026-11-20). |
| F28 | Offline listening | Download a surah or a range in a chosen reciter's voice and listen without internet — only where the source allows downloading (§7.5); otherwise the reciter is streaming only, and the screen says so (§8.12) — added by the author, 2026-11-20. |
| F29 | Virtues — الفضائل | The virtue of prayer, of surahs and of ayahs (and of every other subject the sources cover), **only from authentic hadiths**, verbatim with collection, number and the grade stated by the source; weak and fabricated narrations — common in this subject — are left out (§8.12) — added by the author, 2026-11-20. That rule is for the hadiths chosen from HadeethEnc; Ibn Kathir's «فضائل القرآن» is shown beside them whole, in his own words (the author, 2026-12-27: R19), and so is al-Nasa'i's. |
| F30 | Hifz — الحفظ | Memorise a range: repeat it, hide words to test yourself, a review schedule; progress on the device (§8.13) — added by the author, 2026-11-20, with F31 – F47. |
| F31 | Khatma and wird | Split the Quran over a chosen number of days; today's portion and the progress; no reminder. |
| F32 | Personal notes | A private note on any ayah, on the device only. |
| F33 | Share an ayah | An ayah as an image or text, from the shipped text with its reference (⏸ the font's permission for images). |
| F34 | Word meanings and asbab al-nuzul | In the ayah actions, only from named books with their rights (§8.13). ✔ Word meanings 2026-12-26 ([plan](../plan/ayah-short-meaning-plan.md)); ✔ Asbab al-nuzul 2027-01-02: al-Suyuti and al-Wahidi ([session](../sessions/2027-01-02-subjects-causes-books.md)). |
| F35 | Calendar of Islamic days | Ramadan, the two Eids, the day of Arafah, Ashura, the white days, Mondays and Thursdays — each with its authentic hadith; no reminder. |
| F36 | The last third of the night | Calculated from Maghrib and Fajr, shown on the prayer screen. |
| F37 | Prayer and fasting tracker | Private, on the device only. |
| F38 | Ruqyah — الرقية الشرعية | The ayahs (from the shipped text) and the authentic duas, from a named book: «العلاج بالرقى من الكتاب والسنة» of al-Qahtani, whole and in its order (web, 2026-12-26), and Ibn al-Qayyim's «الطب النبوي» (2026-12-27); one book or both, with a search in their texts. |
| F39 | The Names of Allah — الأسماء الحسنى | Each name with its evidence (the ayah copied from the shipped text, or the hadith) and **its explanations from all three books, each under its source, in this order** (author, 2026-11-20): (1) the list and evidence of Ibn Uthaymeen «القواعد المثلى» with the explanation of al-Sa'di «تفسير أسماء الله الحسنى»; (2) Sa'id al-Qahtani «شرح أسماء الله الحسنى في ضوء الكتاب والسنة»; (3) Abd al-Razzaq al-Badr «فقه الأسماء الحسنى» — verbatim, with volume and page (§8.13). ✔ (2) on the web, 2026-12-26: his 99 Names, whole ([plan](../plan/names-of-allah-plan.md)); (1) and (3) wait for their owners. |
| F40 | Guides | Wudu, prayer, Hajj and Umrah — the rituals as a named book states them (Nusuk's bookings are not offered); text and diagrams, no pictures of people. |
| F41 | Kids | Short surahs with repetition in a muallim recitation; the Arabic letters. |
| F42 | Zakat calculator | The nisab and the rules from a named fatwa body. **No inheritance calculator** — the author agreed (2026-11-20): it needs a scholar. |
| F43 | Home-screen widgets | Prayer times, the Hijri date, an ayah of the day — on the home screen, never as a notification. |
| F44 | Watch | Wear OS and Apple Watch: prayer times and the misbaha. |
| F45 | Car | Android Auto and CarPlay: recitation and radio. |
| F46 | Nearby mosques | On an OpenStreetMap map (ODbL licence, credited in F17); the location stays on the device. |
| F47 | Settings file | Save all settings, markers, notes and progress to a file and load them on another device — there are no accounts. |
| F48 | Names of the Prophet ﷺ — أسماء النبي ﷺ | The authentic hadiths first (Sahih al-Bukhari 3532, Sahih Muslim 2354, 2355 — checked 2026-11-20), then **the long classical lists (200 names or more)**, each name with its source and its meaning as the source gives it; **where its evidence is weak or disputed, the screen says so**, quoting the scholar who says it (author, 2026-11-20; §8.13). |
| F49 | Ethics and conduct — الأخلاق والسلوك | From Dorar's encyclopedia «موسوعة الأخلاق والسلوك»: each subject verbatim with its title, «الدرر السنية» and its clickable link; online only (§8.14) — added by the author, 2026-11-20. |
| F50 | Islamic manners — الآداب الشرعية | From Dorar's encyclopedia «موسوعة الآداب الشرعية»: each subject verbatim with its title, «الدرر السنية» and its clickable link; online only (§8.14) — added by the author, 2026-11-20. |
| F51 | The scholars of Islam — علماء المسلمين | A fourth part of «السِّيَر» (author, 2026-11-21): the great Sunni scholars — al-Bukhari, Muslim, Ibn Kathir, Ibn al-Qayyim and others — each with his life verbatim from a named book of biographies (book · volume · page), and his books linked to F14; ✔ the list of 53 scholars approved by the author (2026-11-21), shown **by group or by time** — in order of death, since the year of birth is not recorded for some and differs between sources for others (§8.11). ✔ 2026-12-30: [35 scholars of the other sciences](../sessions/2026-12-30-sciences-scholars.md) — medicine, mathematics, optics and chemistry, philosophy, geography, language. Of their own books: ✔ [«الجبر والمقابلة» and «نزهة المشتاق»](../sessions/2026-12-30-khwarizmi-idrisi.md). ⚠ Sunni scholars only: 33 of the 35 since [the review](../sessions/2026-12-30-sunni-only-review.md) (R22). ✔ «نزهة المشتاق» is whole, 71 parts, with what does not suit the application hidden ([session](../sessions/2026-12-30-nuzhat-whole.md), R23). ✔ [«المناظر»](../sessions/2026-12-30-manazir-lands.md), the first three of its seven books. |
| F52 | The Arabic dictionary — معجم اللغة العربية | Classical dictionaries searched by root, word or sentence, with or without tashkeel, in one book or in all; every entry verbatim with its book, author, volume and page, and the same root in the other books. 52 of the 53 books of the source, in five kinds; one is out since [the review](../sessions/2026-12-30-sunni-only-review.md) ([the plan](../plan/dictionary-plan.md)); a word of an ayah opens its root, and an entry shows its ayahs ([the plan](../plan/ayah-word-dictionary-plan.md)) — added by the author, 2026-12-25. |
| F53 | User guide — دليل الاستخدام | What every working section offers and how to use it, in the 22 languages, with small pictures; a change to a feature changes its guide — added by the author, 2026-12-26. With it, «كيف يعمل التطبيق»: how the system works in drawings, and the content in numbers. |
| F54 | Topics of knowledge — أبواب العلم | Every subject gathers what the Quran, the Sunnah and the scholars say of it, on a path of stations: the ayahs and their tafsir first, then the chapters of the books, each text with its source; linked subjects, where it is named in the mushaf, the books it comes from ([plan](../plan/topics-plan.md)) — approved by the author 2026-12-29. Built: the Day of Judgement, Paradise, the Fire, [prayer](../sessions/2026-12-29-prayer.md), [the heavens](../sessions/2026-12-29-heavens.md), [the earth, trade, the lands](../sessions/2026-12-30-manazir-lands.md) with the maps of «نزهة المشتاق» and [entries of «معجم البلدان»](../sessions/2026-12-30-buldan-yaqut.md); a station may open [the text itself](../sessions/2026-12-30-topic-texts.md) inside a long chapter |
| F55 | The Prophet's biography — السيرة النبوية | The second of the five Lives, after the prophets and before the Caliphs (the author, 2026-12-29); its books are held: Ibn Hisham's «السيرة النبوية» and Ibn al-Qayyim's «زاد المعاد» ([session](../sessions/2026-12-30-books-of-the-prophets.md)); waits for its page |
| F16 | Quran search | Search for a word with or without tashkeel, by the surah's name, and by the ayah's number (§8.1) — added by the author, 2026-11-17. |
| F20 | Stories of the prophets — قصص الأنبياء | The prophets named in the Quran, each with the ayahs about him (copied from the shipped text), the authentic hadiths about him with their grade, and his story verbatim from a named classical source; the Seerah of the Prophet ﷺ is the last and longest story (§8.11) — added by the author, 2026-11-19. |
| F21 | The Companions — الصحابة | The life of each Companion verbatim from the classical books of the Companions, with the hadiths of his or her virtues and their grade; **all the Companions with all their stories** (author, 2026-11-21, R12) — first the ten promised Paradise, the Mothers of the Believers and the people of Badr, then all the others (§8.11) — added by the author, 2026-11-19. |
| F22 | The Rightly Guided Caliphs — الخلفاء الراشدون | Abu Bakr, Umar, Uthman and Ali: the caliphate of each — how it began, its events year by year, its end — verbatim from named classical histories, with the hadiths of their virtues (§8.11) — added by the author, 2026-11-19. |

Reference applications to study during design: Hisn Al-Muslim, Nusuk, Ayah, إذاعة القرآن الكريم من القاهرة, Radio Garden.
