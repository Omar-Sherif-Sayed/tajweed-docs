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
   (✔ 2026-12-06: al-Minshawi murattal is one — `chapter_recitations:9`, §14). Until it is built a part is skipped with
   a pause — never the whole ayah played for a part.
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

## 10. Open voices, Azure's price and its terms (researched 2026-12-01, the author's request)

### 10.1 Open-source voices that run on our own server

| Model | Licence (read on its own pages) | Our languages | Arabic | Voice | Notes |
| --- | --- | --- | --- | --- | --- |
| **SILMA TTS v1** (`silma-ai/silma-tts`, 150M, F5-TTS) | code MIT, **weights Apache-2.0** | Arabic, English | Fusha / MSA; tashkeel supported, added by CATT when missing (☐ CATT's licence) | cloned from a short reference clip (< 8 s); **its demo reference voice is not for commercial use** — a voice of our own is needed | weights 2.6 GB (`model.pt`, pickle — loaded with `weights_only`) |
| **Chatterbox Multilingual** (Resemble AI, 500M) | **MIT** (code and weights) | 15 of our 22: ar, en, ru, es, de, it, fr, hi, ko, ja, zh, tr, ms, sw, pt — not ur, id, bn, fa, ha, ps, uz | listed; no statement on tashkeel | cloned from a reference clip | ⚠ «retired research, no longer maintained» since August 2026; every output carries an inaudible watermark (Perth) |
| **Habibi** (`SWivid/Habibi-TTS`, F5-TTS) | code MIT; the **MSA** model **Apache-2.0**; the unified model CC-BY-NC-SA (not usable) | Arabic | MSA, no tashkeel needed | cloned from a reference clip | the specialised MSA model only |
| Piper «kareem», Meta MMS | — | — | — | — | not usable (§8) |

**All three clone a voice from a short recording**, so the man's voice must be one we have the right to use: the
author's own voice, or a reader who agrees in writing. That also settles the voice's rights. Pronunciation is
checked on samples before anything else.

### 10.2 Azure — the price (Azure's own price list, `prices.azure.com`, East US, read 2026-12-01)

| Item | Price |
| --- | --- |
| Neural voices | **$15 per 1 million characters** |
| Neural HD voices | $22 per 1 million characters |
| Free tier (F0) | 0.5 million characters a month — ⚠ but the right to use the audio is given to **paid-tier** customers only (§10.3), so the published audio is made on the paid tier |

Characters counted: every letter, mark (each tashkeel mark is a code point), space and punctuation; Chinese and
Japanese characters count twice.

**Our texts** (measured in the local database; HadeethEnc's own count: 4,273 entries in its Arabic root categories,
about 4,000 hadiths): an Arabic hadith averages **≈ 490 characters** (title, text, narrator, grade) and **≈ 1,135**
for its explanation, hints and word meanings.

| What is read | Characters | Azure Neural, once |
| --- | --- | --- |
| Arabic hadiths, text only (~4,000) | ≈ 2 million | **≈ $30** |
| Arabic hadiths with their explanations | ≈ 6.5 million | **≈ $100** |
| Each other language (HadeethEnc's translations, where they exist) | ≈ 1 – 8 million | ≈ $15 – $120 each |
| The 7 Arabic tafsirs (76 million) and the 18 translations (16 million) | 92 million | ≈ $1,400 — ⚠ and see §10.3 |

Made once and kept; a text that changes is made again.

### 10.3 Azure — may the audio be kept and served by us?

- **Microsoft Product Terms** (Azure, Foundry Tools): «For Customers of the paid tier TTS Service only, Customer may
  use the audio output of prebuilt neural voices … including for commercial purposes.» Nothing there limits keeping
  or serving the files, and nothing says they must be deleted when the subscription ends — but it is not stated
  either way (☐ ask Microsoft in writing before relying on it after the account ends).
- **Transparency note:** using prebuilt voices needs no registration; **the synthetic voice must be disclosed to the
  listener** (our screen: «صوت آلي»); Microsoft gives 12 months' notice before removing a prebuilt voice.
- ⚠ **Our content's own terms:** the tafsirs and translations come from the Quran Foundation, whose terms allow their content to
  be shown in the app only and forbid redistribution (§7.1); they do not say whether it may be sent to another
  service or turned into audio — so that needs **their written permission**; until then they are not read by a machine voice. **✔ Given 2026-12-06 — §14.** HadeethEnc permitted its
  content in the app; reading it aloud is a new form — a short letter to them is advised. **This applies to an
  open-source voice too** (the audio is made from their text either way), only the Microsoft part disappears.

## 11. Where the audio lives, its size, and the app's speed (proposal, 2026-12-02)

- **Size (estimate):** speech runs about 13 characters a second; compressed for speech (Opus 32 kb/s, mono) a minute
  is about 240 KB. The Arabic hadiths alone (≈ 2 M characters) ≈ 43 hours ≈ **0.6 GB**; with their explanations
  (≈ 6.5 M) ≈ 140 hours ≈ **2 GB**; every language that HadeethEnc translates, the same order each — all of them
  together tens of GB at most. (The samples are uncompressed WAV, ten times larger; the files we keep are not.)
- **Where:** **not in PostgreSQL** (large binaries make the database and its backups heavy) and **not in GitHub** (size,
  and the sources' terms). The files sit in a folder or object storage beside the server; the database keeps only a
  small row per file — the text's id, language, voice, the SHA-256 of the text it was made from (so a changed text
  is made again), duration, size, path. The name of each file is its hash, so it can be cached for ever.
- **Serving:** the reverse proxy (or a CDN later) serves the files directly, with HTTP range requests — the Spring
  backend only returns the address, never the bytes. Same as the recitations: the browser or phone fetches a file only
  when the listener presses «استمع».
- **Speed:** pages do not load any audio, so the app is not slowed. The audio is made **once, ahead of time** (a batch
  job — on a machine with a GPU for an open model, or Azure's real-time API called by our job; **not** Azure's batch
  synthesis, which stores the input text — §14), never on the live server while a
  visitor waits. Bandwidth: 1,000 listens a day of 3 minutes ≈ 22 GB a month — within a small server's allowance.
- **Time to make it with an open model on this laptop (RTX 3050 Ti):** roughly as long as the audio itself or less —
  the Arabic hadiths with explanations ≈ tens of hours of GPU time, run once.

## 12. After the Azure account ends — may we keep using the audio? (Product Terms read 2026-12-02)

Read in full text: Microsoft Product Terms, Microsoft Azure, all programs
(`microsoft.com/licensing/terms/productoffering/MicrosoftAzure/allprograms`), searched for every clause on output,
termination, expiration, survival and deletion.

- **The grant:** «TTS Service output use rights: For Customers of the paid tier TTS Service only, Customer may use the
  audio output of prebuilt neural voices generated using the TTS Service, including for commercial purposes.» It has
  **no time limit and no condition of staying subscribed**; the only condition is that the audio was made on the
  paid tier.
- **The only limit on output:** it may not be used «to create, train, or improve … a similar or competing product or
  service» (we do not).
- **On termination:** the terms speak of paying for usage after expiration and of Customer Data *hosted on Azure*
  («Data Retention after Expiration or Termination») — nothing about files the customer has already downloaded, and
  **nothing requiring them to be deleted**.
- **But** the terms do not say in so many words that the output right survives the end of the agreement — the
  custom-voice paragraph does say «This paragraph will survive termination», the prebuilt-output clause does not.
- **So:** by the terms as written, audio made on the paid tier and kept on our server may go on being used after the
  account is closed; to remove the doubt, **ask Microsoft in writing before buying** and keep their answer and a copy
  of the terms of the purchase date in `docs/permissions/`.

## 13. Decision (the author, 2026-12-02): Microsoft Azure

After hearing the samples of SILMA and Chatterbox (made on his machine, demo voices only, never published) and
Azure's voices in Edge, **the author chose Microsoft Azure** (prebuilt neural voices, paid tier). The open models are
set aside: their Docker image is removed; the eight samples are kept in his private folder
(`ai-agent-workspace/Tajweed/tts-samples/samples/`) in case they are wanted again; Habibi was not run to the end.

**Next, in order:**
1. The author creates the Azure account (pay-as-you-go) and sends **letter 15** (keeping the audio after the
   subscription ends); letters **16** (HadeethEnc) and **17** (Quran Foundation) for the texts themselves.
2. With the Azure key in the backend's environment (never in GitHub): a page of samples — the same hadith and
   explanation in every Arabic male neural voice, and a male voice in each of our languages — for him to choose the
   voices the visitor may pick from (§7.1).
3. The plan of the code (tables, the batch job, the storage folder, the `tj-listen` component) written for his
   approval before any code (§1: plan, ask, then code); a database change lists its tables and columns first.

## 14. The Quran Foundation's answer (2026-12-06) and what it changes

Letter 17 answered (`docs/permissions/answers/17-quran-foundation-2026-12-06.md`):

1. **Their tafsirs and translations may be read aloud.** The audio is treated like its text: kept on our server only
   while the text is synced (Content Sync, at least every 7 days), made again when the text changes, **deleted with
   the text or when our Quran Foundation access ends**. So, unlike the rest of the audio (§12), this audio is never
   kept after that account ends — the audio table records each file's source so it can be removed with it.
2. **Conditions:** the voice labelled «صوت آلي»; each tafsir and translation credited by name beside the player; no
   sample review needed.
3. **The speech service must not keep the text or train on it.** Microsoft's page «Data, privacy, and security for text
   to speech» (updated 2026-11-24, read 2026-12-06): the **real-time** API does not retain the text or the audio;
   **batch synthesis stores the input text** until deleted; nothing explicit about training on prebuilt-voice input.
   ⇒ **Their texts go to Azure through the real-time API only, never batch synthesis** (our own job calls it, one text
   after another, ahead of time — the app's speed is unchanged, §11); letter 15 asks Microsoft to confirm in writing
   (question 5). Until that answer, their texts wait; HadeethEnc's wait for letter 18.
4. **Al-Minshawi's word timings:** `chapter_recitations:9` in Content Sync, measured on **their** chapter audio files.
   A part of an ayah quoted inside a tafsir can then be played exactly (§7 point 3). ☐ On our account: that the
   resource is offered, which recording it is (compared with the one we play from mp3quran), and the terms for
   streaming their audio in the app.

## 15. IslamHouse's answer (2026-12-15)

HadeethEnc's hadiths and explanations and QuranEnc's translations **may be read aloud** by the synthetic voice, as
described in letter 18: the text exactly as published, «صوت آلي — النص المكتوب هو المرجع» written beside the button,
the audio made again when the text changes; the ayahs never read by a synthetic voice
(`docs/permissions/answers/18-islamhouse-2026-12-15.md`).
