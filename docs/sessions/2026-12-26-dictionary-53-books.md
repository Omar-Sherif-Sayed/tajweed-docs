# 2026-12-25 – 26 · The dictionary's other 45 books, and faster waves (Claude)

The author: «الأثنين مع بعض الكتب الناقصة و جهز الخطة», then «هل الموجات دلوقتي ممكن تنزل أسرع … لو تمام سرعها».

- **All 53 books, 256,051 entries**, in five kinds. The 45 were compared first with other digital copies ([§1.2](../plan/dictionary-plan.md)): 41 of them; three have no second copy and of
  one the other copy is only a part.
- **Backend 1.11.0:** the kind of a book, longer titles and chapters, an entry without a page, one index. The search was rewritten for six times the entries: «قال» took 3.6 s and the
  median of 24 words was 205 ms; now 1.1 s at most and 110 ms.
- **Web:** kinds and a choice of books on the search page, books by kind, eight tabs and «كل الكتب» on an entry. After his look: long entries in paragraphs, both edges even, in a narrower
  card. He asked about «…»: it is in the source's own files (31,610 times in لسان العرب), so it stays.
- **The waves:** eight files at once, about three times as fast ([§7](../plan/seek-bar-plan.md)).
- **A plan only, no code:** [from a word of an ayah to the dictionary](../plan/ayah-word-dictionary-plan.md). It waits for his answers.

| Check | Result |
| --- | --- |
| The 45 books on a private database first | the first eight not read again; all 256,051 stored texts equal to the files |
| On the author's computer | 53 books, 256,051 entries, no error |
| Backend | 126 unit and 56 integration tests, style and Javadoc |
| Web | types and lint clean, 131 unit tests, 24 end-to-end tests on his own site (one was cut short by the time limit of the run, and passed when run again) |
| 22 languages on a phone | the search and a long entry: 44 views, no finding |

**Not checked:** the texts beside the printed books, a real phone, a screen reader, the texts by native readers.
