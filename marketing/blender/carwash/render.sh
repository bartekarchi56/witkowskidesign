# render.sh shot shot ...: three at a time, can be stopped and started again (pictures that exist are kept)
printf '%s\n' "$@" | xargs -P 3 -I{} sh -c '/opt/bpy5/bin/python scene.py {} --pct 52 --samples 6 > out/log-{}.txt 2>&1; tail -1 out/log-{}.txt >> out/render.log'
echo ALL >> out/render.log
