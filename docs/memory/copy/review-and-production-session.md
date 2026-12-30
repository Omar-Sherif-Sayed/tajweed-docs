---
name: review-and-production-session
description: Two Claude sessions work on Tajweed at once — "features" builds, "review and production" reviews, designs and goes live; how they stay out of each other's way
metadata:
  type: project
---

Since 2026-12-30 the author runs two sessions on the same folders: **features** (builds sections and books) and **review and
production** (design changes, review, going online). He wants everything 100% certain with its source, and a product that
goes on after his death (host, domain, keys, payment).

**Why:** both edit the same repositories; a clash would lose work or stop a running task.
**How to apply:** the review session works in a git worktree beside `tajweed-docs` (a direct sibling, or the sync scripts do not
find the private files) and merges with a fast-forward when the other is not in the middle of a commit. After a change that
touches the other session, tell the author exactly what was done: he tells it himself. Never touch the local edits of designs 4
and 5. Status goes in `docs/plan/backlog.md`; releases and commits are in `docs/history/releases.md`, by a script. See
[[tajweed-working-agreement]].
