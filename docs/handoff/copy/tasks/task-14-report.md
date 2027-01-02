# Task 14 — Who taught whom in the supplied lives (ChatGPT)

## Findings

**29 distinct teacher → student pairs have direct textual support, covering 34 of the 169 scholars.** Another 30 pairs have only tentative evidence. A row records one pair in one source item. Multiple witnesses for a pair count once in the pair column.

| Scope | Evidence rows | Directed pairs | Scholars at either end |
| --- | ---: | ---: | ---: |
| All candidates | 111 | 59 | 55 / 169 |
| At least one direct witness, counting only sure rows | 50 | 29 | 34 / 169 |

61 rows are marked `sure: false`. Some have another, clearer witness. The input has **2,151 items in 105 chapters from 15 books**, under 53 distinct roster codes. The candidates occur in 85 items across 31 chapters and 10 books. No candidate surfaced for 114 roster entries. These are limits of this selection of texts.

## Reading the evidence

- Citations below use the book key followed by chapter/item. I searched both names and language of learning, recitation, teaching, transmission and hearing across the two supplied files. I stripped vocalization and tatweel and folded alif forms and final ى for searching only. I checked candidate passages in context and sliced the original text for each quote. No outside biographies or web sources.
- The chapter identifies the subject. The excerpt preserves the other name or a pronoun resolved in the same item. For long lists the governing verb can fall outside the 25-word limit. Read the opening of `TARIKH_KHULAFA` 84/7, `SIYAR_NUBALA` 21/9, 25/6 and 34/8 with the named excerpt. No excerpts were joined across items.
- Sure means the passage identifies the parties and supports teaching, learning or hearing. This includes an identified teacher, reading to someone, explicit oral transmission and witnessed taking down from a person. It does not certify a lifelong apprenticeship or authenticate a report. Plain عن, روى عنه, حدث عنه and lists of transmitters without direct language stay tentative even with clear names. A bare common name stays tentative even where a parallel passage helps.
- Direction matters. In `SIYAR_NUBALA` 21/9 عطاء بن أبي رباح is explicitly one of عاصم’s teachers and also listed as transmitting from him. Only the teaching direction is sure. In 34/82 the embedded chain explicitly has علي بن المديني hearing from أحمد بن حنبل. Neither is the chapter subject. In 19/45 سعيد بن جبير listens to a reading and advises the reader. I treated him as the reviewer of the reading, with the speaker introduced in 19/44.
- In `WAFI_SAFADI` 12/2 the first person reading and hearing medicine is introduced as أثير الدين أبو حيان in that item. The closing attribution is in 12/4. The fuller identification appears in `TARIKH_ISLAM` 2/6. I kept the first witness tentative and did not duplicate it from 2/9 where the student is unnamed. ابن سينا is the author of the work read.
- Repeated testimony can reflect a shared account. For instance, compare `UDABA_YAQUT` 2/14, `WAFAYAT_AYAN` 2/2 and `SIYAR_NUBALA` 2/3 for الخليل teaching سيبويه. A parallel may clarify a pair without making every excerpt independently decisive.

## Five most doubtful candidates

| Teacher → student | Source | Why review it |
| --- | --- | --- |
| يعقوب الحضرمي → أبو عمر الدوري | `SIYAR_NUBALA` 25/6 | The list runs المنهال بن شاذان أبو عمر الدوري together. The opening of 28/1 gives الدوري a different personal name. Check the boundary between readers. |
| شعبة بن الحجاج → يعقوب الحضرمي | `SIYAR_NUBALA` 25/5 | Hearing is explicit. The single word شعبة can match two roster entries. The candidate code is provisional. |
| أحمد بن حنبل → أبو عمر الدوري | `SIYAR_NUBALA` 28/6 | The reverse report depends on a dual pronoun and the name أحمد alone. The full name in 28/10 supports the opposite direction. |
| الكسائي → أبو عبيد القاسم بن سلام | `SIYAR_NUBALA` 23/13 | Only أبو عبيد occurs among transmitters. No patronymic or explicit hearing. |
| الحسن البصري → حفص بن سليمان | `TARIKH_ISLAM` 3/9 | A qualified report of sitting and asking. The item gives no answer or subject of instruction. |

## Chronology

`scholars.json` has no birth field for any of the 169 entries. It supplies 71 death dates and leaves 98 blank. A complete teacher-death versus student-birth test is **unavailable**. Comparing two death dates cannot replace it.

- **Rejected date collision.** `INBA_GHUMR` 2/1 and `HUSN_MUHADARA` 5/1 put ابن خلدون’s birth in 733 AH and name قاضي الجماعة ابن عبد السلام as a teacher. The roster’s العز بن عبد السلام died in 660 AH, 73 years earlier. Mapping that title to this code would be an error. Neither passage is in the JSON.
- Spot checks from the chapters allow overlap for ابن باجه and ابن رشد الحفيد (death 533 and birth 520 in `SIYAR_NUBALA` 12/5 and 13/2), and النسائي and ابن السني (roster death 303 and birth around 280 in 32/2). No known conflicting pair was retained as sure.

## Not a teacher

These passages cannot establish the proposed edge on their own.

| Source | Reason for exclusion |
| --- | --- |
| `SIYAR_NUBALA` 18/19, 23, 30–32 | The account of ابن عيينة hearing ابن كثير is expressly challenged. Seeing him, attending a funeral and disputed identification of the storyteller do not settle the hearing. |
| `SIYAR_NUBALA` 22/4, 28/14, 29/12 | The author found nothing from الشعبي for حمزة. الدوري mentions a journey to نافع he could not afford. مسلم appears among deaths in the same year as السوسي. |
| `UDABA_YAQUT` 2/13, 17, 28, 36, 42, 54–56 | Reading at a grave, debating سيبويه, reading his book to الكسائي, and buying a copy from الفراء’s estate do not establish study with the book’s author. |
| `SIYAR_NUBALA` 10/8, 28/4, 29/3 | ابن سينا benefited from a volume by الفارابي. Learning a reading through a named intermediary does not create direct study with the original reader. |
| `MUJIB_MARRAKUSHI` 1/7, 2/2–3 and `UYUN_ANBA` 9/4 | ابن طفيل introduced and encouraged ابن رشد. The text describes friendship with ابن زهر. Neither passage states instruction. |
| `SIWAN_HIKMA` 7/6 and `UYUN_ANBA` 3/3 | The exchange between الغزالي and الخيام leaves the disputed point unanswered. Questions and answers attributed to البيروني and الشيخ الرئيس alone do not state study together. |
| `SIYAR_NUBALA` 15/22, 21/49 and `WAFAYAT_AYAN` 3/6 | The learners are the father and uncle of ابن أبي أصيبعة, not the narrator. أبو عمرو الشيباني has a different designation from ابن العلاء. علي بن ربن الطبري cannot be resolved to the bare roster label الطبري from the surname alone. |

## Found, not done

- The family بنو زهر has one code. `SIYAR_NUBALA` 11/2 and 11/4 describe different generations. A self-link would erase that distinction.
- The split between `SIYAR_NUBALA` 21/50 and 21/51 leaves حفص unnamed in the second item. See 21/10 and `TARIKH_ISLAM` 3/2 for usable evidence. Likewise `UYUN_ANBA` 10/6 leaves the first-person student unnamed, while `FAWAT_WAFAYAT` 3/2 names ابن أبي أصيبعة. I did not infer a speaker solely from book authorship or expand ابن شهاب in `SIYAR_NUBALA` 19/7 to الزهري without an identity bridge in the inputs.
- Review the provisional identifications before publishing. No external verification, changes to source texts or implementation.

## Opinion

Build a small, source-backed network for the readers and grammarians first. Show the selected scholar’s teachers and students with the exact witness one click away. A useful path runs from أبي عمرو بن العلاء through الخليل to سيبويه. Allow multiple teachers and reciprocal transmission. Keep the tentative rows out of the default view. With only 34 scholars on sure edges, a single comprehensive tree would imply a degree of coverage the books here cannot support.

## Files and checks

- `task-14-links.json` holds the evidence. `task-14-report.md` records method, exclusions and review points. These are the only outputs. No repository, board, memory, session or shared documentation changes. No commit or push.
- Checked JSON parsing, exact key sets, integer references, boolean flags, reasons only on uncertain rows, distinct roster endpoints, unique pair per source item, and verbatim substring membership in the specified book, chapter and item. All 111 quotes passed, from 4 to 25 whitespace-delimited words. Recounted pairs and coverage from the parsed rows. These checks validate references and text. They cannot prove exhaustive recall or resolve historical identities.
