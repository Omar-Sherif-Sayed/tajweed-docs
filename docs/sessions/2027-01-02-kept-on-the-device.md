# 2027-01-02, the night · What a visitor keeps is not lost, and a lighter search (Claude, «review and production»)

**The author's words** (to the session «features», which passed the work on): «قريت اللي انت كاتبه تمام موافقك … حاول تخلص كل اللي تقدر تخلصه … نسبة تاكدك من الشيء 100٪». He agreed to §1 and §4 of
[Claude's answer to the product review](../plan/product-review-response-2027-01-02.md) (`RT-24`). No account, no server, no table.

## 1. What a visitor keeps

Each loss was made into a test in a real Chrome first, and the tests failed on the site as it was.

| The loss | Now |
| --- | --- |
| A file with nothing in it, or with one thing, emptied the device unasked | The file is shown first: its date, and how many notes, marks, ranges and days it has beside those here. Closing the window changes nothing |
| — | «أضِف إلى ما هنا» is the first choice: all that is here stays with its settings; when a note differs both texts stay; the same file loaded twice adds nothing twice |
| — | «استبدل الكل» leaves what the file holds and nothing else, and says so |
| The browser refused the new data and the old was gone, with no word | What is here is copied aside first; the file is written whole or not at all, and the visitor is told. «تراجع» brings back what was there, **joined with what was written since** |
| One broken value, and the saved file held the appearance only | Each value is read alone; the file holds the others, and the page says that it is not whole |
| Two tabs: the second erased what the first wrote | Every change is made to what the device holds at that moment, and the tabs show each other's changes. Two texts of one note written in two tabs both stay |
| A note the browser did not keep was lost in silence | It is told once a visit, and the note stays on the screen and in the saved file |

**Where:** `shared/utils/kept.ts` (the rules of each value), `local-store.ts`, `settings-file.service.ts`, `settings/load-file.ts`, `not-kept.ts` in the web; [its rules for who changes it](https://github.com/tajweedforall/tajweed-frontend/blob/main/docs/features.md). Fourteen new texts, in the 22 languages.

## 2. The search of everything

- A place that does not answer (hadith, books, dictionary, names) is **named, with «try again»**; before, its line vanished. The dictionary refuses a word without Arabic letters: it is not asked for one, and that is no failure.
- **Half the weight, the same answers:** names only for the lives, the subjects and the reciters (three new addresses of the backend, `…/names`), and one text instead of a whole page where only the number is read.

| «الصبر», the built site | Before | After |
| --- | --- | --- |
| The page | 540 KB | 203 KB |
| The same, compressed | 82 KB | **40 KB** |

Six searches («الصبر», «الصلاة», «عمر», «المنشاوي», «البقرة», `mercy`) show the same names, links and numbers before and after.

## 3. Checked

| What | Result |
| --- | --- |
| The web's unit tests, and its lint | 261 pass; clean |
| Page tests in a real Chrome, on the built site with the new backend | 148 of 148; ten are new, and the eight on what is kept failed on the old site first |
| The backend | 145 unit and 99 with the database |
| By «features», with ten checks of its own on the same build | all pass |
| The window, read by eye (Arabic, German) and by the accessibility checker (Arabic, German, Urdu) | no fault found |

Commits: backend `ba20027`, web `03a87ad` and `ed615a5`.

**Not proved:** Safari and Firefox, and a real phone (the trial was in Chrome) · two tabs pressed in the same instant: a browser gives no lock on this storage · Safari's own rule, which deletes what a site keeps after seven days of use without a visit: no code of ours prevents it, and only the saved file helps · the new texts were not read by speakers of the other languages.

## 4. For the author, in the morning

1. **The new window** (agreed) and **the line that says the browser kept nothing**, to see with his own eyes: Settings → «تحميل من ملف».
2. **Not built, his word first:** a line in «ملاحظاتي» and «الحفظ» that says these live on this device only and offers the file (§1, letter e of the answer): it changes the look of two pages.
