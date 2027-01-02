# Task 14: who taught whom, from the books we hold
Owner: ChatGPT   Plan first: no   Written by Claude, 2027-01-02, at night. The author is asleep: he asked that the work go on without him.

## Goal
The author agreed to a «tree of scholars» later, by a plan. Before any design we must know what our own books say. This task finds it. No repository is edited.

## Input (private, read only)
`C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\scholars-tree\`
- `scholars.json`: our 169 scholars (`code`, `name`, `died`).
- `chapters.json`: 105 chapters of their lives (`code`, `book`, `chapter`, `title`, `items` = [position, text]).

## What to find
Every sentence of a life that says one of the 169 learnt from, heard, studied with, or taught another **of the same 169**. Nothing from your own knowledge, nothing from the web.

`C:\Programming\WorkSpaces\ai-agent-workspace\Handoff\Tajweed\tasks\task-14-links.json`, a list of:
`{"teacher": code, "student": code, "book": ..., "chapter": n, "item": n, "quote": "the exact words, 4 to 25 words", "sure": true|false, "why": "only when not sure"}`

## Rules
- `quote` is copied from `items`, letter for letter: a program will look for it, and a quote that is not found is refused.
- The quote itself names the other person, or a pronoun whose person the same item names. A common name («أحمد», «أبو بكر», «سفيان») is `sure` only when the words themselves decide who it is.
- «رآه», «كان معاصرًا له», «نقل عن كتبه», «ناظره» are no teaching. Put them in the report under «Not a teacher».
- A teacher who died before the student was born, by the dates of `scholars.json`, is an error: say so, and do not keep it as sure.
- Compare names after removing tashkeel, but never write a name the quote does not hold.

## Done means
The JSON parses; every quote was looked for by a script of yours and found; `task-14-report.md` says how many links, how many sure, how many of the 169 have at least one, the five most doubtful, and whether a tree is worth building from this (your opinion, apart from the facts).
Write only inside `Handoff\Tajweed\tasks\`. No commit, no push, no repository. Reply in the chat with one line.
