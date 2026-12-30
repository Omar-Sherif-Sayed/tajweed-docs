---
name: review-and-production-session
description: "Two Claude sessions work on Tajweed at once — \"features\" builds, \"review and production\" reviews, designs and goes live; how they stay out of each other's way"
metadata:
  node_type: memory
  type: project
  originSessionId: 1d8f27fb-20c6-42d5-b9e2-791bc0a16342
  modified: 2026-12-30T21:17:47.495Z
---

Since 2026-12-30 the author runs two sessions on the same folders: **features** (builds sections and books) and **review and
production** (design changes, review, going online). He wants everything 100% certain with its source, and a product that
goes on after his death (host, domain, keys, payment).

**Why:** both edit the same repositories; a clash would lose work or stop a running task.
**How to apply:** the review session works in a git worktree beside `tajweed-docs` (a direct sibling, or the sync scripts do not
find the private files) and merges with a fast-forward when the other is not in the middle of a commit. After a change that
touches the other session, tell the author exactly what was done: he tells it himself. Never touch the local edits of designs 4
and 5. Status goes in `docs/plan/backlog.md`; releases and commits are in `docs/history/releases.md`, by a script. The
memory copies itself to `ai-agent-workspace` by hooks in the workspace's `.claude/settings.json`. See [[tajweed-working-agreement]].
