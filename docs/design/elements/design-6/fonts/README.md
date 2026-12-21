# Design 6 — interface and Quran fonts

Copied on 2026-12-19 by `prototypes/tools/build_round6.py` from the web's own packages
(`tajweed-frontend/node_modules/@fontsource/<name>`, version 5.3.0 for all), so that `prototypes/round-6.html`
opens without a network. Every family is under the **SIL Open Font License 1.1**; its licence is beside its files
(`<name>-LICENSE.txt`). The builder also copies each subset's `unicode-range` from the package's own CSS.

| Family | Files | Used for |
| --- | --- | --- |
| Amiri | `amiri-{arabic,latin}-{400,700}` | headings, the printed page's labels |
| Amiri Quran | `amiri-quran-arabic-400` | the Quran when the King Fahd page fonts are absent, and on the four pages without page-font codes |
| IBM Plex Sans Arabic | `ibm-plex-sans-arabic-{arabic,latin}-{400,600,700}` | Arabic interface |
| Inter | `inter-{latin,latin-ext,cyrillic}-{400,600,700}` | Latin and Cyrillic interfaces |
| Vazirmatn | `vazirmatn-arabic-{400,700}` | Persian |
| Noto Naskh Arabic | `noto-naskh-arabic-arabic-{400,700}` | Pashto |
| Noto Nastaliq Urdu | `noto-nastaliq-urdu-arabic-{400,700}` | Urdu |
| Noto Sans Devanagari | `noto-sans-devanagari-devanagari-{400,700}` | Hindi |
| Noto Sans Bengali | `noto-sans-bengali-bengali-{400,700}` | Bengali |

Japanese, Chinese and Korean use the system's fonts in the prototype (their Noto files are large); the web ships them.

**Not here:** the King Fahd Complex QCF V1 page fonts and the surah-names font. The Quran Foundation's terms allow
them only bundled with our running app, never offered separately (AGENTS.md §7.1), so the page refers to the web's
local copy beside this repository (`../../../../tajweed-frontend/public/qf-fonts/`, fetched by
`tools/fetch-qf-fonts.mjs`, never committed) and falls back to Amiri Quran with the same lines when it is absent.
