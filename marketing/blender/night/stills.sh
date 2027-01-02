# bash stills.sh OUT PCT SAMPLES SHOT:T,T ...   two at a time, then the camera finish
O=$1; P=$2; N=$3; shift 3; mkdir -p $O; printf '%s\n' "$@" | xargs -P 2 -I{} sh -c 'a={}; s=${a%%:*}; case $s in drove|paper) export OPEN=$s;; esac; /opt/bpy5/bin/python scene.py $s --at ${a#*:} '$O' --pct '$P' --samples '$N' 2>&1 | grep "SHOT\|Error\|line [0-9]* *, *in\|scene.py"'
