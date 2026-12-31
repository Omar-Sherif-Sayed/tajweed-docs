# The server looks after itself, 2026-12-31 (Claude)

Session «review and production», `RT-15`. The author: «تمام أبدأ بالنقطة 2 وعرفني لما تخلصها عملت أيه بالظبط». Files of the server and documents only: no line of
the backend or the web, no table and no text changed. Nothing was bought, opened or put online.

## What was done

| Before | Now | File |
| --- | --- | --- |
| The containers' logs grew for ever | 50 MB at most for each, 300 MB for the system's own | [`compose.yaml`](../deployment/stack/compose.yaml), [`setup-server.sh`](../deployment/stack/setup-server.sh) |
| Updates waited for a person | Ubuntu and Docker: their updates alone, a restart at 04:30 when one needs it. PostgreSQL and Caddy: every Sunday, after a copy; the old version is put back when the new one does not start | [`setup-server.sh`](../deployment/stack/setup-server.sh), [`update.sh`](../deployment/stack/update.sh) |
| The nightly copy stayed on the server and was lost with it | It also leaves **encrypted** for a store outside, with the private books and the fonts, and is read back whole every Sunday | [`offsite.sh`](../deployment/stack/offsite.sh) |
| The night's work was a line to add by hand | One command on the first day sets everything | [`setup-server.sh`](../deployment/stack/setup-server.sh) |
| Limits of memory for 8 GB | Limits that fit 4 GB; Java ends and starts again when its memory is full | [`compose.yaml`](../deployment/stack/compose.yaml) |

PostgreSQL's image is now named with its system (`18-trixie`): another system could sort texts in another order than the indexes were built with.

## The trial with the real texts, on this computer

A server apart (its own name, port and database, from the copy of 2026-12-30), held to 2 processors and 3.2 GB, and taken away afterwards.

| Question | Answer |
| --- | --- |
| Memory of all the containers | 1.3 GB at most, during the nightly copy with visitors; 0.8 GB with 40 visitors at once. No container ran out |
| The encrypted copy | 592 MB the first time, about 0.2 MB more the second night with nothing changed: far below 10 GB |
| The way back | 76 tables of 76 the same, row by row (62 after one copy; the 14 that the backend writes again at every start, after a copy taken with it stopped) |
| Visitors at once | No page failed, but **about 3 new pages a second**: with 10 at once half the pages took over 2.4 seconds, with 40 over 20 seconds |

**The pages are the slow part** (`RT-20`): the server renders each page again for every visitor, 0.1 to 1.3 seconds of one processor, and the web is one process. It concerns the first page of a
visit; the next ones are drawn by the browser. This computer was also busy with other work, and a small server's processor may be slower: measure again there.

## What GitHub checks now

Listed in [the guide](../deployment/README.md), §6. It found four faults of these files, corrected the same day: the folders brought back could not be read by the site; a new Caddy that falls at every
start was called good, because nothing asked it whether it was well; and the old version could not be put back, because Docker had already thrown it away; and
the setup fell when Ubuntu was updating itself at the same moment.
The weekly update was then tried here in four cases: a bad version, a good one, a copy that fails, and nothing new.

## Not checked, or left

- A real store at R2 or B2: tried against a store of our own only. The author opens it and its key, with the server.
- The syncs with the keys and the making of the waves, within the new limit of memory (they were off).
- Nobody is told when a nightly copy or an update fails: `RT-13`.
- The private folder made by `pack-books.py` is older than the newest books: it is made again on the day of the server, as the guide says.
