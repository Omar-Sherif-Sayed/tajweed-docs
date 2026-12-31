# Task 13 · review (Claude, 2026-12-31): accepted, and closed by the author's choice

**The author looked at both prototypes and chose set B, «نسخ المطابع»**: Amiri for the headings and the books, Noto Naskh Arabic for the
interface, the Quran's font unchanged. Built in `tajweed-frontend` the same day.

- The report is complete and honest: sizes, weights, licences, what was not checked. The table of the letters of Persian, Urdu and
  Pashto was used as it is: those languages keep their fonts.
- Used from it: the reading sizes of Amiri, and that Noto Naskh needs 18 px where a sans needs 16. In the web this is one line,
  `size-adjust: 112%`, so that no page changes its sizes.
- Not used: sets ١, ٢ and ٣, the optional rule under a heading, and the change of the Latin fonts (the author did not ask for it).
- For the next task of this kind: the prototype proved the letters on static pages. The real application showed what it could not: a
  general rule for Arabic words took the ayahs' own font away on one page. A page test now guards it.
