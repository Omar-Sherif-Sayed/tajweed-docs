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
| `web` | the Angular server: it renders each page before sending it | up to 1 GB |
| `backend` | the API under `/v1/`; its health check and its documentation page are not public | up to 2 GB |
| `postgres` | the database, in a Docker volume | the rest |

**Recommended: 8 GB of memory, 2 processors, 80 GB of disk, Ubuntu 24.04 or newer.** The recitations are not stored: they play
from their sources. Prices and offers: [the findings of 2026-12-25](../data-sources/dictionary-lessons-hosting-2026-12-25.md), §3.

## 2. What only the author can do

1. Buy the domain, and rent the server (an account and a payment are his own).
2. Add two **A** records at the domain's seller, to the server's IPv4 address: the domain itself, and `api.`.
   ⚠ **No AAAA record (IPv6)**: Docker would then hide the visitors' addresses, and the limit of requests would count them as one.
3. Choose the database's password and write the keys on the server, in `.env` only — never in a repository or a chat.

## 3. The images

GitHub → `tajweed-docs` → Actions → **stack** → «Run workflow», with `publish` ticked and `api_host` = `api.<the domain>`. It
builds both images, tests the whole stack, and only then publishes them to `ghcr.io/omar-sherif-sayed/…`, as `latest` and
with the day's tag. The web's image carries the backend's address inside its files: another domain needs another run.

The first time, GitHub keeps the two packages private. Either make them public (they hold only what the public repositories
hold, no key and no page font), or log the server in with a token that can only read packages.

## 4. The first day, on the server

```bash
# Docker, from Docker's own repository: https://docs.docker.com/engine/install/ubuntu/
sudo mkdir -p /srv/tajweed && sudo chown "$USER" /srv/tajweed && cd /srv/tajweed
# Copy here the files of docs/deployment/stack: compose.yaml, Caddyfile, .env.example, backup.sh, restore.sh
cp .env.example .env && chmod 600 .env && nano .env
chmod +x backup.sh restore.sh
```

From the author's computer, three things that are never on GitHub because of their owners' terms, straight to the server. The first
line gathers the private books (only the files the backend names, each checked by its SHA-256: 42 books, 39 MB, on 2026-12-31):

```powershell
python -I tajweed-docs\docs\deployment\pack-books.py
scp -r "..\ai-agent-workspace\Tajweed\private-books" user@SERVER:/srv/tajweed/
scp -r "tajweed-frontend\public\qf-fonts" user@SERVER:/srv/tajweed/
scp "..\ai-agent-workspace\Tajweed\db-backups\tajweed-<newest>.dump" user@SERVER:/srv/tajweed/
```

Then the copy goes into the empty database and everything starts:

```bash
./restore.sh tajweed-<newest>.dump
docker compose ps        # four containers, all «healthy» or «running»
```

Without a copy the server starts too, but its tafsirs, hadiths, translations and dictionary would have to be fetched again
over days. **The firewall:** open 22, 80 and 443 only (443 also over UDP).

## 5. Every night, and every new version

- **A copy every night:** the line for `crontab` is at the top of [`backup.sh`](stack/backup.sh). It reads each copy back and keeps seven. ⚠ A
  copy on the same server is lost with the server: take one to the author's computer every week (`scp`), never to a public place.
- **A new version:** publish the images (§3), then `./backup.sh && docker compose pull && docker compose up -d --wait`. ⚠ **When it brings a
  new or a corrected private book, copy the books first** (the first two lines of the box in §4): the backend reads what is new when it
  starts. `docker compose logs backend | grep -i "was not read"` must print nothing.
- **Going back:** write the day's tag instead of `latest` in `.env`, then `docker compose up -d --wait`. If the new version had
  changed the database, put that day's copy back first: `./restore.sh backups/<copy>.dump --replace` (⚠ what came after it is lost).
- **Looking:** `docker compose logs --tail 100 backend`.

## 6. What GitHub checks on every change of these files

The images build; the four containers start healthy; the 114 surahs come from the API; the page of al-Fatihah arrives in Arabic
with its ayahs, rendered by the server; the fonts' folder is served and the books' folder can be read; the health check and the ports of the database, the
backend and the web are closed to the outside; the security headers and CORS; **each visitor has their own limit of requests,
also for the pages the server renders**; a copy is made, refused over a full database, put back, and put into an empty one.

Not checked before the real day: the certificates (they need the domain), the load of many visitors, and the syncs with the keys.

## 7. ☐ Before the public release, not the trial

A student of knowledge reads the religious content (`AGENTS.md` §6.6) · the rights still open: the dictionary's tashkeel (R13), the
Quranic roots (R14) · the privacy page's address · who is told when the server stops (a free uptime service).
