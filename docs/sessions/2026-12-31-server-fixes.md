# The server's files made ready again, 2026-12-31 (Claude)

Session «review and production», step 2 of its plan: what was found on 2026-12-30 before going online (RT-08, RT-09, RT-03). The author's
yes the same day. Nothing is online, and no table changed.

## What was done

- **RT-08 · the private books.** [`compose.yaml`](../deployment/stack/compose.yaml) gives the backend the folder `private-books` beside it, read only. [`pack-books.py`](../deployment/pack-books.py)
  gathers the files the backend's code names, each checked by its SHA-256: 42 books, 39 MB, out of a private folder of 1.3 GB. The [guide](../deployment/README.md)
  says when to copy them: on the first day, and before an update that brings a new or a corrected book.
- **RT-09 · the web's packages.** `domutils` 4.0.2 → 4.1.2 and `css-what` 8.0.0 → 8.1.0, in the lock file only (`tajweed-frontend` 503c65e). They
  are in the server that renders the pages, not in the tools alone. `npm audit --omit=dev`: 0. Lint clean, 178 unit tests passed.
- **RT-03 · the whole server tried here**, with the real texts: backend `b6f6ca6`, the web with the fix above, a database and a port of their own, taken away afterwards.

## What the trial showed

| Question | Answer |
| --- | --- |
| The copy of 2026-12-30 put into an empty server | in 5 minutes, one newer migration added by itself |
| The books that came after that copy | 19 read at the start; 42 of 42 in the database with the right SHA-256 |
| Against the author's database, table by table | the same number of rows in 75 of 76; the last is `shedlock`, the locks of the syncs, which were off |
| The pages, rendered by the server | 11 pages in three languages, a page font, the 114 surahs, CORS, the closed health check: right |
| The nightly copy (`backup.sh`) | 526 MB in 2 minutes, read back whole |
| Memory with nobody visiting | backend 650 MB, PostgreSQL 1.4 GB, web 64 MB, Caddy 15 MB |

⚠ The backend's image was built here without `ffmpeg` (the seek bar's waves), because the network of this computer broke while fetching it. GitHub
builds the complete image, and asks its own questions, on the push of these files: [`stack.yml`](../../.github/workflows/stack.yml).

## Left

The certificates, the load of many visitors and the syncs with the keys wait for the domain and the server (RT-01, RT-02).
