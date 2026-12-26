# The Android application — the plan (`P0-09` and phase 1, 2026-12-26)

**Status: ☐ waiting for the author's yes (§8). No code is written.** It replaces the short text of `P0-09` in
[`execution-plan.md`](execution-plan.md): two languages became 22, design 7 is the design, and the backend it needs exists.

## 1. What the first step gives

An application that opens on the author's phone and on the emulator, in 22 languages, with design 7's colours by day and by night:
the first launch (language and colours), the home page, «كل الأقسام», and About, which reads from the backend. No feature of the web is
copied yet; the features come one by one after it (§6).

## 2. What it is built with

Read from Google's and Maven's own repositories on 2026-12-26; read again on the day the code starts.

| Part | Choice | Version | Why |
| --- | --- | --- | --- |
| Language, build | Kotlin; Gradle (Kotlin DSL, one version catalogue); Android Gradle Plugin | 2.5.0; 9.9.4; 9.5.3 | the Android standard |
| Screens | Jetpack Compose, Material 3 | BOM 2026.12.00 | one way to write every screen; right to left is built in |
| Moving between screens | Navigation 3 | 1.2.2 | Google's newer library for Compose |
| Putting parts together | Hilt (with KSP) | 2.61 | the usual one, checked while building |
| The network | Retrofit, OkHttp, kotlinx.serialization | 3.0.0, 5.5.1, 1.13.0 | the same `BaseResponse` as the web reads |
| Saved on the phone | Room for the Quran and the copies; DataStore for the preferences | 2.8.5; 1.3.0 | Room 3 exists (3.0.3); ☐ compared on the day |
| Sound | Media3 | 1.11.2 | playing with the screen off, the notification's controls, the car later |
| Work in the background | WorkManager | 2.12.0 | downloads, and refreshing what the sources ask to refresh |
| Prayer times | the Adhan library (Batoul Apps, MIT) | ☐ | the same calculation as the web's |

No advertisement, analytics or crash-reporting library, ever.

## 3. Decisions it rests on

- Application id `io.github.omarsherifsayed.tajweed` (final).
- **The oldest Android: 8.0 (API 26)**: about 96 % of phones by [an outside count](https://apilevels.com/); ☐ Google's own table in Android
  Studio is read on the day.
- One module at first, with folders by feature, each `data` → `domain` → `ui`; names as in the backend (`Dto*`). It is split when it is slow to build.
- **KDoc on everything**, checked by the build as on the backend: the author is new to Android and reads the code.

## 4. The Quran on the phone

The backend already writes the phones' file (`./gradlew quranBundle`): one SQLite file of 4.4 MB made by the same migrations as the server's
database, with its SHA-256.

- **It is committed in `app/src/main/assets/`** with its manifest: the text is Tanzil's, free to copy unchanged, and already public in the
  backend's repository. The application reads the Quran without the internet from its first second.
- A test counts 114 surahs and 6,236 ayahs and computes the SHA-256; a second one compares it with the manifest.
- The King Fahd page fonts are **not** in the application or its repository (their terms): ☐ whether the phone may keep them is asked of
  the Quran Foundation; until then the reader uses the font we may ship.
- What is «database only» on the server (Quran Foundation, sunnah.com, the dictionary) is read over the network, never shipped inside.

## 5. The languages and the design

- A small script writes `strings.xml` for the 22 languages from the same texts as the web (`tajweed-docs` and the web's
  `extra-texts.json`), so that a correction is made once. A test fails when a language misses a text.
- The language is chosen inside the application, whatever the phone's language is; Arabic, Urdu, Persian and Pashto turn the screens round.
- The colours come from `design-7.json` by the same script. The fonts are those of the web that carry an open licence.

## 6. After the first step, in order

| | What | On the web already |
| --- | --- | --- |
| A1 | The Quran: the index, the reader by surah and by page, search | ✔ |
| A2 | Listening with the screen off, the reciters, reconnecting by itself; then downloads | ✔ (no downloads) |
| A3 | Prayer times, the Qibla with the phone's compass, the Hijri date | ✔ |
| A4 | **The adhan** — only a phone can do it; its recordings wait for letter 14 | — |
| A5 | Adhkar, duas and ruqyah, the misbaha; hadith; tafsir and translations | ✔ |
| A6 | Hifz, khatma, notes, the tracker, the dictionary, the rest | ✔ |
| A7 | Home-screen widgets, then the car and the watch | — |

## 7. How it is checked

GitHub on every push: the build, the unit tests, Android's lint, KDoc. On this computer: the emulator, in Arabic and English, by day and by
night, with a large font. On the author's phone: a checklist in `docs/quality/`; nothing is called done before it.

⚠ **The disk of this computer.** Drive C: has about 8 GB free of 476. An Android build and the emulator can take most of that. At
least 20 GB should be free first, or GitHub builds and he installs the file on his phone.

## 8. ☐ The author's yes

1. The plan as it is, with Android 8.0 as the oldest?
2. The Quran's file inside the application's repository (§4)?
3. Which phone does he have, and which Android version? (It is the first real test.)
4. Room on drive C:, or building on GitHub?

Not needed now: the Play Store account (25 USD once; a new personal account must first run a test with 12 people for 14 days) —
[`release-and-risks.md`](release-and-risks.md) §15.
