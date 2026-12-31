# Task 13: the fonts of the web, outside the Quran — a second prototype

Owner: ChatGPT — the author asked for GPT-6.3 Astra (he chooses the model in ChatGPT)
Plan first: no. Make the prototype and stop: the author chooses. Claude reviews it before he does.
Written by Claude, 2026-12-31

## The author's words

«بالنسبة للخطوط بتاعت الموقع - حاسسها مش أفضل شيء - يعني خط القرأن الكريم ده كويس جداً - بس باقي النصوص والكتب وعامتاً مش أفضل شيء»
and, after Claude's first prototype: «الخطوط مش عارف ممكن يكون في أفضل … يوريلي خطوط تليق بالموقع وبالدين الإسلامي وشكلها يكون كويس ومناسب للتصميم ولو عاوز تزود شيء زوده»

So: letters that suit an Islamic application, look beautiful, are easy to read for an hour, and belong to Design 7. **The Quran's font does not change.**

## Now, and the first round

- Today: headings, names and titles in Amiri; every other text (books, hadiths, buttons, lists) in IBM Plex Sans Arabic, a modern font without the spirit of naskh.
  Where: `tajweed-frontend/src/tailwind.css` (`--font-heading`), `src/styles/_design-page.scss` (`.design-title` and the classes after it), `src/styles.scss` (`--app-font`), `src/app/shared/constants/languages.ts` (the font of each language).
- The first prototype: `C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\fonts-prototype.html`. Open it first. Four sets:
  A Aref Ruqaa · Scheherazade New · Noto Naskh Arabic; B Amiri · Amiri · Noto Naskh Arabic; C Reem Kufi · Noto Naskh Arabic; D El Messiri · Markazi Text.
- What looked weak to Claude: Aref Ruqaa is hard to read in small headings; Reem Kufi is far from the calm of Design 7; El Messiri and Markazi look like a newspaper; B is the nearest to a printed book, but it changes little.
  The page also was not the real application: its colours and shapes were near, not the same.

## What to make

One file that opens from the disk: `C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\fonts-round-2.html`, the fonts inside it. Any helper script and the downloaded fonts go in `ai-agent-workspace\Tajweed\fonts-round-2\`.

1. **Look widely first, then choose few.** Go through the free Arabic fonts (Google Fonts, SIL, the foundries' own GitHub pages): naskh for reading, thuluth, kufi or another classical hand for large titles, a clear one for buttons.
   Keep a table of what you looked at, with the reason each was left out.
2. **Show four sets at most**, beside today's fonts and set B. Each set names three roles: large titles · reading (books, hadiths, tafsir) · interface (buttons, lists, numbers). One font may hold two roles.
   The sets must differ really, not by a shade. **Say which one you recommend and why.**
3. **On the real pages of Design 7**, with its real colours by day and by night (take the tokens from `src/styles/_directions.scss`; show the application's default direction and two others): the home, a page of a book, a hadith card, a station of
   «أبواب العلم», the list of the scholars, the settings with its buttons and fields.
4. **What proves a font:** a hadith with its full tashkeel (with a shadda and a haraka together, tanwin, the small alef), a page of a book without tashkeel, ﷺ and رضي الله عنه, « » and ﴿ ﴾, the digits ١٢٣, a very long title, small text of 13 px, a name list.
   A mark that touches its letter or another mark, a missing letter or a square: the font is out.
5. **A size and a line height for each role**, set for each font: fonts of the same number of pixels are not the same size to the eye. Compare them at the same apparent height.
6. A control that changes the set on the same page and keeps the place, and one view where the same paragraph stands in all sets, one under another. 1440, 390 and 320 px; nothing wider than the screen.
7. **If you want to add something, add it** (the author's word): a title drawn with more care, a better rhythm of lines, a frame or a divider that suits the letters. Put it behind its own switch, so that he judges the fonts without it.

## The other languages

- Persian, Urdu and Pashto are written in Arabic letters. Say for each chosen font whether it has all of their letters (گ چ پ ژ ک ی · ٹ ڈ ڑ ں ے ہ · ټ ډ ړ ږ ښ ڼ ې ۍ), shown by drawing them. If not, that language keeps its font of today.
- Propose the Latin and Cyrillic font that suits each set (the headings are in Amiri today, whose Latin letters are few), and show one page in English and one in Russian. Hindi, Bengali, Chinese, Japanese and Korean keep theirs.

## Rules that matter here

- **Free fonts only:** SIL OFL 1.1 or as free. Read the licence at the font's own source, write its link. Not to be used: the fonts of the King Fahd Complex (their permission is awaited) and any font without a clear licence.
  The author allows the download of such fonts for this task; list what was downloaded, from where, and its size. Nothing is installed on the machine.
- **Weight:** give each set's woff2 size, only the Arabic part and only the weights used. Aim at not more than 250 KB for a set; say it when a set is heavier.
- **The texts are never typed or invented.** Take them by a script from the application on this machine (`http://localhost:8080/v1/…`, read only) or copy those already in the first prototype. An ayah: from the application, in Amiri Quran. No line of ours beside a religious text.
- §8.10 of `AGENTS.md`, binding for anything you add: no cross or plus shape, no four-pointed star, no person, nothing of the unseen.
- What a shape or a font «means» is «a design choice, not an interpretation».
- **Do not touch any of the repositories.** Claude is working in them at the same time. Nothing of this task is committed: the prototype is private. You write only: the prototype, its folder, `task-13-report.md`, your row in `BOARD.md` and your memory.
- Do not stop or restart the backend (8080) or the web (4201).

## Done means

- The file opens from the disk without the network; you looked at it at 1440, 390 and 320 px, day and night, and enlarged the tashkeel of each set.
- `task-13-report.md`: the sets in a table (roles, sizes, line heights, weight, licence with its link), your recommendation, the fonts left out and why, the letters of Persian, Urdu and Pashto, what would change in the web and where, what was not checked.
- Tell the author one line in Egyptian Arabic: that task 13 is ready, and the full path of the prototype.

## Question for the author, in the report

Which set? He may also take the titles of one and the reading of another: say which mixes go well.
