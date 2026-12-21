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
the author a message to paste to ChatGPT. Commits only when the author asks (ChatGPT may commit while Claude is away).
Related: [[tajweed-working-agreement]].
