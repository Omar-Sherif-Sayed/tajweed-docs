# Task 11, part B: design ج on the web, for pages 1 and 2 of the mushaf

Owner: ChatGPT — GPT-6 Astra, the author's choice (2026-12-28)
Plan first: no — everything is decided below. Do the whole task to the end, with every correction; stop only for a question that belongs to the author.
Written by Claude, 2026-12-28

## The author's words

«ألوان التطبيق — خلي ChatGPT … اكتبله التاسك كاملة بالملاحظات، خليه يعمل كل شيء في الـ task دي، ولما يخلص هقولك تراجع وراه»

## Goal

Opening `/ar/quran/page/1` or `/2` on the web shows the two pages as in **design ج** of `tajweed-docs/docs/design/prototypes/opening-pages.html`, in the colours of the direction the visitor chose, day and night, on a computer and on a phone, with the
seven corrections below. Everything that works on these pages today still works. Pages 3 – 604 are the same to the pixel.

## Decided (do not reopen)

- **Design ج.** د is not built.
- **The application's colours**, from the direction (`--t-…`). «ألوان المصحف» (blue and gold) is not built: no entry, no setting, no code of it in the application.
- The lines, their breaks, the QCF fonts, the wording «آياتها ٧» and the sizes of your plan: `6.4cqw` on a wide leaf, `7cqw` up to 640 px, `4.45cqw` and `4.8cqw` for Amiri Quran, the spacing of the words (−0.11em and 0.145em).

## Read first

`WORKING-RULES.md` · `tajweed-docs/AGENTS.md` §0, §1, §6, §8.10 · the «mushaf» parts of `tajweed-frontend/AGENTS.md` · `task-11.md` (its rules still hold; the size limits are those of `task-11-review.md`) · the end of `task-11-review.md` · your own part B in `task-11-plan.md`, which I agree with.

## The seven corrections (all of them)

| # | What is wrong in the prototype | What is expected |
| --- | --- | --- |
| 1 | «الجزء الأول» touches the top edge of the page, on a phone too | The same room above it as the page's number has below; no mark of a letter cut |
| 2 | A hair-thin seam where each corner piece meets the border | None at 100, 125, 150 and 200 % zoom nor at a device ratio of 1, 2 and 3: one ground drawn under both, or a small overlap |
| 3 | A joint in the double line around the red cartouche, at the middle of its upper and lower side; both panels | One closed path, no joint |
| 4 | The wave bands stop at the corners of the frame | They turn the corner, or end in a small drop, alike at all four corners |
| 5 | The surah's order («١», «٢») is thin and small beside the name | The family of «آياتها» (Amiri, bold), a little larger, centred on the name's height |
| 6 | At night a marker's tint is nearly lost on a dark page | The application's own marker colours, all of them, each clearly seen on pages 1 and 2 at night. If one is too weak, strengthen it on these two pages only, and say so |
| 7 | At night the cartouche may be paler than its border, so the name loses its weight (seen in blue and gold) | In all 29 directions at night the two cartouches are the strongest surface of the page, their text at least 4.5 : 1 |

Make 1 – 5 in the prototype's generator too, so that the approved picture and the application stay the same.

## What to build (`tajweed-frontend`)

1. **`src/app/component/quran/opening-page.ts | .html | .scss`:** one standalone OnPush component that draws the frame, the two panels, the juz and the page's number, and takes the lines by projection. Inputs: the page, the juz label, the surah's name / order /
   ayah count, whether the names font is ready.
2. **`mushaf.html`, `mushaf.ts`:** a branch for pages 1 and 2 only. The templates `line` and `band` stay in the parent and every page from 3 on keeps its present path. Remove from `mushaf.scss` only the rules of the old opening pages, once nothing uses them.
3. **The SVG:** the drawing once per spread with `<use>`; ids that cannot meet another SVG of the page (on a phone both leaves are in the document and one is hidden: a `<use>` must not depend on a definition inside the hidden one); `aria-hidden`, no pointer events. Colours from the tokens, no fixed hex value.
4. **No new text** if possible. If one is needed: the 22 languages through `tools/extra-texts.json` and `node tools/sync-design.mjs`, never by hand in `src/i18n`.
5. TSDoc on every class, input and method; a short comment in the SCSS saying what each layer is.

## What must still work on these two pages (check each one, and say so)

Pressing an ayah or Enter on it opens its actions · the whole ayah tinted under the pointer, on all its lines · the recited ayah followed while playing, and still tinted after the end · «go to the ayah» from another page brings it in sight · an ayah opened from the search stays tinted ·
the markers' colours and the colour of the ayah's number · the arrow keys and the buttons; two pages at a time on a computer, one on a phone · the page drawn by the server without a jump when the browser takes over · Amiri Quran until the page's font has loaded, then the glyphs, without a line leaving the frame ·
`fitLines()` when the window changes its width · the juz list beside the pages keeps its height · the source line under the pages · keyboard focus visible on an ayah · forced colours and printing do not hide the words.

## Not to be touched

Pages 3 – 604, the reader by surah, the backend and the database, the Quran's text and fonts, `package.json` (it carries the author's `--port 4201`: never stage it), designs 4 and 5 and the files of `tajweed-docs` that hold his uncommitted changes (stage your own lines only: `README.md`,
`docs/README.md`, `docs/design/README.md`, `docs/design/design-system.md`, `docs/history/change-log.md`, `docs/history/work-log.md`, `docs/plan/task-status.md`). `public/qf-fonts` never into GitHub; his photos of the mushaf never into a repository. No download. Stop no program you did not start: the web on 4201 and the backend on 8080 run already.

## Done means

- **Before you begin:** pictures of pages 3, 50 and 604 at 1440 and 390 px, day and night, same browser, fonts loaded. **After:** the same pictures, compared pixel by pixel: no difference.
- `npx tsc -p tsconfig.app.json --noEmit`, `npx ng lint`, `npx ng test --watch=false` (157 today), `npx ng build`, `npx playwright test --fully-parallel --workers=3` (49 today): all pass, with the numbers after your additions. New browser tests in `e2e/main-paths.e2e.ts`: the two pages with their
  panels and the right order and count, an ayah of page 1 pressed and its actions opened, the turn from page 1 to page 3 and back, one leaf at 390 px with nothing wider than the screen.
- A script compares the words shown on both pages with Tanzil's text (all 12 ayahs), in the running application, not only in the prototype.
- Seen by you at 1440, 1024, 800, 390 and 320 px, in Arabic and in one left-to-right language, day and night, in at least six directions with «الجبال» among them; contrast and correction 7 measured over all 29 directions, day and night. The corners, joins and repeats enlarged once more: no cross, no plus, no four-pointed star (§8.10).
- The size the two pages add to the bundle and the time of a cold turn to page 1, measured on the production build.
- **Documents:** `tajweed-frontend/AGENTS.md` (the lines on the opening pages «in an oval cartouche» are old now) and `README.md` if needed; in `tajweed-docs`: the feature notes where they describe pages 1 – 2, one line in the change log, a session record marked «(ChatGPT)», §0 of `AGENTS.md` in one or two lines, then `sync_memory.py` and `sync_handoff.py`.
- **Commit and push** `tajweed-frontend` and `tajweed-docs` as `WORKING-RULES.md` says (Omar Sherif, no co-author line, no name of his other project).
- **`task-11b-report.md`:** every file changed and why; the seven corrections one by one, how each was solved and checked; the list «must still work» one by one; the numbers; what was not checked; «Found, not done».
- `BOARD.md`: the row of task 11 → 🔎. Then one line to the author: «task-11B done». Claude reviews when he says so.

## Questions

None open. If one appears that changes what a visitor sees, write it in the report with your recommendation, take the choice nearest to the prototype and go on; stop only if you cannot continue without him.
