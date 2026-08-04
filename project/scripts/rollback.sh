#!/usr/bin/env bash
set -euo pipefail

: "${DEPLOY_DIR:=/opt/phase14-platform}"
cd "$DEPLOY_DIR"

previous="$(cat .previous-image 2>/dev/null || true)"
if [[ -z "$previous" ]]; then
  echo "No previous image was recorded." >&2
  exit 2
fi

export APP_IMAGE="$previous"
printf '%s\n' "$previous" > .current-image
docker compose up --detach --no-deps api
./scripts/smoke_test.sh "${PUBLIC_BASE_URL:-https://example.invalid}"
echo "Rollback completed: $previous"
