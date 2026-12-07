#!/bin/sh
# jsDelivr refuses GitHub packages over 50 MB, and this repo is larger than that.
# This script copies parts of `main` into small branches (each well under 50 MB)
# that jsDelivr can serve. Run it after every change to main, then push.
#   sh scripts/publish-cdn.sh && git push origin cdn-pedals cdn-models cdn-ir
# The mapping must match "cdn.shards" in catalog.json.
set -e
cd "$(dirname "$0")/.."
SRC=${1:-main}
SHORT=$(git rev-parse --short "$SRC")

publish() {
  branch=$1; shift
  idx=$(mktemp -t rigcdn.XXXXXX)
  rm -f "$idx"
  GIT_INDEX_FILE=$idx git read-tree --empty
  for p in "$@"; do
    git ls-tree -r "$SRC" -- "$p" | GIT_INDEX_FILE=$idx git update-index --index-info
  done
  tree=$(GIT_INDEX_FILE=$idx git write-tree)
  rm -f "$idx"
  parent=$(git rev-parse -q --verify "refs/heads/$branch" || true)
  if [ -n "$parent" ] && [ "$(git rev-parse "$parent^{tree}")" = "$tree" ]; then
    echo "$branch: unchanged"; return
  fi
  msg=$(printf 'CDN shard of %s %s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n' "$SRC" "$SHORT")
  if [ -n "$parent" ]; then commit=$(echo "$msg" | git commit-tree "$tree" -p "$parent"); else commit=$(echo "$msg" | git commit-tree "$tree"); fi
  git update-ref "refs/heads/$branch" "$commit"
  echo "$branch: $commit"
}

COMMON="catalog.json README.md CREDITS.md LICENSE LICENSES"
publish cdn-pedals $COMMON pedals
publish cdn-models $COMMON sounds/nam sounds/aidax sounds/proteus
publish cdn-ir $COMMON sounds/ir
