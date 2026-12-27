# 2026-12-27 — The quotation marks whose partner was missing

**The author:** «راجعها» (review them), after [the stray marks](2026-12-27-quotation-marks.md) of the same day had left 315 texts
of four books with an odd number of marks. The rule agreed with him: a mark is corrected only where another copy shows its place,
text by text; what has no evidence stays as it is. Backend and the private files; no table and no page of the web changed.

## What the other copies can show

| Book | The witness | What it can prove |
| --- | --- | --- |
| al-Nawawi «الأذكار» | the other copy of OpenITI, which marks its quotations throughout | both: where a missing mark stands, and that a mark is not there |
| Ibn Kathir «فضائل القرآن» | our raw copy, before our preparation; the other copy has no marks | the marks our own preparation had taken away with the editor's |
| The Muwatta | al-A'zami's edition, which marks **only the words of the Prophet ﷺ** | the end or the beginning of a saying of the Prophet ﷺ; nothing about the words of Malik, the Companions and the Successors |
| al-Darimi | no copy has marks. The same hadith, in the same or nearly the same words at the place of the mark, in at least one of the six books (from sunnah.com) | the same: only a saying of the Prophet ﷺ |

## What was done

| Book | Odd texts | Corrected | Left |
| --- | --- | --- | --- |
| «الأذكار» | 34 | 34: the missing mark put in 25, a mark that the other copy does not have taken out in 9 (two of the 25 by al-Bukhari's text, which the book quotes there) | 0 |
| «فضائل القرآن» | 11 | 5: four opening marks restored; in one the two paragraphs our preparation had joined are two again | 6 |
| The Muwatta | 149 | 20: the missing mark put in 16 (one by al-Bukhari's text); a saying cut in two by the copy made one, as in al-A'zami's, in 2; a mark turned the wrong way in 2 | 129 |
| al-Darimi | 121 | 15: the missing mark put in 13, a saying cut in two made one in 2 | 106 |
| **All** | **315** | **74** | **241** |

- Two of the six left in Ibn Kathir are **meant**: one long quotation opens in a text and closes in the next.
- The others left are nearly all the words of Malik, a Companion or a Successor: the mark that opens or closes them is there, and
  no copy we have says where its partner stands. They are left, not guessed.
- One text of «الأذكار» with an even number of marks (the chapter of a man's praise of himself) had two faults that hid each other:
  the opening mark of «أنا أعلمكم بالله وأتقاكم» is put back; the single mark before an ayah there stands in both copies and stays.

Each correction, with the words round it, is in `tools/quote_fix.json` of the private folder and in the `corrections` of its
book's file; the comparison is in `tools/quote_odd.py`, `quote_books.py` and `quote_single.py`.

## Checks

| Check | Result |
| --- | --- |
| The builders before the corrections | the four present files again, byte for byte |
| Each correction | found exactly once in its book |
| The new files against the old ones | 75 texts changed, only in quotation marks and spaces, and in one of them a full stop and a new line, both from the raw copy; every word, number, page and passage of the Quran the same |
| The database against the files | 1,507, 238, 1,891 and 3,546 texts, 0 different |
| The pages | a corrected text of each of the four books read in the browser |
| The tests of the backend | 138 unit and 74 integration, 0 failed |
