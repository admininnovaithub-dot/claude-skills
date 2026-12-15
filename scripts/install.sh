#!/usr/bin/env bash
# Link skills from this repo into Claude Code's skill folder (macOS / Linux / Git Bash).
#   install.sh [--domains a,b] [--project PATH --name NAME] [--target DIR] [--dry-run]
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target="$HOME/.claude/skills"; domains=""; project=""; pname=""; dry=0
while [ $# -gt 0 ]; do case "$1" in
  --domains) domains="$2"; shift 2;; --project) project="$2"; shift 2;;
  --name) pname="$2"; shift 2;; --target) target="$2"; shift 2;;
  --dry-run) dry=1; shift;; *) echo "unknown arg $1"; exit 2;; esac; done
[ -n "$project" ] && target="$project/.claude/skills"

dirs=()
add() { [ -d "$1" ] && while IFS= read -r f; do dirs+=("$(dirname "$f")"); done < <(find "$1" -name SKILL.md -type f); true; }
if [ -n "$project" ]; then
  [ -n "$pname" ] || { echo "--project needs --name"; exit 2; }
  add "$repo/skills/project/$pname"
else
  add "$repo/skills/global"
  IFS=, read -ra ds <<< "$domains"; for d in "${ds[@]:-}"; do [ -n "$d" ] && add "$repo/skills/domain/$d"; done
fi
[ $dry -eq 0 ] && mkdir -p "$target"

ok=0; skipped=0; stale=0; bad=0; declare -A seen
for s in "${dirs[@]:-}"; do
  [ -n "$s" ] || continue
  name="$(basename "$s")"
  [ -n "${seen[$name]:-}" ] && { echo "Duplicate skill name '$name'"; exit 1; }; seen[$name]=1
  link="$target/$name"
  if [ -L "$link" ]; then
    cur="$(readlink "$link")"
    if [ "$cur" = "$s" ]; then ok=$((ok+1)); continue; fi
    case "$cur" in "$repo"/*) [ $dry -eq 0 ] && rm "$link";; *) echo "  skipped: $name (link points elsewhere)"; skipped=$((skipped+1)); continue;; esac
  elif [ -e "$link" ]; then echo "  skipped: $name (existing unmanaged folder, left alone)"; skipped=$((skipped+1)); continue; fi
  [ $dry -eq 0 ] && ln -s "$s" "$link"; ok=$((ok+1))
done
# stale links into this repo
if [ -d "$target" ]; then for l in "$target"/*; do
  if [ -L "$l" ]; then t="$(readlink "$l")"; case "$t" in "$repo"/*) [ -f "$t/SKILL.md" ] || { [ $dry -eq 0 ] && rm "$l"; stale=$((stale+1)); };; esac; fi
done; fi
# verify
if [ $dry -eq 0 ]; then for s in "${dirs[@]:-}"; do [ -n "$s" ] || continue; n="$(basename "$s")"; f="$target/$n/SKILL.md"
  if [ -f "$f" ]; then head -6 "$f" | grep -Eq "^name:[[:space:]]*['\"]?$n['\"]?[[:space:]]*$" || { echo "  PROBLEM: $n name mismatch"; bad=$((bad+1)); }; fi
done; fi
echo "install: linked=$ok stale_removed=$stale skipped=$skipped problems=$bad"
[ $bad -eq 0 ]
