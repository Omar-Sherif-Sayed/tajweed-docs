# The translations of the meanings from two sources — QuranEnc and the Quran Foundation (plan, 2026-12-18)

**The author (2026-12-18):** «الترجمات لو موجودة في مكانين زي (Quran Foundation) و (QuranEnc API) — أعرض الاثنين ومع كل واحده
هاتعرض المصدر بتاعها» · «تمام علي الأعمدة الجديدة — أكتبهالي في ال plan». Why: IslamHouse's answer of 2026-12-15
(`../permissions/answers/18-islamhouse-2026-12-15.md`) — QuranEnc's translations from its API directly, each credited
«المصدر: QuranEnc.com» with its name and version, refreshed at every release; offline copies allowed.

Status: **✔ approved by the author (2026-12-18)** — the columns, the sync, the endpoint, the unlisted keys and the reply
(letter 21); **the two sources as tabs side by side**, neither first (his words: «tabs جمب بعض علشان مايبقاش في الأول التاني كترتيب»);
✔ the footnotes folded behind a button (the author, 2026-12-18, after seeing the three looks). **✔ Built 2026-12-18**
(`tajweed-backend` 0539e86, `tajweed-frontend` 3c39f1e) and checked on a separate backend with the real QuranEnc API: all
20 translations kept, 124,720 rows, no failure, 35 minutes at one request a second (§8). The phones later.

## 1. What changes for the visitor

- **One tab per source** above the translation («QuranEnc.com» · «Quran Foundation») when a language has two — side by
  side, neither placed first (the author, 2026-12-18); the visitor's last tab is remembered on the device. A language
  with one source shows no tabs.
- Under the surah, the full credit of each:
  - QuranEnc: «المصدر: QuranEnc.com — {title} — الإصدار {version}», linked to its page `quranenc.com/{lang}/browse/{key}`
    (their words, 2026-12-15).
  - Quran Foundation: «المصدر: Quran Foundation (Quran.com) — {name}, {translator}», as today, with the QuranEnc page that
    reviewed it.
- A text is shown as received: nothing merged, trimmed or reworded (§6). An ayah a source left empty (Korean: surahs 14 – 35, §8)
  says «لا توجد ترجمة لهذه الآية في المصدر» — never filled from the other source.

## 2. Which translations (checked 2026-12-15 and 2026-12-18 by reading QuranEnc's API)

| Language | Quran Foundation (today) | QuranEnc (new) | In QuranEnc's list API (version) |
| --- | --- | --- | --- |
| en | Saheeh International (20) | `english_saheeh` | ✔ 1.1.2 |
| ru | Abu Adel (79) | `russian_aboadel` | ✘ not listed — version ☐ |
| es | Isa García (83) | `spanish_garcia` | ✔ 1.0.2 |
| de | Bubenheim and Elyas (27) | `german_bubenheim` | ✔ 1.1.5 |
| it | — (Piccardo left out, 2026-12-01) | `italian_rwwad` **new** | ✘ not listed — version ☐ |
| fr | Rashid Maash (779) | `french_rashid` | ✔ 1.0.3 |
| ur | Junagarhi (54) | `urdu_junagarhi` | ✔ 1.1.3 |
| hi | al-Umari (122) | `hindi_omari` | ✔ 1.1.5 |
| ko | — (Hamed Choi failed the check) | `korean_rwwad` **new** (surahs 14 – 35 empty, §8) | ✘ not listed — version ☐ |
| id | the Complex's edition (134) | `indonesian_complex` | ✔ 1.0.1 |
| ja | Saeed Sato (218) | `japanese_saeedsato` | ✔ 1.0.13 |
| zh | Makin (109) | `chinese_makin` | ✔ 1.0.2 |
| tr | Özek and others (124) | `turkish_shahin` | ✔ 1.0.0 |
| bn | Zakaria (213) | `bengali_zakaria` | ✘ not listed — version ☐ |
| fa | Rowwad (135) | `persian_ih` | ✔ 1.1.3 |
| ms | — | — (Basmeih: 48:10 fails the check) | — |
| sw | Rowwad (1001) | `swahili_rwwad` | ✔ 1.0.6 |
| ha | Gumi (115) | `hausa_gummi` | ✔ 1.2.2 |
| pt | Helmi Nasr (103) | `portuguese_nasr` | ✔ 1.4.1 |
| ps | Rowwad (919) | `pashto_rwwad` | ✔ 1.0.1 |
| uz | Rowwad (868) | `uzbek_rwwad` | ✔ 1.0.4 |

So **18 languages get two** (the same translator through two sources — the texts may differ where QuranEnc has a newer
version), **Italian and Korean get one** (QuranEnc), Malay none. ⚠ QuranEnc's list API omits four of the keys (they answer
by key but their version is not listed): until QuranEnc says where to read it, their version is shown as «—» and their
text is compared in full at every check (§4).

## 3. The database — migration `V1_8_0__translation_sources.sql` (the exact changes)

**`translation`** (one row per translation per source):

| Column | Change | Type | Meaning |
| --- | --- | --- | --- |
| `pk_id` | unchanged | integer | Our id, written in the reviewed list. The Quran Foundation's rows keep their present ids (their resource id); QuranEnc's rows take ids from **5001** up, in the list |
| `provider` | check widened | varchar(20) | `QURAN_FOUNDATION` or **`QURANENC`** (`ck_translation_provider`) |
| `source_key` | **new**, NOT NULL | varchar(60) | The source's own id: the Quran Foundation's resource id as text (`20`), QuranEnc's key (`english_saheeh`). Unique with `provider`: **`uk_translation_provider_source_key`** |
| `quranenc_key` | **new**, NULL | varchar(60) | The QuranEnc page of this translation — today only in the reviewed file; for a Quran Foundation row, the QuranEnc page that reviewed it |
| `source_version` | **new**, NULL | varchar(20) | QuranEnc's `version` (`1.1.2`); null when the source gives none (the Quran Foundation, the four unlisted keys) |
| `source_updated_at` | **new**, NULL | timestamptz | QuranEnc's `last_update`; null as above |
| `checked_at` | **new**, NULL | timestamptz | When the sync last compared this translation with its source |
| `name`, `translator`, `language`, `sort_order`, `created_at`, `updated_at` | unchanged | | `sort_order` stays unique: a language's two rows get two numbers (only to keep the rows in a fixed order; the web shows them as tabs side by side, never as a ranking) |

The migration fills `source_key` (= `pk_id` as text) and `quranenc_key` of the 18 existing rows before setting NOT NULL.

**`translation_text`** (one row per ayah per translation):

| Column | Change | Type | Meaning |
| --- | --- | --- | --- |
| `footnotes` | **new**, NULL | text | QuranEnc's `footnotes` as received (the notes behind the `[n]` marks of the text); null for the Quran Foundation, whose marks are inside the text |
| `source_record_id` | unchanged | integer | The Quran Foundation's record id, or QuranEnc's `id` (1 – 6,236) |
| everything else | unchanged | | the text exactly as received |

No other table changes. Nothing of QuranEnc's text enters a repository (their content stays in the database only, as
HadeethEnc's — the author's rule of 2026-11-22).

## 4. The sync (`QuranEncTranslationSync`, beside the Quran Foundation's)

1. Once a day: `GET /api/v1/translations/list` (one request) — each listed key's `version` and `last_update`.
2. A translation is fetched **whole** (`/api/v1/translation/sura/{key}/{1..114}`, 114 requests, one a second ≈ 2 min) when
   it is new, its version changed, or — for the four unlisted keys — once every 30 days, replacing its rows only when
   all 114 surahs arrived and **6,236 ayahs** are counted; otherwise the old rows stay and the failure is logged.
3. Before every release the sync is run by hand once (their condition: «تُحدَّث من الواجهة البرمجية عند كلّ إصدار»); the
   release checklist (`RT-03`) gets that line.
4. The Quran Foundation's sync stays as it is (Content Sync, every 7 days).
5. The reviewed list `content/reviewed/translations.csv` gets the columns `provider,source_key` and the new rows.

## 5. The endpoint

- **New:** `GET /v1/surahs/{n}/translations` (the request's language) → a list, one item per translation:
  `{ source: { id, provider, name, translator, language, version, updatedAt, quranEncUrl, providerUrl },
  ayahs: [ { ayahNumber, text, footnotes } ] }` — in a fixed order the web does not present as a ranking.
- The old `GET /v1/surahs/{n}/translation` stays until the web uses the new one, then removed (no client of it is
  released).

## 6. The web

The surah reader shows the translation of the chosen tab under each ayah, the tab's credit line under the surah, and
the footnotes folded behind a button «حواشي المترجم (n)» (§7.2). The 22 languages'
texts for the new labels.

## 7. Points for the author

1. ✔ **The order:** tabs side by side, neither first (the author, 2026-12-18).
2. ✔ **QuranEnc's footnotes: folded behind a button** «حواشي المترجم (n)» under the translation (the author, 2026-12-18). What they are: the
   translator's notes, numbered in the text as `[4]` — e.g. Saheeh International 1:2 «Lord[4]» with a note on what
   «rabb» means; some translations have none (Bubenheim: 0 of al-Baqarah's 286 ayahs), others many (Saheeh 79, Junagarhi
   226 — his are long explanations, close to a short tafsir). Stored in `footnotes` either way.
3. ✔ **The four unlisted keys** (Russian, Italian, Korean, Bengali): ask IslamHouse where their version is read (a line
   in the reply below).
4. ✔ **A short reply to IslamHouse** — letter 21 (`../permissions/letters/21-islamhouse-follow-up.md`): thanks; the Malay 48:10 wording and whether a
   revised Malay exists; Korean's empty surahs (14 – 35, found on the first full sync); the four keys missing from the list API.

## 8. The first full sync (2026-12-18, a separate backend and database — the author's untouched)

Every QuranEnc translation of §2 read from the real API, 114 surahs each: **124,720 rows, 0 failed**, 35 minutes.

| Key | Version | Empty ayahs | Ayahs with footnotes |
| --- | --- | --- | --- |
| english_saheeh | 1.1.2 | 0 | 1,613 |
| russian_aboadel | — (not listed) | 0 | 153 |
| spanish_garcia | 1.0.2 | 0 | 1,011 |
| german_bubenheim | 1.1.5 | 0 | 0 |
| italian_rwwad | — (not listed) | 0 | 87 |
| french_rashid | 1.0.3 | 0 | 1,330 |
| urdu_junagarhi | 1.1.3 | 0 | 4,813 |
| hindi_omari | 1.1.5 | 0 | 2,036 |
| korean_rwwad | — (not listed) | **1,955 — surahs 14 – 35, every ayah** | 0 |
| indonesian_complex | 1.0.1 | 0 | 1,357 |
| japanese_saeedsato | 1.0.13 | 0 | 3,484 |
| chinese_makin | 1.0.2 | 0 | 0 |
| turkish_shahin | 1.0.1 | 0 | 0 |
| bengali_zakaria | — (not listed) | 0 | 3,608 |
| persian_ih | 1.1.3 | 0 | 0 |
| swahili_rwwad | 1.0.6 | 0 | 55 |
| hausa_gummi | 1.2.3 | 0 | 1,076 |
| portuguese_nasr | 1.4.1 | 0 | 1,972 |
| pashto_rwwad | 1.0.1 | 0 | 29 |
| uzbek_rwwad | 1.0.5 | 0 | 0 |

⚠ **Korean (Rowwad) is not finished on QuranEnc**: surahs 14 (Ibrahim) to 35 (Fatir) come back empty, not only 20:5 as
read on 2026-12-15. As built, each of those ayahs says «no translation of this ayah in the source» — never filled from
another source. ☐ The author: keep it so, or show Korean only in the surahs it covers. Letter 21 asks IslamHouse.

Seen in the browser (English, Italian, Korean): the two tabs, the folded footnotes, QuranEnc's credit with the version
(none for an unlisted key), Italian and Korean with one source and no tabs. A translation is kept in the browser's cache
for a day (`Cache-Control: max-age=86400`), so the first sync runs before a release (`QURANENC_SYNC_ON_START=true`).

