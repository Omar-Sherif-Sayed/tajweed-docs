# 2027-01-01 — The review of the design, and its first five repairs (Claude, «design»)

The first work of the session «design» (`RT-23`): [the review of every page](../design/design-review-2027-01.md), 27 findings. The author said «تمام أبدأ» to 1, 3, 4, 6 and 10, and
of a check of accessibility in the tests: «لو شايفة كويس ضيفة، ولو لقيته مش كويس تقدر تشيلة». No table, no change in the backend, not a letter of a source.

## What changed for the visitor

| # | Before | Now |
| --- | --- | --- |
| 1 | The sheet of an ayah let the keyboard go to the page behind it (33 of 50 Tabs on a phone) and lost the reader's place | It is the browser's own window, as the reciters': the focus enters it, stays, and goes back to the same ayah. On a computer it stands in the middle |
| 3 | In «Mountains» the word found by a search was not marked at all | A thick line under it, in every search. The recited ayah has a frame in the surah view, a line under it on the printed pages |
| 4 | The title of a chapter of sunnah.com showed the code of a link (295 of the 648 titles read in al-Bukhari's book of tafsir) | The title, and the ayah in it is the link. The characters are those received |
| 6 | Fifty pages said «تعذّر الوصول إلى الخادم الآن.» and no more; a dictionary entry said «nothing was found»; the mushaf waited without a word | «حاول مرة أخرى» on each of them. «لم يُعثر على شيء» only when the backend answers that there is no such thing, without a button. «جارٍ التحميل…» in an empty page of the mushaf, after half a second |
| 10 | «The location is not available» stood there before anyone asked, and said «below» of boxes that are above | Only after a refusal; «or enter it yourself» in the 22 languages |

## The check of accessibility

`@axe-core/playwright` 4.14.1 (MPL-2.0, for the tests only, nothing of it reaches a visitor) looks at 58 pages and the sheet of an ayah, open and with its list open. **Kept**: on its first run over 72 pages
it raised no false alarm, and found four real mistakes that the eye cannot see, repaired here: the name of a surah in the mushaf's band (two places) and the bar of the khatma had no name a screen reader can use, and a list
said its label without what is chosen («القارئ», now «القارئ: محمد صديق المنشاوي · مرتّل»). On GitHub the pages that need no text of the author's database are looked at with every push.

## Seen on the way

- A frame around the recited ayah, as the review proposed, crossed the letters of the next line on a printed page: a line under the words took its place there.
- A new working copy lacks the King Fahd fonts (they are never committed): copy `public/qf-fonts` from the main one before looking at the mushaf.
- Not touched, for the author's word: in «Mountains» the hidden words of the memorisation have the same fault as the found ones (their cover is the colour of the page).

## How it was proved

- **Lint, and the web's 239 unit tests**, three of them new: the title with a link, the message of the location, what cannot be asked for again.
- **132 tests in Chrome on the built site** (62 of them new: three paths and the 59 of axe): 131 passed. The one that failed counted 37 subjects where the session «features» had just put 40 in the database; with its own change
  it passes. They found a fault in this work before it was published: when the font of a printed page came after the sheet was opened, its words were drawn anew and the focus had no ayah to go back to. The mushaf now gives it back itself.
- **Seen**, in `design-review\pictures\after-1\`: the sheet at 390 and 1440, its list open, the title, «try again», the two messages of the mushaf, «Mountains» by day and night, the form before and after a refusal.
- **Once not explained**: an earlier run of the tests had «503» for the page 604 several times, on the development server. Both copies, the old and the new, answer 503 while the backend refuses or is pressed; a new start gave 200 every time.

## The day after (2027-01-02)

The author saw the five and agreed («موافق عليهم»), with one wish: a smaller closing mark.

- **The ✕ of every window** is 14 px instead of 24, in a button of 44, as large as a finger needs. The focus starts at the title, so no ring and no tooltip stand around the ✕ when a window opens from the keyboard.
- **Two places finding 6 had missed**: the search of the dictionary still said «لم يُعثر على شيء» when the server did not answer, and the mosques said their own sentence without a button. Both have «حاول مرة أخرى» now; the mosques
  keep their sentence.
- Proved by lint, the 239 unit tests, six paths in Chrome and axe on the sheet; seen at 390 px by touch and by keyboard, with the windows of the reciters and of the languages.
