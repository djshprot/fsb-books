#!/bin/zsh
# Publishes the site to https://fsb-books.pavelpaulau.com — a Cloudflare Worker with static assets (wrangler.jsonc).
set -euo pipefail
cd ${0:A:h}
python3 -I build/build.py .
npx --yes wrangler@4 deploy 2>&1 | grep -E "Uploaded [0-9]+ files|Current Version|fsb-books.pavelpaulau.com|ERROR|✘" || true
curl -s -o /dev/null -w "live: %{http_code} https://fsb-books.pavelpaulau.com/\n" https://fsb-books.pavelpaulau.com/
