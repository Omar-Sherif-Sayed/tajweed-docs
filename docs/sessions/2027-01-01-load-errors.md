# 2027-01-01 — Five pages say when an answer did not come (Claude, «review and production»)

The author chose this one of three repairs that had been left for after the publication: «الصفحات الخمسة بس». It is B3 of
[the review](../plan/review-2026-12-31.md) (`RT-22`). No table, no text of a source and no new interface text.

## What changed

The home, memorisation, the blessed days, the kids' page and the notes left a part of themselves empty, without a word, when the
server could not be reached. They now say «تعذّر الوصول إلى الخادم الآن.», as the other pages do, with a button «حاول مرة أخرى».
Both texts were already there in the 22 languages.

| Page | What is missing when the answer does not come |
| --- | --- |
| The home | The surah's name and the juz of «continue reading» |
| Memorisation | The surahs, the ayahs, the reciters |
| The blessed days | The links to the hadiths; the dates are calculated in the browser and stay |
| Kids | The short surahs and the reciters; the letters stay |
| Notes | The surahs' names; nothing is said over an empty list |

The button asks only for what failed. While it asks, the message says «جارٍ التحميل…»; it goes when the answer comes. The message is one
component of the web, `tj-load-error`. The other pages have the message without the button, as before.

## How it was proved

- **The backend cut off, in Chrome**: the built site, the five pages, on a phone and a computer in Arabic and on a phone in English:
  the message appears, nothing goes out of the page's width, the backend is brought back, the button is pressed, the message goes and
  what was missing is there. No error of the browser.
- **The tests**: lint, the web's 227 (six are new), and the 70 in Chrome on the built site: 69 at the first time. The opening of the mushaf, which this
  change does not touch, waited 90 seconds once for the page to start, while other tests ran on the computer; it passed the 17 times it
  was repeated. Why it waited is not known.
