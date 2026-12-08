# Places each narrator phrase on its moment and mixes it over the music.  python3 voice.py en
import sys, subprocess, os
L = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
# (start, end in the take, where it goes in the reel, tempo)
CUTS = {'en': [(0, 2.4, .3, 1), (2.75, 5.6, 4.6, 1), (5.9, 8.1, 8.9, 1), (8.4, 10.3, 13.3, 1), (10.6, 12.85, 17.4, 1),
               (13.2, 18.65, 20.8, 1.1), (19.0, 21.5, 27.0, 1), (21.85, 27.6, 29.6, 1.05)],
        'it': [(0, 2.65, .3, 1), (2.95, 6.25, 4.6, 1), (6.5, 8.7, 9.3, 1), (9.0, 11.3, 13.3, 1), (11.65, 13.4, 17.4, 1),
               (13.6, 18.55, 20.8, 1), (18.8, 21.6, 26.9, 1.05), (21.9, 28.2, 29.6, 1.18)]}[L]
# Inna's own lines: Perfect / My tenth one is free / Where is my card? / Unbelievable / Finally!
INNA = {'en': [(0, .8, 2.6), (.9, 2.4, 7.45), (2.7, 3.75, 11.2), (4.1, 5.4, 15.4), (5.7, 6.84, 25.85)],
        'it': [(0, .85, 2.6), (1.1, 2.4, 7.9), (2.7, 3.75, 11.6), (4.15, 5.3, 15.7), (5.38, 6.5, 25.75)]}[L]
src = os.path.join(HERE, f'inna-{L}.mp4'); out = os.path.join(HERE, f'inna-{L}-voice.mp4')
f = []; ins = []
for i, (a, b, at, tp) in enumerate(CUTS):
    f.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS{',atempo=%s' % tp if tp != 1 else ''},adelay={int(at*1000)}|{int(at*1000)}[v{i}]"); ins.append(f'[v{i}]')
for j, (a, b, at) in enumerate(INNA):
    f.append(f"[2:a]atrim={a}:{b},asetpts=PTS-STARTPTS,adelay={int(at*1000)}|{int(at*1000)}[i{j}]"); ins.append(f'[i{j}]')
f.append(f"{''.join(ins)}amix=inputs={len(ins)}:normalize=0,volume=1.5[vo]")
f.append("[0:a]volume=0.3[m];[m][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', os.path.join(HERE, f'narrator-{L}.mp3'), '-i', os.path.join(HERE, f'inna-{L}.mp3'), '-filter_complex', ';'.join(f),
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
print(out)
