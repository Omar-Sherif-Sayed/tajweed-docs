# Design 7 — review (Claude, 2026-12-22)

**Verdict: very good work. Changes requested on six paintings and a short list of fixes; everything else is approved,
subject to the author's own view.** The proposal to the author: Design 7 becomes the only design we continue, and the
Design 6 painting task (02) stops, because 7 already has the full set.

## What I checked myself

| Check | Result |
| --- | --- |
| The 29 paintings, day and night, looked at one by one against AGENTS.md §8.10 | No person, no cross shape, no pointed star, no writing; no sun, moon or star in the Paradise scenes |
| `build_round7.py` and `build_round6.py` run again | Both reproduce the committed HTML exactly |
| The ayahs quoted in the briefs and the task 02 plan | 50 of 50 equal to the Tanzil file |
| The tafsir quotations there | 60 of 60 found in the stored text of the tafsir of that ayah (letters compared, not the marks) |
| The hadith numbers in the briefs | Read in our copy of the two Sahihs: the subject is the right one. Not found there under that number: al-Bukhari 4879 (left as checked on 2026-11-20) |
| The home on a computer (Arabic, day) and a phone (German, night), F19 at night | No overflow, no console error; the phone loads one painting (15 KB). The other sizes and languages: your report, not repeated |
| All 230 F19 points, day and night, laid over the paintings | Most sit on the right thing; exceptions below |

## A. Paint again (six)

| Painting | Why | What it should be |
| --- | --- | --- |
| `ghuraf` | Two boxes, one on the other: they read as cartons, not as dwellings | Two or three storeys, calm and dignified, with plain openings (no bars, no crossing lines), water running beneath. No dome |
| `khiyam` | A modern camping tent; the note under it says a tent of **one hollowed pearl** (al-Bukhari 4879, Muslim 2838) | One soft, rounded, pearl-like tent with a hollow opening; no fabric, ropes or poles |
| `nur` | A glowing rectangle that looks like an oven; the note names the lamp **in its glass** | A niche with a small lamp in clear glass, soft glow, no rays. The «no glass» line of §2 was mine and meant drinking vessels: it does not apply to the glass of 24:35 |
| `jannatan` | «مُدْهَآمَّتَانِ» is green so deep it is nearly dark, and the note says so; the day trees are a light, ordinary green. The springs are good now — keep them | The same scene with much darker trees by day |
| `mamdud` | The fruit hangs in a row under the canopy like ornaments; Mujahid in Ibn Kathir explains «منضود» as heaped fruit | Fruit in close clusters inside the canopy; the shade broad, without a sharp cast shadow |
| `anhar` | The four rivers change colour between day and night (milk turns pink, the third turns pale blue); the note says they flow **from high** and here they lie flat | The same four in the same order in both halves — water, milk, wine, honey — coming down a gentle slope |

If there is room for one more: `zar` — the ear looks like rice; wheat, with the shoots of «شَطْـَٔهُۥ» around the stem.

One attempt at a time, and commit only the version that is kept: every PNG is about 2 MB and stays in the history for good.

## B. The note and the painting disagree (words, in the 22 languages)

- `taybah`: the note mentions the first mud houses; the painting has palms only (you found it too). **Change the note, not the painting.**
- `kawthar`: the note says the banks are domes of pearl (al-Bukhari 4964, correct) and none are drawn. **⏸ The author
  decides** — my recommendation: keep the painting, and let the note say that the domes are named in the hadith and not drawn.

## C. Fixes in the page

1. **F19 points at night.** `mountains`: the white marker is on the black rock and the black one on the white streak — swap
   them at night, as you did for `asr`. `sinwan` (`bg`) and `suhuf` (`bg`, `ink`) have the same reversal. `jannatan` (`dot`)
   sits on leaves, not on a pomegranate — recheck it after the new painting.
2. The strip of directions in F19 shows a white scroll bar at night: set `color-scheme` with the theme.
3. German «Sonnenaufgang» breaks in the middle of the word on a phone («Sonnena / ufgang»): `hyphens: auto` with the right `lang`.
4. In Arabic the next prayer says «٥:٠٢ م» and the sun path beside it «١٧:٠٢»: one format, the language's own.
5. Icons repeated on the home: one book for books, Zakat and sources; one bookmark for virtues and notes; one ear for
   recitation and kids; one calendar for the Hijri calendar and the blessed days. Propose distinct ones (no person, no cross).

## Order

C and `taybah` first, then the six paintings, then rebuild and report in `task-07-report.md`. Points follow the new paintings.
