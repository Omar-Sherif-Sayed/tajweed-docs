# Narrations judged false are hidden in «معجم البلدان», and seven entries enter, 2026-12-31 (Claude)

The author, asked whether to hide the narrations that hadith scholars judged false or baseless: «أخفيها». This widens R23, for books of science, geography and medicine only. A religious book stays whole or absent.

## The rule as applied

- Hidden: a narration a hadith scholar called false, baseless or fabricated, by name or by a general ruling, and one from an unknown narrator whose hadith is rejected, when no scholar accepted it.
- Shown: a narration that is only weak, or that scholars differ on (مرو, which Ibn Hajar called hasan; «اتركوا الترك ما تركوكم»; the prayer worth a thousand in Jerusalem), and sayings of the early generations on which no ruling was found.
- Nothing of ours stands beside the words; the rulings are here only.

## What entered

**Seven entries**, so 90 now, 635 texts: مكة، الكعبة، زمزم (station 1 of the lands), مدينة يثرب (2), المقدس (3), صنعاء (5), تركستان (11). Read whole, compared with the two other copies: 17 slips corrected (46 in all), one of them an ayah the copy had wrong (23:50, «آية»), two a dropped ﷺ. 18 more ayahs marked (42). No table changed.

| Entry | Hidden as false | Who ruled |
| --- | --- | --- |
| مكة | patience with its heat | al-Uqayli: baseless |
| مدينة يثرب | the prayer on leaving Mecca | Ibn Abd al-Barr, Ibn Hazm, al-Dhahabi: fabricated |
| صنعاء | four cities of Paradise and four of the Fire | Ibn al-Jawzi: baseless; Ibn al-Qayyim: every such hadith is a lie; al-Albani |
| تركستان | the first to take the rule from the nation | Ibn al-Jawzi, al-Albani: fabricated |
| المقدس | four passages: its merits joined to the Rock (2), a text of «the book of the Jews», the mark of a foot on the Rock | Ibn al-Qayyim, «المنار المنيف»: every hadith on the Rock is a lie, and so is the foot |
| الكعبة | the angels and the first building, from Hamza ibn Utba | al-Dhahabi, «الميزان»: unknown, his hadith rejected |
| الإسكندرية (in since the second batch) | «خير مسالحكم» | Ibn al-Qayyim: every hadith in praise of it is a lie |

Hidden by the older rules, places only: indecent words (مكة 1, مدينة يثرب 1), words against Companions (صنعاء 1), a love story told of a hadith scholar (المقدس 1), and the words of al-Masudi, who was taken out for Shiism (زمزم 1). 48 passages are hidden in the whole book.

## References fetched

From OpenITI, for the rulings only, not for the application: «المنار المنيف», «ميزان الاعتدال», «تلخيص الموضوعات», «الموضوعات», «اللآلئ المصنوعة», «تفسير ابن كثير»; 27 MB, outside the repositories.

## Left

- The rest of the book, read by the same rule.

## Checks

- **The data**: all 90 chapters of the API equal the file, and the file equals the download but for the corrections and the hidden passages; of the 83 entries before, only الإسكندرية changed; all 157 stations answer as listed.
- **Backend**: 138 unit and 91 integration tests and the static checks.
- **Web**: types, lint, 178 unit tests, 63 browser tests, all passed. Looked at in Arabic: the station of Jerusalem and المقدس wide, مكة on a phone.
