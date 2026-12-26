---
name: backend-run-by-agent
description: "I run and restart the author's Tajweed backend (8080) myself with tools/run-backend.ps1; he often answers from his phone, away from the laptop"
metadata:
  type: feedback
---

Since 2026-12-25 I start and restart the author's backend on port 8080, not he from IntelliJ. After a backend change whose checks
passed, restart it myself, then check that `GET /v1/dictionaries` answers 200; never ask him to restart.

**Why:** «عاوزك أنت تعمل run and restart لل backend … علشان ما أقعدش كل شوية انا اعمل restart - علشان بردو ساعات ببقي بعيد عن اللاب توب»; he
sometimes answers from his phone through the remote session.

**How to apply:** `tajweed-backend/tools/run-backend.ps1` as a background task (it stays running), with `JAVA_HOME`, `TEMP`, `TMP` and
`JAVA_TOOL_OPTIONS` as in the backend's AGENTS.md, and `NAME_BOOKS_FOLDER` =
`C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\books-openiti` (al-Zajjaj, al-Khattabi, al-Nawawi). It stops only this backend. After a computer restart, start it and the waves again. Do not
give him steps that need him at the laptop when I can do them. Related: [[tajweed-working-agreement]], [[frontend-port]].
