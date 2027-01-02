# 2027-01-02 — The second group of the design review on the site, and the home's shortcuts built (Claude, «design»)

The author saw [the nine changes of the night](2027-01-02-design-night-prepared.md) before and after, and said yes in two messages: first «قبل وبعد 4» (8, 11, 19, 25, 15, 7, 20), then 17 and «عن التطبيق» of «قبل وبعد 3». For the home's shortcuts he chose form «ب», small buttons under «متابعة», and **from none to ten** where the study had four.

## On the site

| # | Commit of the web |
| --- | --- |
| 8 · the player on a phone | `df657d1` |
| 11 · «ابدأ» always in sight | `e5d4e30` |
| 19 · the times first | `8955173` |
| 25 · «ابدأ القراءة» | `fadeaff` |
| 15 · no tint without a word | `1cd9733` |
| 7 · the edges | `0e30ec4` |
| 20 · what is chosen | `f76249e` |
| 17 · the width of a page that is read | `2872ad6` |
| «عن التطبيق» | `d615e58` |

The first seven were pushed alone, because his first yes named only their file; 17 and «عن التطبيق» waited for the second.

## The home's shortcuts: built, waiting for his yes

Branch `home-shortcuts` of the web, on the author's computer only.

- Under «متابعة», each chosen section is a small button with its icon, in the order it was chosen. With none chosen there is only a quiet link, «اختصاراتك».
- The pencil, or the link, marks the sections **in their places** on the home, under a line that stays in sight and counts («٣ من ١٠»). At ten the others cannot be pressed until one is taken out.
- Kept on the device, under the key `shortcuts`; it goes with the settings file (F47). Of two devices the two lists become one, ten at most.
- On a phone of 390 px the row is 68 px with none, 124 with three, 280 with ten in Arabic and English, and 332 with ten in German and Russian.
- The row keeps one line's place before the device is read, so with none or one line nothing below it moves. With more lines, what is below goes down once when the page opens.

## How it was proved

- **What is on the site:** lint, 262 unit tests and the 154 tests of the pages on the built site passed twice: with the seven, then with 17 and «عن التطبيق» added. GitHub's check is green for both pushes.
- **The shortcuts:** lint, the build and 262 unit tests; the 155 tests of the pages, one of them new, all passed on the last run; 34 pictures (Arabic, English, German, Urdu, Russian; phone and computer; day and night): nothing wider than the screen, no button under 44 px. axe: six cases of the home, all clean.
- Found on the way: the count was written with its braces («{٣} من {١٠}»), because `tools/extra-texts.json` takes `{n}` and the script doubles it; the counting line covered the top of the first row; the new test pressed faster than the page was drawn, and took out what it had just chosen. All three are repaired.
- In the first full run «one Escape closes a window» failed once. Its output was not kept, so the cause is not known; it passed in the last full run and in every one of the 15 times it was repeated.
