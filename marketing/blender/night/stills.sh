# bash stills.sh OUT PCT SAMPLES SHOT...   two at a time, then the camera finish
O=$1; P=$2; N=$3; shift 3; mkdir -p $O; printf '%s\n' "$@" | xargs -P 2 -I{} sh -c "/opt/bpy5/bin/python scene.py {} --at 1 $O --pct $P --samples $N 2>&1 | grep 'SHOT\|Error'; python3 grade.py $O/{}-1.00.jpg $O/g-{}.jpg"
