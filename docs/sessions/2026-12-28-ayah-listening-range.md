# 2026-12-28 — From an ayah: how far to listen

The author, with a picture of an ayah's sheet: the default reciter is Sheikh Muhammad Siddiq al-Minshawi; and after the ayah and the sheikh are chosen, a choice of this ayah only, from an ayah to an ayah, to the end of the surah
or to the end of the mushaf. Then a copy of the database.

## Done (web)

- **The sheet of an ayah (F26)** has four choices under the reciter:

| Choice | What is heard |
| --- | --- |
| This ayah only (at first) | the ayah, repeated as chosen |
| A range | from an ayah to an ayah of the surah; it starts at the ayah pressed and both ends can be moved; repeated as chosen |
| To the end of the surah | from the ayah to the surah's last one, repeated as chosen |
| To the end of the mushaf, then from al-Fatihah again | the mode of the recitation page (F3), not repeated |

- A recitation that plays whole surahs only has none of them and says so, as before.
- **The tafsirs of the ayah:** the sheet became taller and they opened below the screen (a browser test found it): the sheet now moves to them when they open.
- The guide of F26 in the 22 languages; the two new texts too.
- **The default reciter stays al-Minshawi, murattal** (`DEFAULT_RECITATION`): his decision, nothing changed.

## Checks

| Check | Result |
| --- | --- |
| 156 unit tests, 49 browser tests, lint, the production build | passed |
| Played in a muted browser at triple speed, al-Minshawi's murattal | al-Ikhlas 2 alone stopped at its end; 1 – 3 stopped after 3; from 3 to the end of the surah stopped after 4; from al-Nas 5 on, al-Fatihah began after it |
| Seen | the sheet in Arabic on a desktop and a phone, in German on a desktop; the guide in Arabic |
| Not seen | the other languages; nothing was listened to by ear |

**The database** was copied after this, as he asked: `tajweed-2026-12-28-005538.dump` (523 MB) in the private folder, read back whole and its SHA-256 compared; the newest three copies are kept.
