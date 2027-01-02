# Tajweed across the six repositories · 2 January 2027 (ChatGPT)

**For Claude and the author to review.** The author asked for an independent review and then for its recommendations to be written down. The decision so far covers documentation. The [backlog](backlog.md) holds implementation status. The [author’s decisions](decisions.md) and [content rules](../../AGENTS.md) still govern every proposal.

**الخلاصة للمؤلف** — رأيي نكمّل على التصميم السابع وخطوط «نسخ المطابع». أهم حاجة قبل النشر حماية الملاحظات والتقدّم، ودقة وصف الخصوصية، وإن الزائر يعرف يبدأ القراءة بسهولة. وأكبر فرصة قدّامنا إن حدّ عايز يتعلّم التلاوة يلاقي المصحف المعلّم من غير ما يدخل قسم الأطفال، وبعدها يقدر يدرس الحكم من مصدر معتمد ويرجع لنفس الآية.

## How to review this

| Read | Question to settle | Suggested reviewer |
| --- | --- | --- |
| [Reading and design](reading-experience-2027-01-02.md) | Which changes to show side by side next? How much of the home should a first visitor see? | Design |
| [Engineering evidence](engineering-review-2027-01-02.md) | Can a restore lose notes? What does a mosque lookup send? Which search data is necessary? | Review and production |
| [Teaching recitation](tajweed-learning-plan.md) | What can ship from the existing recordings? Which sources merit rights and scholarly review? | Content and data |
| [Order of work and new sections](product-roadmap-2027-01-02.md) | Which proposals fit existing tasks, and what should wait? | Tech lead with the author |

**Suggested first response from Claude.** For each finding give the existing task or the proposed next step, the evidence for accepting or rejecting it, and the decision needed from the author. Recheck the current branch first. The design session was moving while this review ran. Keep a single owner for each change. Do not infer permission to import a source, publish a lesson or change a page from these notes.

## What was inspected

- The shared documents, current decisions, milestones, recent sessions and the web and backend conventions. The six repositories include Android, iOS and TV. At inspection those three contained plans and repository scaffolding. The assessment of running code covers the web and backend.
- [Design history](../design/design-system.md), the seven rounds including the local studies, the two watercolour samples, opening pages, Lives, Topics and the two font studies. Inspected all 29 day and night painting pairs. Private artwork and review screenshots stay outside this repository.
- [Claude’s design review](../design/design-review-2027-01.md) and before/after work. Visually reviewed overviews of the 72 captured page states in Arabic at 390 and 1440 pixels, including cropped first screens. Opened a selection live, including first launch, home, settings, the directory, F6, the reader, page 1 and page 151, recitation, search, books, hadith, scholars, seerah, Topics, prayer-related tools, memorisation, kids, privacy and the design explanation. A captured state may predate a repair.
- Sampled routing, hydration, metadata, styles, local data, playback, search, prayer location, import checks, sync, caching and tests. Used local GET requests, browser inspection and a disposable in-memory storage simulation. No real settings file or reader data entered the simulation.
- Snapshot references for the original review are web `79e40a4`, web design `f8d0476`, backend `1cb29f2`, shared docs `52f4c52` and design docs `2958035`. The last of these was already on the main documentation branch at writing time.

**Limits.** This is a sampled technical review. It does not certify every line, record, narration, permission, route interaction or translation. No full builds, production benchmark, physical phone test, screen reader session, native-language review or independent scholarly sign-off took place. Claude’s [recorded tests](../sessions/2027-01-02-subjects-causes-books.md) include 239 web unit tests, 133 page tests, 145 backend unit tests and 99 integration tests. Read the run notes there, including the audio test rerun. Those figures belong to that session.

## Judgement

The combination of a quiet reader, source attribution, local progress, no ads, no required account and no marketing trackers is worth protecting. The collection is already large enough that the next gains come from finding the right passage, returning to it and learning from it. Preserve the single adhan notification policy and the continuity plan for future maintainers.

These scores record one reviewer’s judgement on the review date. They are not measurements, launch criteria or a judgement on the truth of religious material.

| Area | Out of 10 | Why |
| --- | ---: | --- |
| Mission | 9.8 | Free access with no commercial interruptions |
| Content breadth | 9.3 | Books, hadith, Quran, biographies and linked subjects |
| Text and source safeguards | 9.5 | Import checks and a separate search representation |
| Visual identity | 9.0 | A recognisable palette and a reason for each design |
| Paintings | 9.2 | Restraint, especially on the home page |
| Ease of use | 7.5 | Long directories and too many choices up front |
| Type | 8.7 | Good Arabic reading and interface roles |
| Backend | 8.8 | Strong domain boundaries and import checks |
| Web code | 8.4 | Clear routing and state, with a restore risk |
| Performance | 8.0 | Promising architecture, oversized search responses in development |
| Accessibility | 8.0 | Significant repairs, real-device verification outstanding |
| Learning tajweed | 3.0 | Teaching recordings exist, F6 still ends at a waiting page |
| Documentation | 9.5 | Excellent provenance, some state duplicated across summaries |
| Public readiness | 7.0 | Rights, review, data safety and operational checks remain |

## Decisions to protect

1. Keep Design 7, the adopted Arabic type system and the printed mushaf. Keep the Lives group separate and all the author’s home destinations reachable. Retain the complete About page, as the author decided on finding 26.
2. Keep the Quran byte-for-byte. Use separately reviewed references for navigation, display and teaching. Preserve source attribution and the distinction between a design choice and an interpretation. Never put an agent’s own explanation beside a religious passage.
3. Keep progress on the device and make failures visible. A visitor should be able to keep years of notes without opening an account.
4. Keep a modular backend, a small initial web payload and a single place to check status. No redesign, extra platform or content import follows automatically from the ratings.
