#!/usr/bin/env bash
# The small updates of the two programs that are not ours, PostgreSQL and Caddy: their security fixes. Every week, by
# setup-server.sh. A copy of the database comes first; if the new versions do not start, the old ones are put back.
# Our own two images are never touched here: a new version of the site is put up by a person (README.md, §5).
set -euo pipefail
cd "$(dirname "$0")"
services=(postgres caddy)
declare -A image old
for service in "${services[@]}"; do
  container=$(docker compose ps -q "$service")
  [ -n "$container" ] || { echo "$service is not running: nothing is updated." >&2; exit 1; }
  image[$service]=$(docker inspect -f '{{.Config.Image}}' "$container")
  old[$service]=$(docker inspect -f '{{.Image}}' "$container")
  # A second name keeps the old version: Docker may throw away one that has lost its only name.
  docker tag "${old[$service]}" "tajweed-old-$service:keep"
done
docker compose pull --quiet "${services[@]}"
new=()
for service in "${services[@]}"; do
  [ "$(docker image inspect -f '{{.Id}}' "${image[$service]}")" = "${old[$service]}" ] || new+=("$service")
done
if [ ${#new[@]} = 0 ]; then echo "$(date -Is) update: nothing new"; exit 0; fi
echo "$(date -Is) update: new versions of ${new[*]}"
back() {
  echo 'update: the old versions are put back.' >&2
  for service in "${new[@]}"; do docker tag "tajweed-old-$service:keep" "${image[$service]}"; done
}
./backup.sh || { back; exit 1; }
if ! docker compose up -d --wait --wait-timeout 300; then
  back
  docker compose up -d --wait --wait-timeout 300
  exit 1
fi
docker image prune --force > /dev/null
echo "$(date -Is) update: done"
