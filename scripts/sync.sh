#!/usr/bin/env bash
# Pull latest skills, then re-link and verify. Never discards local changes.
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [ -n "$(git -C "$repo" status --porcelain)" ]; then echo "sync: local changes present, pull skipped (commit or stash first)"
elif out="$(git -C "$repo" pull --ff-only 2>&1)"; then echo "sync: $(echo "$out" | tail -1)"
else echo "sync: pull failed -> $out"; fi
exec "$repo/scripts/install.sh" "$@"
