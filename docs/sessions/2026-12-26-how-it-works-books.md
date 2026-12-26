# 2026-12-26 — how the application works, pictures in the guide, the PDFs of the duas

The author's answers: he listens to the recordings that look wrong before any decision; small pictures in the guide and a page of the system's drawings and numbers («اقتراحك تمام»); download the
Sheikh's five PDFs («نزلهم»).

## Done

- **The waves** of all 28,486 surahs are finished and the database is backed up ([plan, §7](../plan/seek-bar-plan.md)).
- **The recordings at mp3quran that look wrong:** [the list with a link to each](../data-sources/recordings-to-check-2026-12-26.md), 39 to listen to. Nothing was changed in the applications.
- **The web, `/how`** «كيف يعمل التطبيق», opened from the guide and from «عن التطبيق», in the 22 languages: the way from the source to the screen, what stays on the device, how a recitation and the prayer
  times work, and the content in numbers with two bar charts. The numbers are counted from the backend when the page opens.
- **The user guide:** 16 sections have a small drawing, without words, of what is pressed and what appears.
- **The PDFs:** read, not taken from yet ([plan, §8](../plan/duas-ruqyah-plan.md)): the duas have real text and no rights page; the ruqyah is pictures of pages, with the Sheikh's permission printed.

## Checks

| Check | Result |
| --- | --- |
| Web | 137 unit tests, the two end-to-end tests of the guide and the new page, lint of the touched files, the build |
| Looked at in the browser | Arabic day and night, English, German on a phone; Urdu, Hindi, Korean, Russian, Pashto and Hausa measured on a phone's width: nothing wider than the page |
| Not done | the translations of the new texts have no native reader, as for the others (§1) |
