# 2027-01-02, night · The mushaf's pages after the first two, and the number of the ayah (Claude, «design», with ChatGPT's drawings)

On the site: web `f3462da`, approved by the author from «قبل وبعد 9» («موافق علي قبل وبعد 9»). ChatGPT drew ([task 15](../handoff/copy/tasks/task-15.md), its [report](../handoff/copy/tasks/task-15-report.md)
and [review](../handoff/copy/tasks/task-15-review.md)); Claude built it.

## What he chose
- **The border «أ»**, that of pages 1 and 2, narrower; **the juz, the surah and the page's number stand exactly on its line, as in «ب»**; the label of the hizb as in «أ».
- **The number ١**, the nearest to his printed mushaf: a double line at each side, curved caps above and below. He asked that the digits stand in the middle, across and down.

## What was built
- `page-art`: the border and the band of a surah, drawn once for the two pages and repeated, in the colours of each direction. Each tab takes the place of whole lobes: three on a computer, four on a phone, two for the page's number; none is cut.
- `tj-ayah-number`, the one shape of the whole site, now in the printed pages too. In a page font the font's own rosette keeps its place in the line, unseen. The sides are curved after his mushaf, a change to ChatGPT's drawing.
- **The middle was measured, not judged by eye:** the ink of the digits against the shape, in pixels, over 37 numbers in seven pages: at most 2.6 % of the shape away, less than a pixel.
- The last line of a surah stands in the middle when it is short, as in the picture he chose; before, its few words were drawn apart to the page's width.

## Checked
270 unit tests, 164 page tests (one new), lint, build; accessibility on ten cases, clean; 1440, 1024, 390 and 320 px, day and night, three directions; without the page fonts; print and the system's high contrast.
The letters over 31 pages: larger than before on a computer on all of them (28.9 – 30.9 px, before 28.3); on a phone larger on 30 (19.5 – 20.0, before 19.3) and a third of a pixel smaller on page 585.
The words of the Quran did not change. **Not checked:** real phones, Safari and Firefox, a printed sheet.

## To ask him
Page 545 is headed «سورة المجادلة», the surah of its first ayah; his printed mushaf heads it «سورة الحشر», which begins on it. Told on 2027-01-02, not decided.
