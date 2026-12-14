# A second source for the recitations when mp3quran is down (2026-12-14)

The author (2026-12-14): keeping the files on our own server is dropped, being too costly — «بلاش الفكره دي لأنها
مكلفة»; are there other free sources of the same mushafs that allow us to use them, as a second source when mp3quran
fails? Nothing was downloaded: the lists are the sources' own JSON, and the files were compared with `HEAD` requests
(size only).

## 1. The candidates

| Source | What it has | Its terms (read 2026-12-14) | Network | Verdict |
| --- | --- | --- | --- | --- |
| **Quran Foundation — QuranicAudio** (`download.quranicaudio.com`) | 177 entries (`quranicaudio.com/api/qaris`): about 110 Hafs moshafs, taraweeh of Makkah and Madinah, non-Hafs riwayat, recitations with translations | **Already covered by our agreement** — the developer terms (last updated 2026-11-20) name `quranicaudio.com`, `download.quranicaudio.com`, `verses.quran.com` … as Quran Foundation content «whether or not they are obtained through the APIs»: shown in the app, **credit the Quran Foundation and the reciter**, never rehosted, nothing kept on a server more than a week. quranicaudio.com's own About page (older): personal use, no commercial use, the files «come from many different sources», mp3quran among them | BunnyCDN (Germany), `Access-Control-Allow-Origin: *` | ✔ **the best second source** — no new letter needed |
| **Islamic Network — AlQuran Cloud** (`cdn.islamic.network/quran/audio-surah/128/{edition}/{n}.mp3`) | 157 complete surah editions (its own `info/by-surah/info.json`) | «The website, the API and the audio CDN are completely free»; «You may stream, embed and download the recitations for personal and educational use»; the recordings «remain the copyright of their … reciters»; «If you put them in a commercial product, the reciters may ask you to remove them»; a large app should «get in touch»; «Please cache audio on your side» (terms last updated 2026-11-13) | its own CDN on Hetzner (not Cloudflare); **no CORS header** — fine for playing, not for reading the bytes in the browser | ◐ usable for a free, educational app, **after a short message** (letter 20) |
| EveryAyah | per-ayah files, already a fallback where it is the same recording | request #20971 unanswered; streaming only (the author, 2026-11-22) | BunnyCDN | as today |
| King Fahd Complex audio | — | the two pages found for its audio (`qurancomplex.gov.sa/en/?p=3979`, `?p=4973`) answer 404 today | — | ☐ look again later |
| archive.org, tvquran, assabile, YouTube | scattered uploads by third parties | no owner's permission; YouTube shows ads | — | ✗ not used |

## 2. Are they the same recordings as mp3quran?

A second source is useful as it is today only if it plays **the same recording**: the ayah timings, the highlighting
and the seek bar's segments come from mp3quran's timings. Compared by file size, surahs 1, 2 and 114 (`HEAD`):

| Our recitation | QuranicAudio | Islamic Network |
| --- | --- | --- |
| 1 al-Minshawi, murattal | ✔ same file (± 1 – 7 kB of tags) | — |
| 2 al-Minshawi, mujawwad | ✔ same | ✔ same file + 90 kB (a cover image) |
| 5 al-Husary, murattal | ✔ same audio (a constant 15 kB less) | — |
| 6 al-Husary, mujawwad | ✗ another encoding | — |
| 10 Abdul Basit, murattal | ✗ another encoding (mp3quran's is 32 kb/s) | ✗ the same as QuranicAudio |
| 11 Abdul Basit, mujawwad | ✔ same | ✗ the same as QuranicAudio + 513 kB |
| 13 al-Tablawi, murattal | ✔ same (1, 114; 2 differs by 380 kB — ☐) | ✔ same + 523 kB |
| 18 Yasser al-Dosari | ✔ same | ✔ same + 527 kB |
| 19 al-Sudais | ✗ another | — |
| 20 al-Shuraim | ✔ same | ✔ same + 661 kB |
| 22 Fares Abbad | ✗ another | ✗ QuranicAudio's + 406 kB |
| 23 Saad al-Ghamdi | ✗ another | — |
| 24 Ali al-Hudhaifi | ✗ another | ✗ QuranicAudio's + 645 kB |
| 39 Muhammad Jibreel | ✔ same | — |
| 41 al-Banna, murattal | ✗ another | ✗ another |
| 53 Mustafa Ismail, murattal | ✗ another | ✗ QuranicAudio's + 477 kB |
| 55 Alafasy | ✔ same | ✔ same + 582 kB (2 differs — ☐) |

"Another encoding" may still be the same recording at another bitrate: ☐ measured by its duration (ffprobe reads only
the file's header) before it is attached. A source that is a different recording is not a fallback; it may become its
own recitation, with its own timings (the Quran Foundation gives timings for its chapter reciters).

## 3. The agent's proposal (for the author's approval)

1. **QuranicAudio as the second source** of every recitation where it is the same recording (the ✔ rows, then the rest
   of the catalogue matched the same way), the Quran Foundation and the reciter credited on the player and the
   Sources page; nothing of it kept on our server.
2. **Islamic Network as a third source** where it is the same recording, after letter 20 is answered (or without an
   answer, on the author's decision, since its terms already allow personal and educational use).
3. The three sit on three different networks (Cloudflare, BunnyCDN, Hetzner), so one outage does not silence a
   recitation. The player already moves to the next source by itself (F11).
4. Data only — rows in the existing `audio_source` table (its `provider` gains two values, `QF_AUDIO` and `ISLAMICNET`);
   no new table.

Pages read: api-docs.quran.foundation/legal/developer-terms, quranicaudio.com/about, quranicaudio.com/api/qaris,
alquran.cloud/terms-and-conditions, alquran.cloud/cdn, cdn.islamic.network/quran/info/by-surah/info.json.
