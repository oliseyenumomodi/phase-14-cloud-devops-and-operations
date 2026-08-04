#!/usr/bin/env bash
set -euo pipefail

backup="${1:-}"
if [[ -z "$backup" || ! -f "$backup" ]]; then
  echo "Usage: $0 path/to/backup.dump" >&2
  exit 2
fi

test_db="platform_restore_test"
docker compose exec -T database dropdb --if-exists --username="${POSTGRES_USER:-platform}" "$test_db"
docker compose exec -T database createdb --username="${POSTGRES_USER:-platform}" "$test_db"

cat "$backup" | docker compose exec -T database \
  pg_restore \
    --username="${POSTGRES_USER:-platform}" \
    --dbname="$test_db" \
    --no-owner

docker compose exec -T database \
  psql --username="${POSTGRES_USER:-platform}" --dbname="$test_db" \
  --command="SELECT current_database(), now();"

echo "Restore verification passed for $backup"
