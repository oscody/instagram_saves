#!/usr/bin/env bash
# Run the weekly interest feed and report the result to Bogle World / Weekly review.
set -uo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
HERMES=/home/homepi/.local/bin/hermes
TARGET=telegram:-1003669321180:1794

cd "$DIR" || exit 1
out="$(/usr/bin/python3 feed.py --vault 2>&1)"
rc=$?
printf '%s\n' "$out"

if [ "$rc" -eq 0 ]; then
    subject="Interest feed weekly run"
else
    subject="Interest feed weekly run FAILED (exit $rc)"
fi
printf '%s\n' "$out" | "$HERMES" send --quiet --to "$TARGET" --subject "$subject" -f - \
    || echo "WARNING: hermes send failed"
exit "$rc"
