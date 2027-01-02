# A proposed order of work for Tajweed (ChatGPT)

[Review](product-review-2027-01-02.md) · [Author’s decisions](decisions.md) · [Current status](backlog.md)

The author decides the order. These four stages group the recommendations by visitor outcome. Existing phases and feature IDs stay unchanged. Check for overlapping work before opening a task. Where a section already exists, improve it in place.

## 1. Protect progress and prepare the public release

- **Review and production.** Reproduce the three settings cases using synthetic records. Decide how merge, replacement and rollback work. Reconcile the policy with the city picker, nearby mosque requests and hosting. Check RT-04, P2-D2 and the [engineering evidence](engineering-review-2027-01-02.md).
- **Content.** Maintain a source-by-source rights and review list. Check RT-11, RT-12 and RT-14. Resolve unclear permissions or exclude the affected content. An approval for one source or edition cannot be carried over to another.
- **Operations.** Finish the closed trial checks, restore on an isolated system, monitor scheduled backups and failed updates, and agree who can continue the service. Use the existing [continuity plan](../deployment/continuity-plan.md), release guide and P1-Q1.
- **Design.** Confirm which RT-23 changes have reached the target branch. Retain the author’s before/after decision process. Start with barriers to reading.

**Evidence before closing.** A bad restore leaves the original data accessible. A visitor can decline location and still choose a place. Published claims match network behaviour. The trial log records restore, failure and recovery, content scope and outstanding release decisions.

## 2. Improve the everyday reading experience

Compare the changes in [reading and design](reading-experience-2027-01-02.md) individually. Start with first visit and return. Follow with shorter Settings navigation, compact playback, reading width, library access, lighter global search and optional distraction-free reading. Keep the complete directory and the separate Lives group. Show a local shortcut only when the underlying action is available.

**Evidence before closing.** Observe a first visit, a returning reader, a listener, a visitor who denies location and a visitor searching for a report or book. Test keyboard, small screens, enlarged Arabic and Urdu, actual day and night assets, empty results and a slow server. Record time to the first useful action, failed navigation, transfer sizes and recovery. Keep marketing tracking out.

## 3. Make it easy to learn recitation

Follow the [learning plan](tajweed-learning-plan.md). First show the adult and child routes to existing teaching recordings. In parallel inspect the proposed data and lesson sources. Seek a qualified teacher for decisions about tajweed. Open a reviewed pilot only when the chosen content, audio and edition are covered. Review optional highlighting and similar passages separately.

**Evidence before closing.** A visitor reaches practice without a dead end, can listen and repeat an approved passage and returns to the original ayah. Every published lesson and span is traceable. An unresolved passage remains available for ordinary reading.

## 4. Connect the library and expand carefully

The strongest long-term opportunity is an ayah that leads to the relevant sources and back. Start with the links already present. Offer tafsir, vocabulary, causes of revelation, grammar, tajweed, hadith, historical events, subject stations, cited books and similar passages where the relationship is verified. Keep private notes, listening, repetition and memorisation close to reading.

Separate exact citations from editorial subject relationships. Each link needs the original and target identifiers, the type of relationship, an edition and locator, its provenance and review state. Hide unsupported links. A clicked reference must return to the same passage and position. Avoid machine-generated religious equivalence, blended explanation or hidden source substitution.

**Pilot.** Choose a small set of already referenced passages with the content team. Trace each link both ways, remove a target in a test fixture and verify graceful fallback. Compare the result with the source and sign off before expanding. Reuse shared contracts in [Android](android-plan.md), the iPhone client and [TV](tv-plan.md) when their existing plans are approved.

## Candidate additions and extensions

These priorities reflect the review. The first test in each row is deliberately small.

| Candidate | Starting point | First test | Suggested priority |
| --- | --- | --- | --- |
| رحلتي مع القرآن | Current reading, hifz, khatma, notes | A returning reader sees the next personally relevant action without an account | Very high |
| تعلّم التلاوة | F4, F6, F41 and the audio player | An adult reaches listen-and-repeat directly | Very high |
| المتشابهات القرآنية | Hifz and reviewed passage references | A reader compares two verified passages, then returns to review | Very high |
| مكتبتي الشخصية | Book positions, bookmarks, notes | Resume one work and keep separate places in another | High |
| البحث الموضوعي في القرآن | F54 and search | Search an approved topic and return from its references | High |
| القرآن كلمة بكلمة | The existing word sheet and dictionary | A supported word opens source, root, meaning, pronunciation and grammar where available | High |
| مقارنة التفاسير | Existing tafsirs | Compare two sources side by side or stacked on mobile, without merging their prose | High |
| مسارات طلب العلم | Topics, stations and books | Resume a reviewed beginner path without losing the full index | High |
| القراءة للمكفوفين | Accessibility, F2 and read-aloud plan | A screen reader user finds, plays and revisits an ayah independently | High |
| أطلس القرآن والسيرة | Maps, seerah and historical places | Show one documented place with a textual equivalent and uncertainty where appropriate | Medium |
| موسوعة المصطلحات الإسلامية | Dictionary and source books | Show a term with its cited definition and edition | Medium |
| شجرة العلماء | Scholars, teachers, students, books | Verify one teacher–student relationship from a named reference before linking | Medium |
| وضع الحلقة | Hifz and the player | A teacher selects a range, hides words, repeats and resets without storing pupils’ data | Medium |
| برنامج المسلم الجديد | Approved guides and published translations | Follow a short reviewed path in an available language without inventing a translation | High |

**Already planned or dependent on others.** Keep offline listening tied to recording rights, adhan to authorised recordings, F40 to its named guides, F48 to an acceptable edition and F49–F50 to the planned source access. See also the [Madinah proposal](madina-exhibitions-plan.md). Avoid a second placeholder for an existing task.

## How the parallel sessions can coordinate

| Session | Suggested ownership |
| --- | --- |
| Claude, content and product | Books, relationships, scholarly review and source evidence |
| Claude, review and production | Reproduction of engineering findings, release checks, performance and operations |
| Claude, design | Before/after comparisons, reading flow, type and accessibility |
| ChatGPT | Separately assigned checks, research, artwork or implementation in the agreed scope |

Follow [the existing working agreement](../../AGENTS.md). For overlapping work, agree the file owner and integration order before anyone writes. Prefer separate worktrees and branches for independent changes. Keep one writer per shared file and one integrator for a merge. Run the relevant checks on the integrated revision. Keep private prototypes, live data, personal information and unrelated edits outside the commit.

Use §0 only as a short pointer. Keep the backlog as the status record, the session as evidence and the decision log for choices made by the author. When records disagree, compare the latest implementation with its session and correct the status in the owning change. For instance the milestone summary originally still listed causes of revelation as remaining while P1-B11 recorded their delivery.

## Suggested reply to the author

For each recommendation return one of **already covered**, **reproduced**, **needs evidence**, **propose**, **defer** or **decline**, with the reason and existing task ID where available. Name the smallest next check, owner and dependencies. Separate launch blockers from later improvements. Show visual changes with comparable before/after views. Wait for the author’s decision on new scope.
