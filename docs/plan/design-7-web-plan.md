# Design 7 on the web — the plan

Written by Claude on 2026-12-24 and **approved by the author the same day**, with «all sections» in groups. The design:
[`round-7.html`](../design/prototypes/round-7.html), approved by him the same day. The web runs design 3 until this is done.

## 1. What the visitor will see

| | Now (design 3) | After (design 7) |
| --- | --- | --- |
| Top of every page | A row of 13 links that scrolls sideways | Four links — home, Quran, recitation, all sections — with the Hijri date, the time, search, day / night and settings; on a phone the four links are a bar at the bottom |
| Home | The logo, a «continue» card, then boxes | The painting of the chosen direction beside «continue reading», the prayer times on the path of the sun, then the sections as icons side by side without boxes, the Lives last |
| Colour directions | 28, with vector landscapes | 29 (Ṣinwān is new), each with its watercolour for day and night |
| «Why this design?» (F19) | «Not ready yet» | A page for every direction: the painting with its points, the ayah, the hadith's number, the reason |
| The other pages | Boxes with borders | The same content and behaviour in the calmer look: thin lines and space instead of boxes |

Nothing changes in the Quran text, the printed pages, the player, the search or any content; nothing in the backend or
the database.

## 2. The author's decisions (2026-12-24)

1. **Adhkar, Qibla and Misbaha beside the next prayer are removed.** The same three stand in the sections directly
   below. In their place, the time left until the next prayer. The icons start with daily use: Quran, recitation, prayer
   times, adhkar, Qibla, misbaha.
2. **«Why this design?» is shown on the web now**, inside the rules of §8.10: the ayah from our own text, the hadith by its
   number, and «a design choice, not an interpretation» on every card.
3. **«All sections» is in groups; the home is not** (it keeps its icons side by side): the nine groups of the web's `sections.ts`, in the look of
   Design 7. Daily use first: Quran, listening, prayer, dhikr, memorising, knowledge, guides, the app, the Lives. In a group
   what is ready comes first. *(2026-12-29, the author: ten groups in a new order, and the home shows only what is ready — [session](../sessions/2026-12-29-topics.md).)* The page has no large title, because the header already names it.

## 3. The steps

Three tasks, one after the other. After each one the site works, the checks have passed, it is committed, and the author
looks at it on his own machine before the next starts.

**Task 08 — the base and the home**

1. The builder of design 7 writes its data (directions, points, notes, the new icons) to one file;
   `tools/sync-design.mjs` reads it, so the web and the prototype never disagree. The 174 pictures are copied to
   `public/paintings/` (4.4 MB in all; a visitor loads one — 2 to 35 KB on a phone, at most about 120 KB on a large screen).
2. One component for the painting (the right size for the screen, day or night, drawn by the server too, so it does not jump).
3. The new header, the bottom bar on phones, and the player bar above it.
4. The home. The prayer times come from the page that calculates them today; a visitor who has not chosen a place sees
   «choose your place», never an example time.
5. The end-to-end test of the home rewritten for the new page.

**Task 09 — the colours and «Why this design?»**

1. The first launch and Settings show the 29 paintings. A visitor's saved direction is kept.
2. The page `/<lang>/why/<direction>`; the ayahs come from the backend, never from the design file.
3. The vector landscapes are removed once nothing uses them.
4. Settings takes the whole look of Design 7 here, not in task 10, and keeps what the design lacks: the tashkeel switch, the
   links and the settings file (the author, 2026-12-24).

**Task 10 — every other page in the new look**

In three groups, each its own commit: the Quran, search, recitation, radio, memorisation, khatma and notes · prayer, Qibla,
calendar, blessed days, tracker and mosques · adhkar, misbaha, hadith, virtues, kids, Zakat, sources, about, privacy.

## 4. Who does what

ChatGPT writes the code from Claude's briefs (`task-08.md` …); Claude reviews every change and runs the checks; the
author looks and decides. One writer at a time.

## 5. Done means

- Lint without errors, the unit and end-to-end tests pass, the build stays inside its size budget (1 MB for the first load).
- The 22 languages at 375, 768 and 1440 pixels, day and night: no overflow, no clipped text, no console error.
- «Mountains» keeps its 7 : 1 contrast; every control works with the keyboard; no cross shape, no person.
- The printed pages still have the same 15 lines, word for word.
- The author's `--port` in `package.json` stays local.

## 6. Risks

- **The look of about 25 pages that the prototype does not draw.** They follow the shared pieces of tasks 08 and 09; the
  author sees one group before the next.
- **The language button leaves the header.** It moves to Settings and stays on the first launch; the language is in the
  address, so a shared link always opens in its language.
