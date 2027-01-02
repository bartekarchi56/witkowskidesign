# stills.sh "shot:t1,t2 shot:t ..." OUT.jpg [columns]: test pictures, three at a time
P=/opt/bpy5/bin/python; D=out/$(basename $2 .jpg); mkdir -p $D
for a in $1; do echo "${a%%:*} ${a##*:}"; done | xargs -P 3 -L 1 sh -c "timeout 100 $P scene.py \$0 --at \$1 $D --pct 42 --samples 8 2>&1 | grep -E '^SHOT|Error|line' | tail -4"
$P sheet.py $D out/$2 ${3:-7}
