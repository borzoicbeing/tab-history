#!/bin/bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")/fonts" && pwd)"
mkdir -p "$DIR"
cp -n /usr/share/fonts/truetype/macos/Inter-Regular.ttf "$DIR/" 2>/dev/null || true
cp -n /usr/share/fonts/truetype/macos/Inter-Medium.ttf "$DIR/" 2>/dev/null || true
cp -n /usr/share/fonts/truetype/macos/Inter-SemiBold.ttf "$DIR/" 2>/dev/null || true
cp -n /usr/share/fonts/truetype/macos/Inter-Bold.ttf "$DIR/" 2>/dev/null || true
cp -n /usr/share/fonts/truetype/macos/JetBrainsMono-Bold.ttf "$DIR/" 2>/dev/null || true
if [[ ! -f "$DIR/NotoSansJP-400.woff2" ]]; then
  curl -fsSL -o "$DIR/NotoSansJP-400.woff2" "https://cdn.jsdelivr.net/fontsource/fonts/noto-sans-jp@5.2.5/japanese-400-normal.woff2"
  curl -fsSL -o "$DIR/NotoSansJP-600.woff2" "https://cdn.jsdelivr.net/fontsource/fonts/noto-sans-jp@5.2.5/japanese-600-normal.woff2"
  curl -fsSL -o "$DIR/NotoSansJP-700.woff2" "https://cdn.jsdelivr.net/fontsource/fonts/noto-sans-jp@5.2.5/japanese-700-normal.woff2"
fi
echo "Fonts in $DIR"
