# Reading and finding one’s way through Tajweed (ChatGPT)

[Review and scope](product-review-2027-01-02.md) · [Design guide](../design/design-session.md) · [RT-23 evidence](../design/design-review-2027-01.md) · [Approved design](../design/prototypes/round-7.html)

## What to keep from the seven rounds

| Round | Judgement | Carry forward |
| --- | --- | --- |
| 1 | Familiar, but hard to distinguish from similar apps | Immediate access to reading |
| 2 | Warm and distinctive, with more ornament than a reading page needs | Warm paper tones |
| 3 | The beginnings of a coherent visual identity | The named directions and the reason for each choice |
| 4 | Strong landscape, competing with the reading action | The quality of the painting, with less detail |
| 5 | The quietest visual study | Negative space and soft watercolour edges |
| 6 | Better organisation, some scenes felt diagrammatic | The relationship of reading, prayer and navigation |
| 7 | Best overall balance for this product | Improve this design in place |

Use artwork on the home page, appearance picker and «لماذا هذا التصميم؟». Consider a restrained opening for a large section only when it helps navigation. Keep dense text, books and hadith free of competing illustrations. Keep the distinction between an artistic choice and interpretation explicit. The [drawing rules](../product/feature-notes.md) apply to every new treatment, including small icons.

All 29 [manifest](../design/design-7.json) directions were viewed in both lights. Keep الصُّحُف as the default. طابة, حراء, الفجر, الفُلك, الغيث, الكوثر and صنوان are especially strong for their silhouettes, quiet skies or palette. If a painting pass is requested, compare the saturation of `anhar`, density of `jannatan` and texture of `ghuraf` and `khiyam` against طابة. Keep the high contrast of `mountains` and test search, playing and hidden words there. These are aesthetic judgements. No artwork change is approved here.

## RT-23 decisions and remaining proposals

At this snapshot the author had seen and accepted the [first five repairs](../sessions/2027-01-01-design-first-five.md) and the [next six](../sessions/2027-01-02-design-first-group.md). The original audit recorded 929 measurements and 3,288 pictures. Its night sweep sometimes retained the day painting. Check both assets separately. Chrome measurements do not substitute for real keyboard, mobile and screen reader use.

| Finding | Recommendation for the next review |
| --- | --- |
| 1, 3, 4, 6, 10 | Keep the repaired ayah sheet focus, visible highlights, formatted hadith headings, retry states and accurate location prompt. Check slow page fonts as well. |
| 5, 9, 12, 13, 14, 16 | Retain the second group’s improvements to enlarged text, touch targets, Urdu, marks on long titles, long translations and keyboard navigation. Check the merge before opening another task. |
| 2, 18 | First address the city alternative, coarse location disclosure and unfinished public policy. See [engineering review](engineering-review-2027-01-02.md). |
| 11, 25 | Make the first action visible. Say «ابدأ القراءة» until a real position exists. |
| 8 | Reduce the player footprint. Keep accessible attribution and the actions used most often. |
| 17 | Trial a centred reading column around 760 px. Keep the full width for lists. Compare against the old 1,190 px hadith and 1,240 px book lines and the 710 px station. |
| 7, 20 | Use a consistent selected state, with a visible boundary or shape as well as colour. Keep decorative dividers soft. |
| 15, 23 | Highlight only verified matching words. When positions are unknown leave the words unmarked. Try one hadith search with scopes. |
| 19, 24 | With a saved place show times before the form. Order special days by the next occurrence, including the year boundary. |
| 21, 22, 27 | Unify verse numbers outside printed pages without editing source glyphs. Label counts, show the month in the tracker and remove repeated surah names and repeat labels. |
| 26 | The author declined shortening About. Keep all its information. Test internal anchors if navigation becomes difficult. |

The project’s 44 px touch target remains a useful goal. Check [target size and its exceptions](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) separately from [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Aim for at least 3 to 1 where a visual cue is necessary to identify a control or state. Retain the project’s stronger text contrast in Mountains.

## From first visit to daily use

1. **First launch.** Language, day or night, four sample directions and a link to all 29. Make «ابدأ» accessible in the first viewport and allow immediate use of defaults. The previous audit found the button at 2,644 px on an 844 px screen. The full gallery can remain in Settings.
2. **Home.** Retain the date, time, search and vertically balanced painting with reading and listening. Then prayer times, optionally four or six locally chosen shortcuts, then the full directory without a redundant centred title, followed by Lives as its own group. Keep sources, privacy, About and the guide easy to find. Avoid a second row of duplicate shortcuts when the visitor has selected none.
3. **Returning visitor.** Offer the real reading position first. Surface today’s portion or a due review only when the visitor has started one. Let the visitor reorder shortcuts locally. Do not introduce more notifications.
4. **Settings.** Split language, appearance, typography, prayer and local data into navigable groups. In a local 390 px sample Settings reached about 7,210 px. Provide a reading preview and a visible explanation of what an export contains.
5. **Directory and unavailable sections.** Keep the complete directory and search. Distinguish available, planned and platform-specific entries. At a waiting page offer relevant working routes. On a missing page offer search, home and a safe return to the previous section.

## Page-by-page notes

| Pages | Proposed improvement | What to check |
| --- | --- | --- |
| Printed mushaf, opening spread and surah reader | Optional distraction-free reading, one tap to reveal tools, single or double page on large screens. Keep separate places for printed and flowing text if users switch frequently. | Original page lines, ornaments, ayah focus and font fallback survive mode changes. Keep required credit accessible. |
| Quran index and ayah sheet | Quick access by surah, juz, hizb, quarter and page. Allow pinning frequently used actions. | Reach a known verse within two actions from search. A direct link returns to the right verse. |
| Audio and radio | Compact bar with name, surah, progress and pause. Expand for speed, range, repeat, gap for reciting back, sleep timer, reader, riwayah, source and jump to the current verse. | The old bar and navigation took about 230 of 844 px. Trial about 100 px for the bar. Test long names, buffering, reconnect and radio. Keep credits as the source requires. |
| Books, contents, chapters and maps | Resume, saved titles, subject, author, century and volumes. Search a single title or an author’s works. Offer multiple bookmarks. | A sample library reached 8,729 px on a phone. Restore place after opening a map, footnote or search result. |
| Hadith, collections, a volume and a single report | One search across all, collections, encyclopedia, commentaries, book and narrator where indexed. Keep parallel commentaries separate with citations. | A missing grading remains missing. No generated synthesis. A failed source must be distinguishable from zero matches. |
| Topics, subject and station | Beginner and extended paths with progress, saved stations, related subjects and a return link from an ayah. Retain each source’s own words. | Use the 62 subjects in the reviewed snapshot to test discovery and navigation. No invented thematic or doctrinal connections. |
| Lives, prophets, seerah, events, caliphs, Companions and scholars | Keep the timelines. Add a jump index, books by scholar, teachers and students, places and centuries with evidence. Distinguish approximate dates. | The sampled seerah reached 9,507 px on a phone. Test back navigation from deep events and alternatives to charts. |
| Global search and dictionary | Group by kind with counts, source and direct links. Connect a root to the entry, verses and books. | Test diacritics, spelling variants, partial failure and a return to the same results. |
| Adhkar, duas, ruqyah, virtues and Names | Optional single-item recitation, continuous listening, saving, occasion and source filters. Connect names to their supported occurrences and explanations. | Keep the original order and counts where the source specifies them. Do not alter a supplication or merge accounts. |
| Hifz, khatma and notes | Use existing review dates and hidden words. Add self-marked difficult passages, opt-in redistribution of missed portions, note folders, search and separate export. | No lost progress on restore or a new schedule. Do not silently reschedule. |
| Children and teaching | Offer shortest-first as an option alongside mushaf order. Add levels and repetition. Share the teacher recordings with adults. | Preserve the existing order as a choice. No unverified letter audio or depictions of people. |
| Prayer, Qibla and nearby mosques | Saved times first, local city picker, compass precision and calibration help, data freshness and manual fallback. | Denied permission, unavailable sensors, another time zone and no nearby result. |
| Hijri calendar, special days and tracker | Today and next event first, full dates, easier month navigation. | Month rollover, local adjustment, RTL and numeral conventions. |
| Misbaha and zakat | Optional counting-only display. On the calculator, make the basis, inputs, source and date of any supplied price discoverable. | Enlarged type, accidental reset, invalid input and stale price. Refer calculation rules to the named authority. |
| Appearance and design explanation | Preserve the 29 pairs, palette points, exact cited source and design disclaimer. | Verify night assets on a fresh load, focus on points and comparable contrast. |
| About, sources, privacy, guide and how it works | Keep About complete. Filter sources by language, rights and section. Offer expandable technical details and contextual help. | A visitor can find the source and report a mistake without understanding a checksum. |

## Type and acceptance

Keep [«نسخ المطابع»](../sessions/2026-12-31-letters.md). Amiri for Arabic headings, names and body text, Noto Naskh Arabic at the adopted 112% for the interface, Amiri Quran for ayahs and the page-specific faces in the printed mushaf. Preserve Vazirmatn, Noto Nastaliq Urdu and other language-specific stacks. Arabic reading currently uses 1.28 rem with 2.05 line height. Trial adjustable leading and separate interface, book and Quran sizes. Keep the 700–800 px reading width flexible. Test Scheherazade New or Lateef only as optional reading choices if requested, downloaded on demand.

For each visible proposal show the author the same route, content, direction, scale and device before and after. Check 320, 390, 768 and 1440 px, Arabic, English, Urdu, German and Russian, day, night, Mountains, 200% text, touch and keyboard. Exercise long titles with tashkeel, failed requests, no results and a real return to the previous position. Preserve all 22 translations. Ask the author to choose before pushing a visual change.
