# The author's decisions and open points

What the author decided, and the questions it answers.
Section numbers are those of the parent [`AGENTS.md`](../../AGENTS.md), where this text stood until 2026-12-24. A path in
`code` is relative to the repository.

---

## 18. Decisions and open points

### 18.1 The author's answers (2026-11-16) — numbers refer to the original questions in §18.3

| # | Topic | Decision / status |
| --- | --- | --- |
| Q1 | Name | ✔ **تجويد - القرآن الكريم وعلومه**, short «تجويد» / "Tajweed" (accepted 2026-11-17; ☐ English wording and store check, §2). |
| Q2 | GitHub | ✔ Public repositories; only the author writes. ✔ Account `Omar-Sherif-Sayed` (2026-11-17); since 2027-01-01 the organisation `tajweedforall`. ☐ Creation, push and code licence — R1. |
| Q3 | Fifth repository `tajweed-docs` | ✔ Yes (2026-11-17): the workspace folder itself (§3) — since 2026-11-26 its own folder `tajweed-docs/` beside the other four. Local commit done; GitHub in P0-03. |
| Q4 | Commits and notes | ✔ The agent commits as Omar Sherif (§1). ☐ Push — R1. ✔ Session records in `docs/sessions/`; raw transcripts stay private in `ai-agent-workspace\Tajweed\` (§3). |
| Q5 | UI library | ✔ Angular 22 + Angular Material 22 + Tailwind CSS (§4.2). |
| Q6 | Mobile | ✔ Two native repositories; no Mac / iPhone, a friend's Mac for testing (§4.3, §11–12). |
| Q7 | Database, package, domain | ✔ PostgreSQL. ☐ Base package / application id and domain — R3. |
| Q8 | Figma | ✔ Account exists (Chrome session). HTML prototypes first, Figma after approval (§13). |
| Q9 | Red colouring | ✔ **Withdrawn** (author, 2026-11-17: "if there is no good example, don't do it") → a standard one-colour mushaf with full tashkeel, and Quran search (F16, §8.1). |
| Q10 | Reciters | ✔ "الحذيفي" = علي الحذيفي. ✔ محمد رفعت and البهتيمي left out until a complete mushaf is found (searched again, §7.3). ☐ Sheikh Noreen — R5. |
| Q11 | Hadith and books | ✔ Hadith: الأربعون النووية, then صحيح البخاري and صحيح مسلم. Books: الأم، صحيح البخاري، صحيح مسلم; more recommended later. ☐ The tafsir list is fixed when the licences are checked (§7.2). |
| Q12 | Reviewer | ✔ None for now → rule §6.10; the application is for أهل السنة والجماعة. |
| Q13 | Adhan limits and muezzin recordings | ☐ R6. |
| Q14 | Order of work | ☐ R7. |
| Q15 | Recommendations in §17 | ☐ R8. |

### 18.2 Remaining points (the agent's default is applied unless the author says otherwise)

The author read these on 2026-11-16 and did not object in his next message; the defaults are in effect. **R1 still needs an
explicit yes** (it is public); R3 (permanent) and R10 (public) need the author's confirmation. R2 and R4 are settled.
**Update 2026-11-17: the author answered R1 (yes), R3 (confirmed) and R10 (his personal address) — see the rows.**

| # | Point | Default |
| --- | --- | --- |
| R1 | May the agent create the five public repositories under `Omar-Sherif-Sayed` through the author's Chrome session and push? Code licence? | ✔ **Yes** (author, 2026-11-17: "Create and push: Okay"). The five repositories are created; pushing is allowed for this product from now on. Licence: MIT for the code; content keeps its own licences. |
| R2 | A fifth public repository `tajweed-docs`. | ✔ Settled 2026-11-17 — the workspace folder itself (§3); since 2026-11-26 its own folder `tajweed-docs/`. |
| R3 | Base Java package and the Android / iPhone application id. ⚠ **It can never be changed after the first store release.** | **`io.github.omarsherifsayed.tajweed`** — one identical value for the Java base package, the Android application id and the iPhone bundle id. It is the GitHub user name `Omar-Sherif-Sayed` in lower case **with the hyphens removed**: a Java / Android name cannot contain `-`, and an Apple bundle id cannot contain `_` (✔ Apple: only letters, digits, `-` and `.`, checked 2026-11-17), so plain letters are the only form valid everywhere. ✔ **Confirmed by the author, 2026-11-17 — final.** |
| R4 | Red colouring. | ✔ Closed 2026-11-17 — no coloured words (§8.1). |
| R5 | Sheikh Noreen (riwayah الدوري عن أبي عمرو). | Listening only, labelled with his riwayah, without showing or highlighting the Hafs text (§6.7). |
| R6 | Adhan: accept the iPhone and web limits (§8.6)? Sources for the six muezzins' recordings? | Limits accepted; a muezzin is added only when a clean recording with a known origin and permission is found. |
| R7 | Order: backend + web + Android first, iPhone after each feature is stable on Android? | Yes (§11–12). |
| R8 | Recommendations in §17. | All accepted except the "later" items. |
| R9 | A qualified reviewer before phases 5–7 (tajweed, adhkar, hadith) are published. | Those phases are built, but published only inside the limits of §6.10. |
| R10 | Which e-mail do the commits carry? The author asked for his personal address; his GitHub account hides his address ("Keep my email addresses private" is on), and a pushed commit would show it to everyone, for ever. | ✔ **Decided by the author, 2026-11-17: his personal address** — the one his GitHub account is registered with — in every commit of this product. (The agent had recommended the account's "noreply" address; the author chose otherwise, knowing the address is public in the history.) |
| R11 | The Seerah of the Prophet ﷺ: the last story of F20, or a fourth section of its own? | ✔ **Decided by the author, 2026-11-21: the last story of the stories of the prophets (F20)** — «شايف ان ده مكانها الصحيح». ✔ **Since 2026-12-29 a section of its own, F55**, the second of the five parts of «السير» (the author approved the five and their order). |
| R12 | How far F21 goes. | ✔ **The author, 2026-11-21: all the Companions, with all their stories** — every Companion the chosen books document. Order of work: the ten promised Paradise, the Mothers of the Believers, the people of Badr, then all the others; each entry verbatim from its source. («الإصابة» in the agent's earlier note is the name of Ibn Hajar's book of the Companions, «الإصابة في تمييز الصحابة».) |
| R13 | The Arabic dictionary (F52): its tables, its eight books, and the tashkeel of modern editions whose rights the source does not give. | ✔ **The author, 2026-12-25: approved, downloaded and used with the tashkeel** — «موافق على المعجم - وموافق انها تنزل وتستخدم بالتشكيل»; the same day the other 45 books («أضيف الـ 45 كلهم») and the changes to the tables (1.11.0). **✔ 2027-01-02, the author: no permission is asked** — the books belong to everyone, and their texts are checked by us. ⚠ Told to him: our checking gives no right to an editor's tashkeel; if an owner writes, that book's tashkeel is taken away. |
| R14 | From a word of an ayah to the dictionary: the source of the roots, the download, the place, the table. | ✔ **The author, 2026-12-26: «موافق، ابدأ»**, to the recommended choices ([the plan](ayah-word-dictionary-plan.md) §5): the Quranic Arabic Corpus 0.4 unchanged, named with its link; in the ayah's sheet; «في القرآن» in an entry; `ayah_word_root`. **✔ 2027-01-02, the author: no letter** — its terms already allow any website that names it with its link, and ours does. |
| R15 | A line on the ruqyah page that ruqyah does not replace a doctor? | ✔ **The author, 2026-12-26: no** — «خلينا بكلام الكتاب، مش عاوز إضافات من مزاجنا»: the application conveys the book's words, and adds nothing of its own beside them. |
| R16 | A copy of the database outside this computer, every day? | ✔ **The author, 2026-12-26:** a full copy every day to his own Google Drive, private, that nobody else can download. It is the one exception to «the copies are never online» (they hold texts licensed for the database only): his Drive, never shared, no link. **How (the author, the same day):** he uploads the copy himself to the private folder made for it in his Drive, and the agent checks that it arrived, whole and not shared; Claude's connector to Drive refuses even 8 MB. A copy made every day by itself needs rclone (its official site), his yes to it and his sign-in: not asked for again. **2026-12-27:** his first copy is there, 547,240,917 bytes as on this computer, open to his account only. |
| R17 | One source or several in a section? | ✔ **The author, 2026-12-26:** several in every section — «مش عاوزك تعتمد علي مصدر واحد في أي قسم»; each book with its own words, order and numbers, the search in one book or in all ([plan](many-books-plan.md)). Every download waits for his yes. |
| R18 | Books whose words on the Attributes differ from al-Qahtani's (al-Zajjaj, al-Khattabi): with a condition? | ✔ **The author, 2026-12-27:** «ضيفهم من غير شرط» — shown like the other books and released with them, no caution of ours. The reading by a student of knowledge before the public release (§6.6) stays for all the content. |
| R19 | Ibn Kathir's «فضائل القرآن» on the virtues page, though he quotes weak narrations too, often with his own word on them? | ✔ **The author, 2026-12-27:** «تمام موافق علي الكتابين» — the book whole, nothing taken out and nothing of ours beside it (R15). «Only authentic hadiths» is said of HadeethEnc's part alone. |
| R20 | The texts that touch the disputes between the Companions: left out until a reviewer signs them? | ✔ **The author, 2026-12-30: written with all their sources** — «اللي فيه خلاف تقدر تكب كل مصادرة». Each source verbatim, none preferred, no word of ours (§8.11, rule 5). A student of knowledge still reads them before the public release (§6.6). |
| R21 | Does the download of a book still wait for his yes? | ✔ **The author, 2026-12-30: no** — «نزل كتب تانية ماتستناش موافقتي». It is for the texts of books. What is downloaded, from where and how large is told to him afterwards; the rights rules (§3 of [the plan](many-books-plan.md)) and the private folder stay, and so does his yes for a change of the database's tables and for a program or tool. |
| R22 | Who and what may enter the application? | ✔ **The author, 2026-12-30: Sunni authors and scholars only, and nothing that encourages wine** — «اي حد شيعي مايدخلش معانا في التطبيق», «تشجيع شرب الخمر لا مايدخلش نهائي». No obscene words and no mockery of the religion. A person is taken out for his sect only when many sources and his own books make it certain; a claim alone is not enough. [The review](../sessions/2026-12-30-sunni-only-review.md). |
| R23 | May an ugly passage be hidden inside a useful book? | ✔ **The author, 2026-12-30: yes, in books of science, geography and medicine only**, with «[غير ظاهر لتعارضه مع سياسات الموقع]» in its place («تمام موافق علي كلامك رجعهم»). Never in the Quran, a hadith, a tafsir or a book of the religion: those are whole or absent. For these books alone it changes «nothing is cut from inside a text» and «no line of ours beside a book». The Mu'tazila whose books are of language stay («خلي الزمخشري عندنا ماتشيلهوش»). [The session](../sessions/2026-12-30-nuzhat-whole.md). **Widened on 2026-12-31 («أخفيها»)**: in those books a narration that hadith scholars judged false or baseless is hidden the same way; a weak or disputed one is shown. [The session](../sessions/2026-12-31-buldan-false-narrations.md). **Wider again the same day («شيل كل الأحاديث المكذوبة والضعيفة … ولو كلام عن الله عز وجل غلط», then «خليه ونضف الكتاب»)**: weak, disputed and unfound narrations are hidden too, with words about Allah and tales of the prophets without proof, and astrology. Yaqut stays, for geography, history and language; the entries of Mecca, Medina, Uhud and Jerusalem left. [The session](../sessions/2026-12-31-buldan-cleaned.md). |
| R24 | Do disputed or harsh passages enter a subject of «أبواب العلم»? | ✔ **The author, 2026-12-31: no.** The penalties, greeting non-Muslims and the like stay inside their books, which stay whole; a subject takes one only if a context needs it later. [The session](../sessions/2026-12-31-remembrance-explanations.md). The first exception, by his word the same day: the chapters on insulting the Companions, a station of «حفظ اللسان» ([session](../sessions/2026-12-31-hadith-explanations.md)). |
| R25 | The letters outside the Quran | ✔ **The author, 2026-12-31:** headings and books in Amiri, the interface in Noto Naskh Arabic; the ayahs keep their font. [The session](../sessions/2026-12-31-letters.md). |
| R26 | The domain | ✔ **The author, 2027-01-01: `tajweedforall.org`**, and `tajweedforall.com` leading to it: easy to read, to remember and to write. Both bought for one year at Cloudflare; the product keeps its name. **2027-01-02, he agrees:** one address only, the `.org`; the `.com` and `www` send the visitor to it, since what a visitor keeps stays under the address they came by |
| R27 | Which reports are not shown beside an ayah in «أسباب النزول»? | ✔ **The author, 2027-01-02: six stay hidden** — «موافق على رأيك»: the gharaniq (22:52, 17:73), Talha and the mothers of the believers (33:53), the parents of the Prophet ﷺ (2:119, 9:113), Adam and «عبد الحارث» (7:189), Tha'laba ibn Hatib (9:75), and the shirt (17:29). Each was explained to him with what the scholars say. They stay in the two books, whole as printed, and in the tafsirs |
| R28 | The hadith «إن أبي وأباك في النار» (Muslim 203, Abu Dawud 4718): in a subject of «أبواب العلم» or not? | ✔ **The author, 2027-01-02: it stays out of the subjects** — «سيبه بره الأبواب». It stays in the two books of hadith, as printed |
| R29 | What the exhibitions of Madinah add, and where | ✔ **The author, 2027-01-02: all of [the plan](madina-exhibitions-plan.md)** — «موافق وابدأ كله»: no new section; the subjects, the biography and the Companions hold it. The sayings of the Companions wait for a book chosen with him |
| R30 | A city chosen instead of the location (`P2-D2`), with GeoNames? | ✔ **The author, 2027-01-02: no.** We hold no list of the world's cities, and GeoNames is not used. The privacy policy no longer promises it, and says what the mosques ask for: the squares around the visitor |
| R31 | «التجويد الميسر» of the King Fahd Complex: ask again? | ✔ **The author, 2027-01-02: no more letters for it.** The [permission of 2026-11-26](../permissions/answers/01b-king-fahd-complex-2026-11-26.md) covers what stands on the Complex's site, and the book stands there now. The text is not changed, and the source is named. The Quran Foundation's material is used too, within its terms |
| R32 | Quran.ws for the tajweed marks? | ✔ **The author's measure, 2027-01-02:** taken only if it adds something and is wholly right. It adds marks for heavy and light letters and the degrees of the qalqalah; but 29 of its 201 rules wait for a review and 11 are disputed: not used |
| R33 | The order of the work after the product review? | ✔ **The author, 2027-01-02: agreed.** What a visitor keeps, first ("review and production") · the tajweed book read whole and **its plan shown before it is built** · the encyclopedia of terms · the shortcuts on the home ("design") · the tree of the scholars, then the atlas, each by a plan he approves first. Nothing of the look is pushed before he sees it |
| R34 | «معاني الكلمات» from «السراج في بيان غريب القرآن» (`arabic_seraj`): ask IslamHouse? | ✔ **The author, 2027-01-02: no** — «مالهاش لازمة نسألهم تاني». Their answers of [2026-12-05](../permissions/answers/02-islamhouse-2026-12-05.md) and [2026-12-15](../permissions/answers/18-islamhouse-2026-12-15.md) let all their content on QuranEnc be used: the source named, the text unchanged, free, refreshed at every release. This work is on QuranEnc. Its page names no author, so we name what it names: the book, QuranEnc and the version. Letter 21 is not sent: Malay stays the Arabic with a note, Korean's empty surahs stay as built |
| R35 | The four plans of the night? | ✔ **The author, 2027-01-02.** The terms: all the sciences at once. The tree: built, growing with time, the ten readers in it (the table `life_teacher`). Tajweed: al-Minshawi and Abdul Basit beside al-Husary, the books of Dr Ayman Suwaid in the plan, other books proposed to him **before the code begins**. The two dictionaries: every problem listed first; ⏸ he has not decided. The atlas: no word yet |
| R36 | The pages of the terms and the tree, the books beside the tajweed book, and the two dictionaries? | ✔ **The author, 2027-01-02.** The pages: agreed, pushed. The five books (المقدمة الجزرية, تحفة الأطفال, التحديد, التمهيد, المكتفى): agreed. The dictionaries: «أخفي المشكلات وكمل», with the 213 entries of the other three, what was not read to be read whole. So R23's words also stand in the dictionaries of terms; still never in a religious book. [Done](../sessions/2027-01-02-dictionaries-read.md) the same day |
| R37 | The table of the words' times, and the two dictionaries' writers? | ✔ **The author, 2027-01-02: «ماشي ضيف ayah_word_timing لقاعدة البيانات»** — [built and filled](../sessions/2027-01-02-word-times.md). ⏸ He asked whether the writers of «كشاف» and «دستور العلماء» are trusted: answered the same day, with what was found and not found; ✔ both stay (R38) |
| R38 | The two dictionaries, the five books, the rights of Dr Suwaid's books? | ✔ **The author, 2027-01-02: «خلي الكتابين»**; «ابدأ في ال 5 كتب» — [four are in the library](../sessions/2027-01-02-tajweed-books.md). ✔ The Jazariyya: R39 |
| R39 | The Jazariyya: from the 4th print of Dr Suwaid's edition, printed as free to every Muslim? | ✔ **The author, 2027-01-02: «خدها من الرابعة»** — [in the library](../sessions/2027-01-02-tajweed-books.md), his name and the print under it, and the letter to him says so. Nothing else of his enters before his permission |

### 18.3 Original questions (2026-11-16, kept for reference)

| # | Question |
| --- | --- |
| Q1 | The application's name (Arabic and English) — "Tajweed" is only the folder name. |
| Q2 | GitHub: account or organisation name, repository names (§3), public or private, and the code licence. The GitHub CLI is not installed: install it and sign in (`gh auth login`), or create the repositories through Chrome? |
| Q3 | A fifth repository `tajweed-docs` for this file and shared documents? |
| Q4 | Does the agent commit and push, or only the author? Where do the session notes go? |
| Q5 | PrimeNG: option A, B or C (§4.2)? |
| Q6 | Mobile: Kotlin Multiplatform in one repository, or two native repositories (§4.3)? Is a Mac and an iPhone available? |
| Q7 | Database PostgreSQL? Base Java package (e.g. from a domain you own)? Is there a domain name? |
| Q8 | Figma: is there an account (which plan)? Agree to HTML prototypes first, Figma after approval (§13)? |
| Q9 | Red colouring: which printed mushaf is the model (publisher / photo)? Start with «الله» only (level 1) and add level 2 after a scholar's review? |
| Q10 | Reciters (§7.3): accept incomplete mushafs for محمد رفعت / البهتيمي? How to treat Sheikh Noreen (Duri)? Is "الحذيفي" Sheikh علي الحذيفي? Any muallim mushaf wanted beyond الحصري، المنشاوي، أيمن سويد? |
| Q11 | Hadith scope for the first release (§8.8)? Which tafsirs (§7.2)? Which books first? |
| Q12 | Is there a qualified reviewer for tajweed, hadith and adhkar content (§6.6)? |
| Q13 | Adhan: accept the iPhone and web limits (§8.6)? Any known source for the six muezzins' recordings? |
| Q14 | Order of work: the phases in §14 as written, or another priority? Web + Android first, iPhone after? |
| Q15 | Which recommendations in §17 are accepted? |
