# Lays the ElevenLabs voice on barber-<lang>.mp4: each phrase of the take is cut out and placed on its moment,
# the music is lowered under it. Re-run compose.py first if barber-<lang>.mp4 already has a voice.
#   python3 voice.py en|it
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
# (start in the take, end in the take, where it plays in the reel), from the pauses of each take
CUTS = {
 'en': {'narrator-en.mp3': [(0, 1.76, .3), (2.18, 3.61, 4.4), (4.10, 5.08, 7.3), (5.56, 5.92, 8.3), (6.41, 6.93, 8.9), (7.44, 9.80, 9.5),
                            (10.24, 12.13, 11.95), (12.72, 13.68, 14.2), (14.11, 16.13, 15.8), (16.69, 21.14, 17.8), (21.59, 24.36, 22.8),
                            (24.88, 27.82, 26.6), (28.27, 29.35, 29.75), (29.74, 31.05, 31.1), (31.29, 32.35, 32.7)],
        'marco-en.mp3': [(None, None, 5.85)]},
 'it': {'narrator-it.mp3': [(0, 2.35, .3), (2.87, 4.14, 4.4), (4.58, 5.82, 7.1), (6.36, 6.78, 8.4), (7.19, 7.60, 8.95), (8.08, 10.71, 9.45),
                            (11.12, 12.95, 12.2), (13.47, 14.61, 14.2), (15.04, 17.36, 15.8), (17.88, 23.02, 18.15), (23.45, 26.28, 23.35),
                            (26.67, 30.04, 26.6), (30.52, 31.44, 30.0), (31.79, 33.21, 31.1), (33.48, 34.70, 32.75)],
        'marco-it.mp3': [(None, None, 5.75)]},
}
lang = sys.argv[1]; video = os.path.join(HERE, f'barber-{lang}.mp4'); ins, parts = [], []
for src, cuts in CUTS[lang].items():
    p = os.path.join(HERE, src)
    if not os.path.exists(p): print('missing', src); continue
    k = len(ins) // 2 + 1; ins += ['-i', p]
    for a, b, at in cuts:
        trim = f'atrim={max(0, a - .05):.2f}:{b + .08:.2f},' if a is not None else 'silenceremove=start_periods=1:start_threshold=-40dB,'
        parts.append(f'[{k}:a]{trim}asetpts=PTS-STARTPTS,adelay={int(at * 1000)}:all=1[v{len(parts)}]')
fc = ';'.join(parts) + ';' + ''.join(f'[v{i}]' for i in range(len(parts))) + f'amix=inputs={len(parts)}:normalize=0,volume=1.5[vo];[0:a]volume=0.3[m];[m][vo]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]'
tmp = video + '.vo.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True)
os.replace(tmp, video); print('voice', lang, len(parts), 'phrases')
