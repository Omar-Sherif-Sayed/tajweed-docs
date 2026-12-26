# Going public, risks, recommendations

Hosting, stores, what can go wrong, and what was proposed.
Section numbers are those of the parent [`AGENTS.md`](../../AGENTS.md), where this text stood until 2026-12-24. A path in
`code` is relative to the repository.

---

## 15. Going public — hosting and stores

| Part | How | Cost (☐ confirm current prices) |
| --- | --- | --- |
| Domain | One domain: web application, `api.` for the backend, privacy policy page | about 10–15 USD / year |
| Web (Angular) | **SSR (the author, 2026-11-26)**: the Angular server (Node) in Docker beside the backend, behind the same reverse proxy with HTTPS; the language in the URL (`/ar/…`, `/en/…`) — `docs/plan/web-plan.md` §4 | the same server as the backend |
| Backend | Docker image on a small virtual server (or Oracle Cloud "Always Free"), PostgreSQL beside it, HTTPS by a reverse proxy (Caddy / Nginx), daily database backup, GitHub Actions for build and deploy | 0–6 USD / month |
| Audio | Streamed from the sources — no storage or traffic cost for us | free |
| Google Play | Developer account (one-time fee, identity verification). ⚠ A new **personal** account must run a closed test with **12 testers for 14 days** before publishing. Then: signed app bundle, data-safety form, content rating, privacy-policy link, declarations for exact alarms / playback service / location. | 25 USD once |
| Apple App Store | Apple Developer Program (yearly). ⚠ Needs a Mac with Xcode (or a cloud macOS build service) and an iPhone. TestFlight beta, App Review, privacy labels, background-audio declaration, proof of content rights if asked. | 99 USD / year |

A step-by-step guide for each row is written in `docs/deployment/` when its phase starts. ✔ The server's: [`docs/deployment/README.md`](../deployment/README.md) (2026-12-26).

---

## 16. Risks and honest limitations

1. **Rights to recordings, tafsirs, translations and book editions** (§7.5) — the main non-technical risk.
2. **No qualified reviewer** (author, 2026-11-16) — rule §6.10 limits what can be published; tajweed explanations,
   and hadith explanations wait for a reviewer or a permitted authoritative source.
   (The former risk here — the PrimeNG licence — is gone: Angular Material was chosen, §4.2.)
3. **iPhone**: needs a Mac; full adhan only with the app open (§8.6).
4. **Scope**: 47 features on three clients for one person, and a complete first release (author, 2026-11-20) — the
   first public version comes much later than a phase-1 release would; the phases keep the building in order.
   already a useful application.
5. **Incomplete recitations**: محمد رفعت and البهتيمي are left out until a complete mushaf is found (§7.3); ماهر المعيقلي
   muallim has 38 surahs only.
6. **Riwayah mismatch**: Sheikh Noreen recites الدوري عن أبي عمرو; shown with a clear label, without Hafs word highlighting,
   or postponed until a Duri text is added.
7. **Coloured words** (the name of Allah in red) were withdrawn by the author on 2026-11-17: no verified word list
   exists (§8.1).
8. **Radio streams change or disappear** — health checks and several sources per station reduce it; they cannot remove it.
9. **Review capacity**: correct religious content needs a qualified reviewer's time (§6.6).

---

## 17. Recommendations (not requested, proposed)

Listed for the author to accept or reject — none is built without approval.

- Sources and credits page, and a privacy policy page (both are required by licences and by the stores).
- "Report a mistake" on every content screen (supports the correct-data rule).
- Last read position and bookmarks, saved on the device (no account needed).
- Offline: download a recitation for listening without a network. (Became F28.)
- Go to surah / juz / page; Hijri date on the prayer screen. (Quran search became feature F16; the Hijri date F27.)
- Memorisation helpers: repeat an ayah or a range a number of times; sleep timer. (Became F30.)
- Dark theme, adjustable Quran font size, accessibility labels.
- Later: home-screen prayer widget, Android Auto / CarPlay, tablets. (Widgets, watch and car became F43 – F45, in the first release.)
- A fifth repository for shared documents and design tokens (§3).
- An open-source licence for the code (content keeps its own licences) — §18 Q2.
