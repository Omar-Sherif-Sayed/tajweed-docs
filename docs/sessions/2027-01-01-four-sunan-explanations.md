# 2027-01-01 — the explanations of the six books of hadith (Claude)

His word (2026-12-31): finish every explanation of every hadith, review all of it, against printed editions too, no samples.

## Done and pushed

| Collection | Book | Hadiths with an explanation | Words a print confirms |
| --- | --- | --- | --- |
| al-Bukhari | «فتح الباري» | 7,277 of 7,277 | 98.57% (five prints) |
| Muslim | «المنهاج» | 7,225 of 7,459 | 98.22% (nine scans) |
| at-Tirmidhi | «تحفة الأحوذي» | 3,981 of 4,053 | 96.76% (four prints) |
| Abu Dawud | «عون المعبود» | 5,183 of 5,276 | 96.19% (four prints) |
| Ibn Majah | the notes of al-Sindi | about 90% of 4,345 | 97.94% (three prints) |
| an-Nasa'i | the notes of al-Sindi | 2,451 of 5,768 | 98.14% (three prints) |

- The percentages are measured before the corrections. Every doubtful word was read and decided; lost lines were put back from two prints (5 places in «تحفة الأحوذي», 12 in «عون المعبود», among them the whole page on hadiths 5103 and 5104); pages the copy wrote twice were taken out; 150 numbers with turned digits in «تحفة الأحوذي» were put right.
- «عون المعبود» is by Muhammad Shams al-Haqq al-Azimabadi (d. 1329), helped by his brother Muhammad Ashraf: he says so himself at its end, and the Risala edition's preface agrees.
- A hadith is joined to its neighbour's passage only when that passage quotes its own words. Hadiths left without an explanation are mostly bare chains the scholar passes over; al-Sindi skips many of an-Nasa'i's.

## Not proved

- The scans' own reading is imperfect; a word no scan confirmed was judged from its sentence. About fifteen page references to old editions in «تحفة الأحوذي» could not be checked. No student of knowledge has read the explanations.
- The backend's checks and the commentary's integration test passed; the full integration tests were not run for this step.

## Next

1. A second commentary beside each. Their texts are in the private folder (`sources/hadith-explanations`) and the scans' text in `C:/gtmp/tajweed-scan/txt`: al-Suyuti on all but Abu Dawud («التوشيح», «الديباج», «قوت المغتذي», his notes on an-Nasa'i, and the collected notes on Ibn Majah, whose parts are marked إنجاح, زجاجة, فخر, مرقاة), and Ibn al-Qayyim's notes on Abu Dawud (`sharh_four.streams('abudawud')['qayyim']`). Nothing of them is read or compared yet.
2. Then the subjects: «الزكاة والصدقة», «الحج والعمرة», and 5 – 8 of the approved list.
3. This record's line in the change log, `AGENTS.md` and `backlog.md` (P7-B3), and the counts of the deployment guide.
