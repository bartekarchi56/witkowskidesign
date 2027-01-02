# openings.sh: pictures, words and sound of the other two openings -> out/film-drove.mp4, out/film-paper.mp4 (finished pictures are kept)
printf 'drove\npaper\n' | xargs -P 2 -I{} sh -c 'OPEN={} /opt/bpy5/bin/python scene.py {} --pct 52 --samples 6 > out/log-{}.txt 2>&1; tail -1 out/log-{}.txt'
for o in drove paper; do OPEN=$o /opt/bpy5/bin/python finish.py; done
