# Frames + words + glow + grain + sound -> out/FILM.mp4.   python3 finish.py barber [--still 2.8 OUT.jpg] [--audio]
import sys, os, json, subprocess, functools
import numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import film
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); os.makedirs('out', exist_ok=True); K = sys.argv[1]; FPS = film.FPS; END = film.CUT[K][-1][2]; SR = 48000
FT = '../invisible-regular/fonts/archivo-black.ttf'; BAR = dict(barber=('#D9A441', '#14233F'), salon=('#5B2145', '#FFF3EE'), cafe=('#1F3FD6', '#FFFFFF'))[K]; cl = lambda x: max(0., min(1., x)); out = lambda x: 1 - (1 - cl(x)) ** 4
@functools.lru_cache(None)
def row(t, size, bar):
    f = ImageFont.truetype(FT, size); w = int(f.getlength(t)); h = int(size * 1.22); im = Image.new('RGBA', (w + 108, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if bar: d.rounded_rectangle((30, 30, 78 + w, 22 + h), 16, fill=BAR[0]); d.text((54, 30 + (h - 8) / 2), t, font=f, fill=BAR[1], anchor='lm'); return im
    d.text((34, 34 + (h - 8) / 2), t, font=f, fill=(0, 0, 0, 185), anchor='lm'); im = im.filter(ImageFilter.GaussianBlur(12)); ImageDraw.Draw(im).text((34, 30 + (h - 8) / 2), t, font=f, fill='#FFFFFF', anchor='lm'); return im
def words(im, t):
    for a, b, rows, y, *X in film.WORDS[K]:
        if not a <= t < b: continue
        rows = [(r, a + .09 * i) if isinstance(r, str) else r for i, r in enumerate(rows)]; size = 128 if 'TIMBRO' in rows[-1][0] else 104
        while max(ImageFont.truetype(FT, size).getlength(r.strip('[]')) for r, _ in rows) > 780: size -= 2
        for i, (r, s) in enumerate(rows):
            u = out((t - s) / .3)
            if t < s: continue
            g = row(r.strip('[]'), size, r[0] == '['); yy = int(y + i * int(size * 1.22) - 30 + 26 * (1 - u))
            if r[0] == '[' and u < 1: m = Image.new('L', g.size, 0); ImageDraw.Draw(m).rectangle((0, 0, int(30 + (g.width - 30) * u), g.height), fill=255); g = g.copy(); g.putalpha(ImageChops.multiply(g.getchannel('A'), m))
            elif u < 1: g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * u)))
            im.paste(g, (X[0] if X else 30, yy), g)
    return im
rng = np.random.default_rng(7); GR = [np.repeat(rng.normal(0, 2.3, (1920, 1080, 1)), 3, 2).astype(np.float32) for _ in range(8)]
def picture(i):
    for s, a, n in film.frames(K):
        if a <= i < a + n: p = f'frames/{s}/{i - a:04d}.jpg'
    im = Image.open(p).convert('RGB'); sm = im.resize((270, 480), Image.BOX); hi = sm.point(lambda v: max(0, int((v - 170) * 1.9))).filter(ImageFilter.GaussianBlur(9)); hi = ImageChops.add(hi, sm.point(lambda v: max(0, int((v - 205) * 1.4))).filter(ImageFilter.GaussianBlur(26)))
    im = im.resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2)); im = ImageChops.screen(im, hi.resize((1080, 1920), Image.BICUBIC).point(lambda v: int(v * .30)))
    return Image.fromarray(np.clip(np.asarray(im, np.float32) + GR[i % 8], 0, 255).astype(np.uint8))
def load(p, pitch=1.):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate=44100*{pitch},aresample={SR}' if pitch != 1 else f'aresample={SR}', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
db = lambda x: 10 ** (x / 20)
def active_rms(x): m = np.sqrt((x.mean(1)[:len(x) // 2400 * 2400].reshape(-1, 2400) ** 2).mean(1)); m = m[m > m.max() * .08]; return np.sqrt((m ** 2).mean())
def mix():
    n = int(END * SR); T = np.arange(n) / SR; v = load(f'audio/voice-{K}.mp3'); v *= db(-17) / active_rms(v); vo = np.zeros((n, 2), np.float32); vo[:min(n, len(v))] = v[:n]
    m = load(f'audio/music-{K}.mp3')
    if len(m) < n: x = int(1.5 * SR); tail = m[int(8 * SR):int(8 * SR) + n]; r = np.linspace(0, 1, x)[:, None] ** .5; j = len(m) - x - int(.6 * SR); m = np.concatenate([m[:j], m[j:j + x] * r[::-1] + tail[:x] * r, tail[x:]])
    m = m[:n] * (db(-25) / active_rms(m)); t, g = zip(*film.MUSIC[K]); m = m * db(np.interp(T, t, g))[:, None]
    e = np.abs(vo).max(1); k = 480; e = e[:n // k * k].reshape(-1, k).max(1); s = np.zeros_like(e); a = 0
    for i, q in enumerate(e > .02): a += (q - a) * (.35 if q else .035); s[i] = a
    m *= db(-5 * np.interp(T, np.arange(len(s)) * k / SR, s))[:, None]; fx = np.zeros((n, 2), np.float32)
    for name, at, lv, sec, pitch in film.SOUND[K]:
        x = load(f'audio/sfx/{name}.mp3', pitch); on = np.argmax(np.abs(x).max(1) > np.abs(x).max() * .06); x = x[max(0, on - 200):][:int(sec * SR)]; x *= db(lv) / max(1e-6, np.abs(x).max()); f = min(len(x), int(.12 * SR if sec > .6 else .03 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]; x[:96] *= np.linspace(0, 1, 96)[:, None]
        i = int(at * SR); x = x[:max(0, n - i)]; fx[i:i + len(x)] += x
    a = vo + m + fx; p = f'out/{K}.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', str(SR), p], input=a.astype(np.float32).tobytes(), check=True)
    print(K, 'voice over music+sounds while speaking: %.1f dB' % (20 * np.log10(np.sqrt((vo[e.repeat(k).shape[0] * 0:][:len(e) * k][(e > .02).repeat(k)] ** 2).mean()) / np.sqrt(((m + fx)[:len(e) * k][(e > .02).repeat(k)] ** 2).mean())))); return p
if '--still' in sys.argv: i = sys.argv.index('--still'); t = float(sys.argv[i + 1]); words(picture(round(t * FPS)), t).save(sys.argv[i + 2], quality=93); sys.exit()
a = mix()
if '--audio' in sys.argv: sys.exit()
N = sum(n for _, _, n in film.frames(K)); ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', a, '-t', str(END), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '7M', '-bufsize', '14M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'out/{K}.mp4'], stdin=subprocess.PIPE)
for i in range(N): ff.stdin.write(words(picture(i), i / FPS).tobytes())
ff.stdin.close(); assert ff.wait() == 0; print('done', K, N, 'frames')
