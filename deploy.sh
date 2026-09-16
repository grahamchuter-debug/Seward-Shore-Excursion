#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ ! -f node_modules/.bin/wrangler ]]; then npm install; fi
echo "Building Seward public/ …"
python3 scripts/assemble-public.py
echo "Deploying Seward Shore Excursions to Cloudflare..."
npx wrangler deploy
echo "Done. Check https://sewardshoreexcursion.com/ shortly."
