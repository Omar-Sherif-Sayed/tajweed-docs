# 2026-12-27 — «الكلم الطيب» and «الدعوات الكبير»; al-Nasa'i's «فضائل القرآن» held back

The author, on the seven files of the three books: «نزّلهم».

## Done

- The seven files (OpenITI 2025.1.9, CC BY-NC-SA 4.0) were downloaded to the private folder, and the copies of each book compared word by word.
- **Backend:** Ibn Taymiyyah's «الكلم الطيب» among the adhkar (F12) and al-Bayhaqi's «الدعوات الكبير» among the duas (F23), read at the start from the private folder. No table changed, so the
  database's version stays 1.20.0. Backed up before: `tajweed-2026-12-27-142954.dump`, 523 MB.
- **Web:** the duas are read from al-Qahtani's book, al-Bayhaqi's, or both, with a search in the titles, then in the texts (before: no search on this page); the adhkar page has a third book. Every text of
  the two books has a card with copy, share and print. The duas and the ruqyah now share one page (`dua-books`), and the Names have their own (`names-books`). The guide of F12 and F23 in the 22 languages.

| | Ibn Taymiyyah «الكلم الطيب» | al-Bayhaqi «الدعوات الكبير» |
| --- | --- | --- |
| Base | Shamela 21578, Dar al-Fikr al-Lubnani, 1st ed., 1407 | Shamela 8970, ed. Badr al-Badr, Ghiras, Kuwait, the first complete edition, 2009 |
| Compared with | two copies: al-Albani's edition, and an abridged one | one copy, of an older edition that is not complete |
| Corrected | 150 | 125 |
| Split | 63 chapters, 263 texts, pages 14 – 101 | 138 chapters in two volumes, 675 texts, the hadiths numbered 1 – 671 |
| Passages of the Quran | 51 | 41 |
| File | `kalim-tayyib.json`, `193b836d…` | `dawat-kabir.json`, `0dc53b1e…` |

- **Left out:** the editors' prefaces, notes and numbers of ayahs; in al-Bayhaqi's book the copyists' chain at the head of each volume, a note by Ibn Asakir and the closing line. Ibn Taymiyyah's own takhrij stays:
  it is his text.

## al-Nasa'i's «فضائل القرآن»: held back

Both copies are of one edition, and neither writes «صلى الله عليه وسلم» after the Prophet's name, in any of the 188 places, nor any punctuation. We may not add it ourselves (§6.10). The same book is the «كتاب فضائل القرآن»
of his «السنن الكبرى», which OpenITI has in five copies; the one of Shamela is `0303Nasai.SunanKubra.Shamela0008361-ara2`, 7.7 MB. Whether that copy writes it is not known before it is read. **The download waits for the author's yes.**

## Checks

| Check | Result |
| --- | --- |
| The corrected copy against the split book, word by word | the same words in the same order, but for what was left out on purpose |
| The passages of the Quran against the mushaf | no difference, but for the spelling of «الليل» in five of Ibn Taymiyyah's |
| Every text the API gives against the two files | no difference |
| Backend: 138 unit tests, 74 integration tests | passed |
| Web: 154 unit tests, 45 browser tests (two of them new), lint, build | passed |
| Seen | the list, two chapters and a search of the duas, a chapter of «الكلم الطيب», in Arabic; the duas in English and a chapter on a phone's width |

## What it does not prove

- That our copies equal the print: no page of a print was seen. No copy has tashkeel.
- About 13,500 words of «الدعوات الكبير» stand in the new edition only, so there was nothing to compare them with: they were read. A few places stay as the copy has them because the right word is not certain:
  hadith 202 («وما قضيت لي من فاجعل…», a word seems to be missing), 602 and 611.
- In hadith 216 the copy breaks off inside a narrator's name («محمد بن جعفر بن»); it was completed to «بن أبي كثير», who is the one Khalid ibn Makhlad narrates from. It is in the file's `corrections`.
- al-Bayhaqi narrates weak hadiths too, and often says so himself; the book is shown whole, as R15 and R19 decide.
- A student of knowledge still has to read both before the public release (§6.6).
