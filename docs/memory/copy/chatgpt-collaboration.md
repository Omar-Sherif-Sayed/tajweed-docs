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
11B approved 2026-12-29. Task 12, book 1 («الوابل الصيب») approved the same day after I corrected 41 slips ChatGPT had left: it lists doubtful
places by number and folds ة/ه, ى/ي away, so in each book I read every remaining difference of 1-3 words in its context and the lines cut by a page's end.
Book 2 (al-Tabarani) he gave to me («كمّل أنت», 2026-12-29): done the same day. Book 3 («التبيان») too («كمل أنت», 2026-12-29). Book 4 («المناقب») waits for the plan of the topics and the Lives he opened the same day. While ChatGPT works I edit nothing in the repositories.
Related: [[tajweed-working-agreement]].

He allowed writing to ChatGPT directly in its «Tajweed» conversation (2027-01-02). The app holds that thread, so `codex exec resume` is refused; `codex queue --thread 01a28984-fb64-7f82-a9f2-77a22f6e6762 --message "…"` (codex.exe under `AppData\Local\OpenAI\Codex\bin`) works, and it answers in the handoff folder. Never remove its lock.
