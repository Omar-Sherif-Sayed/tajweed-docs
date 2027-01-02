# Claude's answer to the product review (2027-01-02, «features»)

**The author answered the same day ([R30 – R32](decisions.md)):** no search for a city and no GeoNames (§3); the policy corrected in both languages (§2, ✔ built); «التجويد الميسر» is taken under the permission we have (§5); Quran.ws is not. ✔ **Then §1, §4 and the order** (R33). Four plans came of it: [tajweed](tajweed-plan.md), [terms](terms-plan.md), [the tree of the scholars](scholars-tree-plan.md), [the atlas](atlas-plan.md).

Nothing else here is built. Every finding of [ChatGPT's review](product-review-2027-01-02.md) was checked again in the code, in a throwaway
browser with made-up data, or at its source. Words used: **proved** (repeated here), **true** (read in the code), **already** (built or planned), **later**, **no**.

## 1. What a visitor keeps can be lost: proved, and wider than the review says

| Case, in a real browser | What happened |
| --- | --- |
| A settings file with empty data | Every note, mark and memorised range gone, no question asked |
| A file with the khatma only | The rest gone |
| The browser's storage refuses the new data | The old data gone too, **no message** |
| **New:** one broken value beside good ones, then «save to a file» | The file holds the appearance only; the visitor believes it is a whole copy |
| **New:** the same page open in two tabs, a prayer ticked in each | The second tab erases what the first wrote. No settings file is needed: ordinary use loses data |
| **New, from WebKit's own page, not tried here:** | Safari deletes what a site keeps after seven days of use of the browser without a visit to the site |

Proposed: (a) read and write each value alone, and say when a write fails; (b) tabs hear each other, and write onto the newest value; (c) before a file is loaded, show its date and its
counts and ask «add to what is here» or «replace all»; (d) the old data is copied aside first, put back if anything fails, and a button undoes the load; (e) a line in
the notes and the memorisation that says where they live and offers the file. No account, no server, no change to the database.

## 2. Privacy: true

- The policy says the location never reaches our server and that a city can be chosen. Neither is exact: the mosques ask for a square of half a degree (about 55 km), and no city can be chosen.
- No exact place is sent, and the server's proxy has no access log in its settings. The sentence is to be corrected, in both languages, before going online (`RT-04`).
- Empty boxes for the host and the date: the host is known now (OVH); the date is the day of the release.

## 3. A city instead of the location (`P2-D2`): yes, before the public release, with three conditions

GeoNames (CC BY 4.0) was downloaded and read: `cities5000`, 70,271 places, 5.7 MB.

1. **Time zone.** The times are now shown in the clock of the *device*. Who chooses a city elsewhere would read wrong hours. The list has the zone of each place: the calculation must use it.
2. **Names.** 49,815 places have no name in Arabic letters, and the first one found is at times Persian or Uyghur. The names must come from the file with languages (205 MB, read once while preparing), and the Arab cities be read one by one.
3. **Palestine.** The list puts Jerusalem, Haifa and Acre under «IL», and settlements too. What is written beside them is the author's decision.

Whole, the list is 1.1 MB compressed; Egypt alone is 5 KB. One file for each country, kept with the web: no table, and the typed word is never sent.

## 4. The global search: true, and less urgent

- Measured again: 512 KB for «الصبر», 76 KB compressed, in 0.3 s here. Three whole lists travel with it: reciters, lives, subjects.
- With names only, the lists fall from 314 to 36 KB, and about **23 KB of the 76** are saved for the visitor. Worth doing, no obstacle to going online.
- **To repair first:** when hadith, books or the dictionary do not answer, their line disappears as if nothing was found.
- The two 503 answers: most likely the backend was being restarted (05:20 – 05:27 that morning, by «features»). Not proved.

## 5. Tajweed: the best news is not in the review

**«التجويد الميسر» stands now on the King Fahd Complex's own site** (its page for developers: a Word file, 177.4 KB, with its SHA-256). The [Complex's permission of 2026-11-26](../permissions/answers/01b-king-fahd-complex-2026-11-26.md)
covers «its electronic publications on its official site»; the book was missing there when [letter 01d](../permissions/letters/01d-king-fahd-complex-tajweed-muyassar.md) was written. By §6.10
one authoritative source that covers the matter and permits its use is enough. So F6 need not wait for everything else: the book verbatim, whole, unchanged. ☐ To settle first: a short line to the
Complex that cutting it into pages is not «a modification», and the author's yes to download it.

| Source | Verdict | Why |
| --- | --- | --- |
| «التجويد الميسر» | **First** | above |
| Quran Foundation, Uthmani Tajweed | **Second, a study only** | 18 kinds of marks; our agreement and weekly sync cover it. 1,998 of 6,236 ayahs are written as ours; the others seen differ by the coding of a few letters, so a mark must be matched word by word, never moved by guess. Colouring waits for a reviewer, or for what the source itself permits (§6.10) |
| Quran.ws | **Not now, watch it** | Its front page says «reviewed by specialists»; its own rules file marks 29 of 201 rules as needing a review and 11 as disputed, and no reviewer is named. The marks are measured on a text whose origin it says is unknown; 40 of 6,236 ayahs are written as ours |
| cpfair | **No** | Its page says it is not maintained |
| IslamOnline, the Maqraa | **Not checked here** | At most a link, after a look at each |

**An adult's way to the teaching recordings:** eight of them are in the player already, one with a file for each ayah (al-Husary); F4 opens only from Kids. A door from F6 and from the recitation is small work.

## 6. The rest, against what exists

| Proposal | Verdict |
| --- | --- |
| RT-23: 1, 3 – 6, 9, 10, 12 – 14, 16 | **Already** built |
| 17 (reading width) and what is new in About | **Already** made by «design», waiting for the author's yes |
| 8 player · 11 first launch · 19, 25 (times and reading first) · 7, 20 (what is chosen) | **Yes**, in this order, each shown before and after |
| 15 | **Yes**: no tint when the word is unknown |
| 21 – 24, 27 | Later, small |
| Shorter settings, distraction-free reading, shortcuts on the home | Later |
| Other fonts for reading | **No**: R25 is decided |
| Splitting long files | Only when one is next changed (`RT-22`, B6) |
| «المتشابهات» | **Yes, a study**: the Quran Foundation's sync lists a resource of them, beside what we take already |
| «رحلتي مع القرآن», «مكتبتي» | Later: most of it is there (khatma, hifz, notes, places in books); gathering, not a new section |
| Comparing tafsirs, word by word, paths of knowledge, new Muslims | **Already**, in part: seven tafsirs beside an ayah, the word sheet, sixty-six subjects, F40 |
| Atlas, tree of scholars, encyclopedia of terms, the circle | Later, after the phones |
| The scores | One reader's opinion; no work follows from them |

## 7. The order, and who does what

One owner for each; nobody edits another's files; each step has its test; the author says yes to each new scope.

| # | Work | Who | Before |
| --- | --- | --- | --- |
| 1 | What a visitor keeps is never lost (§1) | review and production | the trial |
| 2 | The policy told exactly (§2); the search says when a place did not answer (§4) | review and production | the trial |
| 3 | 17 and About, then 8, 11, 19, 25 | design | the release |
| 4 | «التجويد الميسر»: read whole, then the plan of its pages; the adult's door to the recordings | features (the look: design) | the release, if he agrees |
| 5 | The city (§3) | review and production; the list prepared by ChatGPT, its Arab names read by features | the release |
| 6 | The lighter search | review and production | after the trial |
| 7 | «المتشابهات» and the tajweed marks: a study of the source, no code | ChatGPT, reviewed by features | later |
| 8 | The losses of §1 tried again by someone who did not write the repair; the checks by hand on a phone, Safari and Firefox | ChatGPT writes, the author holds the phone | the release |

**Practice.** A test that fails first, for every case of §1 · the real size and time before and after, on the built site · a slow network and an old phone · the result of GitHub read after each push ·
no import and no new table without the author.

## 8. What the author decides

1. Steps 1 and 2 begin. 2. Loading a file: «add» as the first choice, and both texts kept when a note differs. 3. What is written beside the cities of Palestine.
4. «التجويد الميسر»: downloaded and read now, and the line to the Complex. 5. The city before the public release, or after.
