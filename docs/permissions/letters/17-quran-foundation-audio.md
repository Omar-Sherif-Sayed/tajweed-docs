# Quran Foundation — reading tafsirs and translations aloud in a synthetic voice (drafted 2026-12-02)

| | |
| --- | --- |
| **To** | Quran Foundation — Content APIs |
| **Address** | developers@quran.com (the address on api-docs.quran.foundation) |
| **Why** | The read-aloud feature (`docs/plan/read-aloud-plan.md` §10.3): the tafsirs and translations of the meanings come from the Quran Foundation through Content Sync. Their Developer Terms allow showing the content in the app and forbid redistributing it; they do not say whether the text may be sent to a speech service (Azure, or an open model on our own server) and kept as audio. Until they answer, the tafsirs and translations are not read by a machine voice. Also asked: word-level timings of al-Minshawi's murattal (§7 point 3 — playing a part of an ayah quoted inside a tafsir) |
| **Status** | ✔ sent and answered 2026-12-06 — **yes** to all three, with conditions ([../answers/17-quran-foundation-2026-12-06.md](../answers/17-quran-foundation-2026-12-06.md)) |

---

**Subject:** Tajweed app — may tafsir and translation texts be read aloud by a synthetic voice? (and word timings)

Assalamu alaykum,

We use the Quran Foundation's Content APIs (Content Sync) in «Tajweed - The Noble Quran and Its Sciences», a free
app for the web, Android and iPhone with no advertisements, no accounts and no data collection. We show seven Arabic
tafsirs and the translations of the meanings in 18 languages, unchanged and credited, as your Developer Terms require.

We are adding a "listen to this page" button for people who cannot read or prefer to listen:

1. **Ayahs** are always played in a human recitation (Sheikh Muhammad Siddiq al-Minshawi, murattal), never by a
   machine voice.
2. **Other text** on the screen — a tafsir, a translation — would be read by a **synthetic male voice**, clearly
   labelled as synthetic, with the written text staying on screen, unchanged and credited.
3. The audio would be generated **once** (either by Microsoft Azure's text-to-speech service or by an open-source
   model running on our own server), **stored on our own server** with the rest of the synced content, served only
   inside the app, regenerated when the text changes at a sync, and deleted if the content is removed or the
   account ends.

Our questions:

1. Do your terms allow tafsir and translation texts obtained through Content Sync to be converted to audio in this
   way and kept on our server? If so, may the text be sent to a third-party speech service (Azure) for the
   conversion, or only processed on our own server?
2. Any conditions you would like (attribution in the audio, specific tafsirs or languages only, review of samples)?
3. Do you offer **word-level timings** for Sheikh al-Minshawi's murattal recitation? We would use them to play only
   the words of an ayah when a tafsir quotes part of it.

Jazakum Allahu khayran,

Omar Sherif
Developer of «Tajweed - The Noble Quran and Its Sciences»
