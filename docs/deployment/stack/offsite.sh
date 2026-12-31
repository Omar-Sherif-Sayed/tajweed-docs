#!/usr/bin/env bash
# The copy outside the server: encrypted here, before it leaves, with RESTIC_PASSWORD of `.env` (the program is restic).
#   ./offsite.sh           sends the database, the private books and the fonts (backup.sh calls it every night)
#   ./offsite.sh check     reads the newest copy back from the store, whole (every week)
#   ./offsite.sh list      the copies that are there
#   ./offsite.sh fetch     brings the newest copy back into ./backups/offsite, for restore.sh; on a new server too
# Kept: one a day for 7 days, one a week for 4 weeks, one a month for 6 months. Only what changed takes new room.
set -euo pipefail
cd "$(dirname "$0")"
[ -f .env ] || { echo 'No .env beside this script.' >&2; exit 1; }
if ! grep -qE '^RESTIC_REPOSITORY=.' .env; then
  echo 'offsite: no store is set in .env (RESTIC_REPOSITORY): NO copy is kept outside this server.' >&2
  [ $# = 0 ] && exit 0 || exit 1
fi
# Docker would make a missing folder itself, as root. The site's own user must be able to read these two.
(umask 022; mkdir -p private-books qf-fonts)
umask 077
restic() { docker compose run --rm -T offsite "$@"; }
database=(--host tajweed --path /tajweed.dump)
sound() { docker compose exec -T postgres pg_restore --file=/dev/null; }

case "${1:-send}" in
  send)
    # Exit code 10 means: the store answers, and holds no copies yet. Any other failure is a failure.
    code=0; restic cat config > /dev/null || code=$?
    if [ "$code" = 10 ]; then restic init; elif [ "$code" != 0 ]; then exit "$code"; fi
    # Not compressed by pg_dump: restic compresses it, and finds again what it already sent last night.
    if ! docker compose exec -T postgres pg_dump -U tajweed -d tajweed --format=custom --compress=0 --no-owner \
      | restic backup --quiet --host tajweed --stdin --stdin-filename tajweed.dump --tag unchecked; then
      echo 'offsite: the copy of the database failed.' >&2
      restic forget "${database[@]}" --tag unchecked --unsafe-allow-remove-all || true
      exit 1
    fi
    restic tag "${database[@]}" --tag unchecked --set whole
    restic backup --quiet --host tajweed /data
    restic unlock --quiet
    restic forget --quiet --host tajweed --keep-daily 7 --keep-weekly 4 --keep-monthly 6 --prune
    echo "$(date -Is) offsite: sent"
    ;;
  check)
    restic check
    restic dump "${database[@]}" --tag whole latest /tajweed.dump < /dev/null | sound
    echo "$(date -Is) offsite: the newest copy was read back whole"
    ;;
  list) restic snapshots ;;
  fetch)
    mkdir -p backups/offsite
    restic dump "${database[@]}" --tag whole latest /tajweed.dump < /dev/null > backups/offsite/tajweed.dump
    restic dump --host tajweed --path /data --archive tar latest /data < /dev/null | (umask 022; tar -x -C backups/offsite)
    echo 'Brought back into backups/offsite: tajweed.dump, and data/ with the private books and the fonts.'
    echo 'Next: cp -r backups/offsite/data/. . && ./restore.sh backups/offsite/tajweed.dump'
    ;;
  *) sed -n '2,8p' "$0"; exit 2 ;;
esac
