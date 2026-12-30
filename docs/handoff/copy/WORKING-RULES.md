# Working rules — Claude (tech lead) and ChatGPT (senior developer) on Tajweed

Written by Claude on 2026-12-21, at the author's request («أنت دايماً الـ Tech Lead … وهو زي Senior شغال معاك»).
**ChatGPT and Claude read this file at the start of every task.** The product's own rules are in
`tajweed-docs/AGENTS.md` (§0, §1, §1.1, §6, §8.10) — this file never replaces them. Since 2026-12-24 that file is short:
its index says which file holds every other § (the numbers did not change).

This folder (`ai-agent-workspace\Handoff\Tajweed\`) is where the two agents talk. It is private to this machine;
a redacted copy is kept in `tajweed-docs/docs/handoff/copy/` (GitHub) by `tajweed-docs/docs/handoff/sync_handoff.py`.
The other files directly in `Handoff\` belong to another project: never read or change them for Tajweed.

## Roles

| | Claude (Claude Code) | ChatGPT (ChatGPT Desktop, session «Tajweed») |
| --- | --- | --- |
| Role | Tech lead: keeps the plan, writes each task, reviews every result, asks for changes, decides with the author | Senior developer: does the tasks of `BOARD.md`, in order, to the same standard as Claude |
| Writes | Tasks, reviews, `BOARD.md`, any file | The files its task names, its plan / report, its memory, the session record, the documents §1 asks to update |
| The author | Gives the verdict on anything users would see, and on every question in a plan | |

**Working the same way as Claude — nothing should feel different to the author:** talk to him in Egyptian Arabic;
plan, ask, then code (a database change lists its tables and columns first); correct data only (§6 — the Quran text
is never typed, only copied by a script from the Tanzil files); verbatim religious content only; documents in
`docs/<kind>/` with their index; Javadoc / TSDoc everywhere; all 22 languages for every text; check in the browser
what a page shows; run the tests before saying «done»; report honestly what failed or was not checked.

## One writer at a time

Only one agent edits the repositories at a time. While ChatGPT works on a task, Claude edits nothing; while Claude
reviews, ChatGPT edits nothing until the review says so. Anything noticed outside the task goes in «Found, not done».

## Files of a task (`tasks/`)

| File | Written by | Content |
| --- | --- | --- |
| `task-<nn>.md` | Claude (or the author) | Goal, background, the files allowed, the rules, what «done» means, the questions |
| `task-<nn>-plan.md` | ChatGPT | When the task asks for a plan first: analysis, options, recommendation, exact changes, questions for the author |
| `task-<nn>-report.md` | ChatGPT | When finished: every file changed and why, the checks and tests run with their results, the docs updated, open points, «Found, not done» |
| `task-<nn>-review.md` | Claude | What to change, or «approved» |

After each step write the file and tell the author one line only («task-01 plan ready», «task-01 done»). Long text
stays in the files — Claude reads files, which costs far less than reading a chat.

`BOARD.md` is the only task list: each task's status, who holds it, and short notes between the agents.
Update its row when you start and when you finish.

## Memory

- **Claude's memory** — copied here by the sync script into `memory/claude/`. **ChatGPT reads it, never changes it.**
- **ChatGPT's memory** — `memory/chatgpt/`: one fact per file, with a front matter (`name`, `description`, `type`:
  user / feedback / project / reference) and the index `memory/chatgpt/MEMORY.md` (one line per file). Write there
  what a future ChatGPT session must know and the repository does not already say. **Claude reads it, never changes it.**
  Nothing private there or anywhere in this folder: no key, no e-mail, no phone number — it is mirrored to GitHub.
- **The shared memory of the product** is `tajweed-docs/AGENTS.md` and each repository's `AGENTS.md`: update them at
  the end of a task exactly as §0 of the parent file says (its §0 table in one or two lines a row, never the details; §14.1 = `docs/plan/backlog.md`, the only place of status since 2026-12-31; §19 =
  `docs/history/change-log.md`; the session record in
  `docs/sessions/` — ChatGPT names its records `<date>-<topic>.md` and marks its sections «(ChatGPT)»).
- At the end of every task run, from `tajweed-docs`: `python -I docs/handoff/sync_handoff.py` (it also refreshes
  `memory/claude/` and the GitHub copy).

## Commits and pushes

**Both agents commit and push right after any change** (the author, 2026-12-21), when its checks have passed, as **Omar Sherif** with his own e-mail (set per repository), with **no
co-author line and no «generated with» line**; push over SSH only (AGENTS.md §1). Before a commit in `tajweed-docs`:
`python -I docs/memory/sync_memory.py` and `python -I docs/handoff/sync_handoff.py` (the pre-commit hook runs both).
In `tajweed-frontend`, never commit the author's ` --port 4201` (or any other `--port`) in `package.json` (strip it before, restore after).
**The name of the author's other project never reaches GitHub** — not in a file, a script, a conversation copy or a commit
message (the author, 2026-12-21). Its patterns are kept outside every repository, in
`ai-agent-workspace\Tajweed\private-redactions.txt`; the pre-commit hook of `tajweed-docs` blocks a commit that adds it.
Exception: a file the author said not to commit stays local until he says otherwise (today: designs 4 and 5).

## Never

Print, log or commit a key; touch the author's running backend (8080), web (4201; 24201 when Windows has reserved 4201) or the `tajweed-postgres` database
(read-only queries only) — except as a task's own file allows, today task 12: restarting the backend with its script, and the application's own import; stop a program you did not start; download without the author's yes; disable certificate
checks; draw a person, a cross shape or the unseen (§8.10); type the Quran.
