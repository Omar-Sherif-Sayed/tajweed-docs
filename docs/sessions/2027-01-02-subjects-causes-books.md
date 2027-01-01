# Thirteen subjects, why each ayah was revealed, two large books and the people of Badr, 2027-01-02 (Claude)

The author: «كمل شغل في الحاجات دي»: the other subjects, the books of the heart and the large books, the other Companions of «الإصابة», and «أسباب النزول» beside the ayah.

## The subjects: sixty-two in all

| Subject | Code | Group | Stations |
| --- | --- | --- | --- |
| «الأيمان والنذور» | `oaths` | money and rights | 29 |
| «الميراث والوصية» | `inheritance` | money and rights | 33 |
| «القضاء والشهادة» | `judging` | money and rights | 32 |
| «الإجارة والشركة والمزارعة» | `hire` | money and rights | 23 |
| «الهبة والوقف» | `gifts` | money and rights | 20 |
| «المظالم واللقطة» | `rights` | money and rights | 26 |
| «الخوف والرجاء والتوكل» | `trust` | the heart | 16 |
| «الجار والصحبة» | `neighbours` | family and people | 25 |
| «المرأة» | `women` | family and people | 27 |
| «الدعوة والأمر بالمعروف» | `calling` | knowledge and life | 18 |
| «الأيام والشهور» | `days` | knowledge and life | 26 |
| «الشمس والقمر والمطر» | `weather` | the creation | 24 |
| «الحيوان والطير» | `animals` | the creation | 26 |

Left out, as he decided before: rulers, penalties, nabidh, and chapters whose hadiths are all weak. Left out for a reviewer: «لا نورث», and women as rulers.

## «أسباب النزول» beside the ayah (F34)

In the sheet of an ayah, a button opens what two books say, each apart, with the way to the whole chapter. Both stand in the library too.

| Book | Code | In the application |
| --- | --- | --- |
| al-Wahidi (d. 468) «أسباب نزول القرآن» | `ASBAB_WAHIDI` | Whole: 86 chapters, 1,499 texts |
| al-Suyuti (d. 911) «لباب النقول في أسباب النزول» | `LUBAB_SUYUTI` | Whole: 103 chapters, 993 texts |

- 914 ayahs have a cause: 732 from al-Suyuti, 599 from al-Wahidi. The list (`revelation-causes.json`) holds places only, no text.
- Al-Suyuti comes first beside the ayah: he says how strong a narration is, and al-Wahidi often does not.
- About 150 slips of al-Suyuti's print were corrected by Ibn Kathir, al-Tabari and Ibn Hisham, each written in the file.
- **Held back from beside the ayah until the author decides**; they stay in the books, as printed: the story of the gharaniq (22:52, 17:73), what is told of Talha (33:53), the parents of the Prophet ﷺ (2:119, 9:113), Adam and the name «عبد الحارث» (7:189), Tha'laba ibn Hatib in al-Wahidi (9:75), and a report without a chain (17:29).

## The books

| Book | Code | Downloaded | In the application |
| --- | --- | --- | --- |
| Ibn al-Qayyim (d. 751) «مدارج السالكين» | `MADARIJ_SALIKIN` | the edition of «عطاءات العلم», 5.7 MB from turath.io (given by its foundation to al-Shamela), and two older typings | Whole: 601 chapters under 104 headings, 1,996 passages of the Quran linked |
| al-Bayhaqi (d. 458) «شعب الإيمان» | `SHUAB_IMAN` | 3 typings of OpenITI, 8 – 9 MB each | Whole: 423 chapters, 10,726 numbered hadiths and reports |
| Ibn Hajar (d. 852) «الإصابة» | `ISABA_IBN_HAJAR` | already there | 523 lives: the 75, and 448 whom the book names among those who were at Badr |

- **«مدارج السالكين»**: the older printings differ from the manuscripts in some 13,600 places, so the edition made from the manuscripts is the text. Its file on the site had **moved or cut the ayahs in about 300 places** (a first or a last word fell, or the quotation slid by a word); each was put back by the two other printings and the mushaf.
- **«شعب الإيمان»**: 98 corrections, among them passages the typing had jumped over, filled from the other edition. Al-Bayhaqi himself says of some narrations that they are weak: **the book holds weak narrations, so no subject takes a hadith from it.**
- **«الإصابة»**: 550 entries were compared with three other printings; only 44 places differ. Left for a reviewer: Qudama ibn Maz'un, al-Nu'ayman, Mu'attib ibn Qushayr and Amr ibn al-Hamiq, for what the book tells of them. «The people of Badr» is the book's own report, and Ibn Hajar doubts it of some.
- The page of the Companions leads to the book.

## Checks

- Backend: 145 unit and 99 integration tests pass. In the long run one unit test on the sound of a recording failed, while the web's tests ran beside it on the same machine; the whole unit run passes again on a quiet machine. Nothing of this change touches it.
- «أسباب النزول»: each of the 914 ayahs of the list was asked through the API; the answer holds the texts of the list and none of those held back. The editor's own numbers in al-Wahidi's book were compared with the places found: 444 compared, two differ (2:232, 2:240), and there the place found is the right one.
- «مدارج السالكين» and «شعب الإيمان»: the written book was compared with the downloaded file letter by letter, by a script that does not read the builder. Every difference is a chapter's name, a reference, or a correction that the file writes down.
- Web: types, lint, 239 unit tests, 133 page tests. The thirteen subjects, the causes under 2:158 and the three books were opened; eight pages were looked at, one in Japanese.
- Not proved: no student of knowledge has read the subjects, the causes or the books. «مدارج السالكين», «شعب الإيمان» and the new lives were compared with other printings, **not read from their first word to their last**; the two books of causes were.
