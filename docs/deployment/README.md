# Going online — the server, step by step (`RT-01`, written 2026-12-26)

**Status: the files are ready and tested by GitHub on every change ([`stack.yml`](../../.github/workflows/stack.yml)). Nothing is
online.** ☐ To settle first, by the author: a trial of the web now, or one complete first release (his decision of
2026-11-20, [`release-and-risks.md`](../plan/release-and-risks.md) §15).

**Who keeps it going without the author, and what it costs for years:** [the continuity plan](continuity-plan.md) (`RT-10`).

## 1. What runs on the server

One small server with Docker, and four containers ([`stack/compose.yaml`](stack/compose.yaml)). Only Caddy can be reached from outside.

| Container | What it does | Memory |
| --- | --- | --- |
| `caddy` | the one door: HTTPS certificates by itself, compression, security headers | little |
| `web` | the Angular server: it renders each page before sending it | up to 512 MB |
| `backend` | the API under `/v1/`; its health check and its documentation page are not public | up to 1.5 GB |
| `postgres` | the database, in a Docker volume | up to 1 GB |

**Recommended: 4 GB of memory, 2 processors, 40 GB of disk, Ubuntu 26.04.** Tried on 2026-12-31 with the real texts: 40 visitors at once, and the
nightly copy while others browse, took 1.3 GB at most in all the containers. ⚠ The limit is the processor, not the memory: about **3 new pages a second**
([what was measured](../sessions/2026-12-31-self-running-server.md)); a page opened in the last ten minutes is kept ready
since, and is hardly any work ([record](../sessions/2026-12-31-ready-pages.md)). The recitations are not stored: they play
from their sources. Prices and offers: [the findings of 2026-12-25](../data-sources/dictionary-lessons-hosting-2026-12-25.md), §3.

## 2. What only the author can do

1. ✔ The domain: `tajweedforall.org` and `tajweedforall.com`, at Cloudflare (2027-01-01). Left: rent the server (an account and a payment are his own).
2. Add five **A** records at the domain's seller, to the server's IPv4 address: `tajweedforall.org`, its `api.` and its `www.`, `tajweedforall.com` and its `www.` (at Cloudflare «DNS only», so that Caddy gets its certificates and sees the
   visitors' addresses).
   ⚠ **No AAAA record (IPv6)**: Docker would then hide the visitors' addresses, and the limit of requests would count them as one.
   The `.com` and every `www` only send the visitor to the same page of the `.org`: `OTHER_ADDRESSES` in `.env`.
3. Choose the database's password and write the keys on the server, in `.env` only — never in a repository or a chat.

### The order at OVH

**2027-01-02, evening:** ✔ the author's account at OVH is ready. ⏸ **No VPS of any size can be ordered anywhere at OVH:** the page says «No VPS is available at the moment», and its
[public stock list](https://ca.api.ovh.com/v1/vps/order/rule/datacenter?ovhSubsidiary=WE&planCode=vps-2027-model2) says `out-of-stock` for the eleven places. No reason or date was found. If it lasts for days: another company with the same size, compared first; the files run on any Ubuntu server.

| At the order | What to choose (OVH and VPS-2: his decisions, 2027-01-02; the rest: proposed to him) |
| --- | --- |
| Model | **VPS-2**: 4 processors, 8 GB, 75 GB |
| Commitment | none, one month: 10 USD; 12 months (8.50 a month, 102 paid at once) after the trial |
| Place | **Milan**. OVH's catalogue has one price for its eleven ordinary places. ⚠ Not a «Local Zone»: dearer, and without the protection from floods of requests. ⚠ The place cannot be changed afterwards ([FAQ](https://docs.ovhcloud.com/en/guides/bare-metal-cloud/virtual-private-servers/vps-faq)) |
| System | **Ubuntu 26.04**, the plain one |
| Extras | none: the weekly copy is included, and ours leaves every night |

**A larger one later** ([OVH's guide](https://docs.ovhcloud.com/en/guides/bare-metal-cloud/virtual-private-servers/upgrade-resources)): from the control panel, the data and the address stay, about ten minutes of stop, the difference paid for the days
left of the month. ⚠ There is no way back to a smaller one, VPS-1 included: that is a new server and a move.

**With 8 GB**, the two memory lines at the end of `.env.example` are opened: the whole database (1.5 GB) then fits in memory. ☐ Measured on the first day; the trial of 2026-12-31 was within 4 GB.

### The closed trial

`ACCESS=closed` in `.env`: the site asks for a name and a password, no search engine keeps it, and the API answers only the site's own pages. ⚠ The last one turns away a passer-by, not someone who pretends to be a page:
the API's address is not given to anybody. The password is typed on the server, hidden, and only its print goes in `.env`, between single quotes:

```bash
docker run --rm -it caddy:2 caddy hash-password
```

Without a print a closed site does not start. On the day of the release: `ACCESS=open`, then `docker compose up -d --wait`.

## 3. The images

GitHub → `tajweed-docs` → Actions → **stack** → «Run workflow», with `publish` ticked and `api_host` = `api.<the domain>`. It
builds both images, tests the whole stack, and only then publishes them to `ghcr.io/tajweedforall/…`, as `latest` and
with the day's tag. The web's image carries the backend's address inside its files: another domain needs another run.

The first time, GitHub keeps the two packages private. Either make them public (they hold only what the public repositories
hold, no key and no page font), or log the server in with a token that can only read packages.

## 4. The first day, on the server

```bash
# Docker, from Docker's own repository: https://docs.docker.com/engine/install/ubuntu/
sudo mkdir -p /srv/tajweed && sudo chown "$USER" /srv/tajweed && cd /srv/tajweed
# Copy here the files of docs/deployment/stack: compose.yaml, Caddyfile, .env.example and the five *.sh
cp .env.example .env && chmod 600 .env && nano .env
chmod +x *.sh
```

From the author's computer, three things that are never on GitHub because of their owners' terms, straight to the server. The first
line gathers the private books (only the files the backend names, each checked by its SHA-256: 64 books, 141 MB, on 2027-01-02):

```powershell
python -I tajweed-docs\docs\deployment\pack-books.py
scp -r "..\ai-agent-workspace\Tajweed\private-books" user@SERVER:/srv/tajweed/
scp -r "tajweed-frontend\public\qf-fonts" user@SERVER:/srv/tajweed/
scp "..\ai-agent-workspace\Tajweed\db-backups\tajweed-<newest>.dump" user@SERVER:/srv/tajweed/
```

⚠ The copy must be one made after 2027-01-01 05:00: the earlier ones hold the old names of the tables
([record](../sessions/2027-01-01-book-tables.md)). A new one is made on the day, when the author says.

Then the copy goes into the empty database and everything starts:

```bash
./restore.sh tajweed-<newest>.dump
docker compose ps        # four containers, all «healthy» or «running»
sudo ./setup-server.sh   # from now on the server looks after itself (§5)
sudo systemctl start tajweed-backup tajweed-offsite-check   # the first copy, inside and outside, now and not tonight
```

Without a copy the server starts too, but its tafsirs, hadiths, translations and dictionary would have to be fetched again
over days. **The firewall:** open 22, 80 and 443 only (443 also over UDP).

## 5. What the server does alone, and what a person does

**Alone**, after [`setup-server.sh`](stack/setup-server.sh) (hours of the server, UTC on most):

| When | What | Where to look |
| --- | --- | --- |
| Every night, 01:15 | A copy of the database, read back; seven are kept ([`backup.sh`](stack/backup.sh)). Then an **encrypted** copy of the database, the private books and the fonts leaves for the store outside ([`offsite.sh`](stack/offsite.sh)): 7 days, 4 weeks and 6 months are kept | `journalctl -u tajweed-backup` |
| Every Sunday, 02:15 | The newest copy outside is brought back and read whole | `journalctl -u tajweed-offsite-check` |
| Every Sunday, 03:00 | The small updates of PostgreSQL and Caddy, after a copy; if they do not start, the old ones are put back ([`update.sh`](stack/update.sh)) | `journalctl -u tajweed-update` |
| Every day | The security updates of Ubuntu and of Docker; a restart at 04:30 only when one needs it | `/var/log/unattended-upgrades/` |
| Always | The logs stay small: 50 MB for each container, 300 MB for the system | |

`systemctl --failed` names a job that failed. ⚠ Nobody is told of it yet: `RT-13`.

**The store outside** (the author opens it, an account of his own): a bucket at Cloudflare R2 or Backblaze B2, 10 GB free at each, and a key for that bucket only; the four
lines under «The encrypted copy» of [`.env.example`](stack/.env.example). ⚠ **`RESTIC_PASSWORD` opens the copies, and nothing else does**: it goes on the private sheet too. The keys of `.env` are not in the copy.

**When the server is lost:** a new one as in §4, with the same four lines in `.env`; then `./offsite.sh fetch`, and the command it prints.

**By a person:**

- **A new version:** publish the images (§3), then `./backup.sh && docker compose pull && docker compose up -d --wait`. ⚠ **When it brings a
  new or a corrected private book, copy the books first** (the first two lines of the box in §4): the backend reads what is new when it
  starts. `docker compose logs backend | grep -i "was not read"` must print nothing.
- **Going back:** write the day's tag instead of `latest` in `.env`, then `docker compose up -d --wait`. If the new version had
  changed the database, put that day's copy back first: `./restore.sh backups/<copy>.dump --replace` (⚠ what came after it is lost).
- **Looking:** `docker compose logs --tail 100 backend`.

## 6. What GitHub checks on every change of these files

The images build; the four containers start healthy; the 114 surahs come from the API; the page of al-Fatihah arrives in Arabic
with its ayahs, rendered by the server; the fonts' folder is served and the books' folder can be read; the health check and the ports of the database, the
backend and the web are closed to the outside; the security headers and CORS; the other addresses lead to the same page of the site; a closed trial opens with its password only; **each visitor has their own limit of requests,
also for the pages the server renders**; a copy is made, refused over a full database, put back, and put into an empty one; **an encrypted copy leaves, the store cannot read it, a failed one is not
kept, and the whole site comes back from it alone**; the jobs of §5 run on a real Ubuntu; a bad update goes back; the site returns after Docker restarts.

Not checked before the real day: the certificates (they need the domain), the syncs with the keys (and their memory), and a real store at R2 or B2.

## 7. ☐ Before the public release, not the trial

A student of knowledge reads the religious content (`AGENTS.md` §6.6) · the privacy page's address · who is told when the server stops (a free uptime service).
