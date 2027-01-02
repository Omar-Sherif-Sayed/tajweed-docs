# 2027-01-02, afternoon: the encyclopedia of terms and the tree of the scholars (Claude, «features»)

The author answered the four plans of the night ([his words, R35](../plan/decisions.md)).

| He asked | Done |
| --- | --- |
| Every problem of the two dictionaries, before anything leaves: their use may be greater than the harm | 46 entries found in «دستور العلماء», 129 in «كشاف», each with its sentence on a private page. **The night's advice, both out, is changed:** «كشاف» can stay with its passages hidden; «دستور العلماء» is to be read whole first. [The plan, §3](../plan/terms-plan.md). He decides |
| What is wrong with ج in «التجويد الميسر» | Explained: the table gives it «الإذلاق», the text and «الجزرية» give it «الإصمات» |
| Al-Minshawi and Abdul Basit beside al-Husary | The times of every word of both were read and measured: 99 % of the ayahs are complete in the مرتل of each. [The plan, §5](../plan/tajweed-plan.md) |
| The encyclopedia, all the sciences at once | ✔ Built: 5,127 terms, `/v1/terms`, the pages `/terms` |
| The tree, growing with time, and the ten readers | ✔ Built: 123 men, 205 pairs, each with its book's sentence; every reader's chain reaches the Prophet ﷺ. [The plan, §5](../plan/scholars-tree-plan.md) |
| The books of Dr Ayman Suwaid, and others to propose, before the code | His books need his permission: [the letter](../permissions/letters/22-ayman-suwaid.md) is ready. Five old books proposed. Nothing of the tajweed section is built |

**A mistake of the night, corrected:** it was written that 26 entries of «التعريفات», «التوقيف» and «الكليات» say what is against the belief of أهل السنة. They are **213**: the first search looked for a few words only. None of them is in the encyclopedia.

**Downloaded, private:** the times of the words of four recitations from the Quran Foundation (456 files, 10 MB); two books of Ibn al-Jazari from the OpenITI corpus, two copies of one of them (8 MB).

**The database:** `V1_13_0`, the table `life_teacher` of the plan; two private books added (`NASHR_ASANID`, `GHAYAT_NIHAYA`). Nothing else changed.

**How it was done, for whoever continues:** in `C:\gtmp\tajweed-nashr\`, copied to the private folder `scholars-tree\tools\`: `people.py` names the men, `data.py` makes the two books, `links.py` finds each sentence and writes `teachers.json`, `livesjson.py` adds the lives. `tajweed-terms-json.py` writes `terms.json`.

**Not proved:** the lives were read by Claude, not by a scholar; the words of the recitations were not listened to.
