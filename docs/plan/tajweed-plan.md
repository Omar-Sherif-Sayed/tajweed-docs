# The tajweed section (F6) and the adults' entry: the plan

Written by Claude on 2027-01-02. ✔ The five books beside it (§5) were approved the same day (R36); the four points of §4 wait for the author. **Nothing of it is built or published.** A private sample can be opened: `ai-agent-workspace\Tajweed\prototypes\tajweed.html`.

## 1. The book, read whole
«التجويد الميسر», King Fahd Complex, 4th edition 1442 - 2020, under the permission of R31. Every line was read, from «فضل القرآن الكريم» to its last, with its 81 notes.

| What was checked | Result |
| --- | --- |
| The Complex's file against the printed 4th edition (the typeset PDF, 176 pages) | The same words; one letter differs: «التفسي» in the file, «التفشي» in print |
| Our file against the Complex's, letter and sign | 101,791, all equal; only the table of letters is not in our file yet (§4) |
| Its examples from the Quran | 943 passages. Each stands now as words of **our** Quran text; 704 of them at the very ayah the book names, the rest in the ayah its sentence speaks of, or a word that stands in many |
| A wrong place in the book | One: «ضرب» is given to an-Nahl 76, where the word is «وضرب»; it is at 75 |
| The signs ﷺ, رضي الله عنه … | Ten, drawn with a special font and lost in a plain reading; each was read from the Complex's own font and written in words, 116 times |
| Words of another reading («ءالِ ياسين») | Left as the book's words, never dressed as our Quran text |

25 lessons, in the book's order: the beginning (8) · the letters (2) · the rules (7) · stopping and the writing (6) · the completion (2).

## 2. What the visitor sees
1. **«التجويد»**: one page, the 25 lessons as a path with what was read, «أكمل من حيث وقفت», and the source.
2. **A lesson**: the book's words, whole and unchanged. The verses of «الجزرية» and «التحفة» stand as verse. Every example is pressed and heard, or all the lesson's examples one after the other.
3. **The voice**: Sheikh al-Husary's teaching recitation, one file for each ayah, in the player already. A word of a long ayah is heard alone: the Quran Foundation gives the time of every word of **this same recording**; 929 of the 943 examples can use it, 14 play their ayah whole.
4. **No colouring of the mushaf and no question or exercise of ours**: both would be religious content we wrote (§6.10).

## 3. The adults' entry, «تعلّم القراءة»
One page of what we have, with no new religious text: the letters → a short surah heard ayah by ayah, **with a silence as long as the ayah to repeat it**, once, three or five times → the first lesson on the letters. It opens from «التجويد», from the recitation and from «الأطفال».

## 4. What the author decides
1. **The table of the letters' qualities.** In the row of ج the book gives «الإذلاق», in the file and in print. Its own text says otherwise twice: the letters of الإذلاق are «فِرَّ مِنْ لُبّ», and every other letter is مصمت. Recommended: leave the table out until the Complex corrects it; all it holds is in the text before it. Not: correct it ourselves, or show it wrong. (Asked about by the author on 2027-01-02, and explained.)
2. ✔ **Approved and filled, 2027-01-02** ([record](../sessions/2027-01-02-word-times.md)): 229,278 rows for the three recitations. **The times of the words** need a table of the database:
   `ayah_word_timing` — `pk_id`, `recitation_id` (→ recitation), `surah_id`, `ayah_number`, `word`, `start_ms`, `end_ms`, `created_at`, `updated_at`; unique on the recitation, the surah, the ayah and the word; 77,000 rows or so. Without it each example plays its whole ayah.
3. **The look**, from the sample.
4. Whether the whole book also stands in the library.

## 5. Three reciters, and the books beside it (the author, 2027-01-02)
**Two reciters more.** He asked for al-Minshawi and Abdul Basit beside al-Husary. The Quran Foundation times every word of both, in the recitation (مرتل) and the melodious one (مجود); its files are EveryAyah's own, equal in size where compared.

| Recitation | Ayahs whose every word has its own time, in order |
| --- | ---: |
| al-Husary, teaching (المصحف المعلم) | 6,187 of 6,236 (99.2 %) |
| al-Minshawi, مرتل | 6,178 (99.1 %) |
| Abdul Basit, مرتل | 6,183 (99.2 %) |
| al-Minshawi, مجود | 5,685 (91 %) |
| Abdul Basit, مجود | 5,575 (89 %) |

Proposed: al-Husary's teaching recitation first, and the two مرتل beside it, chosen by the visitor. The same table holds the three (`recitation_id`); about 232,000 rows. Both مرتل are among our recitations already, with a file for each ayah (1 and 10).

**The books of Dr Ayman Suwaid.** «التجويد المصور», «أبحاث تجويدية», «البيان لحكم قراءة القرآن الكريم بالألحان» and others are his own, in print and sold (مكتبة ابن الجزري, دار الغوثاني): **they enter with his written permission only**, as the books of the two sheikhs. [A letter to him](../permissions/letters/22-ayman-suwaid.md) is written and waits for the author to send it. Until then: his recitation is among our reciters already, and can be one of the voices of the lessons, whole ayahs.

**The books proposed beside «التجويد الميسر»**, all by scholars long dead, so no permission is needed for their words:

| Book | Author, died | Why | Copy |
| --- | --- | --- | --- |
| المقدمة الجزرية ✔ | ابن الجزري 833 | The poem the lessons quote. 120 of 137 half-verses compared: the same letters | one in the corpus |
| تحفة الأطفال ✔ | الجمزوري 1208 | The beginner's poem, quoted by the lessons too | two |
| التحديد في الإتقان والتجويد ✔ | أبو عمرو الداني 444 | The oldest whole book on the subject that we can hold | one |
| التمهيد في علم التجويد ✔ | ابن الجزري 833 | The book before his poem | one |
| المكتفى في الوقف والابتدا ✔ | أبو عمرو الداني 444 | Where to stop, surah by surah: beside the reader rather than the lessons | one |

✔ **The five are in the library since 2027-01-02**, read whole and compared with the printed books; the Jazariyya from the 4th print of Dr Suwaid's edition, R39 ([record](../sessions/2027-01-02-tajweed-books.md)).

Not proposed without a letter, their authors being of our time: «هداية القاري» (المرصفي), «غاية المريد» (عطية قابل نصر). «الرعاية» of Makki is not in the corpus: to look for. Each book is read whole before it enters, and a second copy is looked for.

## 6. The steps after his yes
| # | Step | Checked by |
| --- | --- | --- |
| 1 | The book in the tables of books, no change of theirs (`PrivateBookImport`) | the counts, the checksum, every passage |
| 2 | ✔ The word timings, through Content Sync, their only permitted way for a kept copy (2027-01-02); he has not listened yet | as many words as our text in each ayah; he listens to twenty |
| 3 | The pages, 22 languages for the interface; the lessons stay Arabic, as the other books do | unit and page tests, phone and desktop |
| 4 | The adults' entry | the same |
| 5 | A teacher with an ijazah reads and listens before the public release (§6.6) | his signature |

**How exact the times of the words are.** Measured against the sound of 80 ayahs: the first word begins 0.25 s late in the middle case and 0.4 s at most but for two ayahs of opening letters (20:1, 26:1, 3 – 4 s); the last word ends within 0.1 s in three cases of four; 42 of 46
pauses fall between two words, 4 inside one. So a first word is played from a quarter of a second earlier, and the ayahs of opening letters play whole. 11 ayahs of 6,236 have times out of order: whole too. **Not proved:** how it sounds to an ear; he listens before it is built.
