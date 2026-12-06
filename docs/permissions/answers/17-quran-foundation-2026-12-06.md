# Quran Foundation — answer to letter 17 (2026-12-06)

| | |
| --- | --- |
| **From** | The Quran Foundation (a member of its team, from a `quran.com` address, signed «Quran Foundation»; the message signed by `quran.com`, read by the author in Gmail) |
| **To** | The author, 2026-12-06, in the thread of letter 17 (`../letters/17-quran-foundation-audio.md`) |
| **Subject** | Re: Tajweed app: may tafsir and translation texts be read aloud by a synthetic voice? (and word timings) |

## What it says (in our words)

1. **Yes — reading their tafsirs and translations aloud is allowed.** Audio made from a tafsir or a translation is
   treated **like its source text**: it may be kept on our server **while the source stays current through Content
   Sync**, made again when the text changes, and deleted when the text is removed or our access ends — as letter 17
   proposed. The conversion may be done by **Azure or by our own server**, **on condition that the speech service does
   not keep the text or use it to train its models**.
2. **Conditions:** the voice is **labelled as synthetic**, and **each tafsir and translation is credited by name**.
   They do **not** need to review samples.
3. **Word-level timings of Sheikh al-Minshawi's murattal exist**: Content Sync resource **`chapter_recitations:9`**,
   measured from the start of **their own chapter audio files** (not mp3quran's).

They point to two pages of their documentation: the FAQ on training AI models
(`api-docs.quran.foundation/docs/tutorials/faq/#can-i-use-qf-content-to-train-an-ai-model`) and the audio resource
identities of Content Sync (`…/docs/tutorials/content-sync/getting-started/#audio-resource-identities`).

## What it settles

- **The tafsirs and translations may be read aloud** (read-aloud plan §10.3, §14) — until now they were held back.
- **The audio follows the text's rules:** kept only while synced (at least every 7 days, as their terms require), made
  again on a change, deleted with the text or when the account ends. **Unlike the Azure question (letter 15), this
  audio is not ours to keep after the Quran Foundation account ends.**
- **Azure is acceptable only if it keeps nothing and trains on nothing.** Microsoft's page «Data, privacy, and
  security for text to speech» (learn.microsoft.com, updated 2026-11-24, read 2026-12-06): with the **real-time**
  synthesis API, «Microsoft doesn't retain or store the text that you provide» and does not store the audio; with
  **batch synthesis** (Long Audio API) the input text **is stored** in Azure storage until deleted. The page says
  nothing explicit about training on prebuilt-voice input. ⇒ **only real-time synthesis is used for their texts**, and
  letter 15 now also asks Microsoft to confirm in writing that the text is not used to train their models.
- **A part of an ayah quoted in a tafsir can be played** in al-Minshawi's voice from `chapter_recitations:9` with its
  word timings — ☐ check on our account: that the resource is offered to us, that its audio is the same recording as
  the one we play, and how their audio files may be streamed in the app.
</content>
</invoke>
<invoke name="Bash">
<parameter name="command">cd "C:/Programming/WorkSpaces/Tajweed - The Noble Quran and Its Sciences/tajweed-docs" && python -I - <<'EOF'
def rep(p,pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:60]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='\n').write(s)
ans="../answers/17-quran-foundation-2026-12-06.md"
rep('docs/permissions/letters/17-quran-foundation-audio.md',[("| **Status** | ⏸ sent by the author 2026-12-06 — waiting for the answer |",
 f"| **Status** | ✔ sent and answered 2026-12-06 — **yes** to all three, with conditions ([{ans}]({ans})) |")])
rep('docs/permissions/letters/README.md',[("| ⏸ sent by the author 2026-12-06 — waiting for the answer — tafsirs and translations read aloud; word timings of al-Minshawi |",
 "| ✔ answered 2026-12-06 ([answer](../answers/17-quran-foundation-2026-12-06.md)) — tafsirs and translations may be read aloud (synthetic voice labelled, each credited, the speech service keeps nothing and trains on nothing); al-Minshawi's word timings in `chapter_recitations:9` |")])
# letter 15: real-time synthesis + training question
rep('docs/permissions/letters/15-microsoft-azure-tts.md',[
 ("| **Status** | ☐ ready — the author sends it (after creating the Azure account) |",
  "| **Status** | ☐ ready — the author sends it (after creating the Azure account). **Changed 2026-12-06:** real-time synthesis instead of batch, and question 5 — the Quran Foundation's condition (`../answers/17-quran-foundation-2026-12-06.md`) |"),
 ("1. Generate each audio file **once**, on the paid tier, with batch synthesis.",
  "1. Generate each audio file **once**, on the paid tier, with the **real-time** synthesis API (not batch synthesis,\n   so that no input text is stored)."),
 ("4. If a prebuilt voice is later retired, may we keep using the audio already generated with it?",
  "4. If a prebuilt voice is later retired, may we keep using the audio already generated with it?\n5. Some of our texts are licensed to us on the condition that the speech service **neither keeps the text nor uses\n   it to train its models**. Your page «Data, privacy, and security for text to speech» says the real-time API does\n   not retain the text. Can you confirm in writing that text sent to the real-time API with prebuilt neural voices\n   is **not stored, logged or used to train or improve any Microsoft model**?"),
])
p='docs/plan/read-aloud-plan.md'
s=open(p,encoding='utf-8').read()
rep(p,[
 ("(☐ whether al-Minshawi murattal is one, and its terms). Until then a part is skipped with a pause — never the whole\n   ayah played for a part.",
  "(✔ 2026-12-06: al-Minshawi murattal is one — `chapter_recitations:9`, §14). Until it is built a part is skipped with\n   a pause — never the whole ayah played for a part."),
 ("so that needs **their written permission**; until then they are not read by a machine voice.",
  "so that needs **their written permission**; until then they are not read by a machine voice. **✔ Given 2026-12-06 — §14.**"),
 ("(a batch\n  job — on a machine with a GPU for an open model, or Azure's batch synthesis)",
  "(a batch\n  job — on a machine with a GPU for an open model, or Azure's real-time API called by our job; **not** Azure's batch\n  synthesis, which stores the input text — §14)"),
])
s=open(p,encoding='utf-8').read()
s=s.rstrip('\n')+"""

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
"""
open(p,'w',encoding='utf-8',newline='\n').write(s+"\n")
rep('AGENTS.md',[
 (" and 17 (the Quran Foundation — reading aloud, word timings), all sent 2026-12-06;"," all sent 2026-12-06 (17, the Quran Foundation, ✔ answered the same day: reading aloud allowed with conditions — `docs/permissions/answers/17-quran-foundation-2026-12-06.md`);"),
 ("| 2026-12-06 | Sixty-fifth update (the author):",
  "| 2026-12-06 | Sixty-sixth update: the Quran Foundation answered letter 17 — their tafsirs and translations may be read aloud by a synthetic voice (labelled, each credited; the audio kept only while synced; the speech service keeps nothing and trains on nothing — so Azure's real-time API only, never batch synthesis); al-Minshawi's word timings in `chapter_recitations:9`; letter 15 gains a question on training (`docs/plan/read-aloud-plan.md` §14). |\n| 2026-12-06 | Sixty-fifth update (the author):"),
])
EOF
git status --short