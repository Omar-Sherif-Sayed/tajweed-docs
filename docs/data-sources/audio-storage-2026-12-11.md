# Keeping the recitations on our own server — the facts (2026-12-11)

The author asked (2026-12-11): «التلاوات كلها الصوت مش عندنا؟ ليه مش متخزنة … لو حصل أي مشكلة في (mp3quran أو EveryAyah)
كده الدنيا عندنا مش هاتشتغل؟ وهل الموافقات … بتسمح إننا نخزن ملفات الصوت دي عندنا … وأيه الصعوبات». This file gathers what
is known, for his decision. Nothing has been downloaded.

> **Decided by the author (2026-12-14): no copy on our server — too costly** («بلاش الفكره دي لأنها مكلفة»). Instead, a
> second free source of the same recordings: [`second-audio-sources-2026-12-14.md`](second-audio-sources-2026-12-14.md).

## 1. Where the audio is today

- **Streamed from its source, never copied to our server**: the parent `AGENTS.md` §5 ("Audio is streamed from its
  source … unless a source gives written permission to mirror") and §15 (the hosting plan counts no storage or traffic
  for audio).
- The catalogue (read from the author's database, 2026-12-11): 325 recitations; 299 of them have mp3quran surah files
  (`cdn.mp3quran.net`, behind Cloudflare), 28,486 files in all; 52 EveryAyah folders of per-ayah files
  (`everyayah.com`, behind BunnyCDN) serve 35 recitations: 26 as their only source, the rest as a fallback that was
  measured to be the same recording.
- **When a source fails** (F11, `SourceFailover`): the player retries without end, moving to the next source of the same
  recitation; a daily health check (`HEAD` of every source) flags a dead one. A recitation with one source only — most of
  mp3quran's — stays silent while that source is down; nothing else in the app depends on them (the Quran text, the
  tafsirs, the adhkar, the prayer times are ours).

## 2. What the sources allow

| Source | Keeping a copy on our server | Read |
| --- | --- | --- |
| mp3quran.net | Its privacy page: «جميع الحقوق متاحة للجميع و يحق لأي زائر أو مطور استخدام اي مادة أو رابط من الموقع»; its contact page: «حقوق الموقع متاحة للجميع حتى ولو كانت لإغراض تجارية». A copy is therefore within its words; ⚠ the recordings themselves belong to the reciters (or their heirs and the radios that recorded them) — mp3quran does not say it holds their rights. The courtesy letter (07) could not be sent: the contact form fails. | 2026-11-20 |
| EveryAyah | No published terms; request #20971 (through Quran.com, 2026-11-20) unanswered. The author's decision (2026-11-22): streaming only, downloads off. **No copy.** | 2026-11-22 |
| Quran Foundation | Its developer terms allow a download **on the visitor's device** (private storage, credited, deleted when removed) — not a copy on our server. | 2026-11-21 |

## 3. The size (measured 2026-12-11 with `HEAD` requests, nothing downloaded)

| Recitation | Files | Size |
| --- | --- | --- |
| al-Minshawi, murattal | 114 | 1.67 GB |
| al-Minshawi, mujawwad | 114 | 4.81 GB |
| Badr al-Turki, murattal | 114 | 2.16 GB |

One surah: al-Fatihah 0.84 MB, al-Baqarah 131 MB (al-Minshawi). At about 2 – 3 GB a moshaf, the 299 mp3quran moshafs are
**about 0.7 – 0.9 TB**, and EveryAyah's 52 folders perhaps 0.05 – 0.1 TB more.

## 4. The difficulties

1. **Storage**: about 1 TB — far beyond a small server's disk (§15 plans 0 – 6 USD a month); it needs object storage.
2. **Traffic** — the larger cost: one hour of listening is 30 – 60 MB; 1,000 listeners an hour a day are 1 – 2 TB a
   month, served by us instead of by mp3quran's CDN. Object storage with a CDN is paid by the GB served, unless one with
   free egress is chosen (☐ prices read when chosen).
3. **Keeping it correct**: every file checked when copied (size, duration, the surah's ayah count against the timings),
   and copied again when the source corrects a file; the timings must match our copy, not theirs.
4. **Rights**: the reciters' and radios' rights (§7.5); Apple may ask for proof of the right to distribute.
5. **Our server becomes the single point**: a copy helps only as a second source beside the original, not instead of it.

## 5. Options for the author

| | What | Cost | Needs |
| --- | --- | --- | --- |
| A | Keep streaming (today) | none | — |
| B | **Our copy as the second source** of the most listened recitations (say the requested reciters, about 40 moshafs ≈ 100 GB), mp3quran first, ours when it fails | storage ≈ 100 GB; traffic only while mp3quran is down | his OK, a storage choice; mp3quran's clause already allows it |
| C | A copy of every mp3quran moshaf as a second source | ≈ 1 TB storage | as B, larger |
| D | Ask mp3quran to confirm mirroring in writing (letter 07, through x.com/mp3quran or facebook.com/MP3Quran since the form fails) | none | his sending it |

The agent's recommendation: **D, then B** — a second source for the recitations most used, the original first; EveryAyah
stays streaming until it answers. Letter D written: [`07b-mp3quran-mirror.md`](../permissions/letters/07b-mp3quran-mirror.md).

## 6. What a copy would cost (prices read 2026-12-11)

The author asked (2026-12-11) what keeping every recitation would cost. mp3quran only (≈ 0.9 TB); EveryAyah is not
copied until it answers.

| Where | Price (official page) | 0.9 TB, a month | Traffic to listeners | Note |
| --- | --- | --- | --- | --- |
| **Backblaze B2** | $6.95 / TB / month; egress free up to 3× the stored amount each month, then $0.01 / GB | **≈ $6.3** (≈ $75 a year) | ≈ 2.7 TB a month free | **Not on Cloudflare** — mp3quran's own CDN is Cloudflare, so a copy elsewhere still answers when Cloudflare fails |
| Cloudflare R2 | $0.015 / GB-month, **$0.0185 from 2027-01-01**; egress free; reads (`GetObject`) $0.36 / million after 10 million free | ≈ $16.6 | free, unlimited | the same company as mp3quran's CDN — a Cloudflare outage silences both |
| Hetzner Storage Box BX11 | €3.20 / month (1 TB, before VAT), traffic unlimited | ≈ €3.2 | unlimited, but **10 connections at a time**, shared speed | a backup of the files only — cannot serve listeners |

Besides the monthly price: copying 0.9 TB out of mp3quran once (to be spread over days, a file at a time — letter 07b
asks how they prefer it); every file checked after the copy; an account with a payment card in the author's name (the
author creates it). The most used recitations only (≈ 100 GB): ≈ $0.70 a month on B2.

**The agent's view**: B2 as the second source — the cheapest, outside Cloudflare, and its free traffic (3× the stored
amount) covers the hours when mp3quran is down; first the requested reciters, then everything if the author wants;
after mp3quran answers letter 07b.

Pages read: backblaze.com/cloud-storage/pricing, developers.cloudflare.com/r2/pricing (dated 2026-12-08),
hetzner.com/storage/storage-box/bx11, docs.hetzner.com/storage/storage-box/general.
