# 2026-12-28 — The adhkar page that showed three books, the recited ayah that was forgotten, and a task for ChatGPT

The author, with two pictures: the adhkar page opens with three books and shows the rest only after a hard refresh; an ayah played from its sheet is not tinted as before, and «go to the ayah» does not lead to it (seen
once); pages 1 and 2 of the mushaf need a new design by ChatGPT; he put the new copy of the database on his Google Drive.

## Done

- **The three books (backend, web).** The answer with the books told the browser to keep it for a day, so a book added in that day stayed unseen; a hard refresh hid it, as the server then draws the page itself. Now the books of
  duas and adhkar, their search and the hadith collections are kept but **asked about each time** (`HttpCaching.REVISED`): a new book is seen at once, and an unchanged list costs a `304` without a body. The web asks so for the list
  of books, so a copy already kept in a browser is not used either.
- **The recited ayah (web).** When the ayah, the range or the surah ended, the player forgot which ayah it was: its tint went, and «go to the ayah» led to the first ayah of the surah. It showed more since «this ayah only» is the
  first choice, as one ayah ends soon. Now the last ayah heard stays tinted and the button leads to it until the player is closed or something else is played.
- **ChatGPT's task 11** ([copy](../handoff/copy/tasks/task-11.md)): the two opening pages of the mushaf. Two designs in HTML, the author's choice, then Angular.
- **The copy on Google Drive** has the size of ours, 548,734,522 bytes, and is private; the older one is in the bin. The content was not compared: Drive gives no checksum here.

## Checks

| Check | Result |
| --- | --- |
| The author's case, played muted in a browser | before: the tint gone at the end, the button led to the surah's first ayah · after: 2:3 stays tinted and is brought in sight from another page |
| The list of books, opened twice from another page | five books both times; the second time a `304` |
| Backend: 138 unit tests, 75 integration tests | passed |
| Web: 157 unit tests, 49 browser tests, lint, the production build | passed |
| Not checked | his own browser, with the old list still in it |

## Task 11, part A: the first round reviewed

ChatGPT made two designs of the opening pages; the author chose neither: he wants one worthy of the mushaf, as near as possible to how mushafs are made. The review ([copy](../handoff/copy/tasks/task-11-review.md)) keeps the engineering and
asks for two new designs: one after the arrangement of his own printed mushaf, one after older manuscripts of the Metropolitan Museum (public domain, looked at only). No code changed.

## Task 11, part A: the second round

The author finds **design ج** good (after his printed mushaf); it is recorded and not built now, on his word: there is no weekly usage left. Claude's review approves it, with seven small corrections for part B at the end of
[the review](../handoff/copy/tasks/task-11-review.md). Open: the direction's colours, or the fixed blue and gold.

**Decided the same day:** the application's colours, and ChatGPT builds design ج now, whole, with the seven corrections: [task 11, part B](../handoff/copy/tasks/task-11b.md). Claude reviews when the author says it is done.
