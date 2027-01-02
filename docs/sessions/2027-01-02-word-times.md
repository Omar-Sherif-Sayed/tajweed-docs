# 2027-01-02, night: the times of the words, and who wrote the two dictionaries (Claude, «features»)

The author asked who the two writers are and whether the scholars trust them, said yes to the table `ayah_word_timing` ([R37](../plan/decisions.md)), and asked what each of the five books of tajweed gives.

## The times of the words
- `V1_14_0`: the table `ayah_word_timing`, with the columns he approved. **229,278 rows**, 25 MB.
- `WordTimingSync` fills it, for three recitations we already play ayah by ayah. No recitation had to be added.

| Recitation | Ours | Ayahs that can be used, of 6,236 |
| --- | ---: | ---: |
| al-Husary, teaching | 30 | 6,180 |
| al-Minshawi, murattal | 1 | 6,181 |
| Abdul Basit, murattal | 10 | 6,187 |

An ayah is stored with all its words or not at all; the others are played whole. Nothing shows the times yet: the pages of the lessons come later.

**The plan was wrong in one point.** It took the times from the ordinary address of the recitations, asked every 7 days. The Quran Foundation's [developer terms](https://api-docs.quran.foundation/legal/developer-terms/), read again this day, allow a kept copy **through Content Sync only**; so it is built on it, as the tafsirs are. The raw files that were downloaded to measure the times are deleted.

**To name beside them:** quran-align, Collin Fair, CC BY 4.0, some corrected by the Quran Foundation ([their page](https://api-docs.quran.foundation/docs/api/field-reference#ayah-word-timings)).

**Checked:** every check and test of the backend. **Not proved:** how the times sound to an ear; the author listens to twenty before the pages go to the site.

## Who wrote the two dictionaries
| | كشاف اصطلاحات الفنون | دستور العلماء |
| --- | --- | --- |
| Author | محمد أعلى بن علي الفاروقي التهانوي الحنفي | عبد النبي بن عبد الرسول العثماني الأحمد نكري |
| Lived | India; judge of his village; finished the book in 1158; died after it, 1191 in one report | India; judge of أحمد نكر; finished the book in 1173 |
| What he was | A man of wide reading. He writes that he found no teacher for the sciences of philosophy and read them alone | Known in grammar and logic; wrote glosses on books of logic, kalam and language |
| His creed in his words | «السني الحنفي», in his introduction | asks to be kept firm on «السنة السنية النبوية», in his introduction; he names Naqshbandi teachers with praise |
| Praise found | عبد الحي الحسني, «نزهة الخواطر»: «أحد رجال العلم»; البستاني and دار الإفتاء المصرية: «إماما عالما بارعا في العلوم» | عبد الحي الحسني: «أحد العلماء المشهورين», the first of his time in grammar and logic |
| Criticism found | none of the man; studies of the book look at how he names his sources | none |
| Where the hidden passages come from (the search of a name near each) | more than half name a Sufi source: «الإنسان الكامل» of الجيلي, the commentaries of «الفصوص», «مجمع السلوك», «كشف اللغات» | nearly none names a source |

**What it means.** Both are praised for gathering the terms of language, logic and fiqh; nobody was found who counts them as authorities in creed or hadith. What was hidden is from the philosophical Sufism that their time and place read. Al-Dhahabi on the book it goes back to, «الفصوص»: «سير أعلام النبلاء» 23/48.

**Not found:** a fatwa or a scholar's judgement on either dictionary; what was searched: «نزهة الخواطر» (whole text), the Shamela's pages of both, several searches of the web. That is not a proof that none exists.

**The five books of tajweed:** downloaded, private, 849 KB; not read yet.
