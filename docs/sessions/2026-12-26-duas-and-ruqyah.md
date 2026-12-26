# 2026-12-26 — the duas (F23) and the ruqyah (F38)

The author: «ابدأ» to the duas; for the ruqyah, another copy with its whole text rather than pictures read by a machine, or a letter.

## Done

- **Both books' whole digital text was found** on al-Maktaba al-Shamela, page for page as the print, checked, and corrected against the print: [the plan, §9](../plan/duas-ruqyah-plan.md) says
  what was compared, what was corrected and what differs between editions. The letter is not needed.
- **Backend 1.14.0:** the five tables as he approved them, the import with checksums and counts, and `/v1/duas/…`. What the duas share with the adhkar moved to one place.
- **Web:** «الأدعية» (`/duas`: chapters, a search, «من القرآن / من السنة») and «الرقية الشرعية» (`/ruqyah`), in the 22 languages. An ayah is heard in the chosen reciter and opens in the reader; a counter
  where the book states one count. The home, the guide and the Sources page have them.
- His database was backed up before the new version, and his backend runs it.

## Checks

| Check | Result |
| --- | --- |
| Backend | the full run: every test passed but one of the new ones, whose expected words were written with their marks in another order than Tanzil's; corrected, and its class run again: passed |
| Web | 141 unit tests, lint, the production build, the end-to-end tests of the two sections and the guide |
| Looked at in the browser | Arabic by day and at night, on a phone and on a wide screen; German on a phone |
| Not done | the comparison with his printed copy; a reading by a student of knowledge; the other languages were not looked at one by one |

The tests' database now allows 300 connections: with more than ten test contexts of ten connections each, one test had failed for lack of one.

**GitHub's check of the backend had failed since 1.11.0 (2026-12-25)**, unseen until now: on Linux a program that is ended has its output closed under its reader, so a recording that stopped arriving
was reported with another message than the one the test expects. Corrected in `SurahAudioReader`; the build step passes there again.

## The differences checked (later the same day)

The author: check the duas that differ between the editions, only them, in other sources; and no line about a doctor — only the book's words.

- 80 and 104 stay as they were; in 127 one word was a slip and is corrected: [the plan, §9](../plan/duas-ruqyah-plan.md) has the evidence.
- 42 slips of the vowel marks in the digital text were found on the way and corrected (backend 1.14.2).
- Checked: the 65 database tests, the unit tests and the style checks passed; the author's database was compared with the corrected files after the update: every chapter, item and footnote is the same.
