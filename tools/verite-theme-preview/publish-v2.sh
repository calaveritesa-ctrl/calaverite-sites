#!/bin/sh
# Re-render the preview, re-shoot, rebuild the ZIP and copy everything to outputs.
set -e
H=$(cd "$(dirname "$0")" && pwd); T="$H/../../themes/verite-vitrin"; O=/mnt/user-data/outputs/verite/theme-v3
(cd "$T" && npm run build:css >/dev/null 2>&1)
python3 "$H/render.py" "$T" /tmp/vprev >/dev/null
rm -rf /tmp/vshots && mkdir -p /tmp/vshots && "$H/shootall.sh" /tmp/vprev /tmp/vshots >/dev/null 2>&1
mkdir -p "$O/screens" && cp /tmp/vshots/*.png "$O/screens/"
rm -rf /tmp/vzip && mkdir -p /tmp/vzip && node "$H/vbuild.mjs" "$(cd "$T" && pwd)" /tmp/vzip verite-theme-gallery-v1 | grep -E "valid|discouraged"
cp /tmp/vzip/verite-theme-gallery-v1-*.zip "$O/verite-theme-gallery-v1.zip"
cp "$T/README-AR.md" "$O/README-AR.md"
ls -la "$O/screens" "$O/verite-theme-gallery-v1.zip"
