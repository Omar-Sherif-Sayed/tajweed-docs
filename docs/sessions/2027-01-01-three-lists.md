# 2027-01-01 — The three slow lists of the backend (Claude, «review and production»)

The author: «ابدأ», for step 3 of [the plan](../plan/page-speed-plan.md) (`RT-20`). Code only: no table, no text and no answer changed.

## Why they were slow

Each list counted for every line of its own, again and again: the explained hadiths once for each commentary (twelve times over the whole table of links), the
items once for each of 5,559 chapters, and six questions or more for each of 33 subjects.

## What changed

Each thing is counted once for all the lines: `HadithExplanationReader`, `BookRetrievalServiceImpl`, `TopicRetrievalServiceImpl` of the backend. Nothing is kept in memory, so a text
added or corrected shows at once, as before.

| List | Before | Now |
| --- | --- | --- |
| `/v1/hadith-collections` | about 0.31 s | about 0.06 s |
| `/v1/topics` | about 0.33 s | about 0.07 s |
| `/v1/books` | about 0.14 s | about 0.05 s |

The middle of eight requests each, old and new one after the other on this computer with the real texts, the new one able only to read the database. The server's numbers are measured there.

## How it was proved

- **130 questions asked of the old code and the new**: the three lists in three languages, every subject with its first two stations, the books of every collection, and a subject that does
  not exist. The answers are the same, letter by letter.
- **The tests**: the backend's 235.

## Found on the way, not changed

⚠ **Pages that carry every book's index.** The pages of the duas, the ruqyah, the Names, the adhkar, the virtues and the library all ask for the whole list of 46 books with their 5,559 chapters, and
carry it inside them: 0.9 to 1.5 MB a page, 144 to 185 KB once compressed. The duas need three of those books. Step 5 of [the plan](../plan/page-speed-plan.md): it waits for the author.
