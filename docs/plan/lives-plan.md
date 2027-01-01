# The Lives «السير» — plan (2026-12-30)

F20, F55, F22, F21, F51, in this order, under one page «السير». The rules of [§8.11](../product/feature-notes.md) hold.
**✔ Built on 2026-12-30 on the backend and the web** ([session](../sessions/2026-12-30-lives.md)): the prototype was approved by the author («ابدأ البناء»), then the tables («موافق تمام ممكن تبدأ»). The prototype holds the texts of the books, so it stays
in the private folder (`ai-agent-workspace\Tajweed\prototypes\siyar.html`), never in a repository.

Order on every page, as in [the subjects](topics-plan.md): the Quran, then the hadiths (the two Sahihs first), then the books by the years their authors died in.

| Part | What it opens with | Where its content comes from | Waits for |
| --- | --- | --- | --- |
| Stories of the prophets (F20) | 24 prophets and Muhammad ﷺ, each with the surahs his name stands in; the kinship the Quran states, each link with its ayah | the shipped text, by the name itself; al-Bukhari «أحاديث الأنبياء», Muslim «الفضائل»; Ibn Kathir «قصص الأنبياء», in his order. The places of a story are those Ibn Kathir quotes in it, not a choice of ours | — |
| The Prophet's biography (F55) | 54 stations in 13 stages, all 264 chapters of Ibn Hisham under them | Ibn Hisham; al-Bukhari «المغازي» and «مناقب الأنصار»; Ibn al-Qayyim «زاد المعاد». A date is in the book's own words; where two books differ both stand, with no word of ours | — |
| The Caliphs (F22) | the thirty years, drawn from Safina's words in Abu Dawud 4646, with the hadith 4647 | the chapters of their virtues; Ibn Hisham | ✔ «تاريخ الخلفاء» for each caliphate (2026-12-30) |
| The Companions (F21) | 73 names: a name is there when a chapter's title names him or her; the ten, the Mothers of the Believers, his kin ﷺ | al-Bukhari, Muslim, al-Tirmidhi; Ibn Hisham | ✔ «الإصابة» for the 73 lives (2027-01-01, [session](../sessions/2027-01-01-faith-isaba.md)); ☐ all the other names |
| The scholars (F51) | the 53 approved, by the order of their deaths, with their books in the library | the library; a year only where our records hold it | a book of biographies; al-Dhahabi's ends before the later ones |

## The tables (✔ approved by the author, 2026-12-30)

Migration `V1_23_0__lives.sql`: eight new tables, no change to an existing one. As with the subjects, the rows are keys written by the application
from a reviewed list (`content/reviewed/lives.json`), at start and daily, and can be written again at any time; no text of a book is copied.
Every table also has `pk_id`, `created_at` and `updated_at`.

| Table | A row is | Columns |
| --- | --- | --- |
| `life` | a prophet, an event of the Seerah, a Companion or a scholar | `part` (PROPHET, SEERAH, COMPANION, SCHOLAR), `code`, `position`, `name_ar`, `died_ah` (null where not recorded), `status` (DRAFT, REVIEWED) |
| `life_group` | a stage of the Seerah, a group of Companions (the Caliphs, the ten, the Mothers of the Believers, his kin ﷺ) or of scholars | `part`, `code`, `position`, `name_ar`, `chapter_from`, `chapter_to` (a stage's chapters of Ibn Hisham, else null) |
| `life_group_member` | a life in a group | `group_id`, `life_id`, `position` |
| `life_group_hadith` | a hadith a group opens with (Abu Dawud 4646, 4647; al-Tirmidhi 3747, 3748) | `group_id`, `position`, `sunnah_hadith_id` |
| `life_chapter` | a chapter of a book in a life | `life_id`, `position`, exactly one of `sunnah_chapter_id`, `hadith_chapter_id`, `dua_chapter_id`; `date_words` (the date in the chapter's own words, compared with it at import, else null) |
| `life_ayah` | an ayah a prophet's name stands in | `life_id`, `surah_id`, `ayah`, `times` |
| `life_link` | a kinship the Quran states | `life_id`, `linked_life_id`, `kind` (CHILD, BROTHER), `surah_id`, `ayah` |
| `life_book` | a book of a scholar in the library | `life_id`, `position`, exactly one of `sunnah_collection_id`, `hadith_book_id`, `dua_book_id`, `tafsir_id` |

The ayahs quoted in a story or an event are not stored again: they are read from the book's own passages (`dua_quran_passage`).

## Done, and left

- ✔ The 1,174 hadiths of the 248 chapters were read before they were listed. What touches the disputes between the Companions is shown with all its sources
  (the author, 2026-12-30, [R20](decisions.md)).
- ✔ The import, the endpoints and their tests; the pages and the guide in the 22 languages; the five parts on the home and in «كل الأقسام».
- ✔ «تاريخ الخلفاء» for the caliphates (2026-12-30, [session](../sessions/2026-12-30-tarikh-khulafa.md)): 68 of its chapters in seven lives.
- ◐ «الإصابة»: 448 of the people of Badr ([2027-01-02](../sessions/2027-01-02-subjects-causes-books.md)); ☐ the other names, a book of biographies for the scholars.
- ☐ **The scholars of the other sciences (the author, 2026-12-30, twice in one evening): Ibn Sina, al-Khwarizmi, al-Idrisi «وغيرهم كتير … عاوز سيرهم
  بكتبهم ماتنساهمش»** — their lives with their books, in the scholars' part (F51). Medicine, mathematics, astronomy, geography, optics, chemistry, language.
  ✔ **[The lives of 35 of them](../sessions/2026-12-30-sciences-scholars.md)** (2026-12-30; 33 since [the review](../sessions/2026-12-30-sunni-only-review.md)), their own books: ✔ [the first two](../sessions/2026-12-30-khwarizmi-idrisi.md), ☐ [the others](sciences-scholars-plan.md). How, by the same rules:
  - *The lives* from the old books of biographies, several beside each other (R17), verbatim: to look for in the OpenITI corpus are Ibn Abi Usaybi'a
    «عيون الأنباء في طبقات الأطباء», al-Qifti «إخبار العلماء بأخبار الحكماء», Ibn al-Nadim «الفهرست», Ibn Khallikan «وفيات الأعيان»,
    al-Dhahabi «سير أعلام النبلاء», al-Safadi «الوافي بالوفيات».
  - *Their books*: to look for are Ibn Sina «القانون في الطب», al-Khwarizmi «الجبر والمقابلة» and «صورة الأرض», al-Idrisi «نزهة المشتاق».
    The figures and tables of such books may be missing from a text copy: said plainly when it is so, never redrawn from memory.
  - Where the old scholars differ about a man's creed, every view stands with its source, none preferred, no word of ours (R17, R20).
  - ⚠ The list of 53 was approved name by name: the new names are shown to him as a list with their sources before they are built.
- ☐ A student of knowledge reads these pages before the public release (§6.6).
