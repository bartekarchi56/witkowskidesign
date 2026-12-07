# Places each script line of the voice take at its caption time -> voice-<lang>-sync.wav
import subprocess, re, sys
L = {
 'en': ["You do Giulia's Christmas nails,", 'and on her way out she says: "See you in three weeks!"', 'Three weeks go by. Four. Six.', 'Her polish chips, and she never comes back.', 'She went to the new salon down the road.', 'Your paper stamp card?', 'Lost in her bag, under the receipts.', "With Timbro, her card lives in her phone's Wallet,", 'and every visit adds a stamp.', "If she's late coming back, Timbro messages her for you.", 'So this time, Giulia comes back before her polish chips.', "Comment CARD. We'll build your card for you. Thirty days free."],
 'it': ['Fai a Giulia le unghie di Natale,', 'e uscendo ti dice: "Ci vediamo tra tre settimane!"', 'Passano tre settimane. Quattro. Sei.', 'Lo smalto si rovina, e lei non torna più.', 'È andata nel salone nuovo in fondo alla strada.', 'La tua tessera di carta?', 'Persa nella borsa, sotto gli scontrini.', 'Con Timbro, la sua tessera vive nel Wallet del telefono,', 'e ogni visita aggiunge un timbro.', 'Se tarda a tornare, Timbro le scrive al posto tuo.', 'Così stavolta, Giulia torna prima che lo smalto si rovini.', 'Commenta CARD. Creiamo noi la tua tessera. Trenta giorni gratis.']}
CUE = [0.3, 4.6, 7.2, 9.5, 11.6, 14.2, 15.8, 17.8, 19.9, 22.8, 26.6, 29.7]
END = 33.8
lang = sys.argv[1]; src = f'voice-{lang}.mp3'
err = subprocess.run(['ffmpeg', '-i', src, '-af', 'silencedetect=noise=-35dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
tot = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
# speech chunks
edges = [0.0]; 
for a, b in zip(st, en): edges += [a, b]
if len(st) > len(en): edges += [st[-1]]
else: edges += [tot]
ch = [(edges[i], edges[i+1]) for i in range(0, len(edges) - 1, 2) if edges[i+1] - edges[i] > 0.08]
if ch[0][0] == 0: pass
lines = L[lang]; n, m = len(lines), len(ch)
w = [len(re.sub(r'[^\w]', '', s)) for s in lines]; rate = sum(b - a for a, b in ch) / sum(w)
INF = 1e18; dp = [[INF] * (m + 1) for _ in range(n + 1)]; bk = [[0] * (m + 1) for _ in range(n + 1)]; dp[0][0] = 0
for i in range(1, n + 1):
  for j in range(i, m + 1):
    for k in range(i - 1, j):
      if dp[i-1][k] == INF: continue
      d = ch[j-1][1] - ch[k][0]; c = dp[i-1][k] + (d - w[i-1] * rate) ** 2
      if c < dp[i][j]: dp[i][j] = c; bk[i][j] = k
seg = []; j = m
for i in range(n, 0, -1): k = bk[i][j]; seg.append((ch[k][0], ch[j-1][1])); j = k
seg.reverse()
parts, labs = [], []
# never faster than 1.12x: a line that runs long pushes the next one a little later
tot_d = sum(b - a for a, b in seg); base = max(1.0, tot_d / (END - CUE[0] - 0.15 * n))
prev = 0; at = []
for i, (a, b) in enumerate(seg):
  start = max(CUE[i], prev + 0.15); room = (CUE[i+1] if i + 1 < n else END) - start - 0.1
  t = min(max(base, (b - a) / room), 1.12) if room > 0 else 1.12
  at.append((start, t)); prev = start + (b - a) / t
for i in range(n - 1, -1, -1):  # pull lines back if the end runs over
  s0, t = at[i]; e = s0 + (seg[i][1] - seg[i][0]) / t; lim = END if i == n - 1 else at[i+1][0] - 0.15
  if e > lim: at[i] = (max(s0 - (e - lim), 0.1 if i == 0 else at[i-1][0] + 0.3), t)
for i, (a, b) in enumerate(seg):
  CUE[i], t = at[i]; d = b - a
  print(f'{CUE[i]:5.1f}  {a:5.2f}-{b:5.2f}  {d:4.2f}s  x{t:.2f}  {lines[i]}')
  f = f'[0:a]atrim={max(0,a-0.05):.3f}:{b+0.08:.3f},asetpts=PTS-STARTPTS'
  if t > 1: f += f',atempo={t:.3f}'
  f += f',adelay={int(CUE[i]*1000)}:all=1[s{i}]'; parts.append(f); labs.append(f'[s{i}]')
fc = ';'.join(parts) + ';' + ''.join(labs) + f'amix=inputs={n}:normalize=0,apad=whole_dur={END+0.4}'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-filter_complex', fc, '-ar', '44100', f'voice-{lang}-sync.wav'], check=True)
