# Places each narrator phrase on its moment and mixes it over the music.  python3 voice.py en
import sys, subprocess, os
L = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
# (start, end in the take, where it goes in the reel, tempo)
CUTS = {'en': [(0, 2.4, .3, 1), (2.75, 5.6, 4.6, 1), (5.9, 8.1, 8.6, 1), (8.4, 10.3, 13.3, 1), (10.6, 12.85, 17.4, 1),
               (13.2, 18.65, 21.0, 1), (19.0, 21.5, 26.4, 1), (21.85, 27.7, 28.9, 1.12)]}[L]
src = os.path.join(HERE, f'inna-{L}.mp4'); out = os.path.join(HERE, f'inna-{L}-voice.mp4')
f = []; ins = []
for i, (a, b, at, tp) in enumerate(CUTS):
    f.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS{',atempo=%s' % tp if tp != 1 else ''},adelay={int(at*1000)}|{int(at*1000)}[v{i}]"); ins.append(f'[v{i}]')
f.append(f"{''.join(ins)}amix=inputs={len(ins)}:normalize=0,volume=1.5[vo]")
f.append("[0:a]volume=0.3[m];[m][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', os.path.join(HERE, f'narrator-{L}.mp3'), '-filter_complex', ';'.join(f),
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', out], check=True)
print(out)
