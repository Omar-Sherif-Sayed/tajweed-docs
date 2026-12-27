# 2026-12-27 — The stray quotation marks of three books

**The author:** «نضفها ولكن تأكد الأول أنهم فعلاً خطأ وليسوا مقصودين» (clean them, but first make sure that they are really
mistakes and not meant). Backend and the private files; no table, no word and no page of the web changed.

## How each mark was judged

Every empty or doubled mark was looked at in its sentence, in the raw copy before our preparation, and in another copy of
the same book. A mark was taken out only where its cause was seen.

| Book | What was seen | Done |
| --- | --- | --- |
| al-Nawawi «الأذكار» | The raw copy has the number of a note between the two marks: `"الأم" (¬2) " بإسناده`. Our preparation takes the numbers out, and the second mark stayed alone. The other copy has one mark there | 7 marks out, in 5 texts |
| al-Nawawi «الأذكار», the chapter of a man's praise of himself | `"أنا النبي لا كذب" "أنا سيد ولد آدم"`: hadiths one after the other, each between its own marks. **Meant** | 3 places left as they are |
| Ibn Kathir «فضائل القرآن» | The editor put a word that differs in a manuscript between marks, with the number of a note after it: `" نزل "1`. They are the editor's, not Ibn Kathir's, and the other copy has none. The preparation of 2026-12-27 took out most; those with a space inside, a mark round the number itself (`ابن "2" وهب`) and one long passage had stayed | 34 marks out, in 14 texts |
| The Muwatta | Six and seven marks in a row at the end of two texts, and an empty pair «» between two paragraphs. The other two copies have none | 14 marks out, in 3 texts |
| The Muwatta, the titles | One closing mark at the end of three chapters' titles and six at the end of a fourth, with none that opens; the other two copies have none. Seen only when the page was opened: the first count was of the texts | 9 marks out, in 4 titles |

The six places first counted in Ibn Kathir became fifteen: the others are the same mark of the editor round one word (`" ثلاثة "`), not
doubled, so the first count did not see them.

The places and the corrections are in the private folder (`tools/quote_places.py`, `tools/quote_fix.json`), and each correction
is in the `corrections` of its book's file.

## Checks

| Check | Result |
| --- | --- |
| The unchanged builders, run first | the four present files again, byte for byte |
| Each correction | found exactly once in its book |
| The new files against the old ones | the same but for quotation marks and spaces in 22 texts and 4 titles; the words, chapters, numbers, pages and passages of the Quran unchanged |
| The database against the files | 1,507, 238 and 1,891 texts and the 703 titles of the Muwatta, 0 different |
| The pages | seen in the browser: a text of each of the three books |

A corrected private book of adhkar, duas or virtues went to the end of the list of books; it now keeps its place (`PrivateBookImport`,
with a test). The tests of the backend: 138 unit and 74 integration, 0 failed.

## Found, not done

A single mark whose partner is missing: 149 texts of the Muwatta, 121 of al-Darimi, 34 of «الأذكار» and 11 of Ibn Kathir (a text
counts when its marks are an odd number). It is not the same case: a quotation is really there, and where its other mark
belongs has to be seen in another copy, text by text. No word is wrong. Reviewed the same day: [the session](2026-12-27-single-quotation-marks.md).
