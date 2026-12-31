# تجويد - القرآن الكريم وعلومه · Tajweed - The Noble Quran and Its Sciences

**Tajweed** is a free Islamic application for the Quran, its recitation and its sciences — on the web, Android and
iPhone, in Arabic and English. No advertisements, no registration, no login, no tracking.

> **State (2026-11-17): planning.** There is no application yet. This repository holds the plan; the four
> application repositories are created and empty.

Author: **Omar Sherif — عمر شريف** · <https://www.linkedin.com/in/omarsherif21/>

## What this repository is

The documentation repository of the product (`tajweed-docs`): the plan, the rules, the register of content sources,
the permission letters, the designs and the session records. It holds no application code.

| Repository | Content |
| --- | --- |
| `tajweed-docs` (this one) | Plan, rules, sources, designs, records |
| `tajweed-backend` | Spring Boot REST API (Java, Gradle, PostgreSQL) |
| `tajweed-frontend` | Web application (Angular, Angular Material, Tailwind CSS) · [Design 7 reading, listening and study screens](docs/sessions/2026-12-25-design-7-10a.md) · [Prayer, calendar and tracker](docs/sessions/2026-12-25-design-7-10b.md) |
| `tajweed-android` | Android application (Kotlin, Jetpack Compose) |
| `tajweed-ios` | iPhone application (Swift, SwiftUI) |
| `tajweed-tv` | Television application (Google TV first); no code yet |

All five repositories are at <https://github.com/Omar-Sherif-Sayed>. The four application repositories hold no code
yet.

## Where to read

| File | For |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | The current state, the rules that are never broken, and the index of everything else. **Start at §0.** |
| [`docs/plan/execution-plan.md`](docs/plan/execution-plan.md) | Every task in detail |
| [`docs/README.md`](docs/README.md) | Index of all documents |
| [`docs/sessions/`](docs/sessions/) | What happened in each working session |
| [`docs/design/`](docs/design/) | [Design 7 · 29 watercolours](docs/design/prototypes/round-7.html) · [Design 6 with the home sun path](docs/design/prototypes/round-6.html) · [Review notes](docs/design/design-6.md). Earlier designs: `prototypes/round-1.html` (design 1), `round-2.html` (design 2), `round-3.html` (design 3); their elements as SVG in `elements/` and in Figma |
| [`docs/memory/`](docs/memory/) | A copy of the agent's memory, updated with every commit |

## Planned features

Quran reader with full tashkeel, and search by word, surah name or ayah number · recitation by a chosen reciter (a surah, an ayah range, or without end)
· teaching (muallim) recitation · tafsir of an ayah · the rules of tajweed with the scholars' memory words · Quran
radio stations · prayer times, adhan and Qibla · adhkar with counters · hadith with references · religious books.

## Correct data

The Quran text is imported byte for byte from a verified source and checked by checksum; nothing religious is
written, changed or translated by the developers or by an AI model; every item shows its source. The rules are in
`AGENTS.md` §6.

## Working folder layout

The six repositories sit side by side in one working folder (since 2026-11-26):

```
Tajweed - The Noble Quran and Its Sciences/     the working folder (no repository)
  CLAUDE.md              one line that imports tajweed-docs/AGENTS.md for AI agents
  tajweed-docs/          this repository: AGENTS.md  README.md  docs/
  tajweed-backend/       its own repository
  tajweed-frontend/      its own repository
  tajweed-android/       its own repository
  tajweed-ios/           its own repository
```

## Licence

The content the application will show (Quran text, audio, tafsir, hadith, books) belongs to its sources and keeps
their licences.

The documents and designs written for this project are under the Creative Commons Attribution 4.0 International
licence ([`LICENSE`](LICENSE)) — reuse them with credit to Omar Sherif. **Third-party material kept in this
repository is not covered by it** and keeps its own licence: the Tanzil Quran text file
(`docs/design/prototypes/assets/tanzil/`, Creative Commons Attribution 3.0, no changes allowed) and the fonts the
prototypes load.
