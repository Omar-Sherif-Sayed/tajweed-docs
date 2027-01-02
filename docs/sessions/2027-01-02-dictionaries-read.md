# 2027-01-02, evening: the two dictionaries read whole, and what they hold hidden (Claude, «features»)

The author's answers ([R36](../plan/decisions.md)): the pages of the terms and of the tree go to the site; the five old books of tajweed are approved; in the dictionaries, hide the problems and go on, read what was not read, and tell him in short what the errors are and what the Persian entries are.

## What was done
- **«دستور العلماء» and «كشاف اصطلاحات الفنون» were read whole**, 174 parts, every entry that is in Arabic. Each finding was written with its first and last words, and a script turned it into a place in the text.
- **What is hidden is not in the database at all**: no page, no search, no term. `dictionary-hidden.json` of the backend has numbers and places only. A passage is replaced by the words of R23, in the visitor's language.
- The 213 entries of «التعريفات», «التوقيف» and «الكليات» left the dictionary too; before, they were out of the encyclopedia alone.
- **Both books joined the encyclopedia of terms: 6,959 terms of seven books** (5,127 before). Titles that are a sentence, a month or a name of a figure of geomancy are no terms.

| Book | Entries | Hidden whole | of them in Persian | Passages hidden |
| --- | ---: | ---: | ---: | ---: |
| كشاف اصطلاحات الفنون | 3,216 | 738 | 661 | 209 |
| دستور العلماء | 2,823 | 89 | 12 | 124 |
| التعريفات · التوقيف · الكليات | 7,104 | 213 | — | — |

## What the errors are (the two books, findings by kind)
| Kind | Findings |
| --- | ---: |
| Creation as a manifestation of Allah («وحدة الوجود»), «الإنسان الكامل», worship explained as symbols | 239 |
| Astrology, geomancy, letters, talismans told as useful | 61 |
| A saying given to the Prophet ﷺ or a Companion that is not established | 45 |
| Words about Allah that may not be said | 29 |
| Men who know the unseen or run the creation | 28 |
| Words about the prophets without proof, or a saint set above a prophet | 20 |
| Verses in praise of wine | 17 |
| Against the Companions, most from the sects that are described | 16 |
| Indecent passages | 16 |
| A wrong ruling | 8 |
| Against the Quran's text, its count or its coming down | 8 |

**Left as they are** (the same rule in both): old science, neutral terms of astronomy, the words of the schools of kalam, Hanafi fiqh, weak hadiths that are not baseless, a neutral definition of a sect or of a term of the Sufis.

## The Persian entries
673, all or partly in Persian: symbols of Sufi poetry (the lip, the hair, the tavern as names of divine matters), the arts of Persian verse and metre, the months of the Persian, Turkish, Coptic and Jewish calendars, terms of astrology and geomancy, and meanings of words from Persian dictionaries. They are not shown. They were looked through, not read whole. Some hold good Arabic beside the Persian («التوبة», «الكبر», «اللحن»): the same terms stand in the other books.

## Found on the way
The first run of the import began to read all 52 books again. It was stopped after four (each was whole and unchanged), and the import now counts an older import as one that hid nothing: five books were read, in half a minute. The 3,411 places of «غريب القرآن» of Ibn Qutayba in the ayahs are untouched.

## Checked
Backend: the code checks, the unit tests, every integration test before the final list, then those of the dictionary and the terms again. Web: 265 unit tests, 161 page tests, then the pages of the terms and the dictionary again with the two books. 249,092 entries in the database: 250,132 less the 1,040.

**Not proved:** Claude read, not a scholar. A student of knowledge should read the list before the release.

**For whoever continues:** the notes and the scripts are in the private folder `dictionaries-read\`; `write_hidden.py dustur kashshaf` writes the file again from `notes.txt`.
