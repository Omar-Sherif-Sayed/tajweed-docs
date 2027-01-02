# The product goes on without its author — the plan and its costs (`RT-10`, 2026-12-31)

**The author's wish:** the project does not end with his death. **Status: a plan; nothing was bought, opened or changed.** His
decisions are in §8. Prices and terms were read on the owners' own pages on 2026-12-31, unless a line says otherwise; read them again on
the day of paying. This is a technical plan, not legal advice: inheritance and wills are for a lawyer and a scholar in his country.

**No name, telephone, address or account of any person is ever written in this repository.** They go in a private sheet (§6).

## 1. The answer in short

1. **Nothing online lasts for ever untouched.** With the money paid ahead, a server can stay up for years alone, but its programs
   stop receiving security fixes about 2030 – 2031 (§2). What truly lasts is **two people who can enter, money already paid, and
   copies in several places**.
2. **The cost of the web is about 67 USD a year** on the smaller server (4 GB): 55 for the server, 12 for the domain; ten years, **about 663 USD** at
   today's prices. On the server of 8 GB: about 114 a year, 1,140 for ten. A server that costs nothing exists (Oracle), with risks (§4).
3. **The weakest point today is not the server: it is that every account is one person's.** A closed bank card or a lost e-mail
   would stop everything, whatever was paid.
4. **One part can cost nothing and need nobody:** a light copy of the Quran text on GitHub's free pages (§5, layer 6). It is to be studied first.

## 2. What stops, and when, if nobody touches anything

| What | When it stops | Source |
| --- | --- | --- |
| The server, when its payment fails | At OVH: an invoice not settled after 7 days suspends the service; an expired one is suspended, «then deleted after a few days» | [OVH, billing FAQ](https://docs.ovhcloud.com/en/guides/account-and-service-management/managing-billing-payments-and-services/faq-billing) |
| The domain | On its expiry date, if the payment fails; then 30 days in which it can still be restored, perhaps for a fee. **Up to 10 years** can be paid ahead | [Cloudflare, renewing](https://developers.cloudflare.com/registrar/account-options/renew-domains/) |
| The Google account (the e-mail behind every other account) | Google may delete it after **2 years** without use | [Google, inactive accounts](https://support.google.com/accounts/answer/12418290?hl=en) |
| GitHub | No rule found that deletes an account for being unused. Timed workflows of a public repository stop after 60 days without activity | [GitHub, workflows](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows) |
| Security fixes of the server's system | Ubuntu 24.04: May 2029. **Ubuntu 26.04: May 2031**; to 2036 with Ubuntu Pro, free for up to 5 personal machines | [Ubuntu's cycle](https://ubuntu.com/about/release-cycle), [Pro](https://ubuntu.com/pricing/pro) |
| Fixes of PostgreSQL 18 | 14 November 2030 | [PostgreSQL, versions](https://www.postgresql.org/support/versioning/) |
| The server's disk | Corrected 2026-12-31 (`RT-15`): the containers' logs had no limit, and Docker does not limit them by itself. Now 50 MB each | [Docker, logs](https://docs.docker.com/engine/logging/configure/) |
| The HTTPS certificate | Caddy renews it by itself, while the domain points to the server | [the guide](README.md) §1 |
| The iPhone application (later) | When the yearly membership ends, nobody new can download it; it goes on working for those who have it | [Apple, renewal](https://developer.apple.com/help/account/membership/renewal/) |
| The Android application (later) | It stays, but it is hidden from new users on newer Android versions when it is not updated for them | [Google Play, target level](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) |
| The Hijri calendar | The Umm al-Qura table inside Unicode's library ends with 1600 AH (2174) | [ICU's code](https://raw.githubusercontent.com/unicode-org/icu/main/icu4c/source/i18n/islamcal.cpp) |
| Prayer times | They are calculated and do not expire; a country that changes its rule needs a correction in the code | [prayer methods](../data-sources/prayer-methods.md) |
| The recitations | They play from other sites; one that closes is silent until another source is added | [sources](../data-sources/sources.md) |

## 3. The content: what a successor may keep

| Content | If nobody refreshes it | When another person takes over |
| --- | --- | --- |
| **The Quran text** (Tanzil, CC BY 3.0, verbatim) | Stays. It is in the public repository, with its checksum | Stays |
| **Quran Foundation:** 7 tafsirs, 18 translations, the glyphs and fonts of the mushaf's pages | The server refreshes it by itself every 6 days. If their service cannot be reached for more than 7 days, the last copy may still be used | ⚠ «Credentials and API access do not transfer»: the new owner accepts the terms **with their own account**. If the access is ended, their content **must be deleted promptly** ([terms](https://api-docs.quran.foundation/legal/developer-terms/), §3.1, §6, assignment) |
| **sunnah.com** | Refreshed every 25 days (they ask for once a month) with the author's key ([answer](../permissions/answers/19-sunnah-com-2026-12-07.md)) | They ask for a key of their own |
| **QuranEnc** (20 translations) and **HadeethEnc** | Allowed while the text is unchanged, credited and free; refreshed at every release ([answer](../permissions/answers/18-islamhouse-2026-12-15.md)) | The same terms: no key |
| **The private books** (42) and the dictionaries | Stay in the database | Their files travel in the private copy (§5, layer 4) |

The mushaf page already goes back to the Tanzil text when the glyphs are missing, so the end of that access would not empty the Quran. ☐ There is no
switch yet that removes the Quran Foundation's content everywhere in one step (`RT-17`).

## 4. The costs

### Cheaper, asked by the author on 2026-12-31 («حاسس OVH غالي جداً»)

| Choice | A year, with the domain | What it means |
| --- | --- | --- |
| **Oracle Cloud, Always Free** | 12 USD | 2 ARM processors, 12 GB, 200 GB ([page](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm)). «Unlimited period of time», but **not a promise for life**: see below |
| **OVH VPS-1** | **67 USD** | 2 processors, **4 GB**, 40 GB, weekly copy: 5.35 USD a month, 4.54 with 12 months ([page](https://www.ovhcloud.com/en/vps/)); it grows to VPS-2 when needed |
| **OVH VPS-2** (✔ chosen by the author, 2027-01-02) | **114 USD** | 4 processors, 8 GB, 75 GB |
| IONOS, 4 GB | 180 USD | 14 USD a month ([page](https://www.ionos.com/servers/vps)) |
| AWS Lightsail, 4 GB | 300 USD | 24 USD a month; 8 GB is 44 ([page](https://aws.amazon.com/lightsail/pricing/)). AWS is free for **6 months** only, with up to 200 USD of credit ([page](https://aws.amazon.com/free/free-tier-faqs/)) |

**Is 4 GB enough?** What was measured says yes: with nobody visiting the backend holds 650 MB, the web 64, Caddy 15; PostgreSQL's 1.4 GB is almost all
the system's cache of files, given back when it is asked for (its own memory, read on 2026-12-31: about 0.2 GB). So about 1 GB of 4 is really held.
✔ Proved the same day with the real texts: 1.3 GB at most, with 40 visitors at once, and with the nightly copy while others browse ([record](../sessions/2026-12-31-self-running-server.md)). The processor is
the limit, about 3 new pages a second; the web is one process, so more processors alone would not change that much. Since the same day a page is kept ready for ten minutes and given to everyone ([record](../sessions/2026-12-31-ready-pages.md)), so this holds only for a page nobody opened lately.

**Oracle's free server, in its own words:** «unlimited period of time», yet an account left idle for 30 days or more may be suspended or ended; no support; no prepaid
card ([FAQ](https://www.oracle.com/cloud/free/faq/)). A server that looks idle for 7 days (processor, network **and** memory all under 20%) may be taken back; and there may be no room to create one. In June 2026 the free
server was cut by half, from 4 processors and 24 GB, without an announcement ([InfoQ](https://www.infoq.com/news/2026/07/oracle-cloud-free-tier-limits/)). **So: good for the trial; not as
the only home of a product that must stay when nobody watches it.** The base images we build on exist for ARM; ☐ our own two are not built for it yet.

**Oracle when it is paid** (asked by the author, 2027-01-02; [Oracle's own price list](https://apexapps.oracle.com/pls/apex/cetools/api/v1/products/?currencyCode=USD), of 2026-12-10; a month of 730 hours, before tax):

| What | A month | A year |
| --- | --- | --- |
| A paid account that stays inside the free allowance (2 ARM processors, 12 GB, 200 GB) | 0 | 0 |
| A server like VPS-1, outside the allowance: E4, 1 OCPU (2 threads), 4 GB, its disk inside the free 200 GB | 22.6 | 272 |
| The same with 8 GB | 27.0 | 324 |
| OVH VPS-1, for comparison | 4.54 – 5.35 | 54.5 – 64.2 |

The bill follows the use and has no ceiling: a budget only sends a warning, looked at once a day ([page](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/budgetsoverview.htm)). ☐ Not found in Oracle's
pages: whether a paid account keeps an idle free server from being taken back. The price list gives twice the free ARM allowance of the documents (3,000 hours of processor, not 1,500): the smaller number is used here.

### The server: 8 GB of memory, the size of our guide

| Host | Plan | Price read 2026-12-31 | Can years be paid ahead? |
| --- | --- | --- | --- |
| **OVH** | VPS-2: 4 processors, 8 GB, 75 GB, weekly copy included | 10.00 USD a month, or **8.50 when 12 months are paid at once: 102 USD a year** ([page](https://www.ovhcloud.com/en/vps/), and OVH's public price list for the region «World»; tax may be added by country) | ✔ **A prepaid account**, used first for the renewals until it is empty ([page](https://docs.ovhcloud.com/en/guides/account-and-service-management/managing-billing-payments-and-services/manage-payment-methods)) |
| Contabo | Cloud VPS 4: 4 processors, 8 GB, 100 GB | 5.76 € a month before tax, **for the first 24 months only** ([page](https://contabo.com/en/vps/)); the price after them was not found | ◐ The account has a balance that can be filled ([page](https://help.contabo.com/en/support/solutions/articles/103000327414-how-do-i-top-up-my-account-balance-)); nothing found about years |
| netcup | VPS 1000: 4 processors, 8 GB, 128 GB | 14.50 € a month before tax, on 12 months ([page](https://www.netcup.com/en/server/vps)) | ☐ Not found |
| Hetzner | CX33: 8 GB, 80 GB | 8.99 € before tax, but **«not available»** ([page](https://www.hetzner.com/cloud/cost-optimized)) | ◐ Credit by card only ([page](https://docs.hetzner.com/general/billing-and-account-management/billing-at-hetzner/payment-overview/)) |

**Why OVH:** of the four, it is the only one whose own page says that money put in ahead pays the renewals, and it can be ordered. 75 GB is enough: the
database takes 1.4 GB, a nightly copy 0.5 GB and seven are kept. ☐ To ask OVH in writing before a large deposit: what becomes of the
account and its balance when its holder dies, and whether a renewal of 12 months is taken from the prepaid account with no card on file.

**What OVH promises on the price** (read 2027-01-02, for his question: does a month's price stay, and can years be paid?):

- **Month by month, the price is not fixed:** OVH may change it after an e-mail of 30 days, and he may leave without a penalty. The clause names services «without a Commitment Period»; under a commitment it may still rise for power,
  electronic components or other companies' products ([General Terms](https://www.ovhcloud.com/en/terms-and-conditions/contracts/), 11.2, version of 2025-01-17).
- **From a month to a year:** from the control panel, if the range allows it; it begins at the next renewal ([guide](https://docs.ovhcloud.com/en/guides/account-and-service-management/managing-billing-payments-and-services/manage-commitments)). ☐ Seen in his own panel after the order.
- **More than a year:** OVH's price list gives VPS-2 6 or 12 months at most. Further years: money in the prepaid account, which pays each renewal at the price of its day; taking it back needs their support.
- **Leaving:** up to 24 hours before the month ends. A year paid is not given back.

### Everything, in USD at today's prices, on the server of 8 GB (on 4 GB: 55 and 545 in the first line)

| | The first year | 10 years |
| --- | --- | --- |
| The server, 12 months at a time | 102 | 1,020 |
| The domain, `.org` at 11.84 a year or `.com` at 11.81 ([Porkbun's list](https://api.porkbun.com/api/json/v3/pricing/get); Cloudflare sells [at cost](https://www.cloudflare.com/domains/), its price is seen when buying) | 118 (10 years at once) | 118 |
| Copies outside the server: 10 GB free at [Cloudflare R2](https://developers.cloudflare.com/r2/pricing/) or [Backblaze](https://www.backblaze.com/cloud-storage/pricing) | 0 | 0 |
| The alarm when the site stops: [UptimeRobot](https://uptimerobot.com/pricing/), free plan | 0 | 0 |
| GitHub: public repositories, images, an organisation | 0 | 0 |
| **The web** | **about 220** | **about 1,140** |
| Prices rise: half as much again on the server | — | about 1,650 |
| Optional: a password manager with emergency access, [Bitwarden Premium](https://bitwarden.com/pricing/) | 20 | 198 |
| Later: Google Play, [once](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) | 25 | 25 |
| Later: Apple, [every year](https://developer.apple.com/help/account/membership/program-enrollment/) | 99 | 990 |

- **A domain is never bought once for life.** It is registered by the year, and never more than ten years ahead ([ICANN](https://www.icann.org/resources/pages/faqs-2014-01-21-en)). Each year one more can be
  added. **`.org` or `.com`:** almost one price. The registry of `.com` raised its price on 2026-11-01 from 10.26 to 10.97 and may again by up to 7% in some years
  ([page](https://www.openprovider.com/blog/com-price-increase-domain-resellers)); that of `.org` raised it on 2026-06-01 from 9.93 to 11.00, the first time in ten years ([page](https://domainnamewire.com/2026/03/12/org-prices-to-increase-on-june-1/)). Endings that begin at 2 USD (`.online`, `.site`) renew at about 29.
- **Why a margin for rising prices:** one site that follows Hetzner's prices [shows](https://trackvps.com/hetzner-price-increase) the plan of 8 GB going from 6.49 to 8.49 € in
  June 2026 alone.
- **The iPhone would cost almost as much as the server,** and of the two applications it is the one that leaves its store when a year is not paid. Apple
  waives the fee [only for a registered non-profit, a school or a government](https://developer.apple.com/help/account/membership/fee-waivers/).

## 5. The plan: seven layers, so that no single loss ends the product

| Layer | What is done | Who | Cost |
| --- | --- | --- | --- |
| **1 · People** | **Two people** the author trusts: one close to him, who knows of the death and holds the papers; one technical, who can run a server. Each accepts, and each has their own accounts | the author | 0 |
| **2 · Ownership** | No shared password: each person enters with their own account. **GitHub:** the five repositories move to a free organisation with two owners ([GitHub advises two](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/maintaining-ownership-continuity-for-your-organization)); beside it a [successor](https://docs.github.com/en/repositories/creating-and-managing-repositories/access-to-repositories#about-successors) for his own account, who may act after a death certificate and 7 days, or an obituary and 21 days, on public repositories only. **Domain:** a second [Super Administrator](https://developers.cloudflare.com/fundamentals/manage-members/manage/). **Server:** a second [user with the role Admin](https://docs.ovhcloud.com/en/guides/account-and-service-management/account-information/ovhcloud-users-management). **Google:** [Inactive Account Manager](https://support.google.com/accounts/answer/3036546?hl=en), up to 10 people | the author opens; Claude writes each step | 0 |
| **3 · Money** | The domain for 10 years at once, and one more year each year. The server for the first year by card; when one renewal has been seen to come out of the prepaid account, the years he chooses are put in it | the author | §4 |
| **4 · Copies** | Three places: the server (every night, seven kept) · a private store outside it, **encrypted before it leaves**, by itself every night · a disk at home with the second person, twice a year. They hold the database, the private books and the page fonts. The code and the documents: GitHub, and [Software Heritage](https://www.softwareheritage.org/faq/), which keeps public code for the long term. ⚠ The database is **never** put in a public archive: the owners' terms | Claude builds it | 0 |
| **5 · A server that looks after itself** | Ubuntu 26.04 with its [automatic security updates](https://ubuntu.com/server/docs/how-to/software/automatic-updates/) and a restart when they need one; limits on the logs; small updates of PostgreSQL and Caddy by themselves; the alarm goes to both people | Claude builds and tests it | 0 |
| **6 · The light copy** | The Quran text as ready pages on [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) (free; up to 1 GB, about 100 GB of traffic a month): no server, no database, no payment. If all else stops, this stays as long as GitHub does. Only texts that may be copied without being refreshed enter: Tanzil's first, every other source checked one by one; **never** the Quran Foundation's, whose terms refuse «a website generated once and never refreshed». Measured 2026-12-31: the whole Uthmani text is 1.4 MB, 0.3 MB compressed, so 100 GB is about 330,000 full readings a month | Claude studies it, then asks | 0 |
| **7 · The guide for whoever continues** | One page in Arabic and English: what the product is, its rules of religious content, where everything is, the first day, every month, every year. Then **a rehearsal**: the second person puts the server up from the copies with the guide alone. What was not rehearsed is not counted as done | Claude writes; the second person tries | 0 |

## 6. The private sheet

One sheet, on paper in a closed envelope and in the password manager, never in a repository, an e-mail or a chat: which accounts exist and at which
sites, who the two people are, where the recovery codes of the two-step login are, where the disk is, what is paid and until when, and the
author's own words on what he wants for the project. Passwords stay in the manager: Bitwarden can give a named person access
[after a waiting time](https://bitwarden.com/help/emergency-access/) the owner chooses. Claude makes the empty form; **the author alone fills it**.

## 7. Every year, on one fixed day (about an hour)

One more year on the domain · the prepaid balance looked at · a copy put back on a trial server · the two people asked whether they still
accept · the recovery codes tried · the dates of §2 read again · the sheet renewed.

## 8. The author's decisions

| # | Question | Claude's recommendation |
| --- | --- | --- |
| 1 | The two people | The most important of all, and his alone. The plan starts without them, but it is not a continuity plan until they accept |
| 2 | GitHub: an organisation with two owners, or only a successor | ✔ **Settled 2027-01-01: the organisation `tajweedforall`**, and the six repositories are in it; the second owner is still to come. **The organisation, before the first images are published**: the images carry the owner's name in their address, so a later move means changing them. The old links are [redirected](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository). The application's id does not change |
| 3 | The server | ✔ **Settled 2027-01-02 («موافق علي OVH»): OVH**, for the trial and the release. **VPS-2** («عايز VPS-2»: 4 processors, 8 GB, 75 GB); proposed: month by month for the trial (10 USD), then 12 months at once, 102 USD ([the order](README.md#the-order-at-ovh)) |
| 4 | How many years are put in afterwards | 5 years (510 USD on VPS-2, at the price of 2027-01-02), then one more every year, so that five always remain |
| 5 | The domain's name and ending | ✔ **Settled 2027-01-01: `tajweedforall.org` and `.com`**, one year at Cloudflare, renewed alone each year (until 2028-01-01). After the release: the `.org` up to ten years |
| 6 | The light copy | Yes, studied first |
| 7 | The iPhone's 99 USD a year for ever | Decided when its phase comes; not needed for the web |

## 9. The order of work

| Task | What | Waits for |
| --- | --- | --- |
| `RT-15` | The server looks after itself: limits on the logs, automatic updates, the encrypted copy outside the server | ✔ 2026-12-31, the files ([guide](README.md), §5); the store and its key: the author, with the server |
| `RT-16` | The GitHub organisation, and the names in the files and the workflow | decision 2 |
| `RT-01`, `RT-02` | The domain and the server | decisions 3 and 5 |
| `RT-17` | One switch that removes the Quran Foundation's content everywhere if the access ends | his yes: it touches the backend (session «features») |
| `RT-18` | The light copy: a study of its size, its texts and their rights | decision 6 |
| `RT-19` | The guide for whoever continues, the empty private sheet, the rehearsal | the server being up; decision 1 |

## 10. What was not verified

What OVH does with an account after a death, and whether 12-month renewals leave the prepaid account with no card (☐ to ask) · tax in the author's
country · Cloudflare's own price for the domain · whether a second administrator is free on Cloudflare's free plan · Contabo's price after 24 months ·
whether Software Heritage already holds our repositories (not looked up, because it would send the project's name to an outside service).
