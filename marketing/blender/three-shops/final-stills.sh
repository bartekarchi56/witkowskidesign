#!/bin/bash
# The twelve stills shown for approval, 648x1152, then the words
cd "$(dirname "$0")"
for x in b_neck:20 b_wallet:45 b_night:60 b_chair:30 s_empty:30 s_mirror:30 s_vase:50 s_taken:30 c_fall:14 c_washer:20 c_bar:45 c_house:30; do timeout 200 ./stills.sh ${x%:*} 60 14 ${x#*:}; done
python3 type.py
