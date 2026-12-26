# Frames + words + end card + sound -> out/dominoes-LANG.mp4.   python3 finish.py en [--still 3.2 OUT.png [FRAME.jpg]]   (cover: scene.py LANG --fstop 8 --pct 100 --at 3.62 out/cover-LANG-%.2f.jpg)
# The sound is all made here: every domino plays the next note of a scale on a marimba.
import sys, os, subprocess, math
import numpy as np; from PIL import Image, ImageDraw, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); from timing import *
L = sys.argv[1]; END = 12.0; SR = 48000; BLUE = (43, 47, 255); INK = (10, 10, 12)
P = {k: Image.open(f'out/type/{L}-{k}.png').convert('RGBA') for k in 'a1 a2 b1 b2 name line pill url'.split()}
cl = lambda x: max(0., min(1., x)); eo = lambda x: 1 - (1 - cl(x)) ** 4; io = lambda x: (lambda c: c * c * (3 - 2 * c))(cl(x))
def put(im, k, x, y, u, v=1., rise=30):
    if u <= 0 or v <= 0: return
    g = P[k]
    if u * v < 1: g = g.copy(); g.putalpha(g.getchannel('A').point(lambda a: int(a * u * v)))
    x = (1080 - g.width) // 2 if x is None else x; im.paste(g, (int(x), int(y + rise * (1 - u))), g)
def disc(im, x, y, r, c, ring=0.):
    S = 2; b = Image.new('L', (1080 * S, 1920 * S), 0); d = ImageDraw.Draw(b); d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255); im.paste(c, (0, 0), b.resize((1080, 1920), Image.LANCZOS))
    if ring > 0: b = Image.new('L', b.size, 0); q = r * .68; ImageDraw.Draw(b).ellipse([(x - q) * S, (y - q) * S, (x + q) * S, (y + q) * S], outline=int(230 * ring), width=int(r * .075 * S)); im.paste((255, 255, 255), (0, 0), b.resize((1080, 1920), Image.LANCZOS))
W0 = END3D - .45                                                    # the blue stamp covers the picture, then shrinks into the logo
def picture(t, src=None):
    if t < END3D:
        im = Image.open(src or f'frames/{L}/{min(round(t * FPS), round(END3D * FPS) - 1):04d}.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4, 50, 2))
        k = round(95 * (1 - io((t - 3.1) / 1.5)))                          # early on the phone stands high: lower the picture so the words stay clear of it
        if k: top = im.crop((0, 0, 1080, 40)).resize((1080, 40 + k), Image.BICUBIC); low = im.crop((0, 40, 1080, 1920 - k)); im.paste(top, (0, 0)); im.paste(low, (0, 40 + k))
        v = 1 - io((t - 4.75) / .2); put(im, 'a1', 56, 175, 1, v); put(im, 'a2', 56, 277, eo((t - HIT[0]) / .4), v)
        put(im, 'b1', 56, 175, eo((t - LAND - .1) / .4)); put(im, 'b2', 56, 277, eo((t - REWARD - .1) / .4))
        if t > W0: disc(im, 400, 1030, 1500 * io((t - W0) / .42), BLUE)
        return im
    im = Image.new('RGB', (1080, 1920), INK); u = eo((t - END3D) / .6); disc(im, 540, 1000 + (650 - 1000) * u, 1500 + (112 - 1500) * u, BLUE, cl((t - END3D - .3) / .25))
    put(im, 'name', None, 800, eo((t - 8.85) / .45)); put(im, 'line', None, 1010, eo((t - 9.1) / .45)); put(im, 'pill', None, 1190, eo((t - 9.33) / .45)); put(im, 'url', None, 1330, eo((t - 9.55) / .45)); return im
def sound():
    n = int(END * SR); out = np.zeros((n + SR * 3, 2)); rng = np.random.default_rng(3); f = lambda m: 440 * 2 ** ((m - 69) / 12)
    def add(x, at, g, pan=0.): i = int(at * SR); x = x[:len(out) - i]; out[i:i + len(x), 0] += x * g * (1 - max(0, pan)); out[i:i + len(x), 1] += x * g * (1 + min(0, pan))
    def marimba(m, sec=1.2): t = np.arange(int(sec * SR)) / SR; q = f(m); return (np.sin(2*np.pi*q*t) * np.exp(-t * 4.5) + .28 * np.sin(2*np.pi*q*3.93*t) * np.exp(-t * 17) + .1 * np.sin(2*np.pi*q*9.6*t) * np.exp(-t * 45)) * np.minimum(1, t * 900)
    def bass(m, sec=.55): t = np.arange(int(sec * SR)) / SR; q = f(m); return (np.sin(2*np.pi*q*t) + .35 * np.sin(4*np.pi*q*t) + .12 * np.sin(6*np.pi*q*t)) * np.exp(-t * 5) * np.minimum(1, t * 300) * np.minimum(1, (sec - t) * 40)
    def clack(p): t = np.arange(int(.09 * SR)) / SR; return (rng.normal(0, 1, len(t)) * np.exp(-t * 220) * .5 + np.sin(2*np.pi*1150*p*t) * np.exp(-t * 75) + .6 * np.sin(2*np.pi*2380*p*t) * np.exp(-t * 110)) * np.minimum(1, t * 3000)
    def shaker(): t = np.arange(int(.07 * SR)) / SR; return np.diff(rng.normal(0, 1, len(t) + 1)) * np.exp(-t * 60) * np.minimum(1, t * 400)
    def slide(sec): t = np.arange(int(sec * SR)) / SR; x = np.convolve(rng.normal(0, 1, len(t)), np.ones(24) / 24, 'same'); x = np.convolve(x, np.hanning(40) / 20, 'same'); return x * np.sin(np.pi * t / sec) ** .7
    E = STEP; K = 2 * STEP
    for i, m in enumerate([48, 55, 48]): add(bass(m), i * K, .34)                                      # intro, three beats, the cup slides
    add(slide(1.7), .25, .16, -.3); add(clack(.62), HIT[0], .5)
    for i, m in enumerate([72, 74, 76, 77, 79, 81, 83, 84]):                                           # one note per domino
        add(marimba(m), HIT[i], .36 + .012 * i); add(clack(.9 + .02 * i), HIT[i], .3, (i - 4) / 20); add(shaker(), HIT[i], .05)
        if i % 2 == 0: add(bass([48, 53, 55, 55][i // 2]), HIT[i], .34)
    add(clack(.7), LAND, .55); add(bass(48, .8), LAND, .4)
    for j, m in enumerate([79, 84, 88, 91]): add(marimba(m, 1.6), REWARD + .06 * j, .26)               # reward
    add(slide(.7), CUP2 - .05, .13, .4); g = REWARD - REWARD % E + E                                   # then a small groove until the end
    chords = [(48, [64, 67, 72]), (45, [64, 69, 72]), (53, [65, 69, 72]), (55, [67, 71, 74])]; s = 6.0; k = 0
    while s + k * E < 10.6:
        t = s + k * E; b, c = chords[(k // 4) % 4]
        if k % 4 in (0, 3): add(bass(b), t, .34)
        add(marimba(c[[0, 2, 1, 2][k % 4]] + 12, .9), t, .17, .25 if k % 2 else -.25); add(shaker(), t, .055 if k % 2 else .03); k += 1
    add(bass(36, .9), W0 + .4, .55); add(clack(.5), W0 + .4, .5)                                       # the stamp
    for j, m in enumerate([60, 67, 72, 76, 84]): add(marimba(m, 1.9), s + k * E + .03 * j, .24)
    add(bass(36, 1.3), s + k * E, .4); wet = np.zeros_like(out)
    for d, a in ((.031, .22), (.047, .18), (.071, .13), (.113, .09)): i = int(d * SR); wet[i:] += out[:-i, ::-1] * a
    x = (out + wet)[:n]; fade = int(.35 * SR); x[-fade:] *= np.linspace(1, 0, fade)[:, None]; p = f'out/{L}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), p], input=(x * .5).astype(np.float32).tobytes(), check=True); return p
if '--still' in sys.argv: i = sys.argv.index('--still'); picture(float(sys.argv[i + 1]), sys.argv[i + 3] if len(sys.argv) > i + 3 else None).save(sys.argv[i + 2]); sys.exit()
a = sound()
if '--audio' in sys.argv: sys.exit()
ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', a, '-t', str(END), '-vf', 'noise=alls=3:allf=t', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'out/dominoes-{L}.mp4'], stdin=subprocess.PIPE)
for i in range(round(END * FPS)): ff.stdin.write(picture(i / FPS).tobytes())
ff.stdin.close(); assert ff.wait() == 0; print('done', L)
