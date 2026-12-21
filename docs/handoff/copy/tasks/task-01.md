# Task 01 — Design 6: bring the prayer times' sun path back to the home

**Asked by the author (2026-12-21):** the sun path of design 3 (the prayer times standing on the path of the sun) was
removed from design 6's home when it was rebuilt on design 5's layout; bring it back on the home of design 6.

**Files allowed:** `tajweed-docs/docs/design/prototypes/tools/build_round6.py` (the only source — never edit
`round-6.html` by hand), its output `round-6.html`, `prototypes/i18n/round6/texts.json` (if a text is needed — all 22
languages), and the documents at the end.

**Background:** read `docs/design/design-6.md` (§7 and the last section) and the session record
`docs/sessions/2026-12-19-design-6.md`. Design 3's sun path is in `round-3.html` / `tools/build_round3.py` (read only).
Design 6's home is `viewHome` in the builder: landing (details | painting), then `.utilities` (the next prayer + three
shortcuts).

**What «done» means:**
1. The sun path with the five prayers (and sunrise, as design 3 has it) on the home, in design 5's light style, in the
   direction's colours, day and night; the next prayer marked; the times still marked «مثال توضيحي» (they are an example).
2. It sits under the painting and never pushes the painting out of the first screen on a 1440 × 900 window; on a 390 px
   phone it fits without horizontal scroll.
3. No cross shape, no four-pointed star (a star is a round dot), no person.
4. `python -I tools/build_round6.py` passes all its checks; the page checked in the browser in the 22 languages at 390,
   820 and 1440 px (no raw key, no `{{…}}` left, no horizontal overflow), day and night, with screenshots of Arabic and
   English.
5. Documents: a short paragraph in `design-6.md`, a section «(ChatGPT)» in the session record, the §0 «Design 6
   review» row of `AGENTS.md` and a §19 row; then `python -I docs/handoff/sync_handoff.py`.
6. `tasks/task-01-report.md` written; tell the author «task-01 done».

No plan file needed unless something above is unclear — then write `task-01-plan.md` with the question.
