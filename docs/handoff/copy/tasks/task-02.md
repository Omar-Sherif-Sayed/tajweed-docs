# Task 02 — Design 6: the paintings of every direction

**Asked by the author:** the paintings fill most of design 6's home (design 5's layout); the two pilot paintings
(`jannatan`, `sinwan`) are approved in style («simple like design 5»). Now every direction gets its painting.

**Read first:** `docs/design/design-6-paintings.md` (all of it — §1 «Simplicity» is binding, §2 the never-list),
`docs/design/elements/design-6/paintings/LOG.md`, `docs/design/design-3-meanings.md` (the reason and the ayahs of each
direction), `docs/design/design-5-meanings.md` (design 5's scenes), AGENTS.md §6 and §8.10.

**Step A — the briefs (plan first):** write the brief of every direction of design 6 that has no painting yet (design
3's 27, in the order of the tokens; Mountains last) in §4 of `design-6-paintings.md`, the same form as §4.1 and §4.2.
Also propose, in `task-02-plan.md`, design 5's four directions we do not have (معالم 16:15–16 and 6:97, منازل 10:5,
النحل 16:68–69, الينابيع 39:21) with their tokens and why — **the author decides whether they come in**.
- Each brief follows the ayah, its tafsirs (al-Sa'di, Ibn Kathir — quoted with book and place, never in our own words)
  and the authentic hadith that describes it; where a source does not give a detail, it is not drawn.
- Paradise directions (kawthar, mamdud, anhar, ghuraf, qutuf, khiyam, jannatan): no sun, moon or stars (76:13), no
  domes or lights the sources do not give, nothing of the unseen.
- Every ayah inserted by a script from the Tanzil file (`docs/design/prototypes/assets/tanzil/`), never typed.
Stop after step A: «task-02 plan ready». Claude (or the author while Claude is away) reviews the briefs.

**Step B — the paintings, in batches of four to six:** `elements/design-6/paintings/source/<id>.png`, 1536 × 1024,
day above, night below; one LOG.md row per painting with its exact prompt. Also the two small changes noted in LOG.md
for `jannatan` (the spring water rises and falls) and `sinwan` (the salt land a little whiter).

**Step C — after each batch:** add the direction's points in `PAINTINGS` of `tools/build_round6.py` (360 × 120
coordinates, the same role set as the direction — the builder checks it), rebuild, check each painting in the browser
day and night with F19 («لماذا هذا التصميم؟») pointing at the right places; write `task-02-report.md` for the batch.

**Done:** every direction painted and pointed, the builder's checks pass, the documents updated as in task 01, the
sync script run.
