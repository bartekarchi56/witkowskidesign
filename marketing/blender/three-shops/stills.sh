#!/bin/bash
# Test stills: ./stills.sh "shot ..." [percent] [samples] [frame]
cd "$(dirname "$0")"
for s in $1; do /opt/bpy5/bin/python shots.py $s --pct ${2:-50} --samples ${3:-10} --frame ${4:-45} 2>&1 | grep -E 'Error: |line [0-9]+, in [a-z]|RENDER' | sed "s|/home.*/||"; done
