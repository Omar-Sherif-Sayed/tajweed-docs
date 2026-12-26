# 2026-12-26 — end-to-end tests on GitHub, five more countries' prayer methods, the plan of the duas and ruqyah

The author approved the look of the word meanings, the user guide, the dictionary and the seek bar, and asked for three tasks of the list: the tests on GitHub,
the prayer methods, and the plan of the duas and ruqyah. He asked for both books of meanings to be open by default.

## Done

- **The meanings of an ayah's words:** both books are open when the sheet opens; a book's name folds it (web, the guide's text in 22 languages).
- **The end-to-end tests on GitHub (web):** a job `e2e` with every push builds the backend's `main`, starts it on a new database, serves the site and runs the tests in Chrome.
  Seven tests need texts that stay in the author's database (dictionary, meanings, hadith, tafsir): they carry `@content` and run only on this computer.
- **Prayer methods (`P2-D1`, second batch):** the Emirates, Qatar, Oman, Tunisia and Indonesia, each computed from its official timetable, with their names in 22 languages.
  The five numbers behind each, and what could not be read, are in [`prayer-methods.md`](../data-sources/prayer-methods.md).
- **The plan of the duas (F23) and the ruqyah (F38):** [`duas-ruqyah-plan.md`](../plan/duas-ruqyah-plan.md). No code, table or download.

## Checks

| Check | Result |
| --- | --- |
| Prayer times against the timetables, with the applications' own library | the Emirates 311 days in three cities, Qatar 81, Oman 365, Tunisia 36, Jakarta 365: within one minute, except some days of Asr (Oman, Tunisia, Al Ain) and Isha (Oman), which differ by two |
| Bandung, a high city | ⚠ Maghrib 4 – 5 minutes earlier than the official one; written in `prayer-methods.md`, open |
| Web | 136 unit tests, lint of the touched files, the prayer page opened as a visitor of each of the five countries |
| On GitHub | the trial run passed: unit tests, lint, build, and the 20 end-to-end tests that need no private text |

**Found:** the Dhuhr and Asr columns of Qatar's Ramadan 1448 page look wrong; that page was not used. A search offers `archive.org` `lis_adh08` as the Arabic book of the
duas: it is another edition with a translation, and was not used.
