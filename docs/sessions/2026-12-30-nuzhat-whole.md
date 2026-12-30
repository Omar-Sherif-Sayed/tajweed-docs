# «نزهة المشتاق» whole again, with what does not suit the application hidden, 2026-12-30 (Claude)

The author, after [the review](2026-12-30-sunni-only-review.md): the book may be useful and its author is not a Shia, so could the ugly words alone be replaced by a line that says so? He was given my
opinion and answered «تمام موافق علي كلامك رجعهم», and «خلي الزمخشري عندنا ماتشيلهوش» ([R23](../plan/decisions.md)). No table or endpoint changed.

## The rule

- In place of a passage stands «[غير ظاهر لتعارضه مع سياسات الموقع]», the author's words. The passage is the shortest that can be taken out; every other word is the book's.
- **Only in books of science, geography and medicine. Never in the Quran, a hadith, a tafsir or any book of the religion**, which are shown whole or not at all. The backend enforces it: a book that holds the line
  and is not in `HIDES` of `PrivateBookImport` is refused.
- A book is read before it enters, not only searched for words.

## What came back

The eight parts, so the book has its 71 parts, 2,795 texts and 31 maps, and its own title. **30 passages are hidden in 25 texts**, 2,895 characters of 943,000. Where they are (part of the file : text), without the words:

- Explicit words, or customs told without blame: 3:1 · 4:3 (two) · 5:4 · 9:7 · 9:11 · 9:15 · 19:25 · 19:26 · 20:34 · 22:1 · 22:7 · 22:110 (two) · 25:81 · 26:90 · 31:13 · 50:3 (two) · 50:4 · 57:36
- Wine or a drink that makes drunk: 9:8 · 22:10 · 30:18
- An ugly name for Sunnis: 22:10 · 37:52
- Words that insult a people for their colour or their land: 11:18 · 13:3 (two)
- A clause that has عيسى عليه السلام imprisoned and speaks of a place of the cross, against «وما قتلوه وما صلبوه»: 26:63

Eight of these texts (3:1, 5:4, 11:18, 13:3, 25:81, 30:18, 31:13, 37:52) are in parts that had stayed in the application after the review: the search for words had not found them, or had left them.

## What stayed, for the author to know

- The names the Christians give to their places in Jerusalem and Rome, and what they believe of them, told as theirs (26:62 – 26:68, 43:47 – 43:52).
- Adultery told as a fault (32:22, 49:16, 51:2), the nakedness of some peoples, idols and beliefs told as those of their people, a husband and his wife in plain words (65:20), what the Brahmans drink and leave (11:15).
- The praise of King Roger. The names «خوارج» and «حشيشية» for the sects he met.
- ذو القرنين is الإسكندر in this book, which Ibn Taymiyya and Ibn Kathir do not accept; its stories of far islands are reports. **So the book is in the library and on al-Idrisi's page, and is not a source for «أبواب العلم».**

## How it was read

The eight parts word by word. Of the other 63, every clause that speaks of people, religion, customs, women, drink, medicine or anything rare; the clauses left to a filter are distances, lists of places and the
usual words for a town (429,000 of 798,000 characters), and these were searched for words. ⚠ My word to the author that no explicit custom was found in the part of Morocco was wrong: 22:7 and 22:110 are there.

## Other answers of the same day

- «القاموس المحيط» stays as it is: its author wrote against the Rafida, and defines the sects as the Sunnis do. It was searched by words, not read whole.
- الزمخشري stays («أساس البلاغة», «الفائق»): a Mu'tazili in creed, not a Shia, and his books here are of language. الجاحظ stays too. الطوسي, المسعودي, ابن النديم and الصاحب بن عباد stay out.

## The web

The line is set apart from the book's words in a quiet label, in the visitor's language (`text.hidden`, 22 languages); a copied text keeps the Arabic line. The six maps came back with their parts.

## Checks

- **The database**: after the restart the API equals the file, 71 parts and 2,795 texts, no difference. Against the whole book kept aside, only the 25 texts changed, and only at the 30 places. The 71 pages were opened: 30 labels and 31 maps.
- **Backend**: 138 unit and 90 integration tests, one of them new (a religious book that holds the line is refused), and the static checks.
- **Web**: types, lint, 178 unit tests, the production build and 61 browser tests. Looked at: parts 22 and 9 on a wide screen in Arabic and English, part 22 at phone width in German, by day; the contrast of the label was measured by day (5.8) and by night (5.9).
