# Frames + colour story + words + sound -> out/three-oclock.mp4.   python3 finish.py [--still T OUT.jpg] [--audio] [--cover OUT.png]
import sys, os, subprocess, math
import numpy as np; from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); from cut import *
SR = 48000; INK, BLUE, WHITE = (22, 21, 28), (36, 71, 224), (255, 255, 255); io = lambda x: (lambda c: c * c * (3 - 2 * c))(max(0., min(1., x))); eo = lambda x: 1 - (1 - max(0., min(1., x))) ** 4
back = lambda x: (lambda c: 1 + 2.4 * (c - 1) ** 3 + 1.4 * (c - 1) ** 2)(max(0., min(1., x)))
s0 = {k: v[0] for k, v in CUT.items()}; STAMP2 = at('three.') + .05; HOPS = [s0['refill'] + h for h in refill_hops()]; LOGO = s0['end'] + .28
# words: (from, until, y, size, lines); each word is "text@spoken word", * = blue
def ph(shot, y, size, *lines, end=None, first=None): return (shot, y, size, [[(w.split('@')[0].replace('_', ' ').lstrip('*'), at(w.split('@')[1], s0[shot] - .01), w[0] == '*') for w in l.split()] for l in lines], end)
WORDS_ON = [
 ph('full', 150, 200, '*8_a.m.@Eight', end=at('Not') - .06), ph('full', 190, 122, 'Not@Not one@one', 'free@free stool.@stool.'),
 ph('drain', 150, 200, '*3_p.m.?@Three', end=at('You') - .06), ph('drain', 190, 116, 'You@You can@can hear@hear', 'the@the fridge.@fridge.'),
 ph('alone', 230, 116, 'Same@Same coffee.@coffee.', 'Same@barista. barista.@barista.', end=at('[sighs]') + .1), ph('alone', 230, 122, 'Just...@Just...', 'nobody@nobody there.@there.'),
 ph('reason', 170, 124, 'Give@give them@them', 'a@a reason@reason', 'to@to come@come at@at *3.@three.'),
 ph('scan', 230, 108, 'Your@your stamp@stamp card@card', 'in@in their@their phone.@phone.', end=at('One', s0['scan']) - .06), ph('scan', 230, 138, 'One@One scan.@scan.', 'No@No app.@app.'),
 ph('double', 210, 104, 'Quiet@quiet hours@hours', 'count@count double.@double.', end=at('One', s0['double']) - .06), ph('double', 210, 124, 'One@One coffee.@coffee,', 'Two@two stamps.@stamps.'),
 ph('remind', 230, 122, 'Gone@Gone for@for', 'three@three weeks?@weeks?', end=at('The') - .06), ph('remind', 200, 116, 'The@The card@card', 'reminds@reminds them,@them,', 'by@by itself.@itself.'),
 ph('refill', 190, 112, 'Suddenly,@suddenly, *3_p.m.@three', 'looks@looks a@a lot@lot like@like *8.@eight.')]
WORDS_ON[4][3][1][0] = ('Same', at('barista.') - .24, False)
WORDS_ON[0][3][0][0] = ('8 a.m.', -.2, True)                                  # there from the first frame
_F = {}
def font(sz, n='archivo-800-wide'): return _F.setdefault((sz, n), ImageFont.truetype(f'fonts/{n}.ttf', sz))
_G = {}
def glyph(s, sz, c, n='archivo-800-wide'):
    if (s, sz, c, n) not in _G:
        tr = -.035 * sz; f = font(sz, n); w = sum(f.getlength(ch) + tr for ch in s) - tr; im = Image.new('RGBA', (int(w) + 40, int(sz * 1.5)), c + (0,)); d = ImageDraw.Draw(im); x = 20
        for a, b in zip(s, s[1:] + ' '): d.text((x, sz * 1.1), a, font=f, fill=c + (255,), anchor='ls'); x += (f.getlength(a + b) - f.getlength(b) if b != ' ' else f.getlength(a)) + tr
        _G[(s, sz, c, n)] = (im, w)
    return _G[(s, sz, c, n)]
def words(im, t):
    for shot, y, sz, lines, end in WORDS_ON:
        a = lines[0][0][1]; b = end or CUT[shot][1]
        if not s0[shot] <= t < min(b, CUT[shot][1]) or t < a - .07: continue
        while max(sum(glyph(w, sz, INK)[1] for w, *_ in l) + .24 * sz * (len(l) - 1) for l in lines) > 968: sz -= 2
        for i, l in enumerate(lines):
            x = 540 - (sum(glyph(w, sz, INK)[1] for w, *_ in l) + .24 * sz * (len(l) - 1)) / 2
            for w, t0, hot in l:
                g, gw = glyph(w, sz, BLUE if hot else INK); u = (t - t0 + .07) / .24
                if u > 0:
                    k = .72 + .28 * back(u); q = g if k == 1 else g.resize((max(1, int(g.width * k)), max(1, int(g.height * k))), Image.BICUBIC)
                    if u < .35: q = q.copy(); q.putalpha(q.getchannel('A').point(lambda v: int(v * max(0, u) / .35)))
                    im.paste(q, (int(x + gw / 2 - q.width / 2), int(y + i * sz * 1.06 + g.height / 2 - q.height / 2 + 26 * (1 - eo(u)))), q)
                x += gw + .24 * sz
    if t > LOGO: endcard(im, t)
    return im
def endcard(im, t):
    def put(g, y, t0):
        u = (t - t0) / .35
        if u > 0: k = .8 + .2 * back(u); q = g if u >= 1 else g.resize((int(g.width * k), int(g.height * k)), Image.BICUBIC); im.paste(q, (540 - q.width // 2, int(y + g.height / 2 - q.height / 2)), q)
    put(glyph('Timbro', 168, INK)[0], 560, at('Timbro.') + .12)
    for i, (s, w) in enumerate((('Loyalty cards', 'Loyalty'), ('for coffee shops', 'for'))): put(glyph(s, 66, INK, 'archivo-800')[0], 770 + i * 74, at(w, s0['end']))
    g, w = glyph('30 days free', 56, WHITE, 'archivo-800'); p = Image.new('RGBA', (int(w + 110) * 2, 240), (0, 0, 0, 0)); ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, 239), 120, fill=(43, 47, 255, 255)); p = p.resize((p.width // 2, 120), Image.LANCZOS); p.alpha_composite(g, (35, 20)); put(p, 960, at('shops.') + .3)
    put(glyph('Comment TIMBRO', 50, INK, 'archivo-800')[0], 1100, at('shops.') + .55)
YY, XX = np.mgrid[0:240, 0:135] * 8 + 4.
def blob(x, y, r, soft=90): return np.clip((r - np.hypot(XX - x, YY - y)) / soft + .5, 0, 1)
def colour(t):
    """1 = colour, 0 = grey; a small map that is scaled up"""
    if t < s0['drain'] + .25: return None
    if t < s0['alone']: return np.full(XX.shape, 1 - io((t - s0['drain'] - .25) / .95))
    if t < s0['reason']: return np.zeros(XX.shape)
    if t < s0['scan']: return blob(800, 1290, -60 + 2300 * eo((t - STAMP2) / .75) if t > STAMP2 else -60, 160)
    if t < s0['refill'] or t > HOPS[3] + 1: return None
    m = np.zeros(XX.shape)
    for x, h in zip((95, 385, 690, 985), HOPS):
        if t > h: m = np.maximum(m, blob(x, 1330, 430 * back((t - h) / .3), 110))
    if t > HOPS[3]: m = np.maximum(m, blob(985, 1330, 2300 * io((t - HOPS[3]) / .55), 200))
    return m
def picture(t, src=None):
    n = next(k for k, (a, b) in CUT.items() if a <= t + 1e-6 < b); d = f'frames/{n}'; i = round((t - s0[n]) * FPS); i = i if src else min(i, len([f for f in os.listdir(d) if f[0] == '0']) - 1)
    im = Image.open(src or f'{d}/{i:04d}.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 60, 2)); m = colour(t)
    if m is not None:
        a = np.asarray(im, np.float32); g = (a @ np.array([.36, .52, .12], np.float32))[..., None]; g = g * np.array([1.0, .975, .94], np.float32) * .96 + a * .05; k = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((1080, 1920), Image.BICUBIC), np.float32)[..., None] / 255
        im = Image.fromarray(np.clip(a * k + g * (1 - k), 0, 255).astype(np.uint8))
    for h in [STAMP2, LOGO]:                                                    # the stamps make the picture jump a little
        if h <= t < h + .25: j = 14 * math.exp(-14 * (t - h)) * math.cos(60 * (t - h)); im = ImageChops.offset(im.resize((1112, 1977), Image.BICUBIC).crop((16, 28, 1096, 1948)), 0, 0) if False else im.transform(im.size, Image.AFFINE, (1, 0, 0, 0, 1, j), Image.BICUBIC) if j < 0 else im.transform(im.size, Image.AFFINE, (1, 0, 0, 0, (1920 - j) / 1920, 0), Image.BICUBIC)
    return im
# --- sound -------------------------------------------------------------------------------------------------------------------------
db = lambda x: 10 ** (x / 20)
def load(p, pitch=1.):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate=44100*{pitch},aresample={SR}' if pitch != 1 else f'aresample={SR}', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
def rms(x): m = np.sqrt((x.mean(1)[:len(x) // 2400 * 2400].reshape(-1, 2400) ** 2).mean(1)); m = m[m > m.max() * .08]; return np.sqrt((m ** 2).mean())
def mix():
    n = int(END * SR); v = load('audio/voice-en.mp3'); v *= db(-17) / rms(v); vo = np.zeros((n, 2), np.float32); i = int(LEAD * SR); vo[i:i + len(v)] = v[:n - i]
    m = load('audio/music.mp3'); m *= db(-22) / rms(m[13 * SR:29 * SR]); on = int((np.argmax(np.abs(m[12 * SR:]).max(1) > .12) / SR + 12) * SR)
    x = m[:, 0]; ref = x[24 * SR:28 * SR:8]; lag = max(range(int(4.0 * SR), int(4.6 * SR), 8), key=lambda q: float(np.dot(ref, x[24 * SR - q:28 * SR - q:8]))); bar = lag / 2; print('two bars', lag / SR, 'music enters', on / SR)
    out = np.zeros((n, 2), np.float32); stop = int((s0['drain'] + .12) * SR); a = int(on + bar * 2); out[:stop] = m[a:a + stop]; out[:480] *= np.linspace(0, 1, 480)[:, None]        # full bar: the groove
    k = int(.75 * SR); pos = a + stop + np.cumsum(np.linspace(1, .08, k) ** 1.5); out[stop:stop + k] = m[pos.astype(int)] * np.linspace(1, .1, k)[:, None]                             # the clock spins: the record stops
    st = int((STAMP2 - .02) * SR); j = int(29.0 * SR); xf = 2400; r = np.linspace(0, 1, xf)[:, None]; mm = np.concatenate([m[on:j], m[j:j + xf] * (1 - r) + m[j - lag:j - lag + xf] * r, m[j - lag + xf:]])
    mm = mm[:n - st]; out[st:st + len(mm)] += mm; f = int(1.1 * SR); out[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.3
    e = np.abs(vo).max(1); k = 480; e = e[:n // k * k].reshape(-1, k).max(1); s = np.zeros_like(e); q = 0
    for i, w in enumerate(e > .02): q += (w - q) * (.35 if w else .035); s[i] = q
    out *= db(-5 * np.interp(np.arange(n), np.arange(len(s)) * k, s))[:, None]; fx = np.zeros((n, 2), np.float32)
    h0, h1 = int((s0['drain'] + 1.0) * SR), int(s0['reason'] * SR); t = np.arange(h1 - h0) / SR; hum = (np.sin(2 * np.pi * 100 * t) + .6 * np.sin(2 * np.pi * 200 * t + .4) + .35 * np.sin(2 * np.pi * 300 * t) + .15 * np.sin(2 * np.pi * 500 * t)) * (1 + .12 * np.sin(2 * np.pi * 1.3 * t)); fx[h0:h1] += (hum * db(-33) * np.minimum(1, t / .5) * np.minimum(1, (t[-1] - t) / .12))[:, None]   # the fridge
    D, A = s0['drain'], s0['alone']; seat = s0['full'] + rel('full', 'stool.') - .12
    S = [('cup', seat, -13, .6, 1), ('cup', seat + .16, -15, .6, 1.12), ('whoosh', D + .02, -15, 1.3, 1.1)] + [('page', D + .12 + .17 * i, -19, .3, 1.25 + .1 * i) for i in range(4)] + [('clock', D + 1.25, -17, s0['reason'] - D - 1.3, 1), ('whoosh', STAMP2 - .35, -17, .4, 1.4), ('stamp', STAMP2, -6, 1.2, .8), ('chime', STAMP2 + .05, -20, 1.5, 1.1),
      ('whoosh', at('phone.') - .4, -20, .7, 1.3), ('beep', at('scan.') + .1, -13, .5, 1), ('chime', at('scan.') + .45, -19, 1.4, 1), ('cup', at('coffee,') + .1, -13, .8, 1), ('stamp', at('two') + .06, -9, .8, 1), ('stamp', at('stamps.') + .1, -8, 1, 1.12), ('chime', at('stamps.') + .16, -17, 1.6, 1.12),
      ('buzz', at('reminds') - .22, -15, .55, 1), ('bell', at('reminds') - .1, -15, 1.6, 1.15)] + [x for i, h in enumerate(sorted(HOPS)) for x in (('stamp', h, -15, .5, 1.3 + .08 * i), ('cup', h + .08, -13, .7, 1 + .09 * i))] + [('whoosh', LOGO - .4, -20, .4, 1.4), ('stamp', LOGO, -6, 1.4, .8), ('bell', at('shops.') + .3, -20, 1.8, 1)]
    for name, t0, lv, sec, p in S:
        x = load(f'../three-shops/audio/sfx/{name}.mp3', p); o = np.argmax(np.abs(x).max(1) > np.abs(x).max() * .06); x = x[max(0, o - 200):][:int(sec * SR)]; x *= db(lv) / max(1e-6, np.abs(x).max()); f = min(len(x), int(.12 * SR if sec > .6 else .03 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]; i = max(0, int(t0 * SR)); x = x[:max(0, n - i)]; fx[i:i + len(x)] += x
    q = (e > .02).repeat(k); L = len(q); print('voice over the rest while speaking: %.1f dB' % (20 * np.log10(np.sqrt((vo[:L][q] ** 2).mean()) / np.sqrt(((out + fx)[:L][q] ** 2).mean()))))
    os.makedirs('out', exist_ok=True); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14.5:TP=-1.3:LRA=11', '-ar', str(SR), 'out/mix.wav'], input=(vo + out + fx).astype(np.float32).tobytes(), check=True)
if __name__ == '__main__':
    A = sys.argv
    if '--still' in A: i = A.index('--still'); t = round(float(A[i + 1]) * FPS) / FPS; words(picture(t, A[i + 3] if len(A) > i + 3 else None), t).save(A[i + 2], quality=94); sys.exit()
    if '--cover' in A:                                                          # scene.py cover_full cover_empty --pct 100 --samples 24 --at 0 out : packed on the right, empty and grey on the left
        a, b = [Image.open(f'out/cover_{k}-0.00.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 50, 2)) for k in ('empty', 'full')]
        g = np.asarray(a, np.float32) @ np.array([.36, .52, .12], np.float32); g = Image.fromarray(np.clip(g[..., None] * np.array([1., .975, .94]) * .98, 0, 255).astype(np.uint8)); x = np.arange(1080)[None, :] + (np.arange(1920)[:, None] - 1100) * .10; k = Image.fromarray((np.clip((x - 540) / 2 + .5, 0, 1) * 255).astype(np.uint8)); im = Image.composite(b, g, k)
        for i, (w, c) in enumerate((('Packed at 8.', INK), ('Empty at 3?', BLUE))): q, _ = glyph(w, 136, c); im.paste(q, (540 - q.width // 2, 250 + i * 146), q)
        im.save(A[A.index('--cover') + 1]); sys.exit()
    mix()
    if '--audio' in A: sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', 'out/mix.wav', '-t', str(END), '-vf', 'noise=alls=3:allf=t', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'out/three-oclock.mp4'], stdin=subprocess.PIPE)
    for i in range(round(END * FPS)): ff.stdin.write(words(picture(i / FPS), i / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0; print('done')
