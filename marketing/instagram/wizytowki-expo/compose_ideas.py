# "If I went to a trade fair tomorrow": the Wallet business card in three ideas, built like the Milan
# restaurant reel (hook, 1 2 3, one idea per part with its number, a punchline, Comment TIMBRO).
# Reuses the 3D frames, phone screens and cards of compose.py (same folder), retimed to a new voice
# (ideas.json, voice-ideas-en.mp3).
#   python3 compose_ideas.py          → reel-expo-ideas-en.mp4      (python3 compose_ideas.py 3 12 … for stills)
import numpy as np
import os, sys, json, subprocess, math, importlib.util
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('expo', os.path.join(HERE, 'compose.py')); X = importlib.util.module_from_spec(spec); spec.loader.exec_module(X)
from compose import kinetic, small, scrim, grade, F, K, B, M as MED, ease, pop, W, H, FPS, BLUE, NAVY, INK, WHITE
J = json.load(open(os.path.join(HERE, 'ideas.json'))); s = J['starts']; DUR = J['duration']
VOICE = os.path.join(HERE, 'voice-ideas-en.mp3')
YEL = (255, 210, 63)

def remap(t, a, b, oa, ob):
    """The moment of the old film (oa..ob) shown at new time t (a..b)."""
    return oa + (ob - oa) * max(0., min(1., (t - a) / (b - a)))
def shot(t, a, b, oa, ob):
    return scrim(X.frame(round(remap(t, a, b, oa, ob) * FPS)))
def screen_at(t, a, b, oa, ob):
    return X.screen(remap(t, a, b, oa, ob))
def numchip(im, n, t, t0, y=118):
    """The idea's number in a blue square, top left, as in the Milan reel."""
    k = pop((t - t0) / .35)
    if k <= .01: return
    d = ImageDraw.Draw(im, 'RGBA'); s_ = 52 * k; cx, cy = W / 2, y
    d.rounded_rectangle((cx - s_, cy - s_, cx + s_, cy + s_), 28, fill=BLUE)
    d.text((cx, cy), str(n), font=F(K, max(1, int(76 * k))), fill=WHITE, anchor='mm')
def panel(im, t, t0, calc, big, unit, y=1180, count=None):
    """A white panel: a line of working, the big number (counting up when count is given), a word under it."""
    if t < t0: return
    d = ImageDraw.Draw(im, 'RGBA'); k = ease((t - t0) / .35); o = (1 - k) * 60
    d.rounded_rectangle((70, y - 40 + o, W - 70, y + 360 + o), 44, fill=(255, 255, 255, int(240 * k)))
    d.text((W / 2, y + o), calc, font=F(B, 46), fill=(90, 92, 110, int(255 * k)), anchor='ma')
    if count is not None: big = f'{int(round(count * ease((t - t0 - .4) / 1.2)))}'
    d.text((W / 2, y + 80 + o), big, font=F(K, 170), fill=BLUE + (int(255 * k),), anchor='ma')
    d.text((W / 2, y + 285 + o), unit, font=F(K, 44), fill=INK + (int(255 * k),), anchor='ma')

def make(t):
    # ---- hook: down the aisle to the stand, then the paper cards go
    if t < s[2] - .1:
        if t < s[1]:
            im = shot(t, 0, s[1], 0, 3.4)
            kinetic(im, ['IF I WENT TO', 'A *TRADE FAIR*', 'TOMORROW'], .1, t, y=230, size=96, hold=2.4)
            kinetic(im, ["I WOULDN'T PRINT", 'A SINGLE', '*BUSINESS CARD*'], 2.45, t, y=230, size=90)
        else:
            im = shot(t, s[1], s[2] - .1, 3.4, 5.7)
            kinetic(im, ['AND PEOPLE WOULD', 'STILL *KEEP MY NUMBER*'], s[1], t, y=230, size=84)
    # ---- 1 2 3
    elif t < s[3]:
        im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im, 'RGBA')
        for i in range(3):
            t0 = s[2] + .3 + i * .3
            if t < t0: continue
            k = pop((t - t0) / .35); cx = 230 + i * 310; z = 120 * k
            d.rounded_rectangle((cx - z, 760 - z * 1.2, cx + z, 760 + z * 1.2), 40, fill=WHITE if i else BLUE)
            d.text((cx, 760), str(i + 1), font=F(K, max(1, int(200 * k))), fill=BLUE if i else WHITE, anchor='mm')
        kinetic(im, ['*3* REASONS'], s[2] + .1, t, y=1120, size=130)
    # ---- 1. it can't get lost
    elif t < s[3] + 3.3:
        im = shot(t, s[3], s[3] + 3.3, 6.35, 8.97); numchip(im, 1, t, s[3])
        kinetic(im, ["IT CAN'T", 'GET *LOST*'], s[3] + .05, t, y=230, size=110, hold=s[4] + .2)
        if t > s[4] + .25: kinetic(im, ['THEY *SCAN* MY QR'], s[4] + .25, t, y=230, size=96)
    elif t < s[5]:
        im = X.blurred(8.9)
        if t < s[4] + 5.5:
            X.phone(im, t, s[3] + 3.3, scr=screen_at(t, s[3] + 3.3, s[4] + 5.5, 8.97, 12.5))
            kinetic(im, ['*5 SECONDS* LATER', "IT'S IN THEIR WALLET"], s[3] + 3.4, t, y=90, size=80)
        else:
            X.phone(im, t, 0, scr=screen_at(t, s[4] + 5.5, s[5], 12.6, 15.6))
            kinetic(im, ['NEXT TO THEIR', '*BOARDING PASSES*'], s[4] + 5.5, t, y=90, size=86)
    elif t < s[6] - .1:
        im = X.blurred(20.6); X.phone(im, t, 0, scr=screen_at(t, s[5], s[6] - .1, 23.2, 28.9))
        kinetic(im, ['CALL. EMAIL.', '*SAVE CONTACT.*'], s[5] + .05, t, y=90, size=86, hold=s[5] + 3.4)
        if t > s[5] + 3.5: kinetic(im, ['ONE TAP.', '*NO APP.*'], s[5] + 3.5, t, y=90, size=90)
    # ---- 2. it never goes out of date
    elif t < s[8] - .1:
        im = Image.new('RGB', (W, H), NAVY); numchip(im, 2, t, s[6] - .05)
        kinetic(im, ['IT NEVER GOES', '*OUT OF DATE*'], s[6] + .05, t, y=230, size=96, hold=s[7] - .1)
        if t < s[7]:
            k = ease((t - s[6] - .4) / .5)
            if k > 0:
                c = X.cardimg('timbro', 560).copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * k)))
                c = c.rotate(-4 + 2 * math.sin(t * 1.3), expand=True, resample=Image.BICUBIC); im.paste(c, (int(W / 2 - c.width / 2), int(560 + (1 - k) * 80)), c)
        if t > s[7]:
            kinetic(im, ['CHANGE IT *ONCE*'], s[7], t, y=220, size=96)
            kinetic(im, ['EVERY PHONE', '*UPDATES*'], s[7] + 2.6, t, y=370, size=96)
            for i in range(3):
                k = ease((t - s[7] - .1 - i * .12) / .45); x = 70 + i * 330; y = int(720 + (1 - k) * 900)
                if k <= 0: continue
                d = ImageDraw.Draw(im, 'RGBA'); pw, ph = 280, 590
                d.rounded_rectangle((x - 12, y - 12, x + pw + 12, y + ph + 12), 52, fill=(58, 60, 66)); d.rounded_rectangle((x - 8, y - 8, x + pw + 8, y + ph + 8), 48, fill=(0, 0, 0))
                on = t > s[7] + 2.8 + i * .25
                c = X.cardimg('timbro' if on else 'timbro-designer', pw - 24); im.paste(c, (x + 12, y + 70), c)
                if on:
                    a = ease((t - s[7] - 2.8 - i * .25) / .3); d = ImageDraw.Draw(im, 'RGBA')
                    d.rounded_rectangle((x + 10, y + 14, x + pw - 10, y + 62), 16, fill=(245, 245, 247, int(240 * a)))
                    d.text((x + 26, y + 26), 'Timbro · Founder', font=F(B, 22), fill=INK + (int(255 * a),))
            if t > s[7] + 3.4: small(im, 'DESIGNER  →  FOUNDER', s[7] + 3.4, t, 1420, 50, YEL)
            if t > s[7] + 4.2: small(im, 'First year of changes included, then €3 each.', s[7] + 4.2, t, 1520, 34, (200, 205, 235))
    elif t < s[9] - .1:
        im = shot(t, s[8], s[9] - .1, 17.47, 20.6); numchip(im, 2, t, 0)
        kinetic(im, ['WITH *PAPER*?'], s[8] + .05, t, y=230, size=110)
        panel(im, t, s[8] + 1.2, '500 printed, then a new number', '', 'CARDS IN THE BIN', count=300)
    # ---- 3. the whole stand
    elif t < s[11]:
        im = shot(t, s[9] - .1, s[11], 32.54, 39.55); numchip(im, 3, t, s[9] - .05)
        if t < s[10]: kinetic(im, ['THE WHOLE', '*STAND*'], s[9] + .05, t, y=230, size=110)
        else:
            kinetic(im, ['10 PEOPLE,', '*10 CARDS*'], s[10] + .05, t, y=230, size=104)
            kinetic(im, ['SAME DESIGN,', 'OWN NAME AND NUMBER'], s[10] + 1.8, t, y=1600, size=60)
    elif t < s[12] - .1:
        im = grade(X.blurred(39.0), (14, 20, 64), .5); numchip(im, 3, t, 0)
        kinetic(im, ['THE WHOLE TEAM'], s[11], t, y=300, size=96)
        panel(im, t, s[11] + .2, 'Team: up to 10 people', '€59', 'ONCE', y=560)
        if t > s[11] + 1.4:
            small(im, 'Single €12  ·  Company €5 per person (11+)', s[11] + 1.4, t, 1080, 40, WHITE)
            small(im, 'Prices excl. VAT. In your phone within 24 h.', s[11] + 1.6, t, 1150, 34, (200, 205, 235))
    # ---- punchline
    elif t < s[13]:
        im = shot(t, s[12] - .1, s[13], 51.72, 54.1)
        kinetic(im, ['A PAPER CARD', 'GETS *LOST*'], s[12], t, y=230, size=104)
    elif t < s[14] - .1:
        im = X.blurred(54.0); X.phone(im, t, s[13] - .1, scr=screen_at(t, s[13], s[14], 54.0, 55.8))
        kinetic(im, ['A WALLET CARD', 'GETS *KEPT*'], s[13], t, y=90, size=86)
    # ---- Comment TIMBRO
    else:
        im = Image.new('RGB', (W, H), BLUE); d = ImageDraw.Draw(im, 'RGBA'); t0 = s[14]
        d.text((W / 2, 300), 'COMMENT', font=F(K, 100), fill=WHITE, anchor='mm')
        k = pop((t - t0 - .3) / .4)
        d.rounded_rectangle((W / 2 - 400 * k, 400, W / 2 + 400 * k, 620), 40, fill=WHITE)
        if k > .5: d.text((W / 2, 510), 'TIMBRO', font=F(K, int(170 * min(1, k))), fill=BLUE, anchor='mm')
        if t > t0 + 1.0:
            a = ease((t - t0 - 1.0) / .3); d.text((W / 2, 730), "We'll show you your card.", font=F(B, 56), fill=WHITE + (int(255 * a),), anchor='mm')
        for i, name in enumerate(('abit', 'timbro')):
            k2 = pop((t - t0 - 1.6 - i * .2) / .5)
            if k2 <= .01: continue
            c = X.cardimg(name, 360); c = c.resize((max(1, int(c.width * k2)), max(1, int(c.height * k2))))
            c = c.rotate((-7 if i == 0 else 6) + 2 * math.sin(t * 1.2 + i), expand=True, resample=Image.BICUBIC)
            cx = W / 2 + (-150 if i == 0 else 150); cy = 1130 + 10 * math.sin(t * 1.5 + i)
            im.paste(c, (int(cx - c.width / 2), int(cy - c.height / 2)), c)
        if t > t0 + 3.2:
            a = ease((t - t0 - 3.2) / .35); d = ImageDraw.Draw(im, 'RGBA')
            d.rounded_rectangle((200, 1480, W - 200, 1600), 36, fill=(255, 255, 255, int(45 * a)))
            d.text((W / 2, 1540), 'From €12, once.', font=F(K, 58), fill=YEL + (int(255 * a),), anchor='mm')
        d = ImageDraw.Draw(im, 'RGBA'); d.text((W / 2, 1720), 'timbro.witkowskidesign.com', font=F(MED, 38), fill=(220, 225, 255), anchor='mm')
        f = ease((t - DUR + .6) / .6)
        if f > 0: im = Image.blend(im, Image.new('RGB', (W, H), (0, 0, 0)), f)
    return im

# ---------------- sound: ElevenLabs music bed, hall ambience and effects (sfx/), the voice on top ----------------
SR = 44100
def load(name):
    p = name if os.path.isabs(name) else os.path.join(HERE, 'sfx', name + '.mp3')
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def env(points, n):   # gain curve from (time, gain) points, linear in between
    ts, gs = zip(*points); return np.interp(np.arange(n) / SR, ts, gs)[:, None]
def sound(path):
    n = int((DUR + .2) * SR); mix = np.zeros((n, 2), np.float32)
    def put(clip, t, g=1.):
        a = int(t * SR); b = min(n, a + len(clip))
        if 0 <= a < n: mix[a:b] += clip[:b - a] * g
    voice = load(VOICE)[:n]
    # music: quiet, a little lower under the voice, out with the end card
    m = load('music')[:n]; m = np.pad(m, ((0, n - len(m)), (0, 0)))
    v = np.abs(voice).mean(1); k = int(.25 * SR); v = np.convolve(np.pad(v, (0, n - len(v))), np.ones(k) / k, 'same')
    duck = 1 - .45 * np.clip(v / (v.max() * .25 + 1e-9), 0, 1)
    mix += m * (.2 * duck * env([(0, 0), (.3, 1), (DUR - 1.5, 1), (DUR, 0)], n)[:, 0])[:, None]
    # the hall: loud in the 3D shots, a hint under the phone screens and the cards
    c = load('crowd'); x = int(SR * .5); fade = np.linspace(0, 1, x)[:, None]
    loop = c.copy()
    while len(loop) < n:   # crossfade the 22 s clip into itself
        loop = np.concatenate([loop[:-x], loop[-x:] * (1 - fade) + c[:x] * fade, c[x:]])
    hall = [(s[0] - .4, s[2] - .1), (s[3], s[3] + 3.3), (s[8] - .1, s[9] - .1), (s[9] - .1, s[11]), (s[12] - .1, s[13])]
    pts = [(0, .4)]
    for a, b in hall: pts += [(a - .25, .06), (a, .4), (b - .05, .4), (b + .2, .06)]
    pts = sorted(pts) + [(DUR, 0)]
    mix += loop[:n] * env(pts, n) * .6
    # cuts
    for t in (s[2] - .1, s[3], s[3] + 3.3, s[6] - .1, s[7], s[8] - .1, s[9] - .1, s[11], s[12] - .1, s[13] - .1):
        put(load('whoosh'), t - .45, .28)
    # hook: the paper cards slide off the desk
    put(load('paper'), s[1] + .05, .7)
    # 1 2 3, the number chips, the end card
    for i in range(3): put(load('pop'), s[2] + .3 + i * .3, .45)
    for t in (s[3], s[6] - .05, s[9] - .05): put(load('pop'), t + .05, .35)
    # 1: the scan, the taps on the phone, the card lands in the Wallet
    put(load('scan'), s[3] + 2.5, .5)
    put(load('tap'), s[3] + 4.35, .5); put(load('tap'), s[3] + 6.1, .5)
    put(load('wallet'), s[3] + 6.35, .55)
    put(load('tap'), s[5] + 3.5, .5)
    # 2: the three phones update (one soft ping), the cards in the bin, the counter
    put(load('notify'), s[7] + 2.8, .35)
    put(load('paper'), s[8] + .4, .6); put(load('tick'), s[8] + 1.3, .35)
    # 3: the team pops in, the price
    for k in range(5): put(load('pop'), s[9] + k * .15, .18)
    put(load('pop'), s[11] + .2, .4)
    # punchline and end
    put(load('paper'), s[12] + .3, .5)
    put(load('wallet'), s[13] + .2, .4)
    put(load('hit'), s[14], .5); put(load('pop'), s[14] + .3, .4)
    for i in range(2): put(load('pop'), s[14] + 1.6 + i * .2, .3)
    put(voice, 0, 1.5)
    peak = np.abs(mix).max(); mix = np.tanh(mix / max(1., peak * .9)) if peak > .95 else mix
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-c:a', 'pcm_s16le', path],
                   input=mix.astype(np.float32).tobytes(), check=True)

def main():
    out = os.path.join(HERE, 'reel-expo-ideas-en.mp4'); tmp = os.path.join(HERE, 'video-only.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): ff.stdin.write(make(n / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    sound(os.path.join(HERE, 'mix.wav'))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', os.path.join(HERE, 'mix.wav'),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(os.path.join(HERE, 'mix.wav'))
    os.remove(tmp); print(out)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for a in sys.argv[1:]: make(float(a)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'i{a}.png'))
    else: main()
