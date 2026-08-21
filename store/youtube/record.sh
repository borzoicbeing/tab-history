#!/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
bash "$ROOT/store/youtube/download_fonts.sh"
python3 "$ROOT/store/youtube/mix_audio.py"
python3 "$ROOT/store/youtube/record_playwright.py"
