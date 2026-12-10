#!/usr/bin/env bash
# Apply upstream delta on top of the squashed baseline without keeping
# upstream's full commit history reachable from the default branch.
# Usage: scripts/sync-upstream.sh
set -euo pipefail
cd "$(dirname "$0")/.."

UPSTREAM_URL="https://github.com/ethereumbook/ethereumbook.git"
if ! git remote get-url upstream >/dev/null 2>&1; then
    git remote add upstream "$UPSTREAM_URL"
fi
git fetch -q upstream develop

if [ ! -f .upstream-rev ]; then
    echo "error: .upstream-rev is missing" >&2
    exit 1
fi
OLD=$(tr -d '[:space:]' < .upstream-rev)
NEW=$(git rev-parse upstream/develop)

if [ "$OLD" = "$NEW" ]; then
    echo "upstream already at $NEW"
    exit 0
fi

echo "syncing upstream $OLD -> $NEW"
git diff --binary "$OLD" "$NEW" | git apply --3way --index
printf '%s\n' "$NEW" > .upstream-rev
git add .upstream-rev
git diff --cached --stat
