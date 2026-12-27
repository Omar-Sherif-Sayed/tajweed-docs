# 2026-12-28 — The reciters by name, and the reciter of an ayah

The author, with a picture of the recitation page: show the sheikh with only the number of his recitations, a press opens a list to choose from; the sheikhs in the alphabetical order of the
language; and in the mushaf, when an ayah is chosen and «استماع» pressed, a choice of the reciter as in the memorisation.

## Done (web)

- **The recitation page (F3):** a row is the sheikh's name and the number of his recitations. A press opens a window with them; the one chosen closes it and goes up to where it is played. Escape, the closing
  button and a press outside close it too, and the keyboard returns to the row.
- **The order:** the alphabet of the interface language, on the name shown: the Arabic name in Arabic, Urdu, Persian and Pashto, the English one in the others.
- **The sheet of an ayah (F26):** a list of the reciters above the button that plays: whole recitations in Hafs that can play from an ayah to an ayah, as the memorisation's. One chosen before that cannot do that stays in the list,
  with its riwayah.
- **Which choice it is:** the one of the recitation page, so a reciter chosen in either place is the other's too. The memorisation (F30) keeps its own.
- **Every drop-down list:** opens upwards when the screen has no room under it, and Escape closes the list only, not the sheet it stands in.
- Two recitations of one reciter in one style are told apart by «لكل آية» (al-Husary and Abd al-Basit, mujawwad). The memorisation's list is in the same order.
- The guide of F3 and F26 in the 22 languages.

⚠ The recitation played before any choice is al-Minshawi's murattal (`DEFAULT_RECITATION`), not Abd al-Basit's, whom the author named as the default: nothing was changed; asked. **Answered the same day: al-Minshawi stays the default.**

## Checks

| Check | Result |
| --- | --- |
| 156 unit tests, 47 browser tests, lint, the production build | passed |
| Seen | the page and the window in Arabic on a desktop and a phone, in English on a desktop; the ayah's sheet with its list on a phone |
| Not seen | the other languages' pages; the playing itself was not listened to |
