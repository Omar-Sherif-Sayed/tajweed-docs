# The seek bar — a waveform cut by the ayahs (approved 2026-12-11 and 2026-12-25; built 2026-12-25)

The author chose (2026-12-09 / 12-11): a bar like SoundCloud's waveform, cut into one segment per ayah, each as long as
the ayah lasts — «موافق علي الجدول الجديد». This file lists what is built, the exact table and the two points still
his to approve. **Built on 2026-12-25: §7.**

## 1. What the visitor sees

- The bar of the playing surah: one segment per ayah, its width the ayah's duration from the timings
  (`/v1/recitations/{id}/surahs/{n}/timings`); inside each segment the loudness of the recitation as thin bars; the
  played part in design 3's dot colour, the rest muted; the ayah under the pointer named on hover; a tap or drag seeks.
- Until the waveform is ready (and for a recitation without timings): plain segments, or one plain bar — **never a drawn
  wave that is not the recording's own**.
- EveryAyah's per-ayah recitations: segments from each file's duration (later step). The radio: no bar (it is live).

## 2. Why the server computes it

The browser cannot: it would have to download and decode the whole file (al-Baqarah: 131 MB, about 2.5 GB once decoded)
before drawing. The server reads each surah file once, keeps only the loudness — about 10 bytes a second — and serves it
to every visitor.

## 3. The table (Flyway 1.9.0, `reciter` module)

`audio_waveform` — the loudness of one surah file of one recitation:

| Column | Type | Note |
| --- | --- | --- |
| `pk_id` | `bigint` identity | primary key `pk_audio_waveform` |
| `recitation_id` | `smallint` not null | `fk_audio_waveform_recitation` → `recitation(pk_id)` |
| `surah_id` | `smallint` not null | `fk_audio_waveform_surah` → `surah(pk_id)` |
| `source_url` | `varchar(300)` not null | the file it was read from |
| `source_length` | `bigint` | the file's size then — a change means it is read again |
| `source_etag` | `varchar(200)` | the file's ETag then, when the CDN gives one |
| `duration_ms` | `integer` not null | the decoded duration |
| `step_ms` | `smallint` not null | 100 — one value per tenth of a second |
| `peaks` | `bytea` not null | one byte per step: the loudest sample in it, 0 – 255 |
| `computed_at` | `timestamptz` not null | |
| `created_at`, `updated_at` | `timestamptz` not null | as every table |

Unique `uk_audio_waveform_recitation_surah` (`recitation_id`, `surah_id`). Size: al-Baqarah ≈ 72 kB; a whole moshaf
≈ 1 MB; only what is played is computed.

## 4. The endpoint

`GET /v1/recitations/{id}/surahs/{n}/waveform` →

- `200` `{ durationMs, stepMs, peaks }` (`peaks` in base64), with a long `Cache-Control` and an `ETag`;
- `202` `{ status: "COMPUTING" }` the first time — the server queues the file (one at a time, so mp3quran is never
  flooded) and the client asks again later;
- `404` for a recitation or surah that does not exist.

## 5. Two points for the author

1. **The decoder**: **ffmpeg** (recommended — LGPL build; it reads the file straight from the CDN and hands back the
   samples, nothing written to disk), run by the backend as a separate program: it must be installed on the server
   (one line in the Docker image) and on his machine for development (`winget install ffmpeg`). The alternative, a Java
   library (JLayer, LGPL), needs no install but has not been released since 2008.
2. **Our server reads each played surah file once** from mp3quran (within its terms: «يحق لأي زائر أو مطور استخدام اي
   مادة أو رابط من الموقع»); EveryAyah's files are not read until it answers (streaming only, his decision of
   2026-11-22). The file is never kept — only its loudness.

## 6. The author's answer (2026-12-11) and what ffmpeg is

The author: ffmpeg approved («تمام مع أقتراحك باستخدام ffmpeg»), and asked how large it is, how much memory and CPU it
takes, and what exactly it does.

- **What it is**: a program, not a Java library and not code of ours — the backend runs it as a command (as a person
  would in a terminal), reads the numbers it prints, and keeps 1 byte per tenth of a second. Its licence (GPL / LGPL)
  does not touch our code, because it runs as a separate program.
- **What it reads**: only a surah that a visitor plays, the first time it is played in that recitation — never every
  moshaf at once (that would pull ≈ 0.9 TB out of mp3quran). The next visitor gets the stored result; the file is
  read again only if mp3quran changes it.
- **Size**: on the server, a static Linux build ≈ 80 – 130 MB in the Docker image (a build with the MP3 decoder only is
  a few MB, to try later); on the author's machine `winget install Gyan.FFmpeg.Essentials` (version 9.0.2, read
  2026-12-11) — ☐ its exact size measured when installed.
- **Memory and CPU (estimates, ☐ measured on the first real run)**: tens of MB of memory while it runs, nothing after;
  MP3 decoding is hundreds of times faster than real time on one core — al-Baqarah (about 2 hours of recitation) a few
  seconds of CPU; the time is the download itself (131 MB). One file at a time, so the server is never loaded by it.
- Letter 07b tells mp3quran about this reading.

## 7. As built (2026-12-25, the author: «تمام موافقة ثبتة وأبدأ»)

**What differs from the plan above:**

- **The backend downloads, not ffmpeg.** It passes the file to ffmpeg as it arrives; ffmpeg is allowed no address and no file
  (`-protocol_whitelist pipe`). One request gives the file, its size and its ETag, and half a file is a failure, never a short surah.
- **A third answer:** `200` with `UNAVAILABLE` where there is nothing to read (EveryAyah, ffmpeg missing) or a file failed in the last hour.
  The client keeps the plain bar.
- A played surah's file is compared with its source again after 30 days (`updated_at` = the last comparison), and read again only if it changed.
- A recitation without timings has the wave in one piece; a range shows only the range.
- **The bar runs in the page's direction**: from the right in Arabic, like the ayahs of the mushaf.
- Ayahs stand apart where a segment has 8 pixels on average; al-Baqarah's 286 run on, and the ayah is named under the pointer.
- Keys: arrows 5 seconds, Page Up / Down an ayah, Home, End.

**Measured on the author's machine** (al-Husary's murattal, real mp3quran files):

| Surah | Sound | File | Read in | Kept |
| --- | --- | --- | --- | --- |
| Al-Fatihah (recitation 5) | 56 s | 0.9 MB | 1.6 s | 569 bytes |
| Al-Baqarah (recitation 5) | 3 h 19 min | 191 MB | 35 s, download included | 120 kB |

ffmpeg took 18 to 34 MB of memory. Its last timing (3:19:16) and the file's length (3:19:17) agree.

**ffmpeg on the author's machine:** 9.1 «essentials» (gyan.dev), in `C:\Programming\Programs\ffmpeg-9.1-essentials_build` (330 MB unpacked), on the user's
`PATH`. `winget install` failed on GitHub's certificate (AGENTS.md §1), so the same file was downloaded with certificate checks on and its SHA-256 compared with
winget's. ⚠ IntelliJ must be closed completely and opened again to see it.

**All the recitations, in batches** (the author, 2026-12-25: «كمل علي كل السور … قسمهم»; this replaces «never every moshaf at once» above). A script asks the
author's own backend for one surah after another, ten recitations a batch; what is kept is answered at once, so it can stop and go on another day. No sound
is written to the disk: it passes through memory to ffmpeg. Measured: recitation 1 (al-Minshawi) whole in 11 minutes, 114 surahs; about 14 kB kept a surah.
For the 299 recitations, estimated from the size of surah Ya-Sin in 251 of them: about 500 GB downloaded, about
0.4 GB in the database, and about three days without a stop (393 surahs, 6.9 GB in the first full hour). The author agreed («كمل كلهم»). ⚠ Letter 07b says a file is read when it is first played: it must be corrected before it is sent; so must «one file at a time» (eight were read at once).

**Faster (the author, 2026-12-25: «لو تمام سرعها»).** The limit was the speed of one connection to mp3quran (6 – 8 Mbit/s), not the disk or the processor. The backend now
reads several files at once (`WAVEFORM_PARALLEL`, 1 by default; 8 on his computer for this work), over HTTP/1.1, one connection a file. One file: 17 – 19 Mbit/s. Four: 28 – 30.
Eight: 52 – 60 on average over ten minutes and more, 2026-12-26 — 17 to 20 hours for what was left (24,191 surahs), if the line holds. A connection that hangs is given up after a minute
(`WAVEFORM_STALL`); before, it held its place for 15. What fails is asked again an hour later, twice.

**Finished 2026-12-26 at about 11 a.m.:** all 28,486 surahs of the 299 recitations, none left unread: 6,867 hours of sound, 431 GB read, 259 MB in the database.
The work had stopped at 7:54 at a short drop of the internet line; since then the script waits until the source answers. The length of every wave agrees with its duration.
The database was backed up after it (521 MB, read back whole). ⚠ The comparison found [recordings that look wrong at the source](../data-sources/recordings-to-check-2026-12-26.md).

**Left:** ☐ the size of the Docker image with ffmpeg (the image was not built) · ☐ EveryAyah's ayah files, after its answer · ☐ letter 07b, which tells
mp3quran of this reading, is not sent yet · ☐ the phones.
