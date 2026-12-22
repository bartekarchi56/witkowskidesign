#!/bin/bash
# Quick look: ./look.sh OUT.png PCT shot:second ...   (three at a time)
cd "$(dirname "$0")"; python3 -m py_compile *.py || exit 1; o=$1; p=$2; shift 2; mkdir -p stills/look
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'x={}; timeout 160 /opt/bpy5/bin/python render.py ${x%:*} --at ${x#*:} --pct '$p' --samples 8 --out stills/look --tag @${x#*:} 2>&1 | grep -E "Error: |, line|Traceback"'
python3 - "$o" "$@" <<'P'
import sys, os; from PIL import Image, ImageDraw
n = sys.argv[2:]; c = min(6, len(n)); S = Image.new('RGB', (c * 328, -(-len(n) // c) * 580), '#888')
for i, x in enumerate(n):
    s, t = x.split(':'); p = f'stills/look/{s}@{t}.jpg'
    if os.path.exists(p): S.paste(Image.open(p).resize((320, 569), 1), (i % c * 328, i // c * 580))
S.save(sys.argv[1])
P
