# Releases with their commits, the backlog, and the memory kept by itself, 2026-12-31 (Claude)

Session «review and production», beside the session «features», which builds in the same folders at the same time.

## What the author asked (2026-12-30)

A change log and a backlog in the documents: the first updates itself «مع كل الريليزز والتغيرات اللي بتحصل» with the commit, to go back
safely or start a branch from any feature; the second holds his to-dos and the planning, in tables by the plan's milestones.
The agent's memory always saved in `ai-agent-workspace`. The plan of it was shown to him first, then: «أبدأ بخطوة رقم 1», without
disturbing the task that runs in «features».

## What was done

- **[`releases.md`](../history/releases.md)**, written by [`build_releases.py`](../history/build_releases.py) from git: every commit of the backend and the web on
  GitHub, each with the pair it goes with and the version of the database; the releases from their tags; how to go back, and what
  is dangerous in it. The pre-commit hook of this repository runs it. ☐ No release is tagged yet.
- **[`backlog.md`](../plan/backlog.md)**: every open task by milestone, with a priority (a proposal) and who it waits for; what waits for the author at its
  head. It is now the only place of status. [`task-status.md`](../plan/task-status.md) keeps its text as history.
- **The memory**: Claude Code copies it to `ai-agent-workspace\Handoff\Tajweed\memory\claude\` after every change of a file and at the end of
  every turn ([how](../memory/README.md)). A wiped memory folder no longer empties the copies: before, the next run would have deleted
  them. Tried on temporary folders: a copy, a memory taken out, a wiped folder.

## Rows of the old status that disagreed, settled by the code of the web (`sections.ts`)

F14 (books) and F19 (why this design) stood as not started in one row and done in another: both are on the web. The rows of
phase 9 stood as not started beside «السير», done on 2026-12-30.

## Found on the way, in the backlog

- RT-08: the folder of the private books is not in the server's files, so a new book would not reach the server.
- RT-09: two known weaknesses in the web's packages, both with a fix.
- RT-03: the four containers were last tested together on 2026-12-26.
