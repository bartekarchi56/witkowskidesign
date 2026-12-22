#!/bin/bash
# Contact sheet of finished frames with words: ./check.sh OUT.png FILM SECOND...
cd "$(dirname "$0")"; o=$1; k=$2; shift 2; d=$(mktemp -d); i=100
for t in "$@"; do echo "$t $d/$((i++)).jpg"; done | xargs -P 3 -L 1 python3 finish.py "$k" --still
python3 - "$o" "$d" <<'P'
import sys,glob; from PIL import Image
f=sorted(glob.glob(sys.argv[2]+'/*.jpg')); S=Image.new('RGB',(6*324,576*((len(f)+5)//6)))
for i,p in enumerate(f): S.paste(Image.open(p).resize((324,576)),(i%6*324,i//6*576))
S.save(sys.argv[1])
P
