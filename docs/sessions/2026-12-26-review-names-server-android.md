# 2026-12-26 — the review, the Names of Allah, the server's files, the Android plan, the letters

The author: begin the Names of Allah; the review he was to do is the agent's («هاعتمد عليك في المراجعة»), in every language; the Android plan and the server's files; show him the letters.

## Done

- **The Names of Allah (F39):** the text of al-Qahtani's book taken, compared with the Sheikh's own abridgement and corrected in eleven places; [the plan](../plan/names-of-allah-plan.md) waits for his yes to two
  changes in the database. No code.
- **The duas and the ruqyah:** every word and pair of words compared with the texts of the database; five vowels of the ruqyah corrected (backend 1.14.3); [the plan, §9](../plan/duas-ruqyah-plan.md).
- **The mushaf:** pages 1, 5, 263, 545 and 604 looked at in the browser, line by line: the text, the ayah numbers, the surahs' bands and the quarter's mark are in their places. The words and the lines of all the pages had
  been compared by a program before.
- **The interface:** every text of the 22 languages read against the Arabic, and 132 corrected in 18 languages, among them the form of address in German and Spanish, the grammar of Pashto and Urdu, the letters of
  Hausa, and one Portuguese throughout. Nothing was found in Persian and Bengali.
- **The recordings:** what can be said of the doubled ones without listening ([the list](../data-sources/recordings-to-check-2026-12-26.md)).
- **The server:** the images, the stack, the copies and the way back, and [the guide](../deployment/README.md); the visitor's own address now passes through the web's server, so that the limit of requests counts each visitor.
- **Found while testing the server:** the web's server kept every answer of the backend until it was restarted, so its memory only grew and a correction was not seen. Each page it renders now has its own store.
- **Android:** [the plan](../plan/android-plan.md). No code.
- **The letters:** 07b said that one file is read at a time when it is played; it now says what was done. The five are in one page for him to read and copy.

## Checks

| Check | Result |
| --- | --- |
| Backend | all the checks, the unit tests and the integration tests passed; his backend runs 1.14.3, and its duas and ruqyah are the files' own, item by item |
| Web | lint, 141 tests, the production build; GitHub's run passed |
| The server's files | GitHub built both images, started the four containers with a new database, and passed every check of the guide's §6, the copy and its way back too. In one of the first runs Caddy did not start; the cause was not found and it has not come back in the three runs since, whose notes would show it. Not tried: the certificates, the load of many visitors |

## What this review is not

- One model read the interface: no native reader has. Pashto and Hausa are the least certain.
- The agent cannot hear a recording, nor hold his printed copy. The official PDFs would replace the copy (his yes is asked).
- A student of knowledge still reads the religious content before the public release (`AGENTS.md` §6.6).
