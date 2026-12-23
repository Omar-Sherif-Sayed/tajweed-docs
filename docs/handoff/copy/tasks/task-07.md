# Task 07: finish Design 7

Owner: ChatGPT   Plan first: no — the corrections are written; ask only what is under «Questions»

## Goal

Design 7 is the design we continue (the author, 2026-12-23). When this task is done, every painting shows what its
note says, day and night, and the page has no known fault, so that the author can give his last word before Angular.

## Now / after

F19 → Al-Kawthar. **Now:** the note says the banks are domes of hollow pearl; the painting shows bare banks.
**After:** the same calm river, with low pearl domes along both banks, and each point sits on the thing it names, day and night.

## What to do, in this order

1. `task-07-review.md` §C — the five fixes in the page.
2. §B — the note of `taybah` in the 22 languages.
3. §A — the six paintings: `ghuraf`, `khiyam`, `nur`, `jannatan`, `mamdud`, `anhar`.
4. **`kawthar`, painted again (the author decided, 2026-12-23).** The source is Sahih al-Bukhari 4964: the river's two
   banks are domes of hollow pearl.
   - Keep the present painting's river, its wide empty sky and its soft banks.
   - Add a few low, rounded, pearl-white domes along **both** banks, smaller with distance, edges lost in the mist.
   - Plain and smooth: no crescent, finial, door, window, minaret or building under them; they must not read as a mosque,
     tents or eggs. They differ from the single tent of `khiyam`.
   - The water stays whiter than milk; level with the land, no dug channel.
   - No sun, moon, star or light source, day or night (76:13); no cups.
   - This replaces «No domes» in the brief `design-6-paintings.md` §4.13: change that line there too.
   - The note stays as it is. Move its points onto the domes and the river.
5. Optional, only if it goes well: `zar` (§A, last line).

## Files

- `docs/design/prototypes/tools/build_round7.py`, `round-7.html` (built, never edited by hand), `prototypes/i18n/` texts of Design 7
- `docs/design/elements/design-7/paintings/` — `source/`, `web/`, `LOG.md` (one row per painting with its exact prompt)
- `docs/design/design-6-paintings.md` — only the lines the review corrects (`nur`, `ghuraf`, `khiyam`, `kawthar`)
- The usual documents at the end (AGENTS.md §0, §14.1, §19; the session record; `BOARD.md`)

Do not touch: designs 1 – 6 and their HTML, the four application repositories. Designs 4 and 5 stay uncommitted.

## Rules

`WORKING-RULES.md`, and AGENTS.md §6 and §8.10: no person, no cross shape, no pointed star, nothing of the unseen;
an ayah is only copied by script. Commit only the version of a painting that is kept (each PNG is about 2 MB for good).

## Decided (do not reopen)

- Design 7 is the only design we continue; the painting task of Design 6 (02) is closed.
- `kawthar` gets its domes. `taybah` changes its note, not its painting.
- The four optional palettes wait; 29 directions are enough now.

## Done means

- `build_round7.py` run twice gives the same file; no console error; no overflow at 375, 768 and 1440 px.
- Every new painting looked at in both halves beside its note: each thing the note names is there, nothing else is.
- The F19 points of the seven repainted directions, and of `mountains`, `sinwan` and `suhuf`, checked day **and** night.
- Arabic, English, German and Urdu opened in the browser; the texts complete in the 22 languages.
- Committed and pushed. Report in `task-07-report.md`: files, checks with results, what was not checked, «Found, not done».

## Questions (answer in the report; do not block on them)

- The icons that replace the repeated ones (§C.5): show the author the proposals in the report.

## Before you start

The history of `tajweed-docs` was rewritten on 2026-12-23 to remove a private name; the files are the same, the commit
numbers changed. Your folder here is already right. Never bring back an old commit (no `git reset` / `cherry-pick` to a
number from before that day, no merge of an old copy); if `git status` says «diverged», stop and write it in the report.
