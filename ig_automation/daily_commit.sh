#!/usr/bin/env bash
# Commit and push the day's changes of the instagram_saves repo. Run by ig-daily-commit.timer at 11:15 PM.
# The repo is public on GitHub, so everything committed here becomes public.
# Never forces a push and never pulls. When it cannot finish, it says why in the Hermes chat.
set -uo pipefail

REPO=/home/homepi/Work/ig/instagram_saves
BRANCH=homepi_setup
CHAT=telegram:-1003669321180:1790
# File names that must never be published, whatever .gitignore says.
SECRETS='(^|/)\.env|cookie|credential|secret|token|password|\.pem$|\.key$|id_ed25519|id_rsa|\.sqlite'

stop() {
    echo "NOT DONE: $1" >&2
    [ -n "${DRY_RUN:-}" ] || /home/homepi/.local/bin/hermes send -q --to "$CHAT" "[IG saves] Daily commit not done. $1"
    exit 1
}

cd "$REPO" || stop "Folder $REPO is missing."

now=$(git rev-parse --abbrev-ref HEAD)
[ "$now" = "$BRANCH" ] || stop "The repo is on branch '$now', not '$BRANCH'. Nothing was committed."

# A running pipeline may be half way through writing a file: wait up to 30 minutes for it.
for _ in $(seq 60); do
    pgrep -f 'run_pipeline\.py' >/dev/null || break
    sleep 30
done
pgrep -f 'run_pipeline\.py' >/dev/null && stop "The pipeline was still running after 30 minutes. Nothing was committed."

git add -A || stop "git add failed. Run: git -C $REPO status"

# Notes and code are named after their subject ("...secret recipe_description.md", test_firefox_cookies.py), so skip them.
bad=$(git diff --cached --name-only | grep -Ev '\.(md|py)"?$' | grep -Ei "$SECRETS" | head -5)
if [ -n "$bad" ]; then
    git reset -q
    stop "These files look private, so nothing was committed: $(echo "$bad" | tr '\n' ' ')"
fi

if git diff --cached --quiet; then
    echo "Nothing new to commit"
else
    notes=$(git diff --cached --name-only | grep -c '^"\?IG/')
    files=$(git diff --cached --name-only | wc -l)
    if [ -n "${DRY_RUN:-}" ]; then
        echo "Would commit $files files ($notes post notes):"
        git diff --cached --stat | tail -1
        git reset -q
        exit 0
    fi
    git commit -q -m "Daily update $(date +%F): $notes post notes, $files files" \
        || stop "git commit failed. Run: git -C $REPO status"
    echo "Committed $files files ($notes post notes)"
fi

[ -n "${DRY_RUN:-}" ] && exit 0

# Also pushes commits that an earlier run made but could not push.
if [ -n "$(git rev-list "origin/$BRANCH..HEAD" 2>/dev/null)" ]; then
    out=$(git push -q origin "$BRANCH" 2>&1) \
        || stop "The commit is saved on the Pi, but the push to GitHub failed: $(echo "$out" | tail -2 | tr '\n' ' ')"
    echo "Pushed to origin/$BRANCH"
fi
