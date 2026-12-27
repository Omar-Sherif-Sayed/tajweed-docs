# 2026-12-27 — the texts of «الطب النبوي» and «فضائل القرآن»; the copy of the database checked

The author: «نزلهم», and that he had uploaded the copy of the database to his private folder.

## The copy of the database

`tajweed-2026-12-27-015650.dump` is in his private Drive folder: 547,240,917 bytes, the size of the file on this computer to the byte;
only his own account can open it, and it has no link. The size was compared, not the content. Decision R16 is done for this copy.

## Done

- The eight files (5.4 MB, OpenITI 2025.1.9, CC BY-NC-SA 4.0) were downloaded to the private folder, and the copies of each book compared word by word.
- Both books are corrected, split and ready there. **Nothing is in the database, the API or the web yet: the change of one table waits for his yes** ([plan](../plan/many-books-plan.md), §5, 4).

| | Ibn al-Qayyim «الطب النبوي» | Ibn Kathir «فضائل القرآن» |
| --- | --- | --- |
| Base | Shamela 23649, Dar al-Hilal, Beirut | Shamela 22800, Maktabat Ibn Taymiyya, 1st ed., 1416 |
| Compared with | five copies: the same edition once more, and two other editions | one copy: Dar al-Ma'rifa, 2nd ed., 1407 / 1987 |
| Words | 75,369 | 30,152 |
| Corrected | 295 slips | 89 slips |
| Split | 195 chapters, 484 texts, pages 5 – 317 | 31 chapters, 238 texts, pages 33 – 307 |
| Passages of the Quran | 115 | 103 |
| File | `tibb-nabawi.json`, `2511f09d…` | `fadail-quran.json`, `4a80e3f8…` (since [the correction of its marks](2026-12-27-quotation-marks.md) `266103e7…`, and [the second](2026-12-27-single-quotation-marks.md) `f097aef3…`) |

- **What was corrected:** a broken word, a wrong name, words fallen out, a repetition. In the first book, where the other copies agree against the base, with a few that rest on fewer than all. In the
  second there is only one other copy, so only plain slips were taken from it; where the two manuscripts read differently and both make sense, the base stays. Every change is listed in the file (`corrections`).
- **Left out:** the editors' prefaces, notes, numbers and the headings they added in brackets. In Ibn Kathir's book the marks they put round a manuscript's different reading went too.
- Three sayings that stand in many ayahs («يا أيها الذين آمنوا», «يا أيها الناس», «يا بني آدم»), and one reading that is not the mushaf's, are shown as the book's words, not as a passage of a named ayah.

## Checks

| Check | Result |
| --- | --- |
| The corrected copy against the split book, word by word | the same words in the same order; the differences are the headings, which became titles, and one stray last word («باب») of Ibn Kathir's copy |
| The passages of the Quran against the mushaf | no difference; three passages differ only in how «الليل» is spelled |

## What it does not prove

- That our copy equals the digital copies, not the print: no page of a print was seen. No copy has tashkeel.
- Two of the six copies of «الطب النبوي» come from Shia libraries. They served to compare words only; nothing of their notes was taken.
- Ibn Kathir's book quotes weak narrations too, often with his own word on them. The virtues page (F29) was planned for authentic hadiths only: the author decides.
- A student of knowledge still has to read both before the public release (§6.6).
