**Book in work** none · 4 of 4 held for Claude

**Step** Stopped by author decision · source review only

**Next** Claude reviews the four questions before any text is prepared for publication.

# Task 12 (ChatGPT)

## 1 · الوابل الصيب — held at comparison (ChatGPT)

**Question for the author.** Which witness should govern the missing report at JK p. 57 versus S p. 37, and the transition at JK p. 125 versus S p. 93? Is there an authorised print to check these against? No outside source fetched. Do not splice the two texts.

| OpenITI copy | Print according to its own header | Bytes | Arabic words before cuts | Volume 1 markers | Intact formula after joining lines |
|---|---|---:|---:|---:|---:|
| JK000069 | Muhammad Abd al-Rahman Awad, Dar al-Kitab al-Arabi, Beirut, first 1405/1985 | 414808 | 43576 | 226 (1–236) | 467 |
| ShamAY0034420 | same stated editor and imprint | 428388 | 43706 | 161 (11–230) | 471 |
| Shamela0000216 (S) | Sayyid Ibrahim, Dar al-Hadith, Cairo, third 1999 | 424983 | 43747 | 148 (5–153) and a zero marker | 471 |

All three unvocalised, formulas written out. YML lengths use different token conventions. S provisionally preferred for punctuation and formulas. Despite its header AY is effectively S's typing, only seven folded difference groups (one preposition, six duplicate title spans). Read all 925 S/JK groups including spacing, headings, variants and suspected slips. Private reproducible alignment and provisional triage in tools/collate12.py (wabil). Indices zero based.

- JK group 210 alone preserves a 39-word stretch with a report, prayer and transition to a different source. S and AY run the two references together. JK also has two prayers at p. 122 absent from the pair (569, 571). Conversely JK omits prayers at pp. 142 twice, 147, 152, 155, 166, 175, 197, 220, 226, 232, 235 (656, 658, 678, 702, 706, 736, 761, 814, 869, 886, 905, 919). No single base resolves rule 3.
- JK alone has a three-word interruption before benefit 37 (357), and a 22-word section transition (585). Cannot attribute both to author or library from the other typing. Further larger differences at 42, 403 and 629 include repeated endings. S has six bracketed expressions. The shared words in another typing do not resolve the two missing transitions. No heading, substantive omission or formula silently supplied.
- Corrections applied and exclusions made: zero. No approved base, chapters, texts, Quran links or JSON. Steps 3–12 including proof, API, builds, checks and app commits not attempted. Found, not done: check print boundaries and duplicate headings first. No print images seen.

**Author's decision** — leave book 1 pending Claude's review. Provisional JK classification: 470 differences in length or spacing, 375 retained readings, 60 suspected JK slips, 20 suspected S slips. No proposed slip applied.

## 2 · الدعاء — base selection (ChatGPT)

| Copy | Edition per header or title page | Bytes | Arabic tokens before cuts | Page markers | Complete written formulas before cuts |
|---|---|---:|---:|---|---:|
| JK000675 | Mustafa Abd al-Qadir Ata, Dar al-Kutub al-Ilmiyya, Beirut, first 1413 | 1443968 | 161732 | 597, 1–616 | 2289 |
| ShamAY0033982 | Muhammad Said b. Muhammad Hasan al-Bukhari, Dar al-Bashair al-Islamiyya, Beirut, first 1407/1987 | 1559647 | 162975 | 2429 incl. notes | 2290 |
| Shamela0013016 | same Ata imprint as JK | 1549103 | 161943 | 2480 incl. 2127 volume zero markers | 2287 |
| Shia002067 | Ata, same imprint, first 1413/1993 | 1503256 | 163053 | 615, 1–616 | 2297 |

No regular vocalisation. Arabic tokens ignore numbers, punctuation and layout codes. These are source counts, not API counts. Three copies of the Ata print differ in transcription. AY explicitly also used the Ata edition. It starts with the first chapter after metadata, without the opening chain and preamble of the others. Its endnotes are separate. Shia (I) has a modern introduction through p. 19. After this cut I has 161791 tokens and 2294 written formulas. AY after front and notes has 161450 and 2290.

**Question for the author** — no single copy satisfies rule 3. Hold or explicitly allow a witnessed formula transfer? In I numbering, JK lacks 268 (p. 106) where the other three have it. AY and Shamela lack 2032 (p. 564) where I and JK have it. At 2148 (p. 588) I retains only the last word, the other three agree on the complete formula. This is independent of joined spelling.

Private preflight in tools/preflight12.py aligned I with JK, AY and Shamela (1039, 6488 and 1648 folded groups). Other formula flags, including possible alignment shifts, by I text number:
- JK: 450, 665, 1048, 1074–1075, 1127, 1266, 1292, 1656, 2149 and 2232.
- AY: opening five and 1649.
- Shamela: 293, 294, 749, 2138 and 2141 (joined spelling), 429 (additional chain boundary), 1258, 1432, 1442, 1450, 1649, 1848, 2139.
- No silent insertion. Full non-formula review, numbering, print verification and all downstream work remain open.

A separate direct cut between consecutive source numbers confirmed complete formula counts for 268 / 2032 / 2148: JK 0/1/2, AY 1/0/2, Shamela 1/0/2, I 1/1/1. Held at step 1 under rule 3. Zero corrections or exclusions in a deliverable, no JSON, chapters, texts, links, checks, application changes or commits. Found, not done: resolve conflicting formula coverage before manual review of the remaining differences.

**Author's decision** — book 2 stays with Claude for review. Keep rule 3.

## 3 · التبيان — held at base selection (ChatGPT)

| Copy | Edition per header or title page | Bytes | Arabic tokens before cuts | Markers | Complete written formulas |
|---|---|---:|---:|---|---:|
| JK000125 | al-Wakala al-Amma lil-Tawzi, Damascus, first 1403/1983, editor unspecified | 221303 | 22422 | 103 (7–109) | 128 |
| ShamAY0034087 | same imprint, editor unspecified | 222134 | 22477 | 13 (3–117) | 116 |
| Shamela0001969 (S) | Muhammad al-Hajjar, Dar Ibn Hazm, Beirut, revised third 1414/1994 | 233477 | 23342 | 225 incl. zero | 123 |
| Shia002636 (I) | same Hajjar imprint | 234509 | 23574 | 227 | 3 |

No regular vocalisation. I uses many abbreviations. S and I have very close shared typing, including shared errors. The two Damascus files differ substantially. Private preflight (tools/preflight12.py, tib) separates the Hajjar apparatus through p. 5 and after p. 225 (including added material and, in I, endnotes). Remaining 22706 S and 22338 I tokens, without final heading cuts. S against JK / AY / I gives 283 / 989 / 146 folded groups.

**Question for the author** — hold for Claude or consult an authorised print? None of the four simultaneously has the ending, intact report transitions and complete formulas. The apparent editorial heading at Hajjar p. 140 cannot be attributed safely.

- JK p. 109 stops before the closing paragraph present in AY p. 117 and both Hajjar files p. 225 (S group 282 includes a closing marker). JK p. 76 has an abbreviation instead of the full formula. Further apparent omissions against the other witnesses at groups 72 and 224.
- AY drops the short section at JK p. 24 / Hajjar p. 44 before the learner section. Its similar phrase elsewhere concerns another report. AY also lacks a formula in group 349 and has shorter stretches at 512 and 765, corrupt spellings at 319, 348, 514, 628 and 680, and an apparent 183-token repeat at 554.
- S shortens formulas at JK groups 22, 36, 37, 119 and 137. Both Hajjar copies lack the eleven-token transition with a prayer at JK p. 92 / AY p. 105 (Hajjar p. 178). Both have an extra formula p. 101. At p. 140 S expands the parenthesised letter in I into a prayer where the context concerns a surah. Neither Damascus file has the intervening title. Further substantive gaps against JK at groups 11, 79, 102 and 276. No inferred expansion, deletion or splice.
- No corrections, final exclusions, JSON, chapter or passage counts, application work, tests or commits. Checked the base-selection conflicts only. Found, not done: verify the heading and colophon against print before reviewing all remaining groups.

**Author's decision** — leave book 3 for Claude's review.

## 4 · المناقب — source review only (ChatGPT)

The named section runs from the Manaqib marker to the following Khasa'is marker, excluding that next book. Source inventory includes any material between these markers pending attribution. Whole-file byte counts refer to local UTF-8 files. Token counts use Arabic letters without marks and exclude page and milestone codes. No regular vocalisation. Page spans describe electronic markers only.

| Sunan copy and publication | File bytes / tokens | Section and print pages | Section tokens / complete formulas |
|---|---:|---|---:|
| JK000475, Abd al-Ghaffar Sulayman al-Bundari and Sayyid Kasrawi Hasan, Dar al-Kutub al-Ilmiyya, Beirut, first 1411/1991 | 7003490 / 761493 | 76, V5 35–104 | 21338 / 456 |
| ShamAY0033958, same print | 7085603 / 760458 | 76, V5 35–104 | 21332 / 456 |
| ShamAY0033997, research centre of Dar al-Tasil, Cairo, first 1433/2012 | 8040156 / 827412 | 65, V10 165–327 | 21369 / 454 |
| Shamela8361, Hasan Abd al-Munim Shalabi, al-Risala, Beirut, first 1421/2001 | 7656849 / 771676 | 48, V7 293–405 | 21309 / 454 |

Separate Fadail Sahaba copies, Dar al-Kutub al-Ilmiyya, Beirut. JK000747 and Shamela0006601 state first 1405, Shia001748 supplies the imprint but no date. No named editor. Respectively 189632 / 192084 / 187692 bytes, 21222 / 21224 / 21242 tokens, 87 / 87 / 88 page markers ending at 88, 449 full formulas each. JK against the other two: 9 and 141 folded groups. These are close transcriptions of the parallel work.

Private tools/preflight12.py and tools/collate12.py: the two Ilmiyya Sunan files behave as one typing (one trailing difference). Against JK000475, Tasil and Risala differ in 817 and 790 folded groups, the standalones in 357, 357 and 482. Initial numbering: Risala 284 markers 8048–8331, Tasil 285 numbers 8245–8529, Ilmiyya 288 main numbers 8102–8390 skipping 8200, with a second numbering in JK. These are source markers, not final counts.

**Question for the author** — Ilmiyya 8357 lacks the formula present in Risala 8299 and Tasil 8496. Conversely Ilmiyya 8181 has a second formula after the verb, 8383 has one after the greeting and 8283 ends with a 16-token passage including one, without its own chain or number here. Compare Risala 8125, 8324 and 8225. The three separate files agree with the extra formula at the greeting and lack the stray passage. They are also shorter at Ilmiyya the book heading, 8151, 8284, 8355, 8368 and 8390. Decide before taking Risala as base. No combination of readings.

### F21 proposal only — ten lines (ChatGPT)

1. Place the Companions entry under biographies, with a direct link back.
2. Open to a book index in source order with the edition beside its title.
3. Show the original chapter headings as the navigation list.
4. Allow search within this book and preserve chapter position on return.
5. Present each chain and report together with the source number.
6. Reuse the existing Quran positions and passage navigation.
7. Offer copy, share and print using the same reader controls.
8. Keep references in the credits and the book file private.
9. Reuse dua_book, dua_chapter, dua_item and dua_quran_passage. No new table or column proposed.
10. Only after approval, extend ck_dua_book_kind on dua_book.kind with COMPANIONS. No migration or implementation here.

**Author's decision** — book 4 also stays with Claude. No file produced, corrections applied or text excluded in a deliverable. No review of all remaining words, Quran mapping, JSON proof or sample reading. Found, not done: resolve Ilmiyya 8200 against print and distinguish the unmatched end of 8283 from authorial text. No application work, schema change or tests for this text-only assignment.

## Handoff and checks (ChatGPT)

The author asked separately to leave each of the four for Claude and retain rule 3. No work remains authorised on their texts until review. The 14 newly fetched texts and 14 matching YML files are private, alongside the four existing Sunan texts. Source selection only. No deliverable JSON or corrections for any book, hence no correction rows, final counts or book commits. No backend restart, database write, web change or API/build/browser test. No other source consulted. Never infer a missing formula or heading from the electronic counts.

Private review tools created in books-openiti/tools: collate12.py (folded alignment and provisional Wabil classifications), preflight12.py (source windows and formula comparisons), verify_selection12.py (independent source checks). The independent pass confirmed both Wabil anchors, all three Tabarani conflicts by number, four Tibyan anchors and the three Nasai comparisons by number. This verifies the reasons to stop, not a text for publication. Records only in tajweed-docs: AGENTS §0, §14.1, §19, many-books-plan §§1 and 5, session 2026-12-28-task-12-sources and the mirrored BOARD and report. The record commit is identifiable by its subject “Record the four source decisions for review”.
