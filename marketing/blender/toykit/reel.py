# Words that pop in with the voice, end card, sound mix and encoding, shared by the 3D reels that use toykit.
# A film's finish.py fills in C and calls reel.main(C).   [--still T OUT.jpg [IMG]] [--audio] [--cover IMG OUT.png]
import sys, os, subprocess, math
import numpy as np; from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cut import *
KIT = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(KIT, '..', 'three-shops', 'audio', 'sfx')
SR = 48000; INK, WHITE = (22, 21, 28), (255, 255, 255); io = lambda x: (lambda c: c * c * (3 - 2 * c))(max(0., min(1., x))); eo = lambda x: 1 - (1 - max(0., min(1., x))) ** 4
back = lambda x: (lambda c: 1 + 2.4 * (c - 1) ** 3 + 1.4 * (c - 1) ** 2)(max(0., min(1., x)))
s0 = {k: v[0] for k, v in CUT.items()}; LOGO = s0['end'] + .28
# words: (from, until, y, size, lines); each word is "text@spoken word", * = blue
_cur = {}
def ph(shot, y, size, *lines, end=None):
    """each word is looked up after the one before it, also across phrases of the same shot (a second "the" is never the first one)"""
    out = []; q = _cur.get(shot, s0[shot] - .01)
    for l in lines:
        row = []
        for w in l.split(): s, k = w.split('@'); a = at(k, q); q = a + .01; row.append((s.replace('_', ' ').lstrip('*'), a, w[0] == '*'))
        out.append(row)
    _cur[shot] = q; return (shot, y, size, out, end)
_F = {}
def font(sz, n='archivo-800-wide'): return _F.setdefault((sz, n), ImageFont.truetype(f'{KIT}/fonts/{n}.ttf', sz))
_G = {}
def glyph(s, sz, c, n='archivo-800-wide'):
    if (s, sz, c, n) not in _G:
        tr = -.035 * sz; f = font(sz, n); w = sum(f.getlength(ch) + tr for ch in s) - tr; im = Image.new('RGBA', (int(w) + 40, int(sz * 1.5)), c + (0,)); d = ImageDraw.Draw(im); x = 20
        for a, b in zip(s, s[1:] + ' '): d.text((x, sz * 1.1), a, font=f, fill=c + (255,), anchor='ls'); x += (f.getlength(a + b) - f.getlength(b) if b != ' ' else f.getlength(a)) + tr
        _G[(s, sz, c, n)] = (im, w)
    return _G[(s, sz, c, n)]
TOP = 272                                                                      # Instagram's own buttons cover the first 269 px (marketing/instagram/STYLE.md)
def words(C, im, t):
    for shot, y, sz, lines, end in C['words']:
        y = max(y, TOP)
        ink, hotc = C['ink'].get(shot, C['ink'][None])
        a = lines[0][0][1]; b = end or CUT[shot][1]
        if not s0[shot] <= t < min(b, CUT[shot][1]) or t < a - .07: continue
        while max(sum(glyph(w, sz, INK)[1] for w, *_ in l) + .24 * sz * (len(l) - 1) for l in lines) > 968: sz -= 2
        for i, l in enumerate(lines):
            x = 540 - (sum(glyph(w, sz, INK)[1] for w, *_ in l) + .24 * sz * (len(l) - 1)) / 2
            for w, t0, hot in l:
                g, gw = glyph(w, sz, hotc if hot else ink); u = (t - t0 + .07) / .24
                if u > 0:
                    k = .72 + .28 * back(u); q = g if k == 1 else g.resize((max(1, int(g.width * k)), max(1, int(g.height * k))), Image.BICUBIC)
                    if u < .35: q = q.copy(); q.putalpha(q.getchannel('A').point(lambda v: int(v * max(0, u) / .35)))
                    im.paste(q, (int(x + gw / 2 - q.width / 2), int(y + i * sz * 1.06 + g.height / 2 - q.height / 2 + 26 * (1 - eo(u)))), q)
                x += gw + .24 * sz
    for shot, y, sz, s, w0 in C.get('small', ()):
        if s0[shot] <= t < CUT[shot][1] and t > w0: g = glyph(s, sz, C['ink'].get(shot, C['ink'][None])[0], 'archivo-800')[0]; im.paste(g, (540 - g.width // 2, y), g)
    if t > LOGO: endcard(C, im, t)
    return im
def endcard(C, im, t):
    ink = C['ink'].get('end', C['ink'][None])[0]; last = C['last']
    def put(g, y, t0):
        u = (t - t0) / .35
        if u > 0: k = .8 + .2 * back(u); q = g if u >= 1 else g.resize((int(g.width * k), int(g.height * k)), Image.BICUBIC); im.paste(q, (540 - q.width // 2, int(y + g.height / 2 - q.height / 2)), q)
    put(glyph('Timbro', 168, ink)[0], 560, at('Timbro.') + .12)
    for i, (s, w) in enumerate(C['tag']): put(glyph(s, 66, ink, 'archivo-800')[0], 770 + i * 74 - C.get('up', 0) * 2 // 5, at(w, s0['end']))
    g, w = glyph(C.get('free', '30 days free'), 56, C.get('pill', (0, WHITE))[1], 'archivo-800'); p = Image.new('RGBA', (int(w + 110) * 2, 240), (0, 0, 0, 0)); ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, 239), 120, fill=C.get('pill', ((43, 47, 255, 255),))[0]); p = p.resize((p.width // 2, 120), Image.LANCZOS); p.alpha_composite(g, (35, 20)); put(p, 960 - C.get('up', 0) * 2 // 3, at(last) + .3)
    if C.get('cta', 1): put(glyph(C.get('cta', 'Comment TIMBRO'), 50, ink, 'archivo-800')[0], 1100 - C.get('up', 0), at(last) + .55)
FR, SUF = globals().get('FRAMES', 'frames'), globals().get('SUF', '')         # another language: own folder for the shots with text in the picture, the rest is shared
def fdir(n): return f'{FR}/{n}' if os.path.isdir(f'{FR}/{n}') else f'frames/{n}'
def picture(C, t, src=None):
    n = next(k for k, (a, b) in CUT.items() if a <= t + 1e-6 < b); i = round((t - s0[n]) * FPS)
    im = Image.open(src or f'{fdir(n)}/{i:04d}.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 60, 2))
    if n in C['shade']: im = shade(im, *C['shade'][n])
    for h, a in C['hits']:                                                      # the stamps make the picture jump a little
        if h <= t < h + .5: q = a * math.exp(-11 * (t - h)); k = 1 - .036 * q; im = im.transform(im.size, Image.AFFINE, (k, 0, 540 * (1 - k), 0, k, 960 * (1 - k) + 13 * q * math.cos(55 * (t - h))), Image.BICUBIC)
    return im
def shade(im, c, a=.6, h=760):
    """a soft dark veil from the top, so the words stay readable"""
    y = np.clip(1 - np.arange(1920) / h, 0, 1); m = Image.fromarray(np.repeat((255 * a * (y * y * (3 - 2 * y)) ** .7).astype(np.uint8)[:, None], 1080, 1)); return Image.composite(Image.new('RGB', im.size, c), im, m)
db = lambda x: 10 ** (x / 20)
def load(p, pitch=1.):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate=44100*{pitch},aresample={SR}' if pitch != 1 else f'aresample={SR}', '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
def rms(x): m = np.sqrt((x.mean(1)[:len(x) // 2400 * 2400].reshape(-1, 2400) ** 2).mean(1)); m = m[m > m.max() * .08]; return np.sqrt((m ** 2).mean())
def mix(C):
    """C['music'] = [(film second, music second, dB)]: from that second on the music plays from there, with a short crossfade"""
    n = int(END * SR); v = load(C.get('voice', 'audio/voice-en.mp3')); v *= db(-17) / rms(v); vo = np.zeros((n, 2), np.float32); i = int(LEAD * SR); vo[i:i + len(v)] = v[:n - i]
    m = load('audio/music.mp3'); m *= db(-22) / rms(m[12 * SR:28 * SR]); out = np.zeros((n, 2), np.float32); xf = int(.06 * SR); P = C['music'] + [(END, 0, 0)]
    for (a, q, g), (b, _, _) in zip(P, P[1:]):
        a, b, q = int(a * SR), int(b * SR), int(q * SR); L = min(b - a + xf, n - a, len(m) - q); s = m[q:q + L] * db(g)
        if a > 0: s[:xf] *= np.linspace(0, 1, xf)[:, None]
        if b < n: s[-xf:] *= np.linspace(1, 0, xf)[:, None]
        out[a:a + L] += s
    out[:480] *= np.linspace(0, 1, 480)[:, None]; f = int(.7 * SR); out[-f:] *= np.linspace(1, 0, f)[:, None]
    e = np.abs(vo).max(1); k = 480; e = e[:n // k * k].reshape(-1, k).max(1); s = np.zeros_like(e); q = 0
    for i, w in enumerate(e > .02): q += (w - q) * (.35 if w else .035); s[i] = q
    out *= db(-5 * np.interp(np.arange(n), np.arange(len(s)) * k, s))[:, None]; fx = np.zeros((n, 2), np.float32)
    for name, t0, lv, sec, p in C['sfx']:
        x = load(f'audio/sfx/{name}.mp3' if os.path.exists(f'audio/sfx/{name}.mp3') else f'{SFX}/{name}.mp3', p); o = np.argmax(np.abs(x).max(1) > np.abs(x).max() * .06); x = x[max(0, o - 200):][:int(sec * SR)]; x *= db(lv) / max(1e-6, np.abs(x).max()); f = min(len(x), int(.12 * SR if sec > .6 else .03 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]; i = max(0, int(t0 * SR)); x = x[:max(0, n - i)]; fx[i:i + len(x)] += x
    q = (e > .02).repeat(k); L = len(q); print('voice over the rest while speaking: %.1f dB' % (20 * np.log10(np.sqrt((vo[:L][q] ** 2).mean()) / np.sqrt(((out + fx)[:L][q] ** 2).mean()))))
    os.makedirs('out', exist_ok=True); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14.5:TP=-1.3:LRA=11', '-ar', str(SR), f'out/mix{SUF}.wav'], input=(vo + out + fx).astype(np.float32).tobytes(), check=True)
def main(C):
    A = sys.argv
    if '--still' in A: i = A.index('--still'); t = round(float(A[i + 1]) * FPS) / FPS; words(C, picture(C, t, A[i + 3] if len(A) > i + 3 else None), t).save(A[i + 2], quality=94); return
    if '--cover' in A:
        i = A.index('--cover'); im = Image.open(A[i + 1]).convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 50, 2)); c = C['cover']; im = shade(im, *c['shade']) if c.get('shade') else im; y = c['y']
        for s, col in c['lines']:
            sz = c['size']
            while glyph(s, sz, col)[1] > 950: sz -= 2
            q = glyph(s, sz, col)[0]; im.paste(q, (540 - q.width // 2, y), q); y += int(sz * 1.08)
        im.save(A[i + 2]); return
    miss = [f'{k}/{i:04d}' for k in CUT for i in range(count(k)) if not os.path.exists(f'{fdir(k)}/{i:04d}.jpg')]
    if '--audio' not in A: assert not miss, ('frames missing', len(miss), miss[:5])
    mix(C)
    if '--audio' in A: return
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', f'out/mix{SUF}.wav', '-t', str(END), '-vf', 'noise=alls=3:allf=t', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'out/film{SUF}.mp4'], stdin=subprocess.PIPE)
    for i in range(round(END * FPS)): ff.stdin.write(words(C, picture(C, i / FPS), i / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0; print('done')
