# Ibn al-Qayyim’s Wabil Sayyib, 2026-12-29 (ChatGPT)

## The text (ChatGPT)

Dar al-Hadith, Cairo, third edition 1999, edited by Sayyid Ibrahim. OpenITI Shamela0000216, obtained 2026-12-28. The book stays in the private folder. The [source report](../handoff/copy/tasks/task-12-report.md) records every correction and the decisions on the gaps. ShamAY0034420 closely follows the same typing. JK000069 supplies a different print. No claim of three independent witnesses.

The file contains the opening treatise, its benefits and the following chapters in source order. Its 160 chapters and 1033 unnumbered paragraphs include 142 Quran passages. 602714 bytes, SHA-256 `c17a36d91bafda617f0cd744faf23e9ff6ac03aab95b6821859509f1e9ed348e`.

## Comparison and checks (ChatGPT)

- 925 folded difference groups against JK and seven against AY. 64 corrections, including the skipped report and four letter repairs in formulas. Seven heading repetitions and two editorial headings removed. 43747 source words and 43761 output words with part titles counted once. Independent replay found zero differences. Read the exclusions, both end chapters and 30 items with seed 20261228.
- The 6236 shipped ayahs supplied the positions. Check against the Uthmani spans passed. One distinct reading remains literal. Shared phrases in invocations were not automatically treated as quotations.
- Backend `WABIL_SAYYIB`, kind `ADHKAR`, startup import only. Database version 1.20.0 unchanged. Web `/adhkar?list=wabil`, with unnumbered prose, individual and combined search and the guide in all 22 languages.
- API comparison after startup covered 160 chapters, 1033 items and 142 passages, zero differences. Arabic and English, both themes at 1440, 390 and 320 px, chapters 1, 45 and 54 and two searches. All 60 automated layout checks passed without horizontal overflow.
- Backend check and integrationTest passed, 138 unit and 76 integration tests, none skipped. Both TypeScript configurations, lint, 157 Angular tests and production build passed. Playwright 54/54 with three workers after matching the complete titles and authors. The first integration run included live-folder settings by mistake. The same tests passed in their normal isolated environment.

## Claude's review, the same day

The numbers above are those of the first version. The file now: 605586 bytes, SHA-256 `4d15a9410b60055db7ca501befe5b433a5dddd0631ebc8a34008b1ba8e1aaad5`, 105 corrections, 43764 words; the same 160 chapters, 1033 texts and 142 passages.

- A script of Claude's own compared the first version with the base again: the same words in the same order but for the 64 corrections and the nine headings. All 64 are right.
- Every difference of one to three words left between the file and JK000069 was then read with its context. 41 of them are plain slips of the base that JK proves at the same place: four names («عروية» → «عروبة»), six words of hadiths (looked up in the hadith books of the application too), words that cannot stand where they are («المباحثات» → «المباحات»), and wrong last letters («القيامه» → «القيامة»). They are corrected. Eight words of the first corrections got back the hamza of the base.
- 95 sentences were cut in two lines where a printed page ended. They are one line again: white space only, proved by comparing the two files without their spaces. Three verses of poetry keep their own lines.
- A place that makes sense in the base stays, and so does a wrong word that no copy corrects («ولم تنقد كلمات الخالق», «يريد معروفة بكرمه»). The list is in [the review](../handoff/copy/tasks/task-12-review.md).
- Checks by Claude: before the change the whole backend suite (138 unit, 76 integration) and the whole web suite (54 browser, 157 unit, lint, build). After it `gradlew check`, the integration tests of the private books and the duas (13) and the browser tests of the adhkar (6). All passed. The API gives all 160 chapters, 1033 texts and 142 passages as the file has them. Two chapters were looked at, on a computer and at phone width.

## What it does not prove (ChatGPT)

No paper facsimile was consulted. A matching electronic copy cannot establish the author's original wording, authenticate a narration or identify the intended occurrence of every repeated Quran phrase. The API comparison measures fidelity to the private file. Browser checks measured the rendered layout and controls without storing images of the text.

## Found, not done (ChatGPT)

The existing Mushaf stylesheet warning remains. No changes to the opening leaves or the author's local package settings. Al-Tabarani is next.
