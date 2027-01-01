# Repositories, technology and architecture

How the product is built. Each codebase's own `AGENTS.md` is the reference for its code.
Section numbers are those of the parent [`AGENTS.md`](../../AGENTS.md), where this text stood until 2026-12-24. A path in
`code` is relative to the repository.

---

## 3. Repositories and workspace layout

The author asked for one GitHub repository per client and one for the backend. **Public repositories — anyone can
read, only the author can write** (author, 2026-11-16). Names (final unless the author changes them, §18.2 R1):

```
C:\Programming\WorkSpaces\Tajweed - The Noble Quran and Its Sciences\     a plain folder (the workspace), no repository
  CLAUDE.md              one line: imports tajweed-docs/AGENTS.md (not in any repository — recreate it if lost)
  AGENTS.md              for ChatGPT (Codex), which reads the AGENTS.md of the folder it opens: points to
                         tajweed-docs/AGENTS.md and its §1.1 (not in any repository — recreate it if lost)
  .claude\              the workspace's agent settings (launch.json: the design prototypes' local server)
  tajweed-docs\         the documentation repository  -> github.com/tajweedforall/tajweed-docs
    AGENTS.md            this file (parent)            README.md      for human readers
    docs\
    README.md            index of all documents
    plan\                execution-plan.md — every task in detail
    sessions\            one record per working session
    data-sources\        the register of content sources (task P0-12)
    permissions\         permission letters and answers (task P0-13)
    design\              tokens.json, HTML prototypes, Figma link (task P0-11)
    deployment\          hosting and store guides (release track)
    quality\             acceptance runs, iPhone test sessions
    legal\               the privacy policy (release track)
  tajweed-backend\       Spring Boot REST API            -> github.com/tajweedforall/tajweed-backend
  tajweed-frontend\      Angular web application         -> github.com/tajweedforall/tajweed-frontend
  tajweed-android\       Android application             -> github.com/tajweedforall/tajweed-android
  tajweed-ios\           iPhone application              -> github.com/tajweedforall/tajweed-ios
  tajweed-tv\            Television application            -> github.com/tajweedforall/tajweed-tv
```

| Repository | Holds | Does not hold |
| --- | --- | --- |
| `tajweed-docs` (this repository) | **The main picture of the whole product:** this `AGENTS.md`, the detailed plan and task status, decisions, the register of content sources, permission letters, the design (tokens, HTML prototypes, the Figma link and exported screens), hosting and store guides, session records and conversation copies | Application code |
| `tajweed-backend` | The Spring Boot REST API, the database migrations, the content import tool and the untouched source files of the content (Quran text, search text), the OpenAPI contract | Designs, product decisions |
| `tajweed-frontend` | The Angular web application | Content files (it reads the API) |
| `tajweed-android` | The Android application (Kotlin, Compose) with the Quran database shipped inside it | — |
| `tajweed-ios` | The iPhone application (Swift, SwiftUI) with the same Quran database | — |
| `tajweed-tv` (2026-12-31) | The application on televisions: `google-tv/` first, `web-tv/` for Samsung and LG later ([plan](../plan/tv-plan.md)); no code yet | The iPhone's television, which would be part of `tajweed-ios` |

Each application repository also has its own `AGENTS.md`, `README.md` and `docs/` — only about that codebase; anything
that concerns more than one application is written here.

- **`tajweed-docs` is the fifth repository** (decided 2026-11-17, the author asked for a repository for the plan, the
  designs and everything that is not part of a running application). Until 2026-11-26 it was the workspace folder
  itself, with the four application repositories cloned inside it; **since 2026-11-26 (the author) the
  repositories (six since 2026-12-31, with `tajweed-tv`) sit side by side in the workspace folder**, each in its own folder. The workspace folder's `CLAUDE.md`
  (one line, `@tajweed-docs/AGENTS.md`) makes every agent that opens the workspace read this file. In this repository's
  documents, a path such as `tajweed-backend/docs/…` is relative to the workspace folder. The folder is named
  `Tajweed - The Noble Quran and Its Sciences` (the author's choice, 2026-11-17). ⚠ The name contains spaces: every
  command puts the path in quotes.
- What belongs here: the plan, product rules and decisions, the source register, permissions, designs, store and
  deployment guides, session records. What does not: application code, and documents about one codebase (they live
  in that repository's own `docs/`).
- Each application repository: `AGENTS.md`, `README.md`, `docs/` (+ `docs/README.md` index), `LICENSE`, `.gitignore`,
  CI workflow.
- **The session memory is kept in this repository** in three forms: the current state in §0, a written record per
  session in `docs/sessions/`, and beside it a **conversation copy** — every message the author typed and every text
  answer of the agent, made by a script (rules in `docs/README.md`). ⚠ **Raw transcripts are never
  committed**: a transcript contains whole files of other projects, tool output and the author's e-mail, and this
  repository is public. They are kept privately on the author's machine in
  `C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\transcripts\`, with other private
  material such as the photos of the printed mushaf, and `session-notes.md` — the agent's private notes, which a new
  agent reads once (they hold what must not be public).

---

## 4. Technology

### 4.1 Versions (checked 2026-11-16 — re-check the patch numbers on the day each project is scaffolded)

| Part | Choice | Status |
| --- | --- | --- |
| Java | **25 (LTS)** — JDK 25.0.5 is installed on this machine | ✔ |
| Spring Boot | **4.2.0** (released 2026-11-19) — approved by the author (B1, 2026-11-21); every library's version in `tajweed-backend/AGENTS.md` | ✔ |
| Build | Gradle wrapper **9.9.2** (Groovy DSL — the author's usual choice), checked 2026-11-21 | ✔ |
| Database | **PostgreSQL 18** (18.7; 19.0 too new — B2, author 2026-11-21) + Flyway 12.11 | ✔ |
| Angular | **22.x** — released 2026-06-03, *Active* until 2027-06, then LTS until 2028-06 (angular.dev) | ✔ |
| UI library | **Angular Material 22.x** — 22.2.7 on material.angular.dev, MIT-style licence, no key (decided, §4.2) | ✔ |
| CSS | **Tailwind CSS 4**, added with `ng add tailwindcss` (the official guide, angular.dev/guide/tailwind) — §4.2 | ✔ guide · ☐ exact version at scaffold |
| Node | 22.23.5 installed; confirm it is in Angular 22's supported range when running `ng new` | ☐ |
| Android | Kotlin + Jetpack Compose + Media3 (latest stable at scaffold time) | decided, §4.3 |
| iPhone | Swift + SwiftUI + AVFoundation (latest stable Xcode at scaffold time) | decided, §4.3 |

About "LTS": in Angular, the newest major (22) is the *Active* version — it gets features and fixes. "LTS" is the
security-only phase of the previous major (21, until 2027-06). The best choice for a new project is the Active version.

### 4.2 UI library — decided: Angular Material + Tailwind CSS (PrimeNG dropped)

**Decision (author, 2026-11-16): option C — Angular 22 + Angular Material 22 + Tailwind CSS.** Reason: no licence
key, and the next major versions can be adopted without a licence question.

- **Angular Material** gives the interactive components (inputs, select, dialog, menu, tabs, slider, snack bar, …).
  Pages never import it directly: they use our own wrappers in `shared/component/general/` (the author's rule).
- **Tailwind CSS** gives layout, spacing and typography utilities. For Arabic / English, **only logical-direction
  utilities are used** (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`) — never `ml-*`,
  `mr-*`, `left-*`, `right-*`, `text-left`, `text-right`.
- **One set of design tokens** (§13) as CSS variables feeds both the Material theme and the Tailwind theme, so the two
  never disagree on a colour or a font.
- ☐ At scaffold time: the load order of Tailwind's base styles and the Material theme (CSS layers) is checked on a
  sample page before any page is built.

Background — why PrimeNG was dropped:

✔ Verified on primeui.dev ("The Next Chapter of PrimeTek"): PrimeNG 22 and later are distributed under the **PrimeUI
licence**, not MIT. PrimeNG 21 and earlier stay MIT forever but receive no new versions. The paid "PrimeNG LTS" is
closed for new sales.
Re-read in full on 2026-12-09 (the author asked): the Community key is valid 12 months, renewed free, 30 days of grace, and may not be published — a fork of our public repositories could not build without its own key; PrimeNG 21's last release (21.1.10) accepts Angular ^21 only; the commercial licence $599 a developer ($799 from 2027). Material stays; since 2026-12-09 its whole theme is drawn from design 3's tokens; since 2026-12-11 every button and field of the web goes through a Material wrapper (the author: «خلي كله في ال wrappers»), lint refusing a native control in a page.

| Option | Cost | Notes |
| --- | --- | --- |
| A. Angular 22 + PrimeNG 22, Community licence (not chosen) | Free | For individuals, non-profits and non-commercial open source. A licence key valid 12 months, renewed free every year (30-day grace period). ⚠ With a missing or expired key the library may show a licence notice in the application. |
| B. Angular 21 + PrimeNG 21 (last MIT version) | Free | No key. But Angular 21 is already in its security-only phase (ends 2027-06) and PrimeNG 21 gets no updates. |
| **C. Angular 22 + Angular Material — chosen** | Free (MIT) | Maintained by Google, no key; different components from the ones the author knows. |

The wrapper rule stays: the UI library is used **only through our own shared wrapper components** (the author's rule), so the
library can be replaced later without touching the pages.

### 4.3 Mobile: language and structure — decided: two native applications

**Decision (author, 2026-11-16): option 2 — two native repositories**, `tajweed-android` (Kotlin, Jetpack Compose) and
`tajweed-ios` (Swift, SwiftUI); every feature is written twice. The author has **no Mac and no iPhone**; a friend's
Mac is available for testing when the iPhone application is ready. Consequences: §11–12.

Background — the options that were compared:

- **Android in Java is not the best practice any more.** Google's Android development is Kotlin-first, and Jetpack
  Compose (the current UI toolkit) is Kotlin-only. The author knows Kotlin → **Kotlin**.
- **iPhone:** native is Swift + SwiftUI. ⚠ Building, signing and uploading an iPhone application needs **a Mac with
  Xcode** (or a paid cloud macOS build service) and an iPhone for testing — it cannot be done from Windows.

| Option | What it means |
| --- | --- |
| 1. Kotlin Multiplatform (not chosen) | The logic is written once in Kotlin (Quran data, prayer-time calculation, player rules, API client, storage) and shared by Android and iPhone; optionally the screens too (Compose Multiplatform — stable on iOS since 2025). The author can read and maintain almost everything. ⚠ It fits **one mobile repository** (`tajweed-mobile` with `shared`, `androidApp`, `iosApp`), not two. |
| **2. Two native applications — chosen** | `tajweed-android` (Kotlin, Compose) and `tajweed-ios` (Swift, SwiftUI). Best platform feel; every feature and every fix is written twice, and the author does not know Swift. |

One shared implementation also serves the "correct data" rule: the Quran text handling and the prayer-time
calculation exist once, so the two phones cannot disagree.

---

## 5. Architecture

```
  Angular web  ─┐
  Android app  ─┼──>  Spring Boot REST API (/v1/...)  ──>  PostgreSQL (verified content, Flyway)
  iPhone app   ─┘            │
        │                    └── schedulers: radio / audio source health checks
        └── audio streams directly from the recitation and radio sources (never through our server)
```

- **The backend serves verified content and catalogues**: Quran text and metadata, reciters and their audio sources
  (several mirrors each), timings, tafsirs, tajweed lessons, radio stations, muezzins, adhkar, hadiths, books.
  It is read-only for the public: there is no user data, so there is nothing to log in to.
- **Content enters the database only through reviewed Flyway migrations / import jobs** kept in the repository —
  there is no admin screen in the first versions (no login exists to protect one). ⚠ **Except content whose terms
  forbid a copy in a public repository** — Quran Foundation (only through its Content Sync APIs, at run time, every
  7 days), Dorar (live, cache ≤ 24 h) and HadeethEnc (fetched from its API into our database, refreshed regularly —
  the author, 2026-11-22): their texts are fetched by the running backend and never committed (§7.1, §8.14).
- **Clients work offline for the essentials**: the mobile apps ship the Quran text inside the application (it must
  open without a network); prayer times and Qibla are calculated on the device; API content is cached on the device.
- **Audio is streamed from its source** (not copied to our server) unless a source gives written permission to mirror.
- **Public API hygiene**: versioned paths (`/v1/...`), CORS for the web origin, rate limiting, HTTP caching (`ETag`,
  `Cache-Control`), a content-version endpoint so clients refresh their caches, OpenAPI document as the contract for
  the three clients (`docs/api/openapi.yaml`, generated).
- **No trackers.** No analytics or crash SDK that collects personal data. Location is used on the device only and is
  never sent to the backend.

---

## 9. Backend — `tajweed-backend` (structure and conventions)

The author's usual backend style. The conventions below are the complete list for this product; the repository's
own `AGENTS.md` (task P0-07) repeats them with examples from the code.

```
src/main/java/<base.package>/
  Application.java
  business/<module>/
    controller/      <Entity>RetrievalController ...            @RequestMapping("/v1/<plural-kebab>")
    service/         <Entity>RetrievalService (interface)       service/impl/ <Entity>RetrievalServiceImpl
    repository/      <Entity>Repository (Spring Data JPA)       specs/ <Entity>Specs
    entity/          JPA entities                               mapper/ <Entity>Mapper (final, static methods)
    schema/request/  Req<X>                                     schema/response/ Dto<X> (+ search projections)
    enums/           with nameAr / nameEn                       constant/ Constant<Entity>     scheduler/
  general/           exception (ErrorCode, BaseException, GlobalExceptionHandler), schema (BaseResponse),
                     audit (AbstractAuditingEntity), config (CORS, cache, rate limit, OpenAPI), i18n, util
src/main/resources/
  application.properties (+ application-<profile>.properties)   every value from environment variables
  db/migration/      V<MAJOR>_<MINOR>_<PATCH>__<description>.sql (PostgreSQL)
  i18n/              messages.properties (Arabic) + messages_en.properties (English)
docs/                api/ (OpenAPI), data-sources/, permissions/, deployment/, quality/ (+ README.md index)
```

| Module | Holds |
| --- | --- |
| `quran` | surahs, ayahs, pages / juz / hizb, search text, surah-name spellings |
| `reciter` | reciters, recitations (style, riwayah, completeness), audio sources and mirrors, ayah timings |
| `tafsir` | tafsir books, tafsir text per ayah |
| `tajweed` | topics, rules, memory words, examples (ayah / word + audio) |
| `radio` | stations, streams, health checks |
| `prayer` | calculation-method metadata, muezzins, adhan audio sources |
| `adhkar` | categories, adhkar, counts, references |
| `book` | every book of duas, adhkar, ruqyah, virtues, the Names and knowledge; the duas are from the Quran (ayah references) and from the Sunnah (verbatim, collection, number, grade), occasions (F23) |
| `hadith` | collections, books, chapters, hadiths, grades, reference links; virtues linked to a surah, an ayah or a subject (F29) |
| `library` | books, volumes, chapters, pages |
| `prophet` | prophets, their ayah references, hadiths, story chapters with book / volume / page (F20) |
| `companion` | Companions, groups (the ten, Mothers of the Believers, Badr), hadiths of virtues, life chapters (F21) |
| `caliph` | the four caliphates, events by year, links to `companion` (F22) |
| `meaning` | word meanings and asbab al-nuzul per ayah, with their books (F34) |
| `worship` | the calendar of Islamic days with their hadiths (F35), ruqyah (F38), the Names of Allah with their evidence and explanations by book (F39), the names of the Prophet ﷺ with source, meaning and grade note (F48) |
| `guide` | the wudu, prayer, Hajj and Umrah guides and the kids lessons (F40, F41), the Zakat rules and their fatwa source (F42) |
| `dorar` | the client of Dorar's API (all seven encyclopedias): key from the environment, 24-hour cache, 60-per-minute limiter, attribution and link fields kept — the rules of §8.14 (F49, F50 and the Dorar parts of other features) |
| `appinfo` | about / author, content versions, sources and credits |

Conventions: constructor injection with Lombok `@RequiredArgsConstructor` (no `@Autowired`
fields); `@Transactional(readOnly = true)` on read services; responses wrapped in `BaseResponse<T>`; `Req*` / `Dto*`
naming; closed interface projections for lists; one `ErrorCode` enum grouped by prefix (`NOT_FOUND_*`, `INVALID_*`,
…) with a message key in **both** i18n files; `spring.jpa.hibernate.ddl-auto=validate` (entities must match Flyway
exactly); entities extend `AbstractAuditingEntity`, primary key `pk_id`, every constraint named; never edit an applied
migration; log identifiers not payloads, never swallow an exception; ShedLock-style scheduler pattern; tests — JUnit
Jupiter + AssertJ + Mockito, WireMock for HTTP clients, Testcontainers (PostgreSQL) tagged `integration`, class
Javadoc + `@DisplayName`, given / when / then, `<Module>TestData` fixtures.

Specific to this product: no authentication, roles, permissions or payments (the API is public and read-only);
PostgreSQL; content checksums tested (§6); rate limiting and HTTP caching for a public API.

**Decided 2026-11-21 (the author approved B1 – B5 of `docs/plan/backend-plan.md`):** Spring Boot 4.2.0; PostgreSQL 18;
external APIs through **Spring HTTP interface clients** (`@HttpExchange` on `RestClient`), not OpenFeign / Spring
Cloud; the content pipeline of the plan's §8; API messages in **all 22 languages** (`i18n/messages_<code>.properties`).
Also: Javadoc everywhere, enforced by the build; `BaseResponse` without a time stamp (so `ETag` works); no Spring
Security (a filter sets the security headers). **Scaffolded the same day** — the code and its conventions with real
examples: `tajweed-backend/AGENTS.md`.

---

## 10. Web — `tajweed-frontend` (structure and conventions)

The author's usual web style. The conventions below are the complete list for this product; the repository's own
`AGENTS.md` (task P0-08) repeats them with examples from the code.

```
src/app/
  component/<module>/            pages per feature: quran, recitation, tafsir, tajweed, radio, prayer-times,
                                 qibla, adhkar, misbaha, duas, hijri-calendar, hadith, library, prophets, companions, scholars, hifz, khatma,
                                 islamic-days, ruqyah, names, guides, kids, zakat, mosques, caliphs, about,
                                 onboarding (language choice)
  shared/
    component/general/           our wrappers around the UI library (inputs, buttons, dialogs, drawer, tag, ...)
    component/business/          reusable domain blocks (ayah view, audio player bar, reciter picker, ...)
    layout/                      main layout, navigation, header, footer
    service/                     audio-player, settings, app-translate, error-handling
    service/integration/<m>/     HTTP services, one per backend controller area
    schema/request|response/<m>/ Req<X> / Dto<X> interfaces mirroring the backend
    enums/<m>/                   string enums mirroring backend enum names
    utils/  constants/  validator/  interceptor/  resolver/  directives/
  app.routes.ts  app.config.ts
src/assets/i18n/ar.json | en.json
```

Conventions kept: standalone components; `inject()` field injection; signal APIs only (`input`, `output`, `model`,
`viewChild`, `computed`); built-in control flow (`@if`, `@for`, `@switch`); path aliases (`@component`, `@shared`,
`@environment`, `@assets`); lazy routes with `withComponentInputBinding`; TanStack Query for loading data; ngx-translate
with keys in both files; enum labels through an explicit i18n prefix; ESLint at 0 errors; no `console.log`; strict
templates (`ngc --noEmit`). From day one: `OnPush` / zoneless and Vitest.

UI stack (§4.2): Angular Material through our wrappers + Tailwind CSS utilities (logical-direction utilities only);
component styles stay small — a Tailwind utility first, a component SCSS rule only when no utility fits.

Specific to this product: Arabic-first RTL with a first-visit language choice saved in the browser; all preferences
(reciter, last read position, bookmarks, prayer settings) in browser storage — no account; one global audio player
service that implements §8.3; no third-party scripts (no ads, no trackers).

---

## 11. Android (`tajweed-android`) and 12. iPhone (`tajweed-ios`) — two native applications

Decided 2026-11-16 (§4.3). Order: **Android first**; each feature is ported to iPhone after it is stable on Android,
so the Swift code follows a design that already works.

⚠ **iPhone without a Mac.** Swift code written on Windows cannot be compiled or run there, and code that was never
compiled is not trusted. Plan:

- The Xcode project is described by a text file kept in the repository (a project generator such as XcodeGen —
  ☐ tool chosen on scaffold day), so no Mac is needed to create or change the project.
- **Every push is built and unit-tested on a macOS runner in GitHub Actions** (☐ to verify on scaffold day: standard
  hosted runners are free for public repositories). This proves the code compiles and the tests pass.
- Running on a real iPhone, sound / background / notification behaviour, signing and the App Store upload need the
  friend's Mac and an iPhone (or a paid cloud Mac) — collected into test sessions, with a written checklist in
  `docs/quality/`.
- Nothing in `tajweed-ios` is called "done" before it has been built in CI and tried on a device.

Agreed for both platforms whatever the option:

- Layers: `data` (API client, local database, repositories) → `domain` (models, use cases) → `ui` (screens, state).
  Names mirror the backend (`Dto*`, `Req*`, enum names) so a concept has one name in four codebases.
- Local database for the bundled Quran text and cached content; key-value storage for preferences.
- One player component implementing §8.3; one prayer-time component using the Adhan library.
- Strings in Arabic and English resource files; RTL layouts; dynamic font size; light and dark themes.
- Minimum OS versions, exact library versions and the module tree are fixed on scaffold day and written to the
  repository's own `AGENTS.md`.
- Every public class and function is documented, because the author is new to mobile development; each repository's
  `README.md` explains how to build, run on a device, and release, step by step.
