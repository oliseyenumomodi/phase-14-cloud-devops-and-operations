#!/usr/bin/env bash
set -euo pipefail

image_digest="${1:-}"
if [[ ! "$image_digest" =~ ^sha256:[0-9a-f]{64}$ ]]; then
  echo "Usage: $0 sha256:<64 hexadecimal characters>" >&2
  exit 2
fi

: "${APP_REPOSITORY:=example.invalid/phase14-platform}"
: "${DEPLOY_DIR:=/opt/phase14-platform}"

cd "$DEPLOY_DIR"

previous_file=".previous-image"
current_file=".current-image"
previous_image="$(cat "$current_file" 2>/dev/null || true)"
candidate="${APP_REPOSITORY}@${image_digest}"

printf '%s\n' "$previous_image" > "$previous_file"
printf '%s\n' "$candidate" > "$current_file"

export APP_IMAGE="$candidate"
docker compose pull api
docker compose up --detach --no-deps api

if ! ./scripts/smoke_test.sh "${PUBLIC_BASE_URL:-https://example.invalid}"; then
  echo "Deployment health gate failed; rolling back." >&2
  if [[ -n "$previous_image" ]]; then
    printf '%s\n' "$previous_image" > "$current_file"
    export APP_IMAGE="$previous_image"
    docker compose up --detach --no-deps api
  fi
  exit 1
fi

echo "Deployment passed health gate: $candidate"
