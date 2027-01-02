# Engineering review and verification plan · 2 January 2027 (ChatGPT)

[Scope and revisions](product-review-2027-01-02.md) · [Previous review](review-2026-12-31.md) · [Page speed](page-speed-plan.md) · [Backlog](backlog.md)

These are findings for triage. The first three have enough evidence to reproduce. The fourth is an observation requiring a controlled run. Paths below are relative to the named repository. Line numbers refer to the review snapshot.

## 1. Protect locally stored progress before the public trial

**Impact.** A settings import can remove notes, bookmarks, study records or prayer progress without leaving a usable replacement. There is no remote account to recover them from.

**Evidence in tajweed-frontend.**

- [File parser](https://github.com/tajweedforall/tajweed-frontend/blob/79e40a4/src/app/shared/utils/study.ts#L136) checks the application, version and outer object. It accepts an empty data object and does not validate every section.
- [Settings load](https://github.com/tajweedforall/tajweed-frontend/blob/79e40a4/src/app/component/settings/settings.ts#L109-L125) passes the data to replacement before restoring appearance and reloading.
- [LocalStore](https://github.com/tajweedforall/tajweed-frontend/blob/79e40a4/src/app/shared/service/local-store.ts#L42-L100) removes the current keys first. A failure in a subsequent write is caught without reporting failure to the importer. The export path can also return partial data if a read fails.

**Reproduction.** Run the parser and storage methods against a fresh in-memory map for each case. Put one fictitious note in it. Never use a visitor’s storage. Feed a version 1 settings object identified as `tajweed` and vary its data. In the third case make the mock reject new writes while allowing removals.

| Incoming data | Observed in the isolated test | Required behaviour to agree |
| --- | --- | --- |
| Empty object | Accepted, existing keys disappeared | Reject an ambiguous empty file or require an explicit reset flow |
| Only a partial khatma object | Accepted, note lost, only khatma left | Validate the section. Explain omissions and preserve them on merge |
| New notes with a simulated storage failure | Accepted, no previous or new keys left | Leave the previous record readable and show a recoverable error |

This proves behaviour of the extracted methods. A full browser file-picker test is still due. Replacing missing sections may be intentional for a confirmed full restore. The silent failure path is the highest risk.

**Proposed work.** Validate the version and each known data structure before writing. Distinguish absent, empty and malformed sections. Show a preview with counts and whether existing values will be overwritten. Offer a separate backup, merge and explicit replacement. Define collisions for notes and bookmarks. Preserve local records if the visitor cancels. Treat saved location and activity as private when explaining the export.

Use a recoverable write strategy. One option is to validate a new version separately, verify it, then switch the active reference. Keep the previous version until that switch succeeds. Review storage requirements since two copies can exceed quota. If staging is impossible leave the active data alone. Coordinate preferences and content so a failed import cannot reload a half-restored view. Surface read, parse and write failures.

**Acceptance.** Test a valid round trip, legacy version, invalid or oversized input, missing sections, interrupted writes, full quota, denied storage and corrupted prior data. Compare original records after every refusal and failed restore. Test the real file picker in a disposable browser profile. A successful result is shown only after a verified restore. Include browser close and reopen.

## 2. Describe location use precisely and give a city alternative

**Observed.** In `src/app/shared/constants/privacy-policy.ts` (Arabic lines 56 and 68, English 162 and 174), the policy promises manual city selection and says location never reaches the server. The place form currently offers coordinates. Exact coordinates are used on the device. When finding nearby mosques, [the component](https://github.com/tajweedforall/tajweed-frontend/blob/79e40a4/src/app/component/mosques/mosques.ts#L62-L83) obtains nearby half-degree grid cells. [The service](https://github.com/tajweedforall/tajweed-frontend/blob/79e40a4/src/app/shared/service/integration/mosque/mosque.service.ts#L17-L19) requests them by cell identifier. The lookup can indicate an approximate area. This observation does not establish that exact coordinates are sent or that a server stores the area.

- **RT-04.** Align the public policy, app wording and actual requests. Distinguish prayer and Qibla calculations from mosque area requests. Review proxy and application logging, retention and outbound map links. Confirm the effective date, actual hosting processor and what public contact details the author intends to show. Never copy personal contact details into this report.
- **P2-D2.** Consider moving city selection forward. Evaluate [GeoNames downloads](https://www.geonames.org/export/) and the [data dictionary and CC BY 4.0 notice](https://download.geonames.org/export/dump/readme.txt). Trial `cities5000`, localised alternate names, country, administrative area, coordinates and IANA time zone. Check smaller towns and ambiguous city names. Keep manual coordinates as a fallback. Provide attribution and a dated update procedure if approved.
- Load only a requested country’s data where practical. Search locally without sending the typed city or precise coordinates. Explain the city centre approximation. Do not substitute a place database for the approved prayer calculation methods or official timetable checks in P2-D1.

**Acceptance.** With synthetic places test refusal, manual entry, remote cities across midnight, daylight saving changes, duplicate names, denied sensors and no mosque result. Observe actual requests separately for prayer, Qibla and mosques. Compare with the user-facing text in every supported policy language.

## 3. Reduce the work of global search

**Measured on local development SSR.** A fresh Arabic GET to `/ar/search` produced the following response sizes. Gzip was applied to the received HTML in memory. These are samples, not wire sizes or production latency.

| Query | Raw HTML bytes | Local gzip bytes |
| --- | ---: | ---: |
| الصبر | 509,300 | 74,745 |
| أحمد | 492,323 | 69,039 |

For the first query the embedded data included reciters 150,025 bytes, lives 120,738, subjects 41,830, books 42,134, hadith 24,656, dictionary 11,935, surahs 21,912 and the Quran search response 2,486. The first three lists alone total 312,593 bytes. These are UTF-8 sizes of compactly serialised data per query. Shared lists are useful elsewhere, but the search only needs matches.

[SearchPlaces](https://github.com/tajweedforall/tajweed-frontend/blob/79e40a4/src/app/component/search/search-places.ts#L120-L202) gets three complete lists and selects totals from first-page responses. A missing total falls back to zero before filtering. A failed secondary source can therefore disappear. Check this independently of the Quran result error component. Keep the single SSR-to-client handoff in `src/app/shared/service/query-client.ts`.

**Proposed experiment.** Compare the current response with a bounded search summary containing per-source availability, total, a few named matches, type, source and destination. Fetch full results on entry. Keep language, diacritics, shared searches and back navigation correct. Preserve authorised text boundaries. Show unavailable sources with retry, independently of genuine zero results. In RT-23 finding 15, leave an uncertain match uncoloured until its exact display positions are known.

**Acceptance.** Repeat both searches and an empty, marked and long query. Test one slow source and one missing source. Check counts against the original endpoints, result links, ordering and errors. Compare raw bytes, compressed bytes, requests, rendering time, memory and cache behaviour under identical cold and warm production conditions. Report both the gain and any extra server cost.

## 4. Repeat two transient failures in isolation

During concurrent local development, `/ar/quran/page/151` and `/ar/quran/2` briefly returned 503. Both subsequently returned 200 on localhost at ports 4201 and 24201. The cause was not established. No process was restarted for this review. Repeat with pinned frontend and backend revisions in a separate trial. Record readiness, request timing, status, retry behaviour and recovery when a source stalls. Keep a clear error instead of a blank printed frame or a false empty result. Include the outstanding manual network checks in P1-Q1.

## 5. Architecture and maintenance

**Keep.** Spring Boot and PostgreSQL in a modular monolith, domain boundaries, thin controllers, DTOs, migrations, source checksums, independent Quran search representation, import and integration checks, guarded source replacement and different caching policies for revised and stable data. See `db/migration/V1_0_1__ImportQuranText.java`, `QuranSearchIndex`, `PrivateBookImport`, `SunnahComSync` and `HttpCaching` in the backend.

**Improve incrementally.** Standardise per-source import records, version, review state, last good refresh, correction history and recovery from a partial upstream answer. Track slow queries with a growing library. Isolate heavy imports from read traffic where measurements justify it. Exercise restore from a real backup in a separate environment. Add contract tests for public response shapes before more clients depend on them.

**Keep on the web.** Standalone Angular components, signals, lazy routes, SSR with hydration, TanStack Query, shared controls and tokens, RTL support, sitemap, canonical and language links. Check deep links for chapters, reports, subjects, scholars and verses. Extend discovery for stable published pages where useful. Keep personal and query URLs out of generated lists. Verify share previews and credits.

**Refactoring candidates.** At review time `player.service.ts` had 631 lines, `mushaf.ts` 443, `ayah-actions.ts` 370, `hadith.ts` 362, `reader.ts` 359 and `main-paths.e2e.ts` 1,345. Extract a responsibility only where a separate test becomes clearer. Start with transitions between play, pause, retry and source change. Preserve the existing playback plan, stall and failover tests. Group end-to-end paths by user journey. Line count alone is no reason to rewrite a file.

## 6. Proposed release checks

- Serve only the chosen painting at a suitable size. Defer other directions. Verify that printed page fonts are requested for the relevant pages and that slow fonts preserve focus. Measure list rendering before introducing pagination or virtualisation.
- Test a modest Android device, constrained network, Safari, Firefox, touch, keyboard and real screen readers. Include English, Arabic, Urdu and long labels. Use the existing [page speed plan](page-speed-plan.md) and [manual acceptance record](../quality/p1-q1-web-2026-11-29.md).
- Suggested production targets at the 75th percentile, measured separately on mobile and desktop where data is available, are LCP at most 2.5 seconds, INP at most 200 ms and CLS at most 0.1. These are targets only. Prefer controlled testing and privacy-preserving measurements within the no-tracking rule.
- Verify resuming a saved reading place in one action, opening a known ayah from search within two actions and seeing the next prayer on home when a place is set.
- Check outstanding rights including `arabic_seraj` (RT-11), scholarly review (RT-12), uptime and backup alerts (RT-13), source refresh obligations (RT-14) and restoration and continuity (RT-10 and RT-15). Confirm each against current status before scheduling work.
