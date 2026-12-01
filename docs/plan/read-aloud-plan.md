# Read the screen aloud — the plan (2026-12-01)

The author asked (2026-12-01): a «listen» button on every screen, as on Medium, that reads the whole screen and says how
long it takes; **the Quran in Sheikh Muhammad Siddiq al-Minshawi's voice (murattal)**, everything else in **a man's
voice**, never a woman's. **For discussion — no code until he decides.**

## 1. What the visitor sees

A button «استمع · نحو ٣ دقائق» at the top of a content screen. It plays the screen's parts in order, the part being
read is highlighted, and it can be paused, resumed and stopped. It runs on the same player as the recitation (F11), so
the bar at the bottom, the lock-screen controls and the reconnecting behaviour are the same.

## 2. The two voices

| Part of the screen | Voice | How |
| --- | --- | --- |
| Quran (an ayah or a range: the mushaf page, the reader, the ayah in a tafsir) | **al-Minshawi, murattal** | mp3quran's recording with its ayah timings (already in our catalogue, checked) — played and highlighted ayah by ayah. **The Quran is never read by a machine voice.** |
| Any other text (hadith, tafsir, virtue, a blessed day, …) | **a man's voice** | See §3 — the choice the author makes. |

**Duration:** the Quran part is the sum of the reciter's timings of those ayahs (exact); the text part is its word count
divided by the voice's speed (an estimate) — shown as «نحو …».

## 3. The man's voice — two ways

| | A. The device's own voice (recommended to start) | B. Our server makes the audio |
| --- | --- | --- |
| How | The browser's speech (Web Speech API), Android `TextToSpeech`, iPhone `AVSpeechSynthesizer` | An open-source voice on our server (e.g. Piper — ☐ its Arabic male voice and licence to be read) makes an audio file per text, kept with the text |
| Male voice | Chosen by name where the device has one — found on this machine: «Microsoft Naayf» (Arabic, man, on the device); others known: Edge «Hamed» / «Shakir», iPhone «Maged», Android Google voices with a male variant | Always the same man's voice, on every device |
| Cost | Nothing; works offline; the text never leaves the device (except Chrome's online Google voices — we would use only voices on the device) | Server time and storage for every text in every language; a new step in the content pipeline |
| Weakness | The voice differs between devices; some devices have no male voice for a language | More work; the same accuracy weakness below |

## 4. ⚠ Accuracy — what the author should know

- A machine voice reads **what is written**. Hadith and tafsir texts are not fully vocalised, so it **can mispronounce
  a word or its ending**. It is a reading aid, never the reference: the screen says «قراءة آلية — النص المكتوب هو
  المرجع».
- **Ayahs quoted inside a tafsir or a hadith** (between ﴿ ﴾) would be read by the machine — against the rule above.
  Proposed: they are **skipped with a short pause** (the written ayah stays on the screen); when the text gives the
  ayah's reference in a form we can read, al-Minshawi's recitation of it is played instead (later).
- ﷺ, «رضي الله عنه» and other ligatures are spelled out **for the voice only**; the displayed text is unchanged (§6.1).
- Nothing is summarised or reworded for the voice: it reads the verbatim text on the screen (§6.10).

## 5. Where first

The mushaf page (the page or the two pages shown), the reader by surah, the tafsir of an ayah, a hadith, the
virtues, the blessed days; then every new content screen gets the button when it is built (the parts it plays are
declared by the screen — one shared component `tj-listen` and one service).

## 6. What the author decides

1. The man's voice: A (the device's) or B (our server's).
2. A device with no male voice for that language: hide the button for the text (the Quran still plays) — or use the
   voice it has.
3. Ayahs quoted inside other text: skipped with a pause — or read by the machine.
4. The screens of §5 first — or others.
