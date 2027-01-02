# Data sources

What each source gives, its terms and when they were read. Rights and letters: `docs/permissions/README.md`.
Section numbers are those of the parent [`AGENTS.md`](../../AGENTS.md), where this text stood until 2026-12-24. A path in
`code` is relative to the repository.

---

## 7. Data sources

### 7.1 Verified on 2026-11-16

| Source | What | Facts verified |
| --- | --- | --- |
| Tanzil — `tanzil.net` | Quran text (several script types) | ✔ Creative Commons Attribution 3.0; verbatim copies allowed, **changing the text is not allowed**; the source must be shown with a link to tanzil.net; the copyright notice stays in the files. |
| mp3quran.net API v3 — `mp3quran.net/api/v3` | Reciters, surah audio files, radios, ayah timings | ✔ `reciters` (244 reciters, each with its "moshaf" list and surah count), `radios` (177 entries), `ayat_timing/reads` (115 recitations with per-ayah timings). ✔ Rights clause on its privacy page (read 2026-11-20): any visitor or developer may use any material or link. Advised: a courtesy letter about offline downloads (F28) — `docs/permissions/`. |
| EveryAyah — `everyayah.com` | One audio file per ayah | ✔ Lists the recitations in §7.3. ☐ Terms of use / permission (request #20971). **Used for streaming only from 2026-11-22** (the author's decision; credited, downloads off); the rest after their answer. |
| Quran Foundation API — `api-docs.quran.foundation` | Text, tafsirs, translations, audio with timings | ✔ **Content Sync read 2026-11-22**: «Content Sync is the only permitted path for obtaining and maintaining an offline copy», a next sync at least every 7 days — the backend's tafsir sync follows it (`tajweed-backend`, 1.6.0). ✔ Needs registration: OAuth2 client credentials, secret kept on our server. ✔ **Developer Terms read 2026-11-21** (api-docs.quran.foundation/legal/developer-terms, last updated 2026-11-20): free; the Quran text never modified; content shown only inside the app, never sold or redistributed — **putting their content or raw API data in a public repository, package or data file counts as redistribution**, so tafsir text from them never enters our public repositories or a bundled database; a copy kept longer than 1 week only through their Content Sync APIs, synced at least every 7 days (backend, and devices refreshed from the backend); fonts and Mushaf images obtained from them may be bundled with credit while the account is active; offline recitation downloads on the device allowed (user asks, private storage, credit Quran Foundation and the reciter, delete when removed); no AI training; TLS 1.2+, secrets rotated; **a public Privacy Policy and Terms of Use that follow their Developer Privacy Policy Requirements** (☐ read before release); a breach reported to developers@quran.com within 24 hours; New York law. ✔ **The app was created by the author on 2026-11-21** (pre-live and production client IDs; credentials kept by him, later in the backend's environment). ☐ Before release: a privacy policy that follows their Developer Privacy Policy Packet — it needs **a public e-mail and postal address for privacy questions** (the author chooses them, `RT-04`) (`docs/permissions/`). |
| موسوعة الأحاديث النبوية — `hadeethenc.com` | About 4,000 selected hadiths with grade, who reported it, explanation, word meanings, references and published translations; API `hadeethenc.com/api/v1` | ✔ **Written permission, 2026-11-22** (`docs/permissions/answers/09-hadeethenc-2026-11-22.md`): the content may be included in the app, offline too; no unsuitable advertisements, no change that alters the meaning, the encyclopedia credited as the source (HadeethEnc.com). **Decided by the author (2026-11-22): database only, never in GitHub** — the backend fetches the content from `hadeethenc.com/api/v1` and stores it in its own PostgreSQL; no file of their content is committed to any of our public repositories. |
| الدرر السنية — `dorar.net/api-services` | Hadith search with grading | ✔ **Written API terms exist** (`dorar.net/api-services/terms`, read 2026-11-20) with an access-request form: attribution and a clickable link on every text; the grade never changed or separated from the hadith; no bulk download or full storage (cache ≤ 24–48 h); the key only on our server; 60 requests / minute; a test environment for Dorar's review before publishing. ⇒ a live lookup through the backend, not our hadith database, not offline (`docs/permissions/`). |
| Angular, Spring Boot, PrimeNG | Versions and licences | ✔ §4. |
| Adhan (Batoul Apps) — `github.com/batoulapps` | Prayer-time calculation on the device | ✔ MIT — `LICENSE` of adhan-js, adhan-java, adhan-swift (read 2026-11-20). |
| Noto fonts and Vazirmatn | Interface fonts of the other scripts | ✔ OFL 1.1 — `OFL.txt` of notofonts/devanagari, bengali, nastaliq, arabic, noto-cjk and rastikerdar/vazirmatn (read 2026-11-20). |
| Tanzil Quran Metadata 1.0 — `tanzil.net/res/text/metadata/quran-data.xml` | Page, juz, hizb-quarter and sajdah positions of the Madinah mushaf | ✔ Downloaded 2026-11-17 (SHA-256 in `docs/design/prototypes/assets/README.md`); Tanzil terms (CC BY 3.0). 604 pages, 240 quarters. |
| DigitalKhatt — `github.com/DigitalKhatt` | The whole Quran laid out as the printed old Madinah mushaf (1405H): 604 pages × 15 lines; the fonts DigitalKhatt Old Madina and New Madina | ✔ Layout in `digitalkhatt.org` (MIT); fonts SIL OFL 1.1 (stated in the repositories and inside the font). ✔ Verified 2026-11-17 against Tanzil: 0 word differences in 6,236 ayahs, 0 page-start differences in 604 pages; page 545 equals the author's photo; page 5 equals his printed copy. ⚠ The text's own origin is not stated by DigitalKhatt — the check above is what makes it usable. |
| King Fahd Complex fonts — via the mirror `github.com/nuqayah/qpc-fonts` | QCF page fonts (1405H, one font per page, each word the printed shape) and Uthmanic Script HAFS | ✔ **The Complex's written answer (2026-11-26, `docs/permissions/answers/01b-king-fahd-complex-2026-11-26.md`): its electronic publications published on its official site may be used** — unchanged, its rights kept, the font credited to «مجمع الملك فهد لطباعة المصحف الشريف», no commercial use or income in any form, following its usage policy (☐ no page yet). The site (`qurancomplex.gov.sa/fonts`, read 2026-11-26) now publishes the Hafs font **3.0** with its SHA-256 and seven other riwayat — **not the page fonts**. Before that: the site offered no download («قريباً»); its copyright page was gone (404). Page fonts: "All rights reserved" only — **used by the author's decision (2026-11-17)**, credited, permission requested (`P0-13`). Hafs 0.09: licence inside the font allows use, copy and distribution, forbids sale and modification; ⚠ it does not draw U+06DF, so it is not usable as is. **Hafs 3.0** (official site, 2026-11-26): U+06DF drawn as a dotted circle beside the word in Chrome (2,240 ayahs) — **rejected by the author: no font with this fault is used**. |
| Google Fonts — `github.com/google/fonts` | Amiri Quran, Scheherazade New, IBM Plex Sans Arabic, Inter, Noto Naskh Arabic | ✔ All SIL OFL 1.1 (`ofl/` folders with `OFL.txt`, checked 2026-11-17). |
| Noto Kufi Arabic — `github.com/notofonts/arabic` | The Kufic heading font of design 2 | SIL OFL 1.1 as stated by its packagers (Fontsource, FreeBSD ports; 2026-11-17). ☐ Read `OFL.txt` in the repository before it ships. |
| Apple notifications | Adhan on iPhone | ✔ A notification sound must be under 30 seconds (Apple documentation) — §8.6. |

### 7.2 Candidates — ☐ to verify before use (licence, completeness, accuracy)

| Need | Candidates |
| --- | --- |
| Quran text + matching font | Tanzil Uthmani text, or the King Fahd Complex (مجمع الملك فهد) Hafs text with its Uthmanic font. One text is chosen once and used by all clients. |
| Search text | Tanzil "Simple (Clean)" / "Simple" text — the same ayahs in everyday spelling — kept beside the displayed text as a search index (§8.1). ✔ These text types exist on tanzil.net/download (2026-11-17); ✔ downloaded with the author's permission and imported 2026-11-21 — the same 6,236 ayahs in the same order, checked by the import (`tajweed-backend/docs/data-sources/README.md`). |
| Tafsir (Arabic) | الميسر، السعدي، ابن كثير، الطبري، القرطبي، البغوي — through Quran Foundation API or QuranEnc. |
| Tafsir / translation (English) | QuranEnc (`quranenc.com`), Saheeh International — each translation has its own licence. |
| Prayer-time calculation | The open-source **Adhan** library (Batoul Apps; Kotlin / Swift / JavaScript editions) — calculated on the device, with the official methods (Egyptian General Authority of Survey, Umm Al-Qura, Muslim World League, …). |
| Adhkar | The book حصن المسلم (سعيد بن علي بن وهف القحطاني) — text checked against the printed book, item by item. |
| Duas, ruqyah | «الدعاء من الكتاب والسنة» and «العلاج بالرقى من الكتاب والسنة» (سعيد بن علي بن وهف القحطاني): the digital text of the printed editions on al-Maktaba al-Shamela, checked against the print ([plan, §9](../plan/duas-ruqyah-plan.md)); files, checksums and corrections in the backend. |
| Hadith collections | Verified digital editions of صحيح البخاري and صحيح مسلم (numbering stated), with Dorar links for grading and explanation. |
| Books | المكتبة الشاملة (`shamela.ws`) editions — the classical texts are old, but a modern verified edition (تحقيق) can have rights. Also in use since 2026-12-30: Arabic Wikisource (CC BY-SA 4.0), a scan at archive.org, and pictures of two manuscripts at Wikimedia Commons ([session](../sessions/2026-12-30-khwarizmi-idrisi.md)). |
| Tajweed | Classical texts: تحفة الأطفال (الجمزوري), المقدمة الجزرية (ابن الجزري); reference: Dr. Ayman Suwayd's lessons and التجويد المصور — cited, not copied (book and figures are copyrighted). |
| Tajweed, the lessons | **«التجويد الميسر»**, King Fahd Complex, 4th edition 1442 - 2020, prepared by a committee under Sheikh Dr. Ali al-Hudhaifi; Hafs by way of al-Shatibiyyah. ✔ From the Complex's page for developers, 2027-01-02: `simplified-tajweed.docx`, 181,609 bytes, SHA-256 `f61272c718568295264d41130bde128a53adad2a189ae1c1fcb9a5f76e7fe63f`, equal to the one published. Permission: R31. Kept in the private folder; about 700 of its examples give their surah and ayah. ⚠ Its honorifics are drawn with a font of symbols: they vanish when the text is read plainly, and must be put back one by one |
| Radio stations | mp3quran `radios`; each national station's own published stream; Radio Browser (community list) for discovery only. |
| Adhan recordings | Source and permission for each muezzin — none verified yet (§7.4). |

### 7.3 Requested reciters — what really exists (✔ checked 2026-11-16)

"Surah files" = mp3quran.net (number of surahs out of 114). "Ayah files" = EveryAyah. "Timings" = mp3quran ayah timings.

| Reciter | Surah files | Ayah files | Timings | Notes |
| --- | --- | --- | --- | --- |
| محمد صديق المنشاوي | مرتل 114 · مجود 114 · **معلم 114** | مرتل، مجود | ✔ | Complete. |
| محمود خليل الحصري | مرتل 114 · مجود 114 | مرتل، مجود، **معلم** | ✔ | The muallim mushaf is per ayah on EveryAyah. |
| عبد الباسط عبد الصمد | مرتل 114 · مجود 114 | مرتل، مجود | ✔ | ⚠ No muallim mushaf found for him. |
| محمد محمود الطبلاوي | مرتل 114 · مجود 114 | ✔ | ✔ | Complete. |
| محمد رفعت | ⚠ **31 surahs only** | — | — | **Not included for now** (author's rule: no complete mushaf → not shown). Second search 2026-11-16: surahquran.com lists 32 surahs although the page is titled "المصحف كامل"; archive.org and alkabbah.com hold separate historical recordings only. No complete mushaf found. |
| كامل يوسف البهتيمي | ⚠ not listed | — | — | **Not included for now.** Second search 2026-11-16: archive.org and alkabbah.com hold studio, radio and concert recordings of separate surahs; one alkabbah entry is labelled "المصحف المرتل" but shows no surah list, so completeness could not be confirmed. |
| ماهر المعيقلي | مرتل 114 · مجود 114 · معلم 38 | ✔ | مجود | Muallim incomplete (38). |
| ياسر الدوسري | 114 | ✔ | ✔ | Complete. |
| عبد الرحمن السديس | 114 | ✔ | ✔ | Complete. |
| سعود الشريم | 114 | ✔ | ✔ | Complete. |
| نورين محمد صديق | 114 | — | — | ⚠ **Riwayah الدوري عن أبي عمرو, not Hafs.** The words differ from the Hafs text in places — rule §6.7. |
| فارس عباد | 114 | ✔ | ✔ | Complete. |
| سعد الغامدي | 114 | ✔ | ✔ | Complete. |
| علي بن عبد الرحمن الحذيفي | 114 (Hafs) | ✔ | ✔ | Confirmed by the author (2026-11-16): this is the intended "الحذيفي". |
| أيمن رشدي سويد (for F4 / F6) | **معلم 114** | ✔ | ☐ | Useful for the tajweed section. |

**Added 2026-12-01 (the author's request)** — all on mp3quran, Hafs: محمد جبريل (مرتل 114; EveryAyah, own recitation), بدر التركي (مرتل 114), محمود علي البنا (مرتل 114, مجود 114 with timings; EveryAyah, own recitation), محمود عبدالحكم (مرتل 114), عبدالله خياط (مرتل 114, timings), إدريس أبكر (مرتل 114, timings), أحمد بن علي العجمي (مرتل 114, timings; two EveryAyah folders the same recording, one another), بندر بليلة (مرتل 114, timings), محمد رفعت (**31 surahs** — no complete recording exists; added on the author's request with its surahs listed). Not found with a known source: أبو العينين شعيشع, كامل يوسف البهتيمي (letter 14 asks the Egyptian Radio). «محمد عامر» is not on mp3quran («أحمد عامر» is — ☐ the author says which). سعد الغامدي was already complete. **Then (the author's third message):** أحمد محمد عامر = mp3quran «أحمد عامر» (مرتل 114, timings) and مصطفى إسماعيل (مرتل 114, مجود 114 with timings) added; حمدي الزامل، عبد العظيم زاهر، عبد الفتاح الشعشاعي، أبو العينين شعيشع، كامل يوسف البهتيمي searched again — no complete recording with a known owner or permission (letter 14). **Then the 24 reciters the agent recommended, accepted by the author** (migration 1.11.3): مشاري العفاسي، أبو بكر الشاطري، ناصر القطامي، هاني الرفاعي، خالد الجليل، محمد أيوب، علي جابر، صلاح البدير، عبدالله عواد الجهني، عبدالمحسن القاسم، عبدالبارئ الثبيتي، محمد اللحيدان، عادل الكلباني، عبدالله بصفر، صلاح بو خاطر، محمد المحيسني، ياسر سلامة، منصور السالمي، إبراهيم الدوسري، أحمد نعينع، عبدالرحمن الشحات، عبدالرشيد صوفي، عمر القزابري (ورش, listening only), إسلام صبحي (109 surahs). **Then every other complete moshaf of mp3quran (the author, 2026-12-07: «ممكن تضيفهم كلهم»)**: 113 Hafs and 36 in other riwayat (listening only) — 176 reciters, 244 recitations; **then the moshafs with fewer surahs (the author, 2026-12-07: «ضيفها عادي»)**: all 81, each with its surahs listed (three of women reciters added on his yes) — 244 reciters, 325 recitations. **Rare recordings, concerts and old recitations** (al-Minshawi, Abdul Basit and the others) belong to the Egyptian Quran Radio (`misrquran.gov.eg`, all rights reserved) — letter 14 asks for them (`docs/data-sources/rare-recordings-2026-12-07.md`).

**Re-read 2026-11-22 for the `reciter` module** (mp3quran's own lists — `tajweed-backend/docs/data-sources/README.md`):
mp3quran's ayah timings exist **for some styles only** — al-Minshawi and al-Tablawi: murattal only; al-Muaiqli: mujawwad
only; Ayman Suwayd: none — so the "Timings ✔" above means "for at least one of his recitations". mp3quran also has
other riwayat of requested reciters (al-Husary: Warsh, Qalun, al-Duri; Ali al-Hudhaifi: Qalun, Shu'bah; Abdul Basit:
Warsh) and al-Minshawi's 1967 recording (110 surahs): **all included by the author's decision (2026-11-22)**, the
non-Hafs ones listening only, each with its riwayah said plainly.

The YouTube playlist the author sent is «المصحف المعلم للأطفال — الشيخ الحصري مع ترديد الأطفال». ⚠ YouTube content cannot
be extracted or downloaded (its terms forbid it); it can only be embedded with YouTube's own player, which may show
YouTube advertisements — that conflicts with the no-ads rule. Use the Husary / Minshawi muallim audio sources above.

### 7.4 Requested muezzins — ☐ nothing verified yet

المنشاوي، عبد الباسط، الحصري، محمد رفعت، علي أحمد ملا، حمد بن أحمد الدغريري. For each: find a clean recording, its origin
and the permission to use it; a full version and a short version (under 30 seconds for iPhone notifications, §8.6).

### 7.5 ⚠ Rights

Free of charge is not the same as free to redistribute. Recitation recordings, adhan recordings, tafsir editions,
translations and book editions often belong to a publisher, a broadcaster or an heir. The application links to or
streams from the published source and shows the credit; where the terms are unclear we ask in writing and keep the
answer in `docs/permissions/`. Apple's review can ask for proof of the right to use third-party content.
