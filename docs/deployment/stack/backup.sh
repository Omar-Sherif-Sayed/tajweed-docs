#!/usr/bin/env bash
# Copies the server's database into one compressed file in ./backups, reads the whole copy back to check it, and keeps the
# newest KEEP copies (7). Then offsite.sh sends an encrypted copy outside the server, when `.env` names a store.
# setup-server.sh makes it run every night; `journalctl -u tajweed-backup` shows what it said.
# The copy holds texts that may live in the database only: it never goes into a repository or a public place.
set -euo pipefail
cd "$(dirname "$0")"
umask 077
mkdir -p backups
file="backups/tajweed-$(date +%Y-%m-%d-%H%M%S).dump"
trap 'rm -f "$file.part"' EXIT
docker compose exec -T postgres pg_dump -U tajweed -d tajweed --format=custom --no-owner > "$file.part"
docker compose exec -T postgres pg_restore --file=/dev/null < "$file.part"
mv "$file.part" "$file"
ls -1 backups/tajweed-*.dump | sort -r | tail -n +"$((${KEEP:-7} + 1))" | xargs -r rm --
echo "$(date -Is) $file $(du -h "$file" | cut -f1)"
./offsite.sh
