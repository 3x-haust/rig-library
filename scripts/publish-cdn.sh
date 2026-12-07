#!/bin/sh
# Kept for the old command line; the work is done by publish-cdn.mjs (reads catalog.cdn.shards).
#   sh scripts/publish-cdn.sh [main] && git push origin <the cdn-* branches it prints>
set -e
cd "$(dirname "$0")/.."
exec node scripts/publish-cdn.mjs "${1:-main}"
