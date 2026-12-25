# 2026-12-25 · The mushaf's size, the recited ayah, the index's search (Claude)

The author restarted his backend: the seek bar works on his machine. He asked for four things.

- **The waves of every surah**, in batches: see [the plan, §7](../plan/seek-bar-plan.md). Still running when this was written.
- **A constant page.** The list of the juz's surahs stretched the row, and the pages grew with it. The list now scrolls inside the pages' height.
- **«اذهب إلى الآية»** in the player bar: opens the printed page of the ayah being recited and brings it in sight, also when that page is already open and
  scrolled away. In the reader by surah it stays in that reader. Not shown for a riwayah other than Hafs, nor where the recitation has no timings.
- **The index's search**: one box in place of «go to page». A surah's name (Arabic, transliterated, English, its meaning) or number, a page, a juz, an ayah
  («٢:٢٥٥», «البقرة 255»), words with or without tashkeel. The first five ayahs, then the search page. A found ayah opens tinted on its printed page.
- **Found on the way:** letters typed before the application had started were lost in every text field; they are kept now.

| Check | Result |
| --- | --- |
| Page size | 551 × 810 at 1680 and 2000 px, 405 × 596 at 1100 px, the same beside 2, 11 and 37 surahs |
| Web | lint clean, 125 unit tests, build 781.82 kB first load (+2.1 kB) |
| End-to-end | 21 passed; the test with the button passed again after its last change |
| 22 languages on a phone | the index and three searches, 88 views: no finding |

**The database's copy** (the author asked for one afterwards): `tools/backup-db.ps1` and `restore-db.ps1` of the backend, three copies kept outside the
repositories. Restored into a temporary container: 45 tables, the same rows. ⚠ The same disk as Docker, with 3.5 GB free on that day.

**Not checked:** a real phone, a screen reader, other browsers.

**Later the same day.** The database is copied by hand, not by a daily task (the author). His questions on an Arabic dictionary, free
lessons and going online: [what was found](../data-sources/dictionary-lessons-hosting-2026-12-25.md), waiting for his answers.
