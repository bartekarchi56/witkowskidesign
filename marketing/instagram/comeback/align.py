# Places each phrase of the ElevenLabs take on its moment in the reel -> voice-<lang>-sync.wav
#   python3 align.py en|it
# The take is split at its pauses (silences of 0.12 s or more); the phrases must match CUES one for one.
import subprocess, re, sys
CUES = [  # (start in the reel, phrase)
 (0.3, 'nails'), (4.6, 'on her way out she says'), (5.6, 'See you in three weeks'),
 (7.3, 'Three weeks go by'), (8.3, 'Four'), (8.9, 'Six'), (9.5, 'Her polish chips'), (10.5, 'and she never comes back'),
 (11.6, 'She went to the new salon'), (14.2, 'Your paper stamp card?'), (15.8, 'Lost in her bag, under the receipts'),
 (17.8, "With Timbro, her card lives in her phone's Wallet"), (20.7, 'and every visit adds a stamp'),
 (22.8, "If she's late coming back"), (24.0, 'Timbro messages her for you'), (26.5, 'So this time, Giulia comes back before her polish chips'),
 (29.8, 'Comment CARD'), (31.1, "We'll build your card"), (32.7, 'Thirty days free')]
END = 33.95
lang = sys.argv[1]; src = f'voice-{lang}.mp3'
err = subprocess.run(['ffmpeg', '-i', src, '-af', 'silencedetect=noise=-35dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
tot = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
ed = [0.0] + [v for p in zip(st, en) for v in p] + ([] if len(st) > len(en) else [tot])
ch = [(ed[i], ed[i+1]) for i in range(0, len(ed) - 1, 2)]
# pauses inside a phrase (after a comma) that are not phrase ends, per take (checked by ear against the script)
INSIDE = {'en': [16.95, 19.37, 21.73, 28.09], 'it': [17.95]}
for x in INSIDE.get(lang, []):
  k = next(i for i in range(len(ch) - 1) if ch[i][1] <= x + .05 and ch[i+1][0] >= x - .05); ch[k:k+2] = [(ch[k][0], ch[k+1][1])]
while ch[-1][1] - ch[-1][0] < .3: ch.pop()   # breath at the very end
if lang == 'en': CUES[6:8] = [(9.5, 'Her polish chips, and she never comes back')]   # said in one breath
assert len(ch) == len(CUES), (len(ch), ch)
parts, prev = [], 0
for i, ((a, b), (cue, txt)) in enumerate(zip(ch, CUES)):
  nxt = CUES[i+1][0] if i + 1 < len(CUES) else END
  start = max(cue, prev + .1); d = b - a; t = min(max(1, d / (nxt - start - .08)), 1.15); prev = start + d / t
  print(f'{start:5.2f}-{prev:5.2f} x{t:.2f}  [{a:5.2f}-{b:5.2f}]  {txt}')
  f = f'[0:a]atrim={max(0, a - .04):.3f}:{b + .06:.3f},asetpts=PTS-STARTPTS' + (f',atempo={t:.3f}' if t > 1 else '') + f',adelay={int(start * 1000)}:all=1[s{i}]'
  parts.append(f)
fc = ';'.join(parts) + ';' + ''.join(f'[s{i}]' for i in range(len(parts))) + f'amix=inputs={len(parts)}:normalize=0,apad=whole_dur=34'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-filter_complex', fc, '-ar', '44100', f'voice-{lang}-sync.wav'], check=True)
