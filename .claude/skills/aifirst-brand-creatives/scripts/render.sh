#!/usr/bin/env bash
#
# Render a brand creative to PNG with headless Chrome.
#
#   render.sh <input.html> <output.png> <WIDTHxHEIGHT> [scale]
#
#   render.sh post.html post.png 1080x1350        # → 2160 × 2700 (scale 2)
#   render.sh og.html og.png 1200x630 1           # → 1200 × 630
#
# The size must match the .stage--* class used in the HTML. Scale defaults to 2,
# which is what every platform wants: they downsample, they never upscale.
#
set -euo pipefail

if [ $# -lt 3 ]; then
    sed -n '3,12p' "$0" | sed 's/^# \{0,1\}//'
    exit 64
fi

HTML="$1"
OUT="$2"
SIZE="$3"
SCALE="${4:-2}"

[ -f "$HTML" ] || { echo "render.sh: no such file: $HTML" >&2; exit 66; }

case "$SIZE" in
    *x*) W="${SIZE%%x*}"; H="${SIZE##*x}" ;;
    *) echo "render.sh: size must look like 1080x1350, got '$SIZE'" >&2; exit 64 ;;
esac

# Chrome is the renderer the rest of this project already uses for the brand
# book and the credential artboards, so output stays consistent.
CHROME=""
for candidate in \
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
    "/Applications/Chromium.app/Contents/MacOS/Chromium" \
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
    "$(command -v google-chrome || true)" \
    "$(command -v chromium || true)"; do
    if [ -n "$candidate" ] && [ -x "$candidate" ]; then CHROME="$candidate"; break; fi
done
[ -n "$CHROME" ] || { echo "render.sh: no Chrome/Chromium/Edge found" >&2; exit 69; }

# Absolute file:// URL — a relative one resolves against Chrome's cwd, not ours.
ABS="$(cd "$(dirname "$HTML")" && pwd)/$(basename "$HTML")"

# --virtual-time-budget holds the capture until the Google Fonts request for
# Space Grotesk / Inter / Instrument Serif has landed. Without it the PNG comes
# back in system-ui and the type is wrong.
"$CHROME" \
    --headless \
    --disable-gpu \
    --no-sandbox \
    --hide-scrollbars \
    --force-device-scale-factor="$SCALE" \
    --window-size="$W,$H" \
    --virtual-time-budget=12000 \
    --screenshot="$OUT" \
    "file://$ABS" 2>/dev/null

[ -f "$OUT" ] || { echo "render.sh: Chrome produced no file" >&2; exit 70; }

if command -v file >/dev/null; then
    echo "$(basename "$OUT") — $(file -b "$OUT" | sed 's/PNG image data, //; s/,.*//')"
else
    echo "wrote $OUT"
fi
