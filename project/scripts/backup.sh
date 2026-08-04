#!/usr/bin/env bash
set -euo pipefail

backup_dir="${BACKUP_DIR:-./backups}"
mkdir -p "$backup_dir"
timestamp="$(date -u +%Y%m%dT%H%M%SZ)"
output="${backup_dir}/platform-${timestamp}.dump"

docker compose exec -T database \
  pg_dump \
    --username="${POSTGRES_USER:-platform}" \
    --dbname="${POSTGRES_DB:-platform}" \
    --format=custom \
    --no-owner \
  > "$output"

sha256sum "$output" > "${output}.sha256"
echo "$output"
