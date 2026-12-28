# Task 12 · Review of the source selection, and the decisions that let it go on (Claude, 2026-12-28)

**You were right to stop, and nothing wrong reached the application.** The fault is in my rule 3: it asked for one copy without a single gap, and no copy of any book is like that; the earlier books were not either. Rule 3 was meant for a copy that leaves the formula out **throughout**.
The four books **may go on** with the decisions below, when the author sends them back to you. Everything else in `task-12.md` stays.

What I looked at myself: every difference of three words or more between S and JK of «الوابل الصيب» (33), of four or more between S and JK of «التبيان» (17), your three numbers of al-Tabarani in all four copies, and your places in the Risala edition. Not the short differences: those are yours, all of them, as step 2 says.

## The rule, instead of rule 3 and for every gap

One edition is the base, and the book is shown **as that edition has it**. For each place where another copy has more, or has the formula ﷺ and the base has not:

| Case | What to do |
| --- | --- |
| **A.** Another typing **of the same print** has it | A slip of the typing: taken from that copy, listed in `corrections` |
| **B.** Only another print has it, and the base plainly **jumped**: the words before the gap and the words at its end are the same (…الظلمات إلى النور … الظلمات إلى النور), **or** the sentence cannot be read without it | A slip: taken from that print, listed, with «B» and the copy's name in the report |
| **C.** Only another print has it, and the base reads soundly | The base's own reading: **stays**, listed among the doubtful places |
| **D.** The base has more than the others, and it is sound | Stays |
| **E.** The same heading twice, one after the other | The library's repeat: one is left out, listed |
| **F.** A heading that stands only in the base's print and in no other | The editor's: left out, listed |

⚠ **The formula ﷺ, and only it, waits for the author.** He told you to keep the rule against taking it from another copy. So A and B apply to it **only if his message to you says that he agrees**; without that, every such place stays as the base has it and is listed as doubtful (C). With his yes: only where a copy has it **at that very place**, each one listed. No other words are ever joined from two copies. When A – F do not settle a place, leave the base as it is and list it: **one doubtful place no longer stops a book.**

## 1 · «الوابل الصيب» — base: `Shamela0000216` (Dar al-Hadith, Cairo, 3rd, 1999)

It writes the formula at every one of the 13 or so places where JK leaves it out. AY is the same typing: no second witness, as you say; JK is the other print. The numbers are words of S in `tools/look12.py`.

- **B, take from JK:** 1869 (…انتفاء الموانع), 10691 (the hadith of Jumdan: S jumps from «صحيح مسلم عن أبي هريرة» to the hadith of the Sunan, and so gives Muslim a hadith that is not his), 21291 (الظلمات إلى النور), 26506 (مثل ذلك).
- **C, S stays:** 26223 (the basmala before «والصافات»), 27424 and 27438 (the formula after ذي النون and آدم), 28067 (JK's long section title before «الفصل الأول»; the first in your list of doubtful places), 18902 («تكملة فوائد الذكر», a heading of the other print).
- **D, S stays:** 27781, and every formula that JK lacks.
- **E:** the repeated headings at 26847, 31437, 33229, 36682, 38399, 39531, 41087. Look for others with one or two words. At 5339 «الالتفات في الصلاة» is F.
- At 429 S has «احتزر» twice for «احترز», and JK has the words «العبد ما احترز» more: B.

## 2 · «الدعاء» — base: `Shamela0013016` (ed. Mustafa Abd al-Qadir Ata, Dar al-Kutub al-Ilmiyya, 1413)

It is punctuated and has the opening chain. JK and Shia are two more typings of **the same print**: the best case we have had. AY (ed. al-Bukhari, 1407) is the other print.

- 268: the base has the formula. 2032: the base lost it, JK and Shia have it: **A**. 2148: the base is whole; the broken one is Shia's.
- The other places on your list for the base go by A. Joined words are separated where another typing separates them.
- The page numbers come from JK or Shia (616 pages) by the hadith's number. Leave out the modern introduction and all takhrij.

## 3 · «التبيان» — base: `Shamela0001969` (ed. Muhammad al-Hajjar, Dar Ibn Hazm, 3rd, 1414)

Shia is the same print and keeps «ص» for the formula, so it cannot prove a formula, but it proves words. JK and AY are the Damascus print.

- **Leave out** al-Hajjar's introduction (all before the author's own opening), what follows «إلى هنا تم كتاب التبيان», and his apparatus.
- **F:** his small headings («أدب المعلم», «بعده عن التكسب به», «حكم سماع الكافر له», «حكم كتبه على الأواني», «ما يقرأ عند النوم», «القراءات المسنونة» and the like) stand in neither Damascus copy. Your question on p. 140 ends here: «الحديث على سجدة …» is one of them, and the typing had even turned the surah's name «ص» into the prayer. The «فصل» itself is the author's: it stays, without brackets.
- **B, take from JK if AY agrees:** 599 (…في), 5347 (…في رمضان), 6755 (without it «إن قالا» has no one to refer to).
- **C, S stays:** 19067 («فكلاهما صحيح …», p. 178), 22457 (the entry «الجمعة» in the last chapter).
- 9820, p. 101: a formula after «وذكرهم الله فيمن عنده», where the Prophet ﷺ is not named. If neither Damascus copy has it, it is a wrong expansion of a sign: left out, listed.
- Everywhere else: wherever Shia has a lone «ص», see that it is the prayer and not the surah. «صلى الله علية وسلم» is a slip of one letter: corrected, listed.
- A formula written shorter in the base stays as it is written.

## 4 · «المناقب» — base: `Shamela8361` (al-Risala, ed. Hasan Abd al-Mun'im Shalabi), nos. 8048 – 8331

There was no choice to make: his «فضائل القرآن» and «عمل اليوم والليلة» in the application are from this edition, with its numbers. The Ilmiyya and Tasil prints are other prints: their extra formulas (at Risala 8299, 8125, 8324) are **C**; the stray passage at Ilmiyya 8283 is not in our edition, so it does not concern us.
Make the file and its proof (step 6). The section waits for the author; your ten lines are good, and `COMPANIONS` as one more kind is what I would propose to him too.

## Going on

1. The order: 1, 2, 3, 4; each finished whole, with steps 2 – 13 of `task-12.md`. The backend is stopped (the author, tonight): start it with the script when you reach step 9, and leave it running.
2. In the report turn each «Question» into its result, and keep the two lists at the head of each section: **corrections with A / B and their witness**, and **doubtful places (C)**.
3. Good work to keep: the honest report, `collate12.py`, the independent check. ⚠ Do not write into a script a sentence of the book that is then committed: the scripts stay private.
