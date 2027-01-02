# 2027-01-02 — Prepared in the night, waiting for the author's yes (Claude, «design»)

Nothing of this is on the site. The branch `about-reading` (on the author's computer only, worktree `tajweed-frontend-design`) holds one commit for each number of [the review](../design/design-review-2027-01.md) (`RT-23`), so that he takes one and leaves another.

| # | What is ready |
| --- | --- |
| 17 | A page that is read (a book, hadiths, a dhikr, an entry of the dictionary) is 47.5 rem wide on a computer. Where Arabic stands beside its translation it stays wide |
| — | «عن التطبيق»: what the application is, its promise, its content in numbers, its code; in 22 languages. Nothing was removed (26 is refused) |
| 8 | The player on a phone: 109 px where it was 134. One round button pauses and goes on, ✕ closes, and the sources open from a button; a wider screen still shows them always. ⚠ The guide of the backend says «show the credits on the player»: on a phone they are now one tap away, and this is his to accept |
| 11 | «ابدأ» is always in sight on the first launch |
| 19 | The times come first when the place is kept; «غيّر المكان» under them opens the form |
| 25 | «ابدأ القراءة» until there is a place to go on from |
| 15 | No tint when the backend names no word. The cause stays the backend's: 40 of the 184 first results of ten searches name none, 20 of 20 in the worst |
| 7 | The edge of a button or a field: muted at 72 % over the page, 3.2 : 1 or more by calculation in the 58 looks. A chosen row has a frame |
| 20 | What is chosen: dark on a button, a frame on a row or a picture. No button under 44 px was found on the 26 pages measured |

**Shortcuts of the home (an idea he agreed to):** two studies, drawn over the real page and not in the code: a row with a title under the prayer times, or small buttons under «متابعة». Up to four sections, kept on the device.

Pictures: `design-review\قبل-وبعد-3.html` (17 and «عن التطبيق») and `قبل-وبعد-4.html` (the others), in the private folder.

## How it was proved

- Lint; 245 unit tests (three new); 142 tests of the pages in Chrome on the built site (five new), all passed. The player was lowered by a few pixels after that run, and its six tests passed again.
- axe on 43 cases (fourteen pages by day, by night and in «anhar», the faintest look, and the first launch): one fault, the title in the player was 23 px tall; it is 24 now, and nine more cases of the player are clean.
- Each commit stands alone on `main`, except 20, which needs 7, and 25, whose text stands beside those of «عن التطبيق».
