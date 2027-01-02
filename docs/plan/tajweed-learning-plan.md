# Learning recitation and tajweed · proposal (ChatGPT)

[Review](product-review-2027-01-02.md) · [F6 curriculum, §8.7](../product/feature-notes.md) · [Sources](../data-sources/sources.md) · [Permissions](../permissions/README.md) · [Phase 5](backlog.md)

**Decision sought.** Should adults have a direct way to use the existing teaching recordings while formal lessons remain under review? Which candidates should the content team investigate? This document supplies leads and acceptance checks. No source has been imported or cleared by this review.

## What a visitor can do before a lesson is cleared

In the reviewed web catalogue, `src/app/shared/constants/sections.ts` sends F4 (teaching mushaf) to Kids. F6 leads to a waiting page. The existing Kids component begins at surah 78. The recitation player already supports ranges and repeats. Review coverage at the level of an individual recording. A complete surah catalogue does not establish per-ayah timing or permission to extract clips.

**First proposal.** Give «المصحف المعلّم» an adult entry alongside the existing child path. Offer it from F6 with a clear distinction between available listening and lessons waiting for permission. Do not label an unreviewed course as complete.

1. Choose a teacher recording, riwayah, surah and supported passage. Check the recorded catalogues for al-Husary, al-Minshawi and Ayman Suwayd. Only offer the combinations that exist and may be used.
2. Listen to a full ayah, leave a user-selected interval for repetition, repeat or move ahead. Account for recordings that already include repetition. Avoid doubling the pause. Keep practice speed optional and return to the original speed easily.
3. Preserve the exact audio attribution and the displayed text. Keep a local practice position with an explicit reset. Reuse the reader’s return link. Do not record the visitor, score pronunciation or claim certification.
4. If only continuous audio is available, offer that honestly. No estimated word boundaries or fabricated examples. A missing lesson can link to the authorised recording, a published external reference or the teacher route below.

**Acceptance.** A new adult can start from «التجويد» without choosing a child profile. Test a single ayah, a range, last ayah, interrupted playback, source change, mismatched riwayah, unsupported timing and a return after closing the page. No double pause, skipped word or hidden change of recitation. The child experience remains available.

## Sources to investigate

Checked as leads on 2 January 2027. Recheck the official terms and edition at the time of adoption. The right to link, copy, adapt, cache, distribute, translate and publish recordings must be considered separately.

| Candidate | Why it may help | Next check |
| --- | --- | --- |
| [King Fahd Complex developer platform](https://qurancomplex.gov.sa/quran-developer-platform) | Lists «التجويد الميسر» as a Word file of 177.4 KB with a published SHA-256. A candidate for verbatim lessons. | Keep letter 01d open. Confirm scope for dividing the book, quoting examples, attribution and distribution. Verify the exact file against the register after approval. |
| [Quran Foundation Uthmani Tajweed](https://api-docs.quran.foundation/docs/content_apis_versioned/4.0.0/quran-verses-uthmani-tajweed/) | Returns markup identifying rules in its own text. [Content Sync](https://api-docs.quran.foundation/docs/tutorials/content-sync/getting-started/) documents word-level Uthmani Tajweed. | Review the [storage and refresh rules](https://api-docs.quran.foundation/docs/tutorials/faq/) and the developer agreement. For supported stored resources use Content Sync as required, with updates at least every seven days when connectivity permits. Audio URLs and permission to retain recording files are separate matters. Keep licensed payloads out of public repositories. |
| [Quran.ws annotations](https://github.com/quran-ws/quran-tajweed) | At inspection the project described 197 authored rules, 179 producing spans and 175,901 spans, with Hafs editions for 1405 and 1441. It reports specialist review, CC BY 4.0 data and MIT tools. | Prioritise a source audit. Establish who reviewed which version, provenance, edition-specific offsets and upstream rights. A software licence cannot settle the status of every underlying edition or scheme. |
| [cpfair annotations](https://github.com/cpfair/quran-tajweed) | Hafs positions in Unicode code points. The project declares CC BY 4.0 for the data. | The author ties the offsets to a Tanzil copy from about April 2017 and warns about later encoding differences. Use for comparison only unless correspondence is independently proven. Never apply old positions to the shipped text by assumption. |
| [IslamOnline practical lessons](https://quran.islamonline.net/tajweed) | A structured audio course by Sheikh Sabri Muhammad al-Kilani. | Review the lesson and audience before linking. Request permission before hosting, cutting or embedding recordings. |
| [Maqraa of the Two Holy Mosques](https://maqraa.prh.gov.sa/ar) | A teacher-led route for recitation, memorisation and tajweed. | Verify current availability and enrolment. Clearly mark any external handoff. Do not transfer the visitor’s notes, progress or recording. |

Keep the two classical texts «تحفة الأطفال» and «المقدمة الجزرية» as candidates from identified editions. The [existing sources plan](../data-sources/sources.md) treats the teaching and figures of «التجويد المصور» as references. Do not reproduce copyrighted teaching material or diagrams without rights. Preserve the application’s rule against advertising and third-party tracking.

## Second proposal · source-led lessons

Use the full §8.7 curriculum as the reference. The levels below are navigation proposals for a qualified teacher to assess. They are not lesson text.

| Level | Proposed navigation |
| --- | --- |
| Foundations | Letters, vowels, articulation and listening |
| Beginning | النون الساكنة والتنوين، الميم الساكنة |
| Intermediate | المدود، الغنة، القلقلة |
| Advanced | صفات الحروف، التفخيم والترقيق، الإدغام |
| Further study | الوقف والابتداء and the remaining approved topics |
| Texts for study | The two classical texts, each under its own author, edition and references |

Require source, edition, locator, licence, language, verified passage references, recording and review state per lesson. Include a mnemonic only where the chosen source supports it. Preserve attribution and any named published translation. A missing translation remains visibly unavailable. Train no model on these materials and publish no agent-written religious explanation. Follow AGENTS §6 for approval by a qualified reviewer or a single authoritative source covering and permitting the use. Questions requiring judgement go to an authorised teacher with an ijazah.

## Third proposal · optional guidance beside the ayah

The visitor chooses a rule or taps a word. Show the verified location, rule name, approved verbatim explanation, authorised audio, linked lesson and other reviewed examples. Start with a single rule visible. Offer all approved rules, an accessible non-colour cue and an explicit off state. Keep ayah actions, reading, copying and the printed layout available.

**Data boundaries and proof.**

- Keep Quran content read-only. The current shipped source, edition, riwayah and checksums remain authoritative. No replacement, normalisation or retyping to make an external offset fit.
- Store candidate annotations separately with source version, riwayah, verse ID, exact source coordinates and their units, rule ID, review status and supporting reference. Before a database change Claude should propose the tables and columns for approval under the working rules.
- Start with a small review sample spanning different marks, boundaries, pauses and overlaps. Compare approved editions independently. Count exact matches, mismatches and uncertain positions. Reject ambiguous spans and never silently shift an annotation to a nearby letter. No release by majority vote between data sets.
- Preserve grapheme clusters, combining marks and word shaping. Verify that concatenating the displayed text before and after highlighting gives the original content, including copying and screen-reader output. Keep printed page glyphs untouched. Begin with flowing text if the printed face cannot be marked reliably.
- Test the full approved coverage against edition and source fingerprints, day, night, Mountains, all palettes, zoom and assistive technology. Include incompatible recitations, absent audio, unsupported scripts and withdrawn corrections. Suppress the affected layer when the edition changes pending verification.
- Keep the existing source report channel. A rejected annotation or missing source leaves a readable ayah and an honest unavailable state. The author and qualified content reviewer choose when a pilot can become public.
