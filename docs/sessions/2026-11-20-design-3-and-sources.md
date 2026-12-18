# Session record — 2026-11-20 — design 3 chosen; how the pending sources are cleared

Continues `2026-11-16-planning.md` (§1 – §23). Conversation copy: the end of `2026-11-16-planning-conversation.md` (the same conversation, continued).

## The author's message

```text
* كل شيء تمام حالياً - خلينا نعتمد في الكود علي التصميم رقم 3 وسيب التصاميم الأخري ماتمسحهاش ولكن هايكون شغلنا كله علي التصمرم رقم 3 وأي تحديث او شغل هايكون عليه إن شاء الله 
* خلينا نشوف المصادر - في حاجات كاتب عليها (⏳ بانتظار التحقق أو الإذن) دي هاتتحقق منها ازاي او هاتاخد تالأذن إزاي إننا نستخدم الأشياء دي؟
```

## What the agent did

1. **Design 3 chosen** — recorded in `AGENTS.md` (§0, §13, P0-11, §19) and the plan: all work on `round-3.html`;
   designs 1 and 2 kept unchanged.
2. **The five sources marked pending on design 3's Sources screen checked again on their owners' sites:**
   - Noto fonts (Devanagari, Bengali, Nastaliq Urdu, Kufi Arabic, CJK) and Vazirmatn — `OFL.txt` read: OFL 1.1 ✔;
   - the Adhan library — `LICENSE` of the JavaScript, Java and Swift editions: MIT ✔;
   - mp3quran.net — its rights clause on `mp3quran.net/ar/privacy`: any visitor or developer may use any material or
     link ✔ (a courtesy letter advised for offline downloads);
   - الدرر السنية — **new written API terms** (`dorar.net/api-services/terms`) with an access-request form: attribution
     and clickable link, the grade never altered or separated, no bulk storage (cache 24–48 h), the key only on the
     server, 60 requests a minute, a test environment for their review before publishing ⏸;
   - the King Fahd Complex — still «جميع الحقوق محفوظة», fonts «قريباً»; contact info@qurancomplex.gov.sa ☐ letter.
3. **`docs/permissions/README.md`** — the three ways a source is cleared (read the licence; ask in writing — the agent
   drafts, the author sends; check the content itself), and a status table of every pending source of the product.
4. Design 3's Sources screen updated: mp3quran and Adhan shown as verified, the font row cleared, Dorar pointing to its
   API page.

## The author's second message — "Give me all email required to send it with email and subject and content"

The agent looked for each owner's contact on its own site and wrote eight letters in `docs/permissions/letters/`
(recipient, how to send, subject, Arabic and English text). Addresses found: info@qurancomplex.gov.sa,
info@quranenc.com (decoded from the site's protected link), info@binothaimeen.com, support@dorar.net (with Dorar's
access-request form). Forms only: al-Badr (al-badr.net/contact), mp3quran (contact-us; its page also says its rights
are open to all, even for commercial use), EveryAyah (Quran.com's help centre). Hisn al-Muslim: the author, Sheikh
Sa'id al-Qahtani, died in 2018; his official site binwahaf.com publishes no address; the app he certified gives
hisn-almuslim.com — the letter asks them who holds the rights now.

## The author's third message — what was sent, Hisn al-Muslim, what is left

Sent by the author on 2026-11-20: King Fahd Complex, QuranEnc, Ibn Uthaymeen Foundation (e-mail); Sheikh al-Badr (his
site's form confirmed it); EveryAyah (Quran.com help centre, request #20971, open). mp3quran's form returned an error
each time — optional, since its pages already allow use. The agent reworded question 2 of the Dorar letter (the hadith
texts come from our own edition offline; only a link to Dorar is asked for) and found the Hisn al-Muslim address:
info@hisn-almuslim.com, the support address of the app the Sheikh certified, on its Google Play listing.

## The author's fourth message — the last two letters sent; the letters not yet written

Hisn al-Muslim and Dorar sent (2026-11-20): seven letters out. On the hadith gradings the author said «will get it
from all and mention everyone say what» — recorded in F13: every scholar's ruling with its source. QuranEnc's Arabic
tafsirs checked: al-Mukhtasar, al-Muyassar, al-Sa'di, and three more; Ibn Kathir, al-Tabari, al-Baghawi and al-Qurtubi
are not there. The agent explained why the other letters wait for a chosen edition, and R11 / R12.

## The author's fifth message — Dorar's access request submitted

The author filled Dorar's form with the two texts the agent wrote, selected **all seven encyclopedias** (also akhlaq and
aadab, «so we can add them to our plan and features»), accepted the terms and submitted the request (2026-11-20).
Recorded: F49 ethics and conduct, F50 Islamic manners; the accepted terms as binding rules (`AGENTS.md` §8.14); the
`dorar` backend module and task `P7-B2`. The terms are cited by link and summarised in the rules, not copied.

## 2026-11-21 — the author's sixth message: scholars, sources, R11, R12, the Names on the home screen

The author asked: a fourth part of «السِّيَر» for the scholars of Islam (Ibn al-Qayyim, Ibn Kathir, al-Bukhari, Muslim
…), with all their names shown to him first, and their books in F14; the hadith and tafsir sources explained in
Arabic and researched "from the best place"; R11 — the Seerah is the last story of the prophets; R12 — all the
Companions with all their stories; where the Names of Allah and of the Prophet ﷺ are on the home screen; and «تحري
دائماً أن تأتي بأفضل المصادر … تحري الدقة في كل شيء».

The agent checked the sources: sunnah.com (complete collections; API key by a GitHub issue; offline dump not yet),
HadeethEnc.com (about 4,000 hadiths with grade, explanation, references and translations; open API; info@hadeethenc.com),
the Quran Foundation Content APIs (Ibn Kathir, al-Tabari, al-Qurtubi, al-Baghawi, al-Sa'di, al-Muyassar, al-Wasit; offline
allowed with a weekly sync; developers@quran.com). Recorded R11, R12, F51 and the accuracy rule; letters 09 – 11
drafted; the list of scholars and their books proposed in the answer, for the author's approval.

## 2026-11-21 — the author's seventh message: the scholars approved; the home order; the Sources screen

```text
1- موافق - وزد في الكتب مثل الداء والدواء لأبن القيم - ممكن ان يتم ترتيب العلماء بالعام الذي ولدوا فيه أو بالمجموعة (أول صف في ال table اللي انت كاتبة)
2- الأسماء مع كذا feature تانية خليهم فوق السير مع الراديو والباقي - يعني خلي السير أخر شيء فين design بتاع كل ال features ممكن تعمله في design 3
3- اعملي table فيه أسم كل ملف وأبعته لمين بالظبط في الحاجات اللي ناقصة - وماتنساش تعمل update لصفحة المصادر (اضف ما تم التحقق منه او ما ننتظر التحقق منه)
```

Built in design 3 only, by a new script `tools/build_design3.py` (texts in `i18n/design3/`, 22 languages): the home screen (the Names of Allah, the names of the Prophet ﷺ, memorisation, «كل الأقسام» above the Lives; the Lives last with the scholars); «كل الأقسام» — every feature F1 – F51 marked drawn / inside another screen / to come, which answers «فين design بتاع كل ال features»; the 53 scholars by group or by time; one scholar (Ibn al-Qayyim); the library of 65 books with «الداء والدواء»; the Sources screen with four states. **Ordering by birth year:** the year of birth of several scholars is not recorded (e.g. Ibn Hisham, al-Qurtubi) and differs between sources for others (e.g. Muslim), while the year of death is recorded for all — so «حسب الزمن» orders by death; every year is copied from the biographies before the order is final (`P9-D5`). The table of letters still to send was given in the answer (09 HadeethEnc, 10 sunnah.com, 11 the Quran Foundation; 07 mp3quran optional).

## 2026-11-21 — the author's eighth message: every remaining screen; letters 09 – 11

```text
* الأقتراحات يمكنك عملها الأن, اوافق عليها كلها, اعملها كلها في تصميم 3
* 09-hadeethenc.md  - أرسلت الأيميل
* 10-sunnah-com.md - قمت بإنشاء issue (https://github.com/sunnah-com/api/issues/4480) with status open
* 11-quran-foundation.md - سجلت بالأيميل الخاص بي <e-mail> حالياً مافيش option غير create app وانا لسه مافيش callback url علشان لسه ماعملتش ال application ولا ال apis (https://dev-console.quran.foundation/projects/new) - لو كريتة أنت فأنا عاوزة بالأسم الكامل (Tajweed - The Noble Quran and Its Sciences)
```

Drawn in design 3 only: 28 screens in six batches (`tools/build_design3_screens.py`, texts in `i18n/design3-screens/`, 22 languages); «كل الأقسام» now shows 48 of 51 features drawn. Letters recorded (`docs/permissions/`). **The Quran Foundation app:** its quickstart (read 2026-11-21) says a backend app uses the Client Credentials grant — a callback URL belongs to sign-in flows only, so none is needed; the client secret is shown once; new apps start in pre-live (surahs 1 – 2). The agent did not create the app: the secret must stay with the author (later the backend's environment), never in a chat or a repository — the author creates it with the full name and these settings.

## 2026-11-21 — the author's ninth message: the Quran Foundation form needs a redirect URI

The author sent a screenshot of the «Create app» form (the redirect URI is required) and the link to the Developer Terms. The agent read the terms (summary in `docs/permissions/README.md` and `AGENTS.md` §7.1, §5) and advised: redirect URI `http://localhost:8080/callback` (unused by a backend app, changeable later), «without a Client Secret» unchecked. New rule from the terms: Quran Foundation content in a public repository is redistribution — it is fetched at run time through Content Sync, never committed.

## 2026-11-21 — the author's tenth message: the Quran Foundation app created

The author created the app (screenshots of its overview: server app, active, two environments, 89 pre-live and 12 production permissions) and asked whether anything there is needed. The agent read the Developer Privacy Policy Packet and the FAQ and recorded what is used and when (`docs/permissions/README.md`): the credentials go into the backend's environment at `P0-07`; the tafsir scope checked before production; Social login, Webhooks, Connected Apps and the SDKs not used; the privacy policy needs a public e-mail and postal address — the author's decision before release.

## 2026-11-21 — the author's eleventh message: design 3 approved; the backend plan

```text
راجعت الصميم رقم 3 والدنيا تمام
حالياً لو هانبدأ في مشروع ال backend ايه ال plan وال tools وال libraries اللي شايفها هانستخدمها وال structure اللي هايقوم عليه ال spring boot project - يعني لو هانبدأ فيه دلوقتي هاتعمله ازاي تفصيلياً
```

Design 3 recorded as approved (P0-11). The agent checked today's versions on Maven Central (Spring Boot 4.2.0 of 2026-11-19 and 4.1.3; the libraries Boot manages; springdoc 3.2.1, ShedLock 7.11.0, Bucket4j 8.22.0, WireMock 3.13.2, ArchUnit 1.5.1), postgresql.org (19.0 new, 18.7) and Docker Hub, and wrote `docs/plan/backend-plan.md` with five decisions for the author (B1 – B5). No code written — the author answers first.

## 2026-11-21 — the author's twelfth message: the backend plan approved; Javadoc everywhere

```text
ok for all, don't forget to document everything, also javadoc on the code everywhere, to be readable in the feature
```

B1 – B5 approved. The agent scaffolded `tajweed-backend` (`P0-06` backend part, `P0-07`): Spring Initializr (Boot 4.2.0, Java 25), then the shared layer, `GET /v1/app-info`, 22 message files, the Flyway baseline, `compose.yaml`, `Dockerfile`, CI, and Javadoc on everything — enforced by Checkstyle (Javadoc rules only; a probe class without comments failed the build as it should) and the Javadoc tool. Problems met and fixed: Checkstyle 14 no longer has `JavadocStyle` (replaced by `SummaryJavadoc`) and `MissingJavadocMethod` takes `scope`; the `Vary` header holds several values (test corrected); Mockito's agent loaded at run time (now given up front). Result: 42 tests green (39 unit, 3 integration on PostgreSQL 18), `bootRun` answered in Urdu and French and returned `304` for a repeated request. The latest action versions were read over SSH (`git ls-remote`), because api.github.com fails on this machine's certificate store (§1).

## 2026-11-21 — the author's thirteenth message: «Start doing everything related to the backend project»

The agent read it as a go-ahead for the backend's phase 1 and built the `quran` module: the verified Tanzil files moved from the design assets into `tajweed-backend` (checksums equal), the tables written first in `docs/database/README.md` (the author may still change them — no deployed database has them), a Flyway Java import that checks the SHA-256 of every file and every count before writing, the endpoints, and 57 tests (every stored ayah compared with the file). Found while checking: Tanzil writes the basmala of 95:1 and 97:1 with a shadda («بِّسْمِ») — kept as written, recognised by its letters, noted for `P0-12`; the quarter at 15:49 applied from a reviewed correction file with its evidence. Not done, waiting: the search text needs Tanzil's «Simple» files — downloading them is the author's decision.

## 2026-11-21 — the author's fourteenth message: «Yes, download both»

```text
Yes, download both
```

The agent downloaded Tanzil «Simple» and «Simple (Clean)» (version 1.1) from tanzil.net, recorded their SHA-256, and checked them: the same 6,236 ayahs in the same order as the Uthmani text; Tanzil kept the pause marks, ۞ and ۩ although the download options asked for none — the files are kept as received and the search ignores those signs. The rules of the search were fixed and written (§8.1 rule 3) and implemented in one Java function; an independent Python implementation computed ten reference queries (for example «الصبر» 4 ayahs, «الله» 1,842, «مُحَمَّدٌ» with tashkeel 2), and the Java tests give the same. The backend got the table `ayah_search_text` (migrations 1.2.0 / 1.2.1, the same checks as the Quran import) and `GET /v1/quran-search`: words with or without tashkeel (paged, counted by surah, with the words to highlight where the two spellings have the same words), surah names in Arabic and Latin, and references such as `2:255` or «البقرة 255». 75 tests green. Still to do in `P1-D3`: the common spellings of the surah names from a named source.

## 2026-11-22 — the author's fifteenth message: «Yes, reciters next»

```text
Yes, reciters next
```

The agent read mp3quran's API (reciters, moshaf, riwayat, timing reads, one timing sample) and EveryAyah's list, wrote
the proposal (`docs/plan/backend-plan.md` §13) and asked four questions. The author's answers: download everything
from mp3quran; EveryAyah now, streaming only, «and continue the task after them answers, save that»; the other
riwayat «Include them all, وكمان مع كل رواية وضح هي ايه سواء حفص او غيرها»; both incomplete recitations.

Built: the `reciter` module (migrations 1.3.0 / 1.3.1, four endpoints, the daily health check). Found and handled:
mp3quran's timings exist for some styles only (§7.3 corrected); Ali al-Hudhaifi's timings miss the last ayah in 112
of 114 surahs and were left out whole; 7 other surahs left out with reasons. A measurement decided which EveryAyah
folders are the same recording as an mp3quran recitation — the last ayah of every surah, file length against
mp3quran's timing; same recording when 90 % agree within 5 % (controls between different reciters: 15 – 23 %):
al-Minshawi murattal 99 %, al-Husary murattal 100 / 98 %, Abdul Basit murattal 100 %, al-Tablawi murattal 100 %,
al-Shuraim 95 / 94 % — attached as fallbacks; al-Husary mujawwad 51 %, Abdul Basit mujawwad 88.5 %, al-Muaiqli 27 %
(against his mujawwad), Yasser al-Dosari 56 %, al-Sudais 39 – 43 %, Fares Abbad 27 % — their own recitations; «Ghamadi»
75 % against Saad al-Ghamdi — his own recitation; «Hudhaify» — not measurable, left out. 90 tests green.

## 2026-11-22 — the author's sixteenth message: the King Fahd Complex's answer

The author showed the Complex's reply (info@qurancomplex.gov.sa, 2026-11-22 09:45): not a decision — it asks for the
request again as a formal letter addressed to «سعادة الأمين العام لمجمع الملك فهد لطباعة المصحف الشريف وفقه الله» with
«مع التحية والتقدير». The answer was saved (`docs/permissions/answers/01-king-fahd-complex-2026-11-22.md`) and the
letter written in that form (`docs/permissions/letters/01b-king-fahd-complex-secretary-general.md`), the request
unchanged; the author fills in the Hijri date and his mobile number (kept out of this public repository) and sends it
as a reply in the same thread.

The author: «تم الارسال, بأنتظار الرد» — the letter was sent on 2026-11-22; the status updated to waiting.

## 2026-11-22 — the author's messages: «ال backend خلصتة ولا لسه…» and «تمام ابدأه»

The agent listed what the backend has and what is left; the author approved the three items that need nobody else.
Done: (1) the phase 1 contract — `tajweed-backend/docs/api/client-guide.md`; (2) the phones' Quran bundle — a SQLite
file written by running the server's own import migrations on SQLite tables with the same columns, then compared with
the Tanzil files line by line; the same SHA-256 on every build; (3) About and Sources: already served by
`/v1/app-info` and `/v1/content-version` — documented, no code. Also: the author's network blocked SSH to GitHub for a
while; after he changed networks the docs commit was pushed; CI run #1's red mark is the old, fixed scaffold run.

## 2026-11-22 — the author's message: HadeethEnc's answer

The author showed HadeethEnc's reply (info@hadeethenc.com, 13:31) to letter 09: permission to include the content of
the hadith encyclopedia, on three conditions — no unsuitable advertisements, no change that alters the meaning, the
encyclopedia credited as the source (HadeethEnc.com). Recorded in `docs/permissions/answers/09-hadeethenc-2026-11-22.md`
(their text verbatim; the author's address and phone number in the quoted thread left out). Open: whether their
content may be committed to a public repository — decided on `P7-D1`.

The author asked what "a data file" means and whether keeping their content in the database avoids the question.
The agent explained (a committed file in a public repository lets anyone download the whole encyclopedia) and agreed;
**the author: «Yes, record it» — database only, fetched from their API, never in GitHub**; no follow-up letter.

## 2026-11-22 / 23 — the author's five points

The author: «القارئ الشيخ علي الحذيفي» (EveryAyah's «Hudhaify» is him); «نص سياسة الخصوصية - أيميلي الشخصي …» (his own
e-mail in the privacy policy); «أقسام ينفع نبنيها دلوقتي -> أبدأ فيها»; «قسم ينفع نبدأه دلوقتي بس محتاج منك حاجة ->
اعمله وعرفني بعد كده خطوات اني اخلي ال keys عندي»; «طريقة حساب مواقيت الصلاة لكل دولة (P2-D1) -> اعملهم».

The agent read the sources (mp3quran's 177 radio channels; HadeethEnc's API; the Quran Foundation's OAuth, Content
API and Content Sync docs — «Content Sync is the only permitted path for obtaining and maintaining an offline copy»),
wrote the tables (`docs/plan/backend-plan.md` §14) and asked four questions. **The author's answers**: radio —
recitation only; tafsirs — everything (read with §6.10: the Arabic seven, translations only with a named translator);
the postal address — he sends it later; the tables — yes.

Built and pushed (`tajweed-backend` 9e2fbd3, 97 tests): recitation 38; the radio module (a decision for every channel;
the stream check had to retry — mp3quran's server answers `500` under load; two streams `404`); the HadeethEnc module
(database only); the tafsir module (Content Sync; tested against a local fake server; the live check waits for the
keys — `docs/setup/quran-foundation-keys.md` tells the author how to set them without writing them anywhere).

`P2-D1`: the method of each official timetable computed from the timetable itself (sun position at the published
minutes). Verified: Türkiye (365 days: 18° / 17°), Malaysia (365 days: 18° / 18° plus about two minutes — not the 20°
preset), Singapore (365 days: 20° / 18°), Egypt and Saudi Arabia (one published day each: 19.5° / 17.5°; 18.5° and
90 minutes). A call to the Umm al-Qura site's own backend was refused by the agent's safety check (it imitated the
site's origin); the official page was read in the browser instead, as a visitor.

The privacy policy was drafted in Arabic and English (`docs/legal/privacy-policy.md`) with three gaps: the postal
address, the host, the effective date.

## 2026-11-26 — the author: «المفاتيح جاهزة»

The keys were in his user environment (checked by length only, never printed); this session had started before, so
they were passed to the test process alone. Docker Desktop was started. `./gradlew liveTest`: the token and HadeethEnc
worked; the sync stopped — **pre-live offers only tafsirs 159, 169, 170, 381, 804, 926, none of our seven**. Changed:
the sync skips a chosen tafsir its environment does not offer and records it; the live test can name one pre-live
offers (`QF_LIVE_TAFSIRS=169`). Second run: 293 rows (surahs 1 – 2), 1:1 covered, status OK. Next for the author: the
Quran Foundation's production approval.

## 2026-11-26 — the author's production keys

The author set his production keys the same way («تم»). `liveTest`: the token was granted with both scopes; all seven
tafsirs are offered in production; Content Sync answered `422` «Duplicate resource group: tafsirs» — the filter must
name the group once (`tafsirs:14,15,…`); fixed, and the client's errors now carry the API's message. Second run:
42,623 rows, the seven tafsirs, all covering 1:1. Everything was stored only in the test's throwaway database.

## 2026-11-26 — the author: the workspace as five folders side by side

The author asked that the workspace folder hold the five repositories side by side, this one in `tajweed-docs/`, as on
GitHub. Both other sessions of the family were idle. The move: `.gitattributes`, `.gitignore`, `AGENTS.md`, `README.md`,
`LICENSE` and `docs/` moved; `.git` could not be renamed (Windows: a watcher held the folder) — `mv` had copied its
whole content before failing, so the moved repository was checked (`git fsck` clean, status clean, level with
`origin/main`, hook and SSH settings in place) and the empty `.git` left behind was removed. Added the workspace
`CLAUDE.md` (`@tajweed-docs/AGENTS.md`); updated §0, §3, the README, `.gitignore`, the four application repositories'
`AGENTS.md` (`../tajweed-docs/AGENTS.md`), the prototypes' `launch.json` and the agent's memory note.

## 2026-11-26 — the author: «تمام ممكن تبدأ ال web ال angular»

The plan (`docs/plan/web-plan.md`) with the versions read on npm (Angular 22.3.0 of 2026-11-18, TypeScript 6.0, Node
22.23.5 in range) and four questions. **The author's answers**: SSR; the first launch as in design 3; TanStack Query;
the language in the URL. Built `tajweed-frontend` (682097f): the scaffold merged into the existing repository; Material's
`ng add` Google Fonts links removed; every route rendered per request; the language resolvers, `hreflang`, the cookie
redirect in `server.ts`; design 3 synced by `tools/sync-design.mjs`; the font CSS of eight scripts split out of the first
load (1.29 MB → 685 kB raw). Checked in the browser with the local backend (port 4200 was held by another program, so
the web ran on 4201 and the local backend's `CORS_ORIGINS` allowed it): the first launch, «Start», `/ar/about`, `/ur/`
server-rendered, the 302 and the 404. A button wrapper bug (content projected into a hidden `@switch` branch) was found
in the browser and fixed.

## 2026-11-26 — the King Fahd Complex's answer

The author showed the Complex's answer (comm@qurancomplex.gov.sa, 12:04): its electronic publications published on its
official site may be used — following its usage policy, unchanged, its rights kept, the font credited to the Complex,
never for commercial purposes or income. The agent read `qurancomplex.gov.sa/fonts` in the browser: the Hafs font 3.0
(SHA-256 published, with a signed Word document of the text), seven other riwayat, the basmala, shahada and
«المدرجات» fonts — **not the 1405H page fonts** (our default, held from a mirror); no usage-policy page yet (the privacy
policy «قريباً»). Recorded in `docs/permissions/answers/01b-king-fahd-complex-2026-11-26.md`; a follow-up asking about the
page fonts and the usage policy drafted (`letters/01c-…`). The author's phone number in the quoted thread was not copied.

## 2026-11-26 — Hafs 3.0 tried, and rejected

With the author's permission the agent downloaded «رواية حفص عن عاصم» 3.0 from `qurancomplex.gov.sa/fonts` (SHA-256
equal to the published one; licence inside the font: free use and distribution, no sale, no modification), started the
backend and the web, and showed it on a review page beside Amiri Quran. In the Tanzil text the small high rounded zero
(U+06DF) is drawn as a dotted circle beside the word (103:3 «ءَامَنُوا۟»); it is in 2,240 ayahs. The author: «مش هانستخدم
أي font فيه مشكلة العلامة الخطأ الموجودة في سورة العصر - أستخدم خطوط تانية». The review page and the font were removed
from `tajweed-frontend` (never committed). He asked what exactly we asked the Complex for, and whether the 1405H page
fonts were on any site we wrote to: the letters 01 and 01b asked the Complex — the fonts' owner — for exactly the 1405H
page fonts; they were never on its site («قريباً» in 2026-11, and not among the fonts published on 2026-11-26); our
copies come from a third-party GitHub mirror (`nuqayah/qpc-fonts`), to which we never wrote.

## 2026-11-26 — the web's ready features

The author: «أبدأ بكل الحاجات الجاهزه اللي مش مستنية رد من أي حد», and «in compose.yaml in backend add container_name and
(restart: unless-stopped)». The backend's PostgreSQL container is now `tajweed-postgres` with `restart: unless-stopped`
(recreated locally, the volume kept). The web got every feature whose inputs are ready (`docs/plan/web-plan.md` §6):
the reader by surah, markers, ayah actions with the tafsirs, search, the resilient player with the recitation modes,
radio, hadith, prayer times with the last third of the night, the Qibla, the Hijri calendar, Sources. The prayer
methods became a shared data file (`docs/data-sources/prayer-methods.json`). Letter 01c was sent by the author
(without the Hafs 3.0 point) and recorded.

## 2026-11-26 — the printed pages

The author sent design 3's screen «8 · Web — the reader on a computer, two pages like an open mushaf» (pages 545 – 546):
«that is what we speak about in design 3, وليس سورة كاملة في صفحة واحده — update angular design». The agent tested
DigitalKhatt Old Madina on the Tanzil text first: the pause mark ۛ of 2:2 lies on the line, 9:1's small waw with madd
breaks — so, like Hafs 3.0, not usable with our text. Two questions, two answers: **Amiri Quran now** (the King Fahd page
fonts when permitted), and **the table `mushaf_line`** as proposed. Built: the backend's import (every Tanzil word matched
to the DigitalKhatt layout, every token on one line, 604 × 15 lines, 114 headers, 112 basmalas), `/v1/pages/{p}` with
the lines and the quarter signs; the web's printed pages — page 545 line by line as the author's photo. The author's
backend in IntelliJ kept running the old code; a second copy on 8081 applied the migration and served the checks, the
web pointed at it for the test and back at 8080 after. CORS: the backend's default now allows 4200 and 4201.

## 2026-11-27 — «زي المصحف بالظبط»

The author sent photos of his printed mushaf and of the Ayah app and asked for everything to be exactly as the mushaf,
and to be spoken to in Lebanese (then, for one question, Egyptian). The agent tested Amiri Quran on 2:2: the pause mark
ۛ, written by Tanzil as a word of its own after a space, sits tiny on the space; attached to its word it draws right.
The King Fahd Complex's site offers a round basmala, the shahada and «المدرجات» fonts — not the mushaf's basmala or
surah names. Asked where else, the agent found the Quran Foundation's font guide: QCF V1 (the 1405H page fonts),
the surah-names font, bundling allowed under conditions. The author chose it, approved the table `qf_mushaf_word`, our
own server for the fonts, our own ornament, and the marks attached. Built: the ornament, tabs, bands, margin labels,
the opening pages in an oval cartouche, the marks attached (`tajweed-frontend` 165f452). Waiting: his keys and his OK
to download the fonts.

## 2026-11-27, later — «أعمل كل اللي فاضل»

The author: do everything left; download the fonts (OK); the postal address (he first offered his e-mail — the agent
explained a postal address is a place, and he sent it); research authoritative sources. His keys were already in the
environment, so the first `mushafs:2` snapshot was read: 83,665 glyphs, its lines agreeing with ours except for an ayah's
number opening the next line (566 lines, as printed). Built and checked in the browser: the QCF V1 pages, then
memorisation, khatma, notes, share as text, tracker, kids, settings with its file, the privacy page. F46: he chose a wide
area from our server and asked whether it is best and whether the direct way breaks any terms — the comparison is in
`docs/data-sources/candidates-2026-11-27.md` §3. The research's findings are in the same file.

## 2026-11-27, third message — six points

The author: Zakat — write both fatwas, saying which is Egypt's and which Saudi Arabia's, with sources; the CLI's change in
`angular.json` (he only added `--port 4201`); where the scope `content.chapters.read` is in the console; which Hisn
al-Muslim site was meant; how to approve the letters; F46 from our server. Done: the console read (no such scope —
`content.quran.read` is granted, surah names checked); `angular.json` restored (the Angular CLI's analytics id — a
usage-reporting id of the CLI, not of the app — kept out of the public repository); the two sites read («رسالة الحرمين»:
official, complete, 31 translations, all rights reserved; `hisnmuslim.com`: no owner or terms); the fatwas read in full
(the earlier Egyptian note corrected); the Zakat screen built and checked in the browser (340,000 / 32,725 with the
sample prices; below and above the nisab); the F46 tables written for his approval.

## 2026-11-29 — «اللي يتعمل دلوقتي تمام أعمله»

The author: build what can be built now; the mosque tables approved; «التجويد الميسر» approved; no translator per
language from him — the agent chooses from a trusted site and checks it carefully; a summary in Arabic of what
`design-3-meanings.md` asks him to approve; the direction's landscape as the home page's wallpaper, with the agent's
view. Built and checked in the browser: the home band; virtues, blessed days, misbaha, nearby mosques (Cairo's square
asked live: 610 mosques, 86 s the first time, 0.17 s after); the surah meanings. Found: the Complex's site rebuilt, its
books «قريباً», the e-book portal gone — the tajweed book cannot be copied now. Translators: QuranEnc-reviewed and
offered by the Quran Foundation, then 20:5 and 48:10 compared — Malay (ta'wil of the Hand) and Korean («sits») refused.
P1-Q1 on the web recorded (`docs/quality/p1-q1-web-2026-11-29.md`).

## 2026-12-01 — the translations, the search fixes, the letters

The author approved the translation tables and the search fixes, allowed Piccardo for Italian until QuranEnc's, asked
which letters were meant (new ones — now written), and asked that the home landscape be removed («مش عاجباني خالص»).
Built: the translation module (sync, endpoint with the source, the reader's section), the two search fixes; removed:
the home band. Checked: the real sync (19 × 6,236), six more creed ayahs; found: Piccardo's notes merged into 916
ayahs — Italian left out (§6), the Arabic with a note. Letters 01d, 02b, 12, 13, 14 written; Maspero's address not found.

## 2026-12-01, second message — more reciters

The author: run the CLI analytics command (done by him); keep `--port 4201` out of every commit (saved to memory); the
new letters with links; Italian left out — approved; more reciters, and every recitation of the old and new ones. Done:
mp3quran's lists re-read (unchanged since 2026-11-22); 9 reciters, 13 recitations added through migration 1.11.1 with
the same checks as the first import; the earlier reciters re-checked; Shuaishaa and al-Bahtimi not found; «محمد عامر»
asked (mp3quran has «أحمد عامر»).

## 2026-12-01, third message — Ahmed Amer, Mustafa Ismail, the home as design 3

The author: «أحمد محمد عامر» is mp3quran's «أحمد عامر»; search again for Shuaishaa and al-Bahtimi and add Hamdi
al-Zamil, Mustafa Ismail, Abd al-Azim Zahir and Abd al-Fattah al-Shaashai; recommend more reciters; add what the home
page misses. Asked how the unfinished sections should appear — his choice: like design 3, a page saying what each
waits for, and «كل الأقسام». Done: migration 1.11.2 (Ahmed Amer; Mustafa Ismail's murattal and mujawwad); the five
others found only as scattered third-party uploads (Islamweb, Midad, Way2Quran, archive.org) — letter 14; the web's
home with every tile of design 3 and the Lives row, `/sections` and `/sections/f<n>`; a list of recommended reciters
given to the author.

## 2026-12-01, fourth message — the recommended reciters

The author: «تقدر تضيف القراء اللي اقترحتهم كلهم». Done: migration 1.11.3 — 24 reciters, every mp3quran moshaf of each
(29; the other riwayat listening only; Islam Sobhi's 109 surahs), their EveryAyah folders measured against mp3quran and
against each other (3 fallbacks, 12 own recitations), 1,938 timing files with four failing surahs excluded. The code
of 1.11.1 now adds a missing riwayah (al-Duri an al-Kisai) and takes exclusions and extra sources from a subclass.

## 2026-12-01, fifth message — the surah band, searchable lists, the reciters' search

The author, with a photo of page 151: the band shows «الأعراف سورة» instead of «سورة الأعراف»; every drop-down list
with a search; the reciters' page searchable by the sheikh, the mushaf and the riwayah. Found: in the Quran
Foundation's surah-names font «surah» and «007» are two ligatures, laid out left to right because the text is Latin.
Done in `tajweed-frontend`: the band in two pieces right to left; the wrapper `tj-select` with a search box in place of
the ten native lists; the reciters' search; checked in the browser (pages 151 and 604, the recitation and prayer pages).

## 2026-12-01, sixth message — the juz list, a review, Flyway

The author: `"analytics": false` may be committed; juz 13's list lacks Yusuf (the juz begins at 12:53); a review of the
backend, database and web — is it the best practice?; can the Flyway files be reorganised without losing the data (his
idea: temporary tables) — the last two for discussion before any code. Done: the juz list (`tajweed-frontend`
a31eb44); the review and the proposal in `docs/plan/review-2026-12-01.md`, waiting for his decisions.

## 2026-12-01, seventh and eighth messages — the review carried out

The author approved every recommendation and, after the repeatable migrations were explained, «ممكن تبدأ». Done: the
Flyway squash with `R__01_Reciters` / `R__02_Radios`, the merged catalogue files, the timing zips, one test container,
the player and mushaf splits, Playwright; the local database rebuilt beside the old one and compared (schema and data
identical, the new reciters' radio stations linked). The author stopped his IntelliJ backend; the databases were swapped (`tajweed` new, `tajweed_before_squash` old) and the backend checked on it.

## 2026-12-01, ninth message — the hovered ayah, the surah band, reading the screen aloud

The author: the backend runs on the swapped database; hovering an ayah tinted only its line; the surah name touched
its frame (photos of his printed mushaf, pages 249 and 255); a «listen» button on every screen — the Quran in
al-Minshawi's murattal, other text in a man's voice, with the time it takes. Done: the hovered ayah tinted whole on
every line, its number too (a signal, not `:hover`); the name smaller in a cartouche in the middle of the band, raised
to its middle (`tajweed-frontend` da12b44, checked on pages 1, 5 and 255). The read-aloud plan written for his decision
(`docs/plan/read-aloud-plan.md`): the device's voice or our server's, a device without a male voice, ayahs quoted
inside other text, the first screens. The browser pane on this machine has «Microsoft Naayf» (Arabic, male).

## 2026-12-07 — sunnah.com's key, every complete moshaf, Maspero's address, rare recordings

The author: delete the 16 GB of voice models if still there; he made his Azure account and listened to several voices;
two e-mails from sunnah.com; add all of groups A and B; Maspero still has no address, search more; and look for rare
recordings, concerts and old recitations of al-Minshawi, Abdul Basit and the others. Done: the model cache deleted
(16 GB; the samples kept); sunnah.com's terms recorded without the key or the staff's name, the import proposed for
his approval (`docs/plan/sunnah-com-plan.md`); 149 moshafs added in `tajweed-backend` after checking every file
(176 reciters, 244 recitations; the migration reads four labels and one riwayah name written differently);
`quran@maspero.eg` found on the radio app's Google Play page, and the radio's official site `misrquran.gov.eg` found
to hold the rare recordings, concerts, ibtihalat and adhans — letter 14 rewritten for all of them
(`docs/data-sources/rare-recordings-2026-12-07.md`).

## 2026-12-07, later — the incomplete moshafs, sunnah.com's collections

The author asked for the PowerShell line that sets `SUNNAH_API_KEY` (given in the chat, reading the key from a prompt so
that it never appears in the history), told the agent to add the incomplete moshafs, and answered the three questions
of the sunnah.com plan: every collection, English and the other languages shown with sunnah.com as the source, the
tables approved. Done: 78 incomplete moshafs added with every file checked (three of women reciters held for his
decision); migration 1.6.0 and `SunnahComSync` in the backend, tested against a local server (the daily limit, the
pause, the resume); `/v1/hadith-collections`; the web's «كتب الحديث» tab. Not yet seen with real data: the first sync
waits for the key; the web page was checked by its tests and build, not in the browser.

Then the author set the key, restarted IntelliJ and the agent, and approved the three held moshafs. They were added
(rows 323 – 325). One request to sunnah.com with his key (`/collections`) answered 200 with 29 collections — and showed
that `hasBooks` / `hasChapters` come as «yes» / «no», which the sync had read as booleans (chapters would have been
skipped); fixed, and the test now uses the real form. His backend was not running, so no sync has run yet.

Then the author asked whether Hisn al-Muslim may be used for the adhkar — «أتأكد إن الكتاب نفسه يسمح بكده» — and said
his backend and web were running. The book's own rights page (the 42nd printing, 1436H, read in the archive.org scan's
text layer) lets anyone print and distribute it free of charge, without deletion, addition or change, with «وقف لله
تعالى» on the cover; recorded in `docs/permissions/answers/04-hisn-almuslim-printed-notice-2026-12-07.md`, with what
it means for an application (the whole book, unchanged, with its references; translations not covered). The
Sheikh's official site, binwahaf.com, has the book as a PDF (1.9 MB) — not downloaded: it waits for his OK. sunnah.com's
`hisn` (132 chapters, 268 items) has the Arabic dhikr without the book's references, so alone it is not the whole book.

The «كتب الحديث» page was checked in the browser (the empty state). The first sync did not run at :15: the laptop
had slept, and then the job ran but saw no key — IntelliJ had been open since 2026-12-02, before the key was set, and
every program it starts inherits its old environment. The author closed and reopened IntelliJ; with the cron set to
every minute for one run (his request; reverted at once, never committed) the sync began at 23:29: 29 collections,
97 books of al-Bukhari, about 600 hadiths in Arabic and English in the first minute, shown on the web page with their
grades and links. The rest (about 200,000 hadiths at 4,500 requests a day) fills over several days, by itself.

The author asked whether the requests were used up and whether every minute would load more: no — one run goes on
until it ends or reaches 4,500 requests in the UTC day, and more runs add nothing; about 4,000 – 5,000 requests in
all, so one or two days. Then «نزله وأقرأه»: the official PDF of Hisn al-Muslim was downloaded and read page by page
(kept privately; findings in `docs/permissions/answers/04-hisn-almuslim-printed-notice-2026-12-07.md`).

Then the author decided (2026-12-07, night): no letter about the book — the Sheikh wanted it spread; both sources
(his official site and sunnah.com) on every dhikr and on the Sources page; the book's text and its fuller tashkeel,
compared with sunnah.com; every virtue the book states into the virtues section. On 2026-12-08 the text was taken from
the official PDF without typing: its fonts keep the name of every glyph, and a decoder (kept privately with the PDF)
turned the names into letters and marks, put each mark on its letter and rebuilt the lines right to left — p. 33's
unnamed fonts matched by shape. Result: 132 chapters, 267 adhkar, 314 footnotes, every footnote tied to its mark;
260 of sunnah.com's 268 entries match letter for letter, the other 8 explained (one real wording difference, 133);
the book has 0.83 marks per letter, sunnah.com 0.59; three marks the decoder had misplaced were corrected against the
page images. The virtues: 52 entries (4 ayahs and 9 hadiths of «فضل الذكر», 18 adhkar of the three «فضل» chapters,
19 footnotes, 2 adhkar). The plan and the five tables went to the author (`docs/plan/adhkar-hisn-plan.md`); the
web's Sources page got the list of the sites the content comes from, the Sheikh's site and sunnah.com first
(`tajweed-frontend` ea80607).

## 2026-12-08, sixth message — the adhkar of «حصن المسلم» built

The author approved the plan («Approved, build it»): the five tables, the book's text as a public file in
`tajweed-backend`, the ayahs from Tanzil, the counts from a reviewed list. Building it showed that a passage of the Quran
in the book is not always named by a footnote, and is sometimes part of an ayah; the agent proposed that
`hisn_quran_passage` point at the text that holds it (the n-th ﴿ ﴾) with the first and last word when only part of an
ayah is quoted — the author first asked for the question again in Arabic and whether the table is for Hisn al-Muslim
only (yes), then approved it («موافق (المقترح)»).

Built: `tajweed-backend` 1a043c4 — migration 1.7.0, `V1_7_1__ImportHisnAlMuslim` (the book's file and the counts, every
check before a row), module `adhkar` with three endpoints, its integration test; `tajweed-frontend` 051286d — the
adhkar list and the chapter page with the counter, the virtues page's Hisn section, the misbaha's link, texts in the 22
languages. Checked in the browser against a separate backend on a fresh database (port 8090, its own container,
removed after): the search, Ayat al-Kursi from Tanzil, the footnotes, the counter (3 → 2 → 1, then the next dhikr), the
52 virtues, the English interface. The check found dhikr 76 showing al-Falaq and al-Nas in the book's own letters: page
57 prints the bracket before al-Falaq the other way and «﴾(ثلاث مرات)» after al-Nas; the generator restores both as
dhikrs 70 and 99 print them, and the test now checks the three surahs. Also found: on this machine Gradle needs
`JAVA_TOOL_OPTIONS=-Djdk.net.unixdomain.tmpdir=C:/tmp` (Java cannot make its AF_UNIX pipe under the user's `%TEMP%`) —
written in `tajweed-backend/AGENTS.md`. The author's own backend gets the tables when he restarts it.

## 2026-12-08 / 09, seventh and eighth messages — the tashkeel switch, Material themed by design 3

The author's seventh message (2026-12-08, with a picture of HadeethEnc's hadith card: «التشكيل» switch, the size, print,
download, share, copy) and his answers: the shadda is hidden too; the seek bar of the player (dragging, like SoundCloud
or YouTube) is left for when the feature is built; Angular Material kept; the tashkeel switch per page and a general
setting, **shown by default**; best practice in everything. Answered for him the same day:

- **PrimeNG 22's terms, read in full** (primeui.dev, its licence and FAQ): PrimeNG 22 and later are under the PrimeUI
  licence — the Community licence is free for individuals, a key valid 12 months, renewed free, a 30-day grace, without
  a valid key the deployed app may show a licence notice; the key may not be published, so a fork of our public MIT
  repositories could not build without its own; the terms may change. PrimeNG 21 stays MIT but its last release
  (21.1.10, 2026-09-09) accepts Angular ^21 only. The commercial licence: $599 a developer until the end of 2026, then
  $799. ⇒ Material stays (the decision of 2026-11-16 holds).
- **The free libraries that follow Angular** (npm, 2026-12-09): Angular Material 22.3.2 (MIT, peer ^22 || ^23 — made
  by the Angular team, released with every Angular version), @angular/aria 22.3.2 (MIT, headless), Taiga UI 5.36
  (Apache-2.0), NG-ZORRO 22.2.1 (MIT), Spartan 1.11 (MIT, < 23), ngx-bootstrap 22 / ng-bootstrap 21. Material is the
  only one released by Angular itself on Angular's own day.
- **The seek bar**: four styles shown to him (a YouTube-like bar with a tick at every ayah, SoundCloud's waveform, the
  ayah chips, buttons); recommended: the first on the web, the buttons on the phones; built as our own `tj-seek-bar`;
  the duration of EveryAyah's files measured once by the backend (a database change, its columns listed when built).

His eighth message, «موافق، ابدأ», to «Material in design 3's colours first, then the tashkeel?»:

- **Material themed by design 3** (`tajweed-frontend` `styles.scss`): every `--mat-sys-*` role Material reads — the
  surfaces and their containers, primary and its container, secondary, tertiary, the inverse pair — mapped onto the
  tokens, so a wrapper follows the 28 directions, day and night. New wrappers: `tj-switch` (slide toggle),
  `tj-icon-button` (icon button with its tooltip).
- **The tashkeel switch** — a display layer, never a change of the stored text (`shared/utils/tashkeel.ts`): it hides
  U+064B – U+0652 and U+0670, never a letter or a hamza seat; **the Quran keeps every mark** — Tanzil's passages in the
  adhkar, the Quran Foundation's `qpc-hafs` spans, and an ayah quoted in ( ), { } or ﴿ ﴾. sunnah.com's `[quran …]`
  markup, which was shown raw, is removed. On the adhkar, the hadith (HadeethEnc and the collections), the tafsirs and
  the virtues: a toolbar like HadeethEnc's — the size, copy and share (the text **as received**, with its source),
  print (that card only).
- **The switch is held for the hadith and the tafsirs.** The browser check showed al-Tabari's tafsir of 2:255 losing
  the marks of the ayah in its heading — its `qpc-hafs` spans hold the footnote numbers, and its ayahs are written fully
  vocalised with nothing around them. A scan of every stored Arabic text (read-only, compared with Tanzil's Simple
  Clean text) then found ayahs quoted inside hadiths with no bracket: six Quran words or more in a row, vocalised, in
  about 23 of HadeethEnc's 2,776 texts and 491 of sunnah.com's 45,173 (e.g. HadeethEnc 3384, 9:31; the story of
  al-Khidr, 18:63). Short phrases also match (لا إله إلا الله), so a length rule alone cannot tell an ayah from a
  hadith's own words. So the switch is offered only on the adhkar and the virtues of «حصن المسلم»; the hadith and the
  tafsirs keep their tashkeel until the backend marks the Quran in them — a design for the author to decide. Settings → «النصوص»: the general
  switch, which clears every section's own choice. Three new icons in design 3's style (copy, share, print — no cross).
  Texts in the 22 languages. 88 tests, lint clean, the build passes.
- **Checked in the browser** on the author's running web, its requests sent to a separate backend (port 8090, a fresh
  container): the morning-and-evening adhkar with the switch off — the book's words without marks, Ayat al-Kursi with
  all of them; the size; the virtues; the general switch in Settings; a hadith and two tafsirs with the toolbar and no
  switch.
- Found on the way: after Docker restarted (all containers «Up 22 minutes»), the author's backend on 8080 answers
  `/v1/app-info` but every request that reads the database waits until it times out, and the adhkar answer 500 (its
  tables come with his next restart) — one restart of his backend fixes both.
- Also learnt: `node tools/sync-design.mjs` rewrites `src/i18n` from `tools/extra-texts.json`; 32 keys typed only into
  `src/i18n` in earlier commits were moved into it (no text changed), and the rule is in `tajweed-frontend/AGENTS.md`.

## 2026-12-09, ninth message — when unsure, keep the tashkeel; the seek bar; Material

The author restarted his backend and web, and wrote four points: «لو في شيء مش متأكد فيه تشكل أو لا سيبه بالتشكيل»;
the seek bar's style 2 (SoundCloud) — why not, and with style 3's per-ayah segments inside it; and whether we use
Angular Material.

- **His backend** answers again (the adhkar, hadith and tafsir endpoints in well under a second).
- **The adhkar checked against his rule.** A scan of «حصن المسلم» (every dhikr and footnote, outside ﴿ ﴾, ( ), { },
  against Tanzil's «Simple (Clean)») found **62 of the 267 adhkar with four Quran words in a row** — the dua of
  Dhu al-Nun (124 = the words of 21:87), «حسبنا الله ونعم الوكيل» (128), «حسبي الله لا إله إلا هو …» (83, 9:129),
  «إنا لله وإنا إليه راجعون» (154), al-Ikhlas's last two ayahs inside 63 and 65 … The switch would have hidden their
  marks. Three words flagged 109 (common phrases such as «الحمد لله الذي»); four is the threshold. The fix:
  `tajweed-backend` 638a907 — `QuranWording` (built once from `ayah_search_text`) and `DtoAdhkarText.quranWording`, no
  schema change, the 62 checked by a test against the independent scan; `tajweed-frontend` 1bfa512 —
  `tj-adhkar-text` keeps every mark of a flagged text and says why («بقي بتشكيله: فيه كلمات من القرآن الكريم», 22
  languages); a missing flag counts as yes. Checked in the browser on a separate backend (122 – 124 kept, 125
  hidden). His backend serves the flag after its next restart; until then every dhikr keeps its tashkeel.
- **The SoundCloud bar.** SoundCloud owns its files and draws the wave once, when a track is uploaded. Our audio is
  streamed from mp3quran and EveryAyah — both send `Access-Control-Allow-Origin: *` (checked 2026-12-09), so a browser
  may read the bytes, but the wave needs the whole file decoded: al-Baqarah in al-Minshawi's murattal is 131 MB, about
  2.5 GB of samples in memory — not on a phone, and every surah downloaded twice. The way: the backend computes each
  surah's wave once, on its first play, and keeps a few kilobytes for every client (a new table and a decoding library —
  for his approval when the feature is built). His combined design drawn: one segment per ayah, its width the ayah's
  duration (mp3quran's timings), the wave inside; where no wave is computed yet, plain segments (never an invented
  wave); a radio has no bar.
- **Angular Material**: yes — through `tj-button`, `tj-switch`, `tj-icon-button` (3 files import it, themed by design 3);
  `tj-select` is our own; 56 plain `<button>` and 12 `<input>` in the pages are not wrapped yet.

## 2026-12-11, tenth message — everything in the wrappers; the seek bar's table; why the audio is not ours

The author: point 1 (keep the tashkeel of the Quran's words) and point 2 (the seek bar, «موافق علي الجدول الجديد»)
accepted; «خلي كله في ال wrappers … علشان ماننساش» — Material everywhere, the design refined later; and why the
recitations are not stored on our server, whether the sources allow it, and what is hard about it.

- **Every control through the wrappers** (`tajweed-frontend` 00a57ac): 63 native buttons and 14 fields in 25 pages and
  shared blocks replaced; new `tj-choice` (a card or row button — a station, a recitation, a colour direction, a
  language, the misbaha's ring, the adhkar counter — with Material's ripple, the page's layout in `look`),
  `tj-toggle-group` (the khatma's days, the misbaha's count, the Hijri adjustment, the recitation mode, the index's
  tabs), `tj-text-field` (search, numbers, the note), `tj-file-button` (the settings file); `tj-button` gains `text`,
  `full`, `selected`, `expanded`, `haspopup`, `label`; the night switches are `tj-switch`. Lint now fails on a native
  control outside `shared/component/general/` (`no-restricted-syntax`, tried with a planted button). Found on the way:
  the reader's text size showed a «+» — a cross shape — now two letters as on the text toolbar. The language list with
  its search field is loaded with `@defer`; the first load grew 741 → 808 kB (181 → 192 kB over the network), the
  warning raised to 850 kB. 96 unit tests (5 new for the wrappers), 8 end-to-end tests, checked in the browser on his
  web (recitation, misbaha — its count and target restored after the test —, settings, the language list, the reader
  and the ayah actions).
- **Why the audio is not ours** (`docs/data-sources/audio-storage-2026-12-11.md`): streaming by design (§5, §15);
  mp3quran's own words allow using any material, but the recordings belong to the reciters; EveryAyah unanswered, so
  streaming only; sizes measured with `HEAD` requests only — al-Minshawi's murattal 1.67 GB, mujawwad 4.81 GB, Badr
  al-Turki 2.16 GB, all mp3quran ≈ 0.7 – 0.9 TB; the cost is the traffic more than the disk; four options, the agent's
  recommendation: confirm with mp3quran, then our copy as a second source of the most used recitations.
- **The seek bar** (`docs/plan/seek-bar-plan.md`): the table `audio_waveform` column by column, the endpoint with `202`
  while computing, ffmpeg as the decoder — the decoder and our server reading each played surah once wait for his OK.

## 2026-12-11, eleventh message — what a copy costs; letter 07b; what ffmpeg is

The author: point 1 accepted; point 2 — the agent's view, the cost of keeping every recitation, the best way, and
whether new letters are needed; point 3 — ffmpeg approved, with questions on its size, memory, CPU and what it reads.

- **Prices read on the official pages**: Backblaze B2 $6.95 / TB a month with free egress up to 3× the stored amount;
  Cloudflare R2 $0.015 / GB-month, $0.0185 from 2027-01-01, egress free; Hetzner's BX11 €3.20 for 1 TB but ten
  connections at a time. All of mp3quran (≈ 0.9 TB): ≈ $6.3 a month on B2, ≈ $16.6 on R2. The agent's view: B2 as the
  second source — mp3quran's CDN is Cloudflare, so a copy on R2 would fail with it (`audio-storage-2026-12-11.md` §6).
- **Letter 07b** (`docs/permissions/letters/07b-mp3quran-mirror.md`): a backup copy, offline listening, the seek bar's
  reading, and how they prefer the files moved — a short message for X / Facebook and the full letter; it replaces 07.
- **ffmpeg** (`seek-bar-plan.md` §6): a separate program the backend runs, reading only a surah that is played, once;
  sizes and load written as estimates, to be measured on the first run.

## 2026-12-14, twelfth message — no copy on our server; a free second source

The author: keeping the recitations on our server is dropped — too costly; are there other free sources of the same
mushafs that allow us to use them as a second source when mp3quran is down?

- **Found**: the Quran Foundation's QuranicAudio (`download.quranicaudio.com`, 177 entries from `quranicaudio.com/api/qaris`)
  — its files are named in our developer terms as Quran Foundation content (credit it and the reciter, never rehost),
  so no letter is needed; Islamic Network (`cdn.islamic.network`, 157 complete surah editions from its own
  `info.json`) — free, «for personal and educational use», recordings the reciters' copyright, large apps to get in
  touch: letter 20. Not used: archive.org, tvquran, assabile, YouTube; the King Fahd Complex's audio pages answer 404.
- **Compared with `HEAD` only** (surahs 1, 2, 114 of 17 recitations): QuranicAudio the same file as mp3quran for 9
  (al-Minshawi both, al-Husary murattal, Abdul Basit mujawwad, al-Tablawi, al-Dosari, al-Shuraim, Jibreel, Alafasy);
  Islamic Network's files are mp3quran's or QuranicAudio's with a cover image added — the same as mp3quran for 5.
  "Another encoding" to be measured by duration before it is attached.
- **Proposed**: QuranicAudio second, Islamic Network third, only where the recording is the same; rows in
  `audio_source`, two new `provider` values; credits on the player and the Sources page
  (`docs/data-sources/second-audio-sources-2026-12-14.md`). Letter 07b keeps only offline listening and the seek bar.

## 2026-12-15, thirteenth message — IslamHouse's answer to letter 18

The author forwarded IslamHouse's answer (photos of the e-mail). Recorded in
`docs/permissions/answers/18-islamhouse-2026-12-15.md`: offline allowed with refresh at every release; their credit
line; the translations from QuranEnc's API directly; reading aloud allowed; Hisn al-Muslim's translations on the same
terms. Checked by reading QuranEnc's API: Malay (Basmeih) 48:10 unchanged — still fails the creed check; Italian Rowwad
sound; Korean Rowwad sound, 20:5 empty; QuranEnc's list API omits some translations (their version read elsewhere).
Nothing built: the move of the translations to QuranEnc waits for the author's OK on the tables.

## 2026-12-18, fourteenth message — both sources of a translation

The author: where a translation is on both the Quran Foundation and QuranEnc's API, show both, each with its source;
the new columns approved, to be written in the plan. Written: `docs/plan/translations-quranenc-plan.md` — the 21
languages and the key of each on QuranEnc (18 get two, Italian and Korean one, Malay none), migration `V1_8_0` with
every column, the sync (daily version check, a whole translation fetched only when its version changes, 6,236 ayahs
counted), `GET /v1/surahs/{n}/translations`, the web, and four points for him. Read on QuranEnc's API page: its list
filters by language and localises titles; four of our keys are absent from it. Nothing built.

## 2026-12-18, fifteenth message — tabs, and what the footnotes are

The author: the rest of the plan approved; the two sources as tabs side by side so that neither comes first; what is
meant by the footnotes? Read on QuranEnc's API: the translator's own notes, numbered in the text (Saheeh International
1:2 «Lord[4]»); al-Baqarah has none in Bubenheim, 79 in Saheeh, 226 in Junagarhi (long explanations). The plan updated
(tabs, the decided points); letter 21 written. ☐ His choice for the footnotes, then the build.

## 2026-12-18, sixteenth to eighteenth messages — ChatGPT, the footnotes' looks, the build

The author added ChatGPT to his machine and asked whether that is a problem: no — one agent per repository at a time,
the same rules (this file) for both. He asked to see the footnotes: the three looks drawn on al-Fatihah 2 with
QuranEnc's real text (shown, folded, hidden); he chose **folded behind a button**. Built the same day:
`tajweed-backend` 0539e86 (migration 1.8.0, `QuranEncTranslationSync`, `GET /v1/surahs/{n}/translations`; the
integration tests green — one only needed the new migration in its list) and `tajweed-frontend` 3c39f1e (tabs, folded
footnotes, QuranEnc's credit, 22 languages; lint, 97 unit tests). Checked on a separate backend (port 8090) and
database (a container made for the check and removed after), with one translation of the Quran Foundation copied
read-only from his database for the tabs: the real QuranEnc sync kept all 20 translations (124,720 rows, 35 minutes);
in the browser English showed both tabs, the folded footnotes and «Source: QuranEnc.com — … — version 1.1.2»;
Italian and Korean one source without tabs. Found: **QuranEnc's Korean is empty in surahs 14 – 35** (1,955 ayahs) —
letter 21 now asks about it; ☐ the author: keep the per-ayah note or show Korean only where translated.

## Pages read

- https://raw.githubusercontent.com/batoulapps/adhan-js/master/LICENSE (and adhan-java, adhan-swift)
- https://raw.githubusercontent.com/notofonts/devanagari/main/OFL.txt (and bengali, nastaliq, arabic, noto-cjk), https://raw.githubusercontent.com/rastikerdar/vazirmatn/master/OFL.txt
- https://mp3quran.net/ar/privacy
- https://dorar.net/article/389 · https://dorar.net/api-services · https://dorar.net/api-services/terms
- https://qurancomplex.gov.sa/
- https://play.google.com/store/apps/details?id=com.arabiait.hisnmuslim
- https://hadeethenc.com/ar/home · https://hadeethenc.com/api/v1/hadeeths/one/?language=ar&id=2962 · https://hadeethenc.com/ar/home/contact
- https://sunnah.com/developers · https://github.com/sunnah-com/api
- https://api-docs.quran.foundation/ · https://api-docs.quran.foundation/docs/connected-apps/ · https://api.quran.com/api/v4/resources/tafsirs
- https://quranenc.com/api/v1/translations/list · https://quranenc.com/ar/browse/arabic_saadi (and the other Arabic keys)
- https://tanzil.net/download/ (the Simple and Simple Clean text types, 2026-11-21)
- https://www.mp3quran.net/api/v3/reciters (ar, eng), /moshaf, /riwayat (ar, eng), /languages, /ayat_timing/reads, /ayat_timing · https://everyayah.com/data/recitations.js · https://everyayah.com/recitations_ayat.html (2026-11-22)
- https://repo1.maven.org/maven2/ (metadata of Spring Boot and each library) · https://www.postgresql.org/versions.json · https://services.gradle.org/versions/current
- https://api-docs.quran.foundation/legal/developer-privacy/ · https://api-docs.quran.foundation/docs/tutorials/faq/ · https://api-docs.quran.foundation/legal/developer-terms/ · https://api-docs.quran.foundation/docs/quickstart/ · https://www.mp3quran.net/api/v3/radios?language=ar (and language=eng)
- https://quranenc.com/ar/home/contact_us · https://binothaimeen.net/ · https://al-badr.net/contact · https://www.mp3quran.net/ar/contact-us · https://everyayah.com/ · https://binwahaf.com/ · https://apps.apple.com/app/id1439791907 · https://hisn-almuslim.com/
- https://archive.org/details/7sn-muslem · https://archive.org/stream/7sn-muslem/7sn_muslem_djvu.txt · https://binwahaf.com/ar/book/854/ · https://binwahaf.com/ar/audio-book-series/897/ · https://sunnah.com/hisn · https://api.sunnah.com/v1/collections/hisn (and its books, chapters, first hadiths — 2026-12-07)
- https://primeui.dev/ (licence, FAQ, «The Next Chapter of PrimeTek») · https://registry.npmjs.org/ (primeng, @angular/material, @angular/aria, @taiga-ui/core, ng-zorro-antd, @spartan-ng/brain, ngx-bootstrap, @ng-bootstrap/ng-bootstrap — 2026-12-09)
