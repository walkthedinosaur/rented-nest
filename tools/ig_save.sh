#!/usr/bin/env bash
# Used by .github/workflows/instagram.yml: commit posts.json (and one ops-daily line) after a publish, then push.
# If the push fails, the post is still live: ig_publish.py finds it on Instagram next time and never posts it twice.
set -euo pipefail
out="${1:?output file}"
if git diff --quiet -- ops/instagram/posts.json; then
  echo "Nothing to save."; exit 0
fi
if line=$(grep -E '^(published|already live)' "$out"); then
  printf -- '- **Instagram publisher (GitHub Action, %s UTC):** %s\n' "$(date -u '+%a %d %b %H:%M')" "$line" >> ops/reports/ops-daily.md
  grep -E '^queue:' "$out" | sed 's/^/  - /' >> ops/reports/ops-daily.md || true
fi
git config user.name "The Rented Nest agents"
git config user.email "walkthedinosaur@users.noreply.github.com"
git add ops/instagram/posts.json ops/reports/ops-daily.md
git commit -qm "Instagram (GitHub Action): ${line:-queue update}"
for i in 1 2 3 4; do
  git push -q origin HEAD:main && { echo "Saved."; exit 0; }
  sleep $((i * 5))
  git pull -q --rebase origin main || { git rebase --abort || true; }
done
echo "::error::The post may be live, but the log could not be saved."; exit 1
