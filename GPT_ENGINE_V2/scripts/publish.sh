#!/usr/bin/env bash
set -euo pipefail
# Do not force-push or overwrite another workflow's independent evidence.
for attempt in 1 2 3 4 5; do
  git pull --rebase origin main || { git rebase --abort || true; exit 1; }
  if git push origin HEAD:main; then exit 0; fi
  sleep "$((attempt*2))"
done
echo "Publication conflict persisted; retain Actions artifact" >&2
exit 1
