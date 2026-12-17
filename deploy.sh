#!/usr/bin/env bash
# Usage: ./deploy.sh TAG  - run that image version, check its health, roll back if it fails.
set -euo pipefail
NEW="$1"
OLD="$(cat .deployed 2>/dev/null || true)"

run() {
  IMAGE_TAG="$1" docker compose --progress quiet up -d
  for attempt in 1 2 3 4 5; do
    if curl -fs localhost:8080/health > /dev/null; then return 0; fi
    sleep 1
  done
  return 1
}

if run "$NEW"; then
  echo "$NEW" > .deployed
  echo "Deployed $NEW: healthy"
else
  echo "Deploy of $NEW failed the health check"
  if [ -n "$OLD" ]; then
    run "$OLD"
    echo "Rolled back to $OLD"
  fi
  exit 1
fi
