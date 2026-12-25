# From a word of an ayah to the dictionary — the plan

**Status: ☐ waits for the author's answers (§5). No code is written.** He asked for the plan on 2026-12-25 («الأثنين مع بعض الكتب الناقصة و جهز
الخطة»), after the roots source was found ([dictionary plan](dictionary-plan.md), §3).

## 1. What the visitor gets

In the reader, on an ayah: «معاني الكلمات في المعجم» shows the ayah's words. A word opens its root in the dictionary, المفردات في غريب القرآن first, then
the other books. A word without a root (a particle such as «في», a pronoun) opens nothing.

## 2. Can the dictionary do it alone? No

Measured on 2026-12-25 with the 53 books: 200 different words of the Quran, drawn at random, searched as they are written. The right root is the first result
for 108, among the first ten for 34 more, and missing for 58. A list of the words' roots is needed.

## 3. The source of the roots

**The Quranic Arabic Corpus**, version 0.4 (Kais Dukes) — <https://corpus.quran.com>.

| | What was read or measured, 2026-12-25 |
| --- | --- |
| Terms, at the head of its file | GNU GPL, with terms of its own: verbatim copies may be made and distributed, «CHANGING IT IS NOT ALLOWED»; it may be used in any website or application, provided the source is clearly named with a link to it; its notice is reproduced in what is derived from it |
| Its FAQ | Not for commercial purposes. It gives its own accuracy as 99% |
| Words | 77,429; 50,268 have a root; 1,651 different roots |
| Beside our text (Tanzil Uthmani) | The same number of words in 6,232 of the 6,236 ayahs. The other four (2:181, 8:6, 13:37, 37:130) have one word more in ours, and are matched by hand |
| Beside the dictionary | 1,648 of the 1,651 roots are in it; 1,481 are in المفردات |

⚠ These counts were made with a **corrected copy** of the file (`mustafa0x/quran-morphology`), which was only read. That copy has no licence file, and changing the
original is not allowed by its terms: **we do not ship it.** What is used is version 0.4, unchanged. ☐ The counts are made again on version 0.4: its roots are
written in another alphabet (Buckwalter) and some differ.

- Its GPL concerns the file and what is made from it. The file never enters our repositories; the server reads it once, as with the dictionary's books, after its SHA-256.
- 99% leaves about 500 words with a root that may be wrong. So a root is a **way into the dictionary, never a statement about the ayah**: the page says «الجذر بحسب
  المدونة القرآنية», with the link and «report a mistake». A root that is not in the dictionary, or that no reviewer can place, opens nothing.
- ☐ A question to its author (Kais Dukes) about using the roots alone, in a table, before the public release.

## 4. How it would be built

| Step | What |
| --- | --- |
| 1 | The original file: its SHA-256, its counts, its roots beside the dictionary's, the words matched to ours; the four ayahs |
| 2 | A table `ayah_word_root`: `ayah_id` → `ayah`, `word` (the index from 0 of the words of `text_uthmani`, as in `mushaf_line`), `root` varchar(20); key (`ayah_id`, `word`, `root`); index on `root`. **The ayah's text is not touched**; only positions are kept. Filled at run time by a switch that is off by default |
| 3 | `GET /v1/ayahs/{surah}/{ayah}/roots`: the words that have a root, each with its first entry in the dictionary |
| 4 | The reader's sheet of an ayah: the words as they stand in our text; the root's page of the dictionary with المفردات first. The texts in the 22 languages |
| 5 | The other way, from the same table and at no further cost: in a dictionary entry, «في القرآن» — the ayahs that have the root |
| 6 | Tests: every word of every ayah has its place; no root for a word that does not exist; the known ayahs |

About one session of work for the server and the web; the phones later.

## 5. Questions to the author

1. **The source**: the Quranic Arabic Corpus, version 0.4 unchanged, with its name and link on the page — recommended — or wait until its author answers a letter?
2. **The download**: its page asks for an e-mail address. He downloads the file himself, or allows the agent to take the same unchanged file from a public copy and
   compare the copies with each other.
3. **Where**: in the sheet that opens on an ayah — recommended, the mushaf page stays as it is — or by a long press on the word itself, in the page?
4. **«في القرآن» in the dictionary** (step 5): in the same task?
