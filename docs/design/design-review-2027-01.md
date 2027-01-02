# The review of the design, page by page (`RT-23`, 2027-01-01)

Written by the session «design» from [its guide](design-session.md), §3. The review changed nothing in the web; the author chooses by number.
**Repaired, with his yes: 1, 3, 4, 6, 10** ([record](../sessions/2027-01-01-design-first-five.md)) and **5, 9, 12, 13, 14, 16** with the hidden words of «Mountains» ([record](../sessions/2027-01-02-design-first-group.md)), then **7, 8, 11, 15, 17, 19, 20, 25** ([record](../sessions/2027-01-02-design-second-group.md)), with the home's shortcuts he asked for.
**26 is refused** (2027-01-02): About is not to be shortened; what is new may be added to it. Since that day he sees each change before and after, and says yes, before it is pushed. What stands below is the web as it was.
The pictures and the measures are in the private folder `ai-agent-workspace\Tajweed\design-review\`, never in a repository: `مراجعة-التصميم.html` is this list in Arabic with its pictures, `pictures/`
holds them all, `data/` the measures, `tools/` the scripts. A picture named below is under `pictures/`.

**How sure** (guide, §4): **M** measured by a script · **S** seen in the picture · **C** read in the code too · **J** judged, a proposal.

## What was looked at

- 72 addresses with real content, from every route of `app.routes.ts`, and the first launch (not in the sweep: opened in the visitor's way, 11). Arabic, English and Urdu at 390, 768 and 1440 px; German and Russian at 390 and 768: 929 measured pages, 3,288
  pictures. Arabic, English and Urdu each in «الصُّحُف» and «الجبال», day and night.
- The contrast of the text in the 29 directions, day and night, on ten pages. Twelve pages in each of the 22 languages at 390 px. Letters at 200 % (Arabic, 390). 320 px (Arabic, German).
- The keyboard: the first 30 stops of each page (Arabic, 1440), and the sheet of an ayah. Every page while the backend refuses, and while it never answers. Five ways of a visitor.

**Good, and measured:** no page scrolls sideways at any of these widths, 320 px included. Every text measured has its 4.5 : 1, and 7 : 1 in «Mountains». No control without a name, no picture without its `alt`, no page where the
focus cannot be seen. Going back to one's place in a book, and opening the mushaf to go on reading, work without a stop.

**Not covered:** no real screen reader, no real phone, no browser but Chrome. By eye: the 72 pages in Arabic on a phone, 36 of them at 1440, samples of the rest; the others were only measured. The night pictures
change the colours of a page already open, so a painting in them is still the day's.

## 1. What stops someone

| # | Where | What was found | How | Proposal |
| --- | --- | --- | --- | --- |
| 1 | The sheet «خيارات الآية» (`ayah-actions`) | The focus does not enter it: of 50 Tabs, 33 went to the page behind it on a phone, 43 on a computer. After closing, the place in the mushaf is lost. It says `aria-modal` all the same | M · `parts/sheet-390.jpg` | Build it on `tj-sheet` (the browser's `<dialog>`), as the reciters' window; the focus returns to the ayah |
| 2 | Prayer times, Qibla, mosques | Whoever does not share the location can only type a latitude and a longitude. The privacy policy says a city can be chosen: it cannot | S C · `probes/denied.jpg` | The search for a city (`P2-D2`, waiting for a source and its licence) before going online; until then, correct the sentence in the policy |
| 3 | «Mountains», every search | The tint of a found word is the colour of the page (`--t-dotsoft` = `--t-bg`): 1.00, day and night, in the one direction made for weak sight. The ayah being recited: 1.14 and 1.21 | M S · `ar/390/search-results-mountains-0.jpg` | In «Mountains» only: a thick line under the word, a frame around the ayah |

## 2. What hinders

| # | Where | What was found | How | Proposal |
| --- | --- | --- | --- | --- |
| 4 | Hadith card, al-Bukhari | The title of a chapter shows raw HTML (`<a href="https://quran.com/…">`): 295 of the 648 titles read in book 65, 25 of 72 in 97, 1 of 57 in 60. Other books were not counted | M S · `probes/html.jpg` | Draw the title as the body is drawn (`hadith-card.html:23`); not a letter changed |
| 5 | Letters at 200 % | The misbaha goes 138 px outside, the buttons of the mushaf 44, kids 3; words break inside («الف/جر»); 1,356 of 9,306 texts, on 42 pages, do not grow: their size is in px | M S · `big/ar-390-200/` | Sizes in rem, the ring never wider than the screen, no break inside a word |
| 6 | The backend does not answer | 50 of 72 pages say so without «try again»; five have it. A dictionary entry says «لم يُعثر على شيء», which is not true. The mushaf waits without a word | M S · `abort/`, `hang/` | `tj-load-error` on the fifty; the entry's message; «جارٍ التحميل» in the mushaf |
| 7 | Edges of fields and buttons, the chosen button | The edge has less than 3 : 1 in 56 of the 58 looks (at most 1.75); the green of the chosen one 1.07 – 1.30 in all 58 | M · `data/looks.json` | A token of its own for the edge of a control; a frame or ✓ on the chosen one. It changes the look: before and after shown first |
| 8 | Player bar on a phone | 167 px, 230 with the navigation: 27 % of the screen. Three lines are names of sources in English; the reciter's name is cut; «إيقاف مؤقت» beside «إيقاف» | M S · `parts/player-390.jpg` | The sources behind a small button, icons for pause and close: about 100 px |
| 9 | Smaller than 44 px | 590 of 4,565 controls (Arabic, 390): options of a list 28, index / by surah 34, chips of the Lives 38, next page 40, source links 23 – 29, parts of a book 24 | M · `parts/select-390.jpg` | 44 in the shared components; links inside a sentence stay |
| 10 | The form of the place | «الموقع غير متاح» stands there before anyone asked, and says «بالأسفل» of boxes that are above | S C · `flows/ar-390/prayer-2.jpg` | Only after a refusal; the words corrected in the 22 languages |
| 11 | First launch on a phone | «ابدأ» is at 2,644 px on a screen of 844: the 29 directions come first | M S · `flows/ar-390/first-1.jpg` | The button fixed at the bottom; or six directions and «all» |
| 12 | Urdu | Hints cut at the bottom (31 – 34 px in a room of 24), labels touching their box, «اردو» unreadable in the list of languages, «5:06 PM» here and «PM 3:50» there | M S · `probes/urdu-field.jpg`, `one/urdu-chip.jpg` | A line height for Nastaliq in fields and labels, a larger «اردو», one order for the time |
| 13 | Long titles with tashkeel | 33.6 px letters on a line of 45.4: the marks of two lines meet | M S · `probes/title.jpg` | 1.7 for a title with tashkeel only |
| 14 | Other languages | The hint of a search is cut in Books (en, es, de, fr, pt) and Names (de); a word breaks on the home (ru, es, de, it, sw, ha) | M · `data/langs.json` | The hint above the field, as elsewhere; smaller or hyphenated words |
| 15 | Search of the Quran | The whole ayah is tinted when the backend gives no word: 23 of 182 results of five searches | M S · `ar/390/search-results-suhuf-0.jpg` | The cause is the backend's: for «review and production». Here, no tint instead of all of it |
| 16 | Keyboard, screen reader | Nine stops before the content, no «skip to the content» (71 of 72 pages); the mushaf has no `h1`, a hadith has two | M · `data/keyboard-ar-1440.json` | A link on the first Tab; a hidden heading for the page |
| 17 | Long lines at 1440 | A hadith is 1,190 px wide, a book 1,240; «أبواب العلم» 710 | M J · `ar/1440/collection-book-suhuf-0.jpg` | About 760 for reading; lists keep their width |
| 18 | Privacy | Empty boxes for the date and the host, and a task number (`RT-01`), shown to the visitor | S · `ar/390/privacy-suhuf-0.jpg` | The author gives the two facts before going online |
| 19 | Prayer times with a place kept | The form first, the first time at about 490 px | S J · `ar/390/prayer-suhuf-0.jpg` | The times first, «change the place» as a line below |

## 3. The same thing drawn in two ways

| # | What was found | How | Proposal |
| --- | --- | --- | --- |
| 20 | «Chosen» in four ways (green, beige with a frame, dark, thick frame); buttons of 34, 38, 40 and 44 px | M S | Dark for one choice everywhere, 44 px |
| 21 | The number of an ayah in four ways: a circle (surah), ﴿١﴾ (memorisation), bare (subjects), an ornament (adhkar) | S | The circle outside the printed mushaf; the text untouched |
| 22 | A count with its name or alone: «الأحاديث: ٧٢٧٧» in Books, «٧٢٧٧» in Hadith, «١٥» in the ruqyah | S | With its name |
| 23 | Three search fields on the page of hadith | J | One; the results already let one choose |

## 4. Taste

| # | What was found | Proposal |
| --- | --- | --- |
| 24 | The blessed days are not in the order of their dates: «today» stands at the bottom | The nearest first |
| 25 | «تابع القراءة — الفاتحة» for who never read here | «Start reading» until the first page |
| 26 | About repeats the list of Sources; the checksums are shown to all | A short About; checksums behind «technical details» |
| 27 | The tracker's date has no month; a surah's name twice in the Urdu index; «التكرار × ٣» above a list that says «× ٣» | Each said once, and whole |

## The order proposed

First 1, 3, 4, 6 and 10: small, and they change no look (✔ 2027-01-01). Then 5, 9, 12, 13, 14 and 16. Then 7, 8, 11 and 20, which change what is seen: a picture of before and after first. 2 and 18 wait for the author. ✔ 2027-01-02: all are done but 18, which waits for his two facts; 2 was closed by R30 and 26 refused ([the last record](../sessions/2027-01-02-design-third-group.md)).
