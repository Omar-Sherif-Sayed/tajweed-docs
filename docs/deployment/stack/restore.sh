#!/usr/bin/env bash
# Puts a copy (backup.sh, or tools/backup-db.ps1 of tajweed-backend) into the server's database.
#   ./restore.sh backups/tajweed-....dump             into an empty database: the first day
#   ./restore.sh backups/tajweed-....dump --replace   ⚠ over the database that is there: what it holds is lost
set -euo pipefail
cd "$(dirname "$0")"
file="${1:?which copy? ./restore.sh <file.dump> [--replace]}"
[ -s "$file" ] || { echo "No such file, or an empty one: $file" >&2; exit 1; }
sql() { docker compose exec -T postgres psql -v ON_ERROR_STOP=1 -U tajweed -d "$1" -Atc "$2"; }
docker compose up -d --wait postgres
docker compose exec -T postgres pg_restore --file=/dev/null < "$file"
if [ "$(sql tajweed "select count(*) from information_schema.tables where table_schema = 'public'")" != 0 ] && [ "${2:-}" != --replace ]; then
  echo "The database is not empty. Add --replace to put the copy in its place." >&2
  exit 1
fi
docker compose stop caddy web backend
sql postgres 'drop database tajweed with (force)'
sql postgres 'create database tajweed owner tajweed'
docker compose exec -T postgres pg_restore -U tajweed -d tajweed --no-owner --exit-on-error < "$file"
docker compose up -d --wait
echo "Restored: $(sql tajweed 'select count(*) from flyway_schema_history') migrations are recorded."
