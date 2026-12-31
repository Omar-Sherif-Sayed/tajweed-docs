# «العلم وفضله», «بر الوالدين وصلة الرحم», the repository of the televisions, 2026-12-31 (Claude)

After [the subject of recitation](2026-12-31-recitation-search.md). The author's words: take the word «بحث» out from beside the magnifier; make and push the repository `tajweed-tv`, his television is a TCL of about 2024 on Google's Android; a command for ChatGPT (GPT-6.3 Astra) for fonts that suit the site and the religion, reviewed by Claude; **all the subjects proposed are approved**; the exact objections to the passages of «الكبائر» and of greeting, in short; the scholars are fine.

## The two subjects

| Subject | Code, group | Stations | Entries | Opened by |
| --- | --- | --- | --- | --- |
| «العلم وفضله» | `learning`, «العلم والحياة» | 24 | 125 | 20:114 |
| «بر الوالدين وصلة الرحم» | `kinship`, «الأسرة والناس», the first of its group | 23 | 87 | 17:23 |

- The chapters come from the books of knowledge of al-Bukhari, Muslim, Abu Dawud, at-Tirmidhi and Ibn Majah, their chapters of kindness and kinship, «الأدب المفرد», «رياض الصالحين», al-Darimi, the Muwatta, al-Nawawi, al-Dhahabi and al-Qurtubi.
- al-Darimi keeps his chapters on knowledge in his introduction, which has no number: the key `SUNAN_DARIMI/0/32` now names it (`ChapterKeys`), with a test.
- **Left out:** every chapter whose hadiths are all graded weak by its source, and at-Tirmidhi's on the learned man above the worshipper (six of seven weak). From «الكبائر», which stays whole in the library: its chapter on lying about the Prophet ﷺ, which opens with takfir, and its chapter on parents, which ends with penalties told from the Torah. From al-Nasa'i's «فضائل القرآن», the chapter on speaking of the Quran without knowledge, half of which is on the Khawarij.
- Ayahs quoted in a chapter without a mark were looked for in every chapter of both subjects and listed in `quoted`.
- The group «العلم والحياة» was shown in Arabic in every language: its name is now in the 22.

**Approved, in this order, still to do:** الذكر والدعاء · الصيام والزكاة والحج · الموت والجنائز · عيادة المريض · الطعام والشراب، والنوم، والسفر · أسباب النزول وعلوم القرآن.

## What was objected to, in short

No objection to the books or to the hadiths, and nothing is removed from them. The objection is to a **subject page**, where a ruling stands alone:

1. **Greeting non-Muslims:** the scholars differ (al-Nawawi and Ibn al-Qayyim both report it), and one narration read alone can be taken as leave to harm people. Proposed: one station that shows every view. ⏸ his answer.
2. **The penalties:** they belong to the judge and the state; some are disputed or abrogated (the fourth drinking: at-Tirmidhi himself says so); some rest on narrations al-Dhahabi himself calls not established. Proposed: they stay inside the book only.
3. **Names of groups** of al-Dhahabi's own time in two chapters. The chapter on insulting the Companions is not objected to: it is the creed of أهل السنة.

## The televisions

[`tajweed-tv`](../plan/tv-plan.md) is made on this machine, with its README, `AGENTS.md` and licence and no code. His television runs Google TV, so Google TV comes first and lives in this repository, not in `tajweed-android` as the draft said. It is not on GitHub yet: the author makes the empty repository there, then the agent pushes.

## The fonts

Task 13 of the board is written for ChatGPT: a second prototype in the private folder, touching no repository. Claude reviews it.

## The header

The word beside the magnifier is out; the icon keeps its title and its name for screen readers.

## Checks

- Backend: the code rules, 138 unit tests and 92 integration tests, one of them new, all passed. The import of the subjects: 20 subjects, 358 stations, no key missing; both openings are quoted in their chapters.
- Web: type check, lint, 183 unit tests, 64 page tests, all passed.
- Looked at in the browser, at 390 and at the pane's width: both subjects, a station whose chapter holds only al-Bukhari's own words, the last station, the header without the word, the English index.
- The marks of the ayahs in 1,606 chapters: 460, none left to correct.
- Not proved: that each hadith is authentic beyond the grade its source gives; a student of knowledge has not read the two subjects.
