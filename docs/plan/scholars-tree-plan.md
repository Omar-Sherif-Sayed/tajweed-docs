# The tree of the scholars: the plan

Written by Claude on 2027-01-02, after [task 14](../handoff/copy/tasks/task-14-report.md) (ChatGPT). **Nothing is built.**

## 1. What our books prove today
Our 169 scholars and the 105 chapters of their lives were searched for every sentence that says one of them learnt from another. ChatGPT found them; Claude looked for every quote again by another program, and read those called sure.

| | |
| --- | ---: |
| Sentences found, each with its book, chapter and words | 111 |
| Pairs of teacher and student that are certain | **29** |
| Scholars who have one of them at least | **34 of 169** |

They are almost all readers and grammarians: مجاهد ← ابن كثير ← أبو عمرو ← الخليل ← سيبويه, and نافع with ورش and قالون, عاصم with حفص and شعبة. **A tree of all the scholars would be four fifths empty.** The reason is simple: we took from «سير أعلام النبلاء» only some of the lives.

## 2. What is proposed
**First, the readers of the Quran**: the ten, their narrators and their teachers up to the Companions, and so to the Prophet ﷺ. It is the chain by which the Quran reached us, the sources state it plainly, and it suits this application more than any other tree.

| Step | What | Source |
| --- | --- | --- |
| 1 | The chains of the ten readings, read whole | «النشر» of Ibn al-Jazari, where he gives his chains, against «غاية النهاية» and «السبعة» (two sources at least, R17) |
| 2 | Each link with its sentence, as task 14 did | the same |
| 3 | The page: one scholar, his teachers above, his students below, each pressed; the sentence and its book one press away | — |
| 4 | Then the imams of fiqh and the scholars of hadith, from the whole lives of «سير أعلام النبلاء» | after 1 – 3 |

Two links stay apart in what is shown: **«قرأ عليه، أخذ عنه»** and **«روى عنه»**; men of one age narrated from each other.

## 3. The change of the database (needs his yes)
`life_link` holds ayahs that join two stories and cannot hold this. A new table:

`life_teacher` — `pk_id` · `student_id` (→ life) · `teacher_id` (→ life) · `manner` (`STUDIED` or `NARRATED`) · `book_id` (→ book) · `chapter` · `item` · `quote` · `created_at` · `updated_at`; unique on the two men, the manner, the book, the chapter and the item; a man is never his own teacher.

Teachers who are not among the 169 (زر بن حبيش, أبو عبد الرحمن السلمي) enter as lives first, or the chain breaks at them.

## 4. Found on the way
- «بنو زهر» are one entry of ours for several men: to divide.
- 98 of the 169 have no year of death in the database: to fill from the books.
