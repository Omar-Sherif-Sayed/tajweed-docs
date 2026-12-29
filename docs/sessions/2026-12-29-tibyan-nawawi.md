# Al-Nawawi's «التبيان في آداب حملة القرآن», 2026-12-29 (Claude)

The author: «كمل أنت». Book 3 of [task 12](../handoff/copy/tasks/task-12.md), done by Claude; ChatGPT waited.

## The text

Dar Ibn Hazm, Beirut, third edition 1414 / 1994, edited by Muhammad al-Hajjar ([shamela.ws/book/1969](https://shamela.ws/book/1969)), from the OpenITI corpus. The book stays in the private folder, never on GitHub.

`tibyan-nawawi.json`: 298481 bytes, SHA-256 `6ebb92e6e1c1e4abac5a39f6675699205b5f63466b4b8b4693ffb82a8ab4c82b`. 122 chapters (the first is al-Nawawi's own preface), 238 texts without numbers, 117 Quran passages, 157 corrections.

| Copy | What it is |
| --- | --- |
| Shamela0001969 | the base |
| Shia002636 | another typing of the same print; it writes «ص» for the prayer on the Prophet ﷺ, so it proves words only |
| JK000125, ShamAY0034087 | two typings of the Damascus print (1403 / 1983) |

## How it was compared

Every place where the three copies differ from the base was read (1,101, of them 636 in ShamAY0034087 alone, mostly its own typing errors), and weak letters, hamzas and rare words in lists of their own. The base's wording stays wherever it can stand. A correction needs a base that cannot stand, and another copy that has the right word at that very place. The rules are those of [the review](../handoff/copy/tasks/task-12-review.md).

## The corrections (157, each written in the file)

- **Sentences the typing dropped**: in the preface («الأبواب أفرده بالشرح والضبط الوجيز الواضح على ترتيب وقوعه في»), on the completion in Ramadan («رمضان ختمتين وسيأتي وكانوا يؤخرون العشاء في»), and on the dhikr of the one in janaba («وغير ذلك من الأذكار للجنب والحائض قال أصحابنا وكذا»).
- **Words that changed the meaning**: «يغشاه» → «يخشاه», «استواء الصدق» → «استواء السر», «تكلمت» → «تكملت», «يستقل» → «يستقبل», «منه» → «منهم», «مقدمته» → «قدمته», «ويشتق» → «ويشق», «العار» → «الشعار», «مصحكان» → «مصحفا إن كان».
- **Words of ayahs** the typing broke: «القرآن», «أبرئ», «أؤنبئكم», «وقالت», «الذين», «قرئ»; and the surah's name «اقتربت».
- **The prayer on the Prophet ﷺ**: written «ص» in five places, and written whole there; misspelt («علية») in two; taken out in one place, where it had been added after the words «فيمن عنده» and neither Damascus copy has it.
- **Stray words** of the editor's notes inside the text («ولم», «بين», «حديث», «سعيد», «وتقليم» and others), joined words, ة / ه, ى / ي and hamzas.

## Left out

The editor's introduction and what follows the end of the book, his 70 small headings, his notes, the numbers and stars he gave to lists, and the epigraph before the opening. Neither Damascus copy has them.

## Chapters

The ten «باب» are the parts. Every «فصل» is a chapter, under the author's own title where he gave one. ⚠ A «فصل» without a title is listed by its opening words: that label is our arrangement, made of the author's words, and the text itself begins whole with «فصل: », so no word is lost. The last chapter, the explanation of the words, has one line for each entry.

## Kept as the base has it, and doubtful

- «وعقبة بن عمرو», where the Damascus copies have «عمر»; «مسلم بن مسلم القشيري»; «أبو حنيفة بن النعمان بن ثابت», where nothing better is in a copy to prove a change.
- P. 178 «فكلاهما صحيح», and the entry «الجمعة» of the last chapter: decided in the review.
- «حسن غريب», «للإمام والمنفرد», «يتتعتع», «وتحقق الخط», «أو جسها», «وأنقى لقلب الشيخ», «لدككت», «والنحل»: another copy has another word, and the base can stand.
- An-Naml 25, «ويعلم ما يخفون وما يعلنون»: the base writes it with the ي. The shipped mushaf (Hafs) has the ت, so the words stay plain text and are not placed as a passage of it.
- The spelling of the print («شئ», «الاديان», «الإعتناء») is not changed.

## The Quran

117 passages, each stored as positions in the shipped mushaf, and the words agree. An ayah said as a dhikr, where the author says that the Quran is not intended, stays plain text; so do the names of surahs in lists.

## In the application

Backend: `TIBYAN_NAWAWI`, kind `VIRTUES`, read at the start; no table changed, no database copy (none was asked for). Web: `/virtues?list=tibyan`, alone, with the other sources, and in their one search; the guide's text in the 22 languages; the credits.

## Checks

- **The file against the base**, by a script that does not use the builder: 217 differences, all of them the corrections and what was left out. The prayer on the Prophet ﷺ: 123 times in the base, 128 in the file (5 written whole for «ص», 2 mended, 1 taken out after «فيمن عنده», 1 gone with a heading of the editor's, where the typing had turned the surah's name «ص» into it).
- **The API against the file**, after the restart: 122 chapters, 238 texts and 117 passages, no difference.
- **Read by eye**: the first and the last chapter whole, every paragraph break, and 30 texts chosen at random.
- **Backend**: `check` and `integrationTest`, 138 unit and 76 integration tests, none failed.
- **Web**: 55 browser tests: 54 passed in the full run; the one for this page failed on a slip of its own new lines, was corrected and passed alone. 157 unit tests, types, lint and the production build.
- **Looked at**: the list, the preface, ayahs, a poem, the last chapter, a search in all the sources; Arabic and English, day and night, 1440, 390 and 320 px. Nothing moves sideways, no error in the console.

## What it does not prove

No paper copy was looked at. That the file equals a typed copy does not prove the typing equal to the print, and says nothing of how strong a narration is.
