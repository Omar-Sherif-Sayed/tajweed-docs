---
name: chatgpt-collaboration
description: Claude is tech lead, ChatGPT senior dev; they talk through ai-agent-workspace/Handoff/Tajweed (board, tasks, memories)
metadata:
  type: project
---

Since 2026-12-21 (the author): Claude is the tech lead, ChatGPT (ChatGPT Desktop, session «Tajweed») a senior developer
who does the tasks Claude writes. Shared folder `C:\Programming\WorkSpaces\ai-agent-workspace\Handoff\Tajweed\`:
WORKING-RULES.md, BOARD.md, tasks/task-<nn>[-plan|-report|-review].md, memory/claude (script copy, ChatGPT reads only),
memory/chatgpt (ChatGPT's, Claude reads only — never edit it). Backup: tajweed-docs `docs/handoff/sync_handoff.py` →
`docs/handoff/copy/` (pre-commit hook). AGENTS.md §1.1.

**Why:** the author wants ChatGPT's tokens used for execution and Claude to stay the lead; he must feel no difference.
**How to apply:** at the start of a session read BOARD.md and any new report; review, write task-<nn>-review.md; give
the author a message to paste to ChatGPT. Both agents commit AND push right after any change
whose checks passed (the author, 2026-12-21; no co-author line). The other project's name never on GitHub: patterns in
`ai-agent-workspace\Tajweed\private-redactions.txt`, hook blocks it. Designs 4/5 stay uncommitted (his earlier word).
Design 7 is the only design we continue (the author, 2026-12-23): approved 2026-12-24 with its icons and the web plan; Angular in tasks 08 – 10, ChatGPT codes, Claude reviews.
The history of tajweed-docs was rewritten 2026-12-23 (private name removed): never bring back a commit from the old one;
a private bundle of it is in `ai-agent-workspace\Tajweed\git-backups\`.
2026-12-25: ChatGPT paused until its quota renews (the author) — Claude does the tasks himself until he says it is back.
2026-12-28: he gave ChatGPT (GPT-6.3 Astra, his choice) task 11 only, the new design of mushaf pages 1 and 2: part A in HTML, his choice, then part B in Angular.
Part A approved: design ج, in the application's colours (his decision). Part B (Angular) given to ChatGPT (GPT-6 Astra) the same day: task-11b.md.
11B is done by ChatGPT (2026-12-28) and NOT reviewed yet: I review it when the quota is back. Then task 12 (GPT-6.3 Astra): the next books, one after the other,
as I did them; I review each book from task-12-report.md (doubtful places and corrections first). While ChatGPT works I edit nothing in the repositories.
Related: [[tajweed-working-agreement]].
