# Read the screen aloud — the plan (2026-12-01)

The author asked (2026-12-01): a «listen» button on every screen, as on Medium, that reads the whole screen and says how
long it takes; **the Quran in Sheikh Muhammad Siddiq al-Minshawi's voice (murattal)**, everything else in **a man's
voice**, never a woman's. **His answers of 2026-12-01 are in §7; the voices wait for §8.**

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

## 7. The author's answers (2026-12-01)

1. **Our server's voice** — not the device's. He listens to every available voice and picks one or several; **the
   visitor chooses among them on the first launch (beside the colour directions) and in Settings**.
2. Only the voices he allows — never a device voice, so a device without a male voice changes nothing.
3. **An ayah quoted inside a tafsir or a hadith is found in the mushaf and played in al-Minshawi's voice — only when it
   is certainly that ayah.** The rule (proposed): the quoted text, tidied by the search function (§8.1 rule 3), must
   equal **one whole ayah and only one** in the Quran, or the text gives its reference (surah and number) and the words
   agree with that ayah; otherwise it is skipped with a pause. ⚠ A quote of **part** of an ayah needs the timing of
   each word: mp3quran gives the ayah's timing only; the Quran Foundation gives word timings for some recitations
   (☐ whether al-Minshawi murattal is one, and its terms). Until then a part is skipped with a pause — never the whole
   ayah played for a part.
4. The six screens of §5 first.

## 8. The voices — what exists (searched 2026-12-01; ☐ each licence read on its own page before use)

| Engine | Male voices | Licence / cost | Verdict |
| --- | --- | --- | --- |
| Piper (open source) — Arabic «kareem» (ar_JO) | one Arabic man | ⚠ the voice's dataset has no licence file (questions open on its repository); said to be trained on top of a research-only English voice | **Not usable** until its owner states a licence (§6.8) |
| Meta MMS-TTS (open source) | one voice per language, its sex not chosen | CC BY-NC 4.0 — non-commercial only (our app is free and has no income) | Possible but weak quality; not a choice of male voices |
| Microsoft Azure Speech (neural) | Arabic: Hamed (Saudi), Shakir (Egypt) and a male voice for most Arab countries; male voices in all our 22 languages ☐ | Paid per character with a monthly free amount; needs an Azure account | **Best candidate**: improved Arabic diacritics (2024) |
| Google Cloud Text-to-Speech | Arabic male voices (ar-XA) ☐; most of our languages | Paid with a free amount; needs a Google Cloud account | Candidate |
| Amazon Polly | Arabic: «Zayd» (Gulf, male, neural); fewer of our languages | Paid with a free amount; needs an AWS account | Candidate |

**How the audio is made:** once per text and language, on our server, kept with the text and served like the
recitations; re-made only when the text changes — so the cost is paid once, not per visitor. ☐ Each provider's terms
on keeping and serving the audio are read before the choice.

**How the author listens:** the cloud voices need an account of his (a card for the free tier); with its key in the
backend's environment, a page of samples is generated — the same sentence (a hadith from HadeethEnc and a line of a
tafsir) in every male voice of every provider, for him to choose. He can also try the providers' own demo pages.

## 9. The author's two questions (2026-12-01) and the answers

1. **Does the app depend on Azure while it runs?** No, in this plan: Azure is used once, to *make* each audio file;
   the file is stored on our own server and served from there, so if Azure stops, every file already made keeps
   playing. Only a new or changed text waits until Azure is back (or until another provider makes it). ☐ To read
   before the choice: Microsoft's Product Terms for Text-to-Speech — that the audio of the prebuilt neural voices
   may be kept and served publicly, and that it stays ours if the account ends (a Microsoft Q&A answer says the paid
   tier allows using the output; the contract itself not yet read). Azure also sells speech "containers" that run on
   one's own server, but the disconnected ones need Microsoft's approval and a yearly commitment — not needed if the
   files are kept.
2. **Can Claude make the audio itself?** No. Claude writes text and code; it has no voice and cannot produce audio
   files. What it can do: write the code that sends each text to the chosen engine, checks the result and stores it,
   and the page of samples. The pronunciation is the engine's. Checked again 2026-12-01 at the author's request (he has heard Claude's voice in the Claude app): the Claude API's list of features (platform.claude.com/docs/en/build-with-claude/overview) has no speech or audio output — text, images and files only; the voice of the Claude app belongs to the app and cannot be used to make files for another product.
