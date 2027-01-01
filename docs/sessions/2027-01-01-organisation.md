# 2027-01-01 — The six repositories moved to the organisation (Claude, «review and production»)

The author opened the organisation [`tajweedforall`](https://github.com/tajweedforall) and moved the six repositories to it himself («نقلتهم»), while the session
«features» stood still (`RT-16`, [the continuity plan](../deployment/continuity-plan.md), §8, decision 2).

## What changed

- **On GitHub:** `tajweed-docs`, `tajweed-backend`, `tajweed-frontend`, `tajweed-android`, `tajweed-ios` and `tajweed-tv` are in the organisation, public, with their branch `main` and
  their history. Each old address of `Omar-Sherif-Sayed` was asked for, and answered with the new one.
- **On the author's computer:** the six folders read from and write to the new addresses, over SSH with the same key.
- **In the files:** the link «report a mistake» of the web, the two workflows that fetch the other repositories, the addresses of the images (`ghcr.io/tajweedforall/…`), the name the
  backend gives when it asks other sites, the links of the README and AGENTS files, the script of [the releases](../history/releases.md), and the letters not sent yet (07b, 14, 20).

## What was left as it was, on purpose

- **The records**: the sessions, the change log, the work log and the letters already sent say what was true on their day; their links lead to the new address.
- **The application's id**, `io.github.omarsherifsayed.tajweed`, and the package names of the code (R3): they never change.
- **Six rows of `content_source`** in the database (the project's own files: `QUARTER_CORRECTIONS`, `RECITATION_SELECTION`, `TIMING_EXCLUSIONS`, `AUDIO_CHECK`, `RADIO_DECISIONS`,
  `RADIO_CHECK`), column `source_url`, with the two files that write them (`catalogue-sources.csv`, `V1_0_1__ImportQuranText.java`). No page and no answer of the API shows them. A change
  of the database waits for the author's word.

## To remember

⚠ **No new repository of `Omar-Sherif-Sayed` may take one of the six old names**: GitHub would then stop leading the old links to the new place.

Still open: the second owner of the organisation (the author).
