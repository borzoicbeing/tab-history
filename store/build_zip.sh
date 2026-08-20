#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
version="$(python3 -c "import json; print(json.load(open('${root}/manifest.json'))['version'])")"
out="${root}/store/tab-history-${version}.zip"

rm -f "$out"
(
  cd "$root"
  zip -X -r "$out" \
    manifest.json \
    background.js \
    picker.html \
    picker.css \
    picker.js \
    overlay.js \
    overlay.css \
    icons/icon16.png \
    icons/icon48.png \
    icons/icon128.png
)

echo "Wrote $out"
unzip -l "$out"
