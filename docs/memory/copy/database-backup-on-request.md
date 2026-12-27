---
name: database-backup-on-request
description: "Never back up the Tajweed database on my own (not before an import or a migration either): only when the author asks for it"
metadata:
  type: feedback
---

A copy of the database (`tajweed-backend/tools/backup-db.ps1`) is made only when the author asks for one. Not before a new version, a
migration or an import, and not on a schedule.

**Why:** 2026-12-27: «بس مش كل شوية تاخد نسخة backup من ال database، خدها بس لما اطلب منك». I had been taking one (over 500 MB) before every import.

**How to apply:** it replaces his earlier wish for a daily dump and the older line «a new copy after any large import». If a change could lose
data that cannot be imported again, say so and ask him; do not take the copy myself. Related: [[backend-run-by-agent]].
