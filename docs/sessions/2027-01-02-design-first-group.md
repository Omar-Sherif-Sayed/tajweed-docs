# 2027-01-02 — The first group of the design review (Claude, «design»)

Findings 5, 9, 12, 13, 14 and 16 of [the review](../design/design-review-2027-01.md) (`RT-23`), and the hidden words of the memorisation in «Mountains». The author saw the pictures before and after, and agreed.
**His rule from now on:** a change of the design is shown to him before and after; it is pushed after his yes.

| # | Now |
| --- | --- |
| 5 | Letters twice as large: nothing leaves the screen on the pages that broke, no word breaks by chance. 64 of 9,495 texts keep their size (1,356 before), all of the printed page, whose size is the page's. The prayer times of the home stand in two columns only then |
| 9 | 44 px for the buttons of the mushaf, the Lives, the letters of the dictionary, the parts of a book, the lines over a station. The lists are taller for a finger only. A short link that stands alone has the room around it (`tap`). Links in the line of the sources stay, «أبلغ عن خطأ» among them: larger, they would lie on each other |
| 12 | Urdu: whole letters in the fields, labels away from them, «اردو» readable in the lists, «3:41 AM» everywhere |
| 13 | A title with its tashkeel has the room its marks need |
| 14 | The hints of the searches are short enough in every language; the long words of the home are divided where a language divides them (`SOFT`, nine words) |
| 16 | The first Tab offers «تخطَّ إلى المحتوى» (22 languages); the mushaf has a heading a screen reader hears; a hadith has one |
| — | In «Mountains» each hidden word is a line |

**A fault of the first five, found here:** when the font of a printed page came *after* the ayah's sheet was closed, its words were drawn anew and the place was lost. The mushaf now gives it back whenever the font comes; a test holds the font back to prove it.

## How it was proved

- Lint, 242 unit tests (three new), and 137 in Chrome on the built site (four new): 136 passed; axe ran out of time once on a heavy page, and passed the four times it was repeated, in six seconds each.
- Measured again: the 72 pages with letters at 200 %, fifteen pages in the 22 languages, and where a finger still presses (1,306 controls; those left under 44 are the links in lines of sources, and the four dots of a painting, which have buttons below it).
- Seen: `design-review\pictures\g1\`, before and after.

## After the push: one Escape (the same day)

The check on GitHub failed for the two pushes of this day (79e40a4, f8d0476): the sheet of an ayah stayed open after Escape. Not the test's fault: the tooltip «إغلاق» of the ✕ took the first Escape for itself, and only the second
closed the window; on this computer it happened in 4 of 18 tries. The ✕ of a window has no tooltip now (its name is still read aloud), 18 of 18 close, and a test presses Escape from the ✕ itself. **Learnt:** the result of GitHub is read
after every push, before the next one.
