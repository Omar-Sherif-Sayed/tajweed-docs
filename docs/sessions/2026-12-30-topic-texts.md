# A station of «أبواب العلم» opens the text itself, 2026-12-30 (Claude)

The author: «ضيف العمودين», the two columns that [the same day's work](2026-12-30-manazir-lands.md) asked for. What al-Idrisi says of minerals, crafts and trade lies inside long parts, and a station opened the whole part.

## What changed

- **The database** (`V1_24_0__topic_texts.sql`): `topic_station_chapter.item_from` and `item_to`, both `smallint` and both empty for a whole chapter. A check wants both or none, only with a scholar's chapter. No other table changed and no row was lost.
- **The list** (`topics.json`): the places follow a colon, `NUZHAT_IDRISI/5:11-12`, or `NUZHAT_IDRISI/9:3` for one text. Still keys only. Texts that the chapter does not hold are left out with a warning.
- **The backend**: a station answers with the two places and with the first words of the first text (`DtoTopicScholarPlace`).
- **The web**: the first words stand under the part's title, so two places of one part are told apart. The link opens the part at its first text (`?at=`, `&to=`) and a line stands beside every text meant; the rest of
  the part stays around them. A part named several times shows its map once. No new word of the interface.

## The places chosen

43 places, 72 texts, all of «نزهة المشتاق», each read whole before it was chosen; the words «معدن», the stones and ores, the crafts, trade and pearls were looked for in the whole book first.

| Subject | Station | Places (part:text) |
| --- | --- | --- |
| The earth | ما يستخرج من البحر | 23:30–31 · 27:24–28 · 32:9 |
| | الأنهار | 5:2–3 · 25:10 |
| Trade | التجارة في البحر | 7:14 · 8:7 · 11:7 · 16:10 · 17:14 · 18:5–6 · 22:82 |
| | الصناعات | 15:29 · 16:34 · 21:3 · 26:81 · 26:87 · 27:41 · 32:64 · 32:90 · 32:98 |
| | المعادن | 5:11–12 · 9:1 · 9:3 · 14:9–12 · 17:9 · 22:31 · 29:42 · 29:70 · 32:76 · 32:124 · 58:5 |
| The lands | مكة · المدينة | 16:18–19 · 16:31–32 |
| | الشام | 26:83–84 · 26:87, and the whole of part 36 |
| | اليمن · عمان والبحرين | 7:12 · 7:14 · 17:9–10 · 17:11–15 · 27:19–23 |
| | مصر | 25:4–10 · 25:14, and the whole of part 15 |

- No text with a hidden passage (R23) was chosen.
- **Jerusalem stays the whole part**: the text on the Aqsa mosque (26:63) holds a hidden passage, and it is long in the churches of the city under the Franks.
- The other stations of the lands stay whole parts too: the whole part speaks of that land.
- ⚠ The places are the texts' numbers in the private file of the book. If the file is made again with its texts divided otherwise, they are read and chosen again.

## Checks

- **The data**: after the restart all 157 stations of the 8 subjects answer exactly as the list says; every opening is the beginning of its text in the book's file, and no place holds a hidden passage. The ayah marks: 0 left to correct.
- **Backend**: 138 unit and 91 integration tests (one new) and the static checks.
- **Web**: types, lint, 178 unit tests, the production build and 63 browser tests (one new). Looked at: Arabic and German, wide and phone, day and night.
- **A fault of mine, caught by a browser test**: a space left above the texts made «continue where you stopped» remember the text before the one opened. Taken away; the layout already keeps the header's height free.
