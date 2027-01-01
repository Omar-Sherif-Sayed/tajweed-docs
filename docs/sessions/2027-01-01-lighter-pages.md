# 2027-01-01 — Lighter pages for the sections of books (Claude, «review and production»)

The author asked first whether it would change anything for the visitors: «لو مش هايأثر ممكن تبدأ». Step 5 of [the plan](../plan/page-speed-plan.md) (`RT-20`). No table, no text and no design
changed.

## What changed

Each section of books asks for its own books only, `GET /v1/books?kind=DUA`, and not for the index of all 46, which every page then carried inside it. The library still asks for all.

| Page (Arabic) | Before | Now | Compressed, as it travels |
| --- | --- | --- | --- |
| The duas | 943 KB | 183 KB | 142 → 29 KB |
| The ruqyah | 946 KB | 150 KB | 142 → 23 KB |
| The Names of Allah | 986 KB | 199 KB | 144 → 26 KB |
| The adhkar | 1,003 KB | 387 KB | 149 → 56 KB |
| The virtues | 1,536 KB | 738 KB | 183 → 64 KB |
| The library | 973 KB | 973 KB | 150 KB: it shows them all |

A visitor who goes from one section to another asks the backend once for the new section's books (20 to 50 ms here), where one long list served them all.

## How it was proved

- **The sections:** every book of a section's list is of that section's kind, and the six kinds together are the 46 books, each equal to the same book of the whole list.
- **105 pages before and after**, the built site of each, with the real texts: every section with every book it can show, in Arabic, English and Urdu, and chapters of each. What stands in the page is
  the same, letter by letter, but for the numbers Angular gives its fields by chance and a mark it sets by the time of drawing.
- **In Chrome**: a walk through the sections and a search, on both: the same words shown, no error.
- **The tests**: the backend's 236 (one is new), lint and 221 of the web (one is new), and the 70 in Chrome on the built site with the new backend.

The first comparison was worth nothing and was done again: both sites had answered 400 to every address, so that nothing was compared. The script counts the pages answered since.

## To remember

⚠ A book added to a section's list in the web (`dua-items.ts`) must have that section's `kind` in the backend, or the section will not show it.
