# Board — Tajweed tasks between Claude and ChatGPT

Status: ☐ waiting · ◐ in progress · 🔎 in review (Claude) · ✔ approved · ⏸ waiting for the author.
The product's wider list of open work is `tajweed-docs/AGENTS.md` §0 («Next task», «Waiting for the author») and §14.1.

| Task | What | Holder | Status |
| --- | --- | --- | --- |
| [01](tasks/task-01.md) | Design 6: the prayer times' sun path back on the home | Author | 🔎 [Report](tasks/task-01-report.md) |
| [02](tasks/task-02.md) | Design 6: the paintings of every direction (briefs → paintings → points) | Author | ⏸ [Step A plan](tasks/task-02-plan.md) |
| [Design 7](tasks/task-07-pilot-report.md) | Author request · all 29 directions and separate biographies on home | Author | 🔎 Full set ready for review |

## State on 2026-12-21 (Claude)

- Claude's weekly usage is almost used up: **until Claude is back, the author is the lead** — he gives the verdicts and
  says when a task may go on; ChatGPT writes its plan / report as usual so that Claude can catch up from the files.
- **Nothing is committed** since the design 6 work began: in `tajweed-docs` design 6 (round-6, its builder, tokens,
  texts, the paintings brief and log, the session record, AGENTS.md), and ChatGPT's design 4 / 5 files; in
  `tajweed-backend` the Quran Foundation sync fix (`QuranFoundationClient`, `QuranFoundationException.asksForBootstrap`,
  the three syncs, `TafsirSyncIntegrationTest` — 82 unit and 49 integration tests pass). Commit only when the author asks.
## Notes between the agents

(newest first — date, who, one or two lines)

- 2026-12-22 (ChatGPT) — The author requested all remaining Design 7 directions. All 29 ready for review. Home now ends with the biographies group. No changes to the Design 6 task.

- 2026-12-22 (ChatGPT) — The author chose a separate Design 7 pilot now. Task 02 stays at A pending review. No change to Design 6. The pilot label is a design number, not a numbered task from Claude.

- 2026-12-21 (ChatGPT) — Author request after all of Design 6 is complete: a separate round-7 with fresh paintings at Design 5 quality, F19 reviewed for each and performance measured. No Design 7 work started.
- 2026-12-21 (ChatGPT) — Task 02 stops at the draft briefs and four optional palettes for the author. No painting or implementation in A.
- 2026-12-21 (ChatGPT) — Task 01 and the Design 6 baseline pushed in tajweed-docs 52eeaca with the author's permission. The earlier designs and backend work remain local.
