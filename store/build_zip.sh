#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
version="$(python3 -c "import json; print(json.load(open('${root}/manifest.json'))['version'])")"
out="${root}/store/tab-history-${version}.zip"
stage="$(mktemp -d)"

cleanup() { rm -rf "$stage"; }
trap cleanup EXIT

cp "${root}/background.js" \
   "${root}/picker.html" \
   "${root}/picker.css" \
   "${root}/picker.js" \
   "${root}/overlay.js" \
   "${root}/overlay.css" \
   "$stage"

mkdir -p "${stage}/icons"
cp "${root}/icons/icon16.png" "${root}/icons/icon48.png" "${root}/icons/icon128.png" "${stage}/icons/"

python3 - << PY
import json
from pathlib import Path
manifest = json.loads(Path("${root}/manifest.json").read_text())
manifest.pop("key", None)
Path("${stage}/manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
PY

rm -f "$out"
(
  cd "$stage"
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
python3 - << PY
import json, zipfile
with zipfile.ZipFile("${out}") as zf:
    manifest = json.loads(zf.read("manifest.json"))
    print("version:", manifest.get("version"))
    print("has key:", "key" in manifest)
zf = zipfile.ZipFile("${out}")
zf.printdir()
PY
