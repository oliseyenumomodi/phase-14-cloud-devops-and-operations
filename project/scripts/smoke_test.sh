#!/usr/bin/env bash
set -euo pipefail

base_url="${1:-${PUBLIC_BASE_URL:-http://localhost:8080}}"

health="$(curl --fail --silent --show-error "${base_url}/health")"
ready="$(curl --fail --silent --show-error "${base_url}/ready")"

python - "$health" "$ready" <<'PY'
import json
import sys

health = json.loads(sys.argv[1])
ready = json.loads(sys.argv[2])

if health.get("ok") is not True:
    raise SystemExit("Health response did not report ok.")
if ready.get("ready") is not True:
    raise SystemExit(f"Readiness failed: {ready}")
print("Smoke test passed.")
PY
