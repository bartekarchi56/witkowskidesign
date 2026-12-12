#!/bin/bash
# Renders the film shot by shot (each shot loads only its own set).
#   ./render.sh OUT_DIR [--preview]      SAMPLES=16 by default for the final
set -e
cd "$(dirname "$0")"
OUT=${1:-frames}; shift || true; mkdir -p "$OUT"
for r in "0 63" "64 110" "111 167" "168 365" "366 467" "468 521" "522 589" "590 689" "690 915"; do
  set -- $r
  if ls "$OUT"/$(printf %04d $2).png >/dev/null 2>&1; then continue; fi   # resumable
  blender -b -P film.py -- "$OUT" --range $1 $2 $PREVIEW > "$OUT/log_$1.txt" 2>&1
  echo "shot $1-$2 done $(date +%T)"
done
