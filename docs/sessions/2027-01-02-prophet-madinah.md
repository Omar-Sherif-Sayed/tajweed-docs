# His day and his description ﷺ, Madinah, the beginning of creation, the battles, the groups of Companions (2027-01-02, Claude)

The author: «موافق وابدأ كله», to [the plan of what the exhibitions of Madinah add](../plan/madina-exhibitions-plan.md). Six of its seven parts are built; the
seventh, the sayings of the Companions, waits for the book he chooses. No table of the database changed.

## Four subjects: sixty-six in all

| Subject | Code | Group | Stations |
| --- | --- | --- | --- |
| «يوم النبي ﷺ» | `prophet-day` | the biography and history | 29 |
| «شمائل النبي ﷺ» | `shamail` | the biography and history | 37 |
| «المدينة المنورة» | `madinah` | the biography and history | 26 |
| «بدء الخلق» | `beginning` | the creation, first | 17 |

Two stations joined «الطب والمرض»: the Indian costus, and kohl. What the plan asked for «المرأة» stands there already; the henna has only weak hadiths and stays out.

**Left out on purpose**

- Chapters with only weak hadiths («أحب الشراب إليه»), and the long list of the names of his swords and mounts in «زاد المعاد», which leans on a weak hadith.
- Chapters that speak of rulers or of what came between the Companions, though sound («علامات النبوة» as a whole, «التعاون في بناء المسجد»).
- Muslim 2789 (the earth on Saturday), for what al-Bukhari and others said of it: the subject does not use it. It stays in the book, and in two older subjects.
- His sight in a dream: the subject on dreams waits for the author.

## The book «الشمائل المحمدية» of al-Tirmidhi (d. 279), `SHAMAIL_TIRMIDHI`

- Whole: 57 chapters, 415 hadiths, from a copy of OpenITI of the edition of Isam Musa Hadi (258 KB), without the editor's notes. Compared word by word with
  three other copies; **two slips of typing corrected**. Compared letter by letter with its source afterwards: nothing else differs.
- Two thirds of its hadiths were found by a program in the six books. A subject takes from it **only hadiths found in the two Sahihs or graded sound or good in
  the Sunan**, and each of those was read. The others stay in the book, which gives no grade.

## A book read and not taken: «الدرة الثمينة» of Ibn al-Najjar (d. 643)

Its chapters on the wells, Uhud, the rooms and the pulpit were read. Sound hadiths stand in it beside narrations of Muhammad ibn al-Hasan ibn Zabala, whom the
scholars accuse of lying, and it cannot be hidden in part (R23). So «المدينة المنورة» stands on the books of hadith, Ibn Hisham, «زاد المعاد» and al-Idrisi.

## The biography and the Companions

- «السيرة النبوية»: a door to the three subjects at its top, and «الغزوات», eighteen of its events in a list of their own. No word of how many they were.
- «الصحابة»: five groups (the people of Badr 70, the martyrs of Uhud 28, women on the campaigns 6, the young 8, buried in al-Baqi' 3) and **52 new lives: 125**.
  Each group opens with its hadiths; Badr and Uhud show the list of Ibn Hisham.
- The 47 lives taken from «الإصابة» were read. A name is in a group only when Ibn Hisham or Ibn Hajar says so. Left out where they doubt: Usayd at Badr, Shammas and Fatimah
  in al-Baqi'. Left out for a reviewer: Ubadah ibn al-Samit, for what is told of him and Mu'awiyah.
- The scholars of Madinah, asked for by the plan, have no lives with us yet: not built.

## Checks

- Backend: 145 unit and 99 integration tests pass. Web: types, lint, 244 unit tests, 137 page tests, with the design session's work of the same night.
- Every station of the four subjects was opened through the API; all answered. The marks of the ayahs: «0 left to correct». Two wrong marks of sunnah.com were corrected
  in the list (`bukhari/10/105`, `bukhari/65/48.03`).
- Six pages were looked at, three of them on the width of a phone.
- Not proved: no student of knowledge has read any of this. «الشمائل» was compared with other copies, not read from its first word to its last.
