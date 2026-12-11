# Business card reel at a trade fair (EN), in the style of the Milan restaurant reel: Blender frames of the
# exhibition hall, the big white words with Timbro-blue chips, the real phone screens and cards, the price
# and the end card; then music and the voice (ElevenLabs, timed in marketing/animation/wizytowki.json).
#   xvfb-run -a blender -b --factory-startup -P blender/scene.py -- 0 1950      (3D frames → frames/)
#   node screens.js                                                              (phone screens → screens/, cards/)
#   python3 compose.py                    → reel-expo-en.mp4     (python3 compose.py 3.0 12.5 … for preview stills)
import os, sys, json, subprocess, math
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'milan-restaurant'))
import compose as M                      # kinetic(), small(), scrim(), fonts and easing of the Milan reel
from compose import kinetic, small, scrim, F, K, B, ease, pop, W, H, FPS, BLUE, NAVY, INK, WHITE
J = json.load(open(os.path.join(HERE, '..', '..', 'animation', 'wizytowki.json'))); S = J['starts']; DUR = J['duration']
VOICE = os.path.join(HERE, 'voice-en.mp3')
FR, SC, CD = (os.path.join(HERE, d) for d in ('frames', 'screens', 'cards'))
TB = (31, 79, 224)
SHOTS = [(0, S[1] + 2.0), (S[2] - .1, S[3]), (S[5] - .1, S[6]), (S[9] - .1, S[11]), (S[14] - .1, S[15])]

# ---- pictures ----
_fr = {}
def frame(n):
    """The 3D frame n, or the nearest one rendered (2D parts fall back to the last 3D frame)."""
    for d in range(0, 40):
        for m in (n - d, n + d):
            p = os.path.join(FR, f'{m:04d}.png')
            if os.path.exists(p):
                if m not in _fr: _fr.clear(); _fr[m] = Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
                return _fr[m].copy()
    return Image.new('RGB', (W, H), NAVY)
_bl = {}
def blurred(t):
    n = round(t * FPS)
    if n not in _bl: _bl[n] = frame(n).filter(ImageFilter.GaussianBlur(22))
    return _bl[n].copy()
def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); im.putalpha(m); return im
_cards = {}
def cardimg(name, w):
    if (name, w) not in _cards:
        im = Image.open(os.path.join(CD, name + '.png')).convert('RGB'); im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
        _cards[(name, w)] = rounded(im, int(w * .04))
    return _cards[(name, w)]
def screen(t):
    n = round(t * FPS)
    for d in range(0, 6):
        p = os.path.join(SC, f'{n - d:04d}.png')
        if os.path.exists(p): return Image.open(p).convert('RGB')
    return Image.new('RGB', (780, 1688), (0, 0, 0))

def phone(im, t, t_in, y0=330, pw=660, scr=None):
    """An iPhone with the real screen of the animation at time t, rising in at t_in."""
    ph = int(pw * 1688 / 780); px = (W - pw) // 2; k = ease((t - t_in) / .5); py = int(y0 + (1 - k) * 1300)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((px - 10, py + 30, px + pw + 30, py + ph + 60), 110, fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(30)); im.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((px - 22, py - 22, px + pw + 22, py + ph + 22), 104, fill=(58, 60, 66))
    d.rounded_rectangle((px - 16, py - 16, px + pw + 16, py + ph + 16), 100, fill=(12, 12, 14))
    s = rounded((scr or screen(t)).resize((pw, ph), Image.LANCZOS), 84); im.paste(s, (px, py), s)

def chip(im, s, y, size=64, a=1.0, bg=WHITE, fg=BLUE):
    d = ImageDraw.Draw(im, 'RGBA'); f = F(K, size); w = d.textlength(s, font=f)
    d.rounded_rectangle((W / 2 - w / 2 - 30, y - 18, W / 2 + w / 2 + 30, y + size * 1.15), 24, fill=bg + (int(255 * a),))
    d.text((W / 2, y), s, font=f, fill=fg + (int(255 * a),), anchor='ma')

def make(t):
    shot = any(a <= t < b for a, b in SHOTS)
    im = scrim(frame(round(t * FPS))) if shot else None
    # ---- 1. the hook, at the stand
    if t < S[1] + 2.0:
        if t < 4.55:
            kinetic(im, ['I STOPPED HANDING OUT', '*PAPER* BUSINESS CARDS'], .2, t, y=240, size=84, hold=S[1] - .15)
            kinetic(im, ['THIS IS WHAT I', '*HAND OUT NOW*'], S[1], t, y=90, size=86)
        else:
            im = scrim(blurred(4.5)); phone(im, t, 4.55)
            kinetic(im, ['THIS IS WHAT I', '*HAND OUT NOW*'], S[1], t, y=90, size=86)
    elif t < S[2] - .1:
        im = scrim(blurred(4.5)); phone(im, t, 4.55); kinetic(im, ['THIS IS WHAT I', '*HAND OUT NOW*'], S[1], t, y=90, size=86)
    # ---- 2. the scan
    elif t < S[3]:
        kinetic(im, ['THEY *SCAN* THE QR', 'ON MY CARD'], S[2], t, y=240, size=92)
    elif t < S[4]:
        im = blurred(S[3] - .1); phone(im, t, S[3])
        kinetic(im, ['*5 SECONDS* LATER', "IT'S IN THEIR WALLET"], S[3] + .1, t, y=90, size=80)
    elif t < S[5] - .1:
        im = blurred(S[3] - .1); phone(im, t, S[4] - 9)
        kinetic(im, ['NOT WITH THE', '*CREDIT CARDS*'], S[4], t, y=90, size=86, hold=S[4] + 2.3)
        kinetic(im, ['WITH THE', '*PASSES*'], S[4] + 2.4, t, y=90, size=86)
    # ---- 3. the bin
    elif t < S[6]:
        kinetic(im, ['IT *STAYS* THERE.'], S[5], t, y=240, size=96)
        kinetic(im, ['NOT IN A *DRAWER*'], S[5] + 1.1, t, y=380, size=96)
    # ---- 4. the page, the contact, the website
    elif t < S[9] - .1:
        im = blurred(S[6] - .1); phone(im, t, S[6] - 9)
        if t < S[7]: kinetic(im, ['TAP THE CARD:', '*MY PAGE* OPENS'], S[6] + .1, t, y=90, size=86)
        elif t < S[8]: kinetic(im, ['CALL. EMAIL.', '*SAVE CONTACT.* WEBSITE.'], S[7] + .05, t, y=90, size=80)
        else:
            kinetic(im, ['ONE TAP.', '*NO APP.*'], S[8], t, y=90, size=86, hold=S[8] + 2.4)
            kinetic(im, ['NO TYPING', 'MY *NUMBER*'], S[8] + 2.5, t, y=90, size=86)
    # ---- 5. the team
    elif t < S[11]:
        if t < S[10]: kinetic(im, ['NOT JUST', '*FOR ME*'], S[9], t, y=240, size=100)
        else:
            kinetic(im, ['YOUR *WHOLE TEAM*'], S[10] + .05, t, y=240, size=90)
            kinetic(im, ['SAME DESIGN,', 'OWN NAME AND NUMBER'], S[10] + 1.6, t, y=1600, size=60)
    # ---- 6. it updates itself
    elif t < S[12]:
        im = Image.new('RGB', (W, H), NAVY)
        for i in range(3):
            k = ease((t - S[11] - .1 - i * .12) / .45); x = 70 + i * 330; y = int(720 + (1 - k) * 900)
            if k <= 0: continue
            d = ImageDraw.Draw(im, 'RGBA'); pw, ph = 280, 590
            d.rounded_rectangle((x - 12, y - 12, x + pw + 12, y + ph + 12), 52, fill=(58, 60, 66)); d.rounded_rectangle((x - 8, y - 8, x + pw + 8, y + ph + 8), 48, fill=(0, 0, 0))
            ch = t > S[11] + 1.7 + i * .25
            c = cardimg('timbro' if ch else 'timbro-designer', pw - 24); im.paste(c, (x + 12, y + 70), c)
            if ch:
                a = ease((t - S[11] - 1.7 - i * .25) / .3); d = ImageDraw.Draw(im, 'RGBA')
                d.rounded_rectangle((x + 10, y + 14, x + pw - 10, y + 62), 16, fill=(245, 245, 247, int(240 * a)))
                d.text((x + 26, y + 26), 'Timbro · Founder', font=F(B, 22), fill=INK + (int(255 * a),))
        kinetic(im, ['CHANGE IT *ONCE*'], S[11] + .05, t, y=200, size=96)
        kinetic(im, ['EVERY PHONE', '*UPDATES*'], S[11] + 1.6, t, y=360, size=96)
        if t > S[11] + 1.9: small(im, 'DESIGNER  →  FOUNDER', S[11] + 1.9, t, 1420, 50, (255, 210, 63))
    # ---- 7. the price
    elif t < S[14] - .1:
        im = M.grade(blurred(36), (14, 20, 64), .55); d = ImageDraw.Draw(im, 'RGBA')
        kinetic(im, ['PAY *ONCE*.'], S[12], t, y=170, size=110)
        kinetic(im, ['NO SUBSCRIPTION.'], S[12] + 1.4, t, y=320, size=80)
        k = ease((t - S[12] - .4) / .4)
        if k > 0:
            d.rounded_rectangle((90, 520 + (1 - k) * 80, W - 90, 980 + (1 - k) * 80), 44, fill=(255, 255, 255, int(240 * k)))
            d.text((W / 2, 560 + (1 - k) * 80), 'FROM', font=F(B, 46), fill=(90, 92, 110, int(255 * k)), anchor='ma')
            d.text((W / 2, 620 + (1 - k) * 80), '€12', font=F(K, 220), fill=BLUE + (int(255 * k),), anchor='ma')
            d.text((W / 2, 880 + (1 - k) * 80), 'ONCE', font=F(K, 52), fill=INK + (int(255 * k),), anchor='ma')
        for i, (name, price, who) in enumerate((('SINGLE', '€12', 'one person'), ('TEAM', '€59', 'up to 10'), ('COMPANY', '€5', 'per person, 11+'))):
            k = ease((t - S[13] + .1 - i * .15) / .35)
            if k <= 0: continue
            x = 90 + i * 310; y = 1060 + (1 - k) * 60
            d.rounded_rectangle((x, y, x + 280, y + 270), 32, fill=(255, 255, 255, int(40 * k)), outline=(255, 255, 255, int(90 * k)), width=3)
            d.text((x + 140, y + 34), name, font=F(B, 32), fill=(220, 225, 255, int(255 * k)), anchor='ma')
            d.text((x + 140, y + 88), price, font=F(K, 96), fill=WHITE + (int(255 * k),), anchor='ma')
            d.text((x + 140, y + 210), who, font=F(M.M, 30), fill=(220, 225, 255, int(255 * k)), anchor='ma')
        if t > S[13] + .9:
            small(im, 'Prices excl. VAT. In your phone within 24 h.', S[13] + .9, t, 1400, 34, (200, 205, 235))
            small(im, 'Changes free the first year, then €3 each.', S[13] + .9, t, 1450, 34, (200, 205, 235))
        kinetic(im, ['USE IT AS LONG', 'AS YOU *WANT*'], S[13], t, y=1580, size=70)
    # ---- 8. lost / kept
    elif t < S[15]:
        kinetic(im, ['A PAPER CARD', 'GETS *LOST*'], S[14], t, y=240, size=100)
    elif t < S[16]:
        im = blurred(S[15] - .1); phone(im, t, S[15] - .05)
        kinetic(im, ['A WALLET CARD', 'GETS *KEPT*'], S[15], t, y=90, size=86)
    # ---- 9. end card
    else:
        im = Image.new('RGB', (W, H), BLUE); d = ImageDraw.Draw(im, 'RGBA'); t0 = S[16]
        kinetic(im, ['YOUR BUSINESS CARD,', 'IN THE *PHONE*'], t0, t, y=150, size=84)
        for i, name in enumerate(('abit', 'timbro')):
            k = pop((t - t0 - .5 - i * .2) / .5)
            if k <= .01: continue
            c = cardimg(name, 420); c = c.resize((max(1, int(c.width * k)), max(1, int(c.height * k))))
            c = c.rotate((-7 if i == 0 else 6) + 2 * math.sin(t * 1.2 + i), expand=True, resample=Image.BICUBIC)
            cx = W / 2 + (-170 if i == 0 else 170); cy = 900 + (20 if i == 0 else -10) + 10 * math.sin(t * 1.5 + i)
            sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 30, 110), (int(cx - c.width / 2 + 20), int(cy - c.height / 2 + 40)), c)
            sh = sh.filter(ImageFilter.GaussianBlur(24)); im.paste(sh, (0, 0), sh)
            im.paste(c, (int(cx - c.width / 2), int(cy - c.height / 2)), c)
        if t > t0 + 2.3: chip(im, 'FROM €12, ONCE.', 1370, 70, ease((t - t0 - 2.3) / .35))
        if t > t0 + 3.6:
            a = ease((t - t0 - 3.6) / .35); d = ImageDraw.Draw(im, 'RGBA')
            d.rounded_rectangle((250, 1530, W - 250, 1650), 36, fill=(255, 255, 255, int(45 * a)))
            d.text((W / 2, 1590), 'LINK IN BIO', font=F(K, 56), fill=(255, 210, 63, int(255 * a)), anchor='mm')
        d = ImageDraw.Draw(im, 'RGBA'); d.text((W / 2, 1760), 'Timbro · by abit.', font=F(M.M, 36), fill=(220, 225, 255), anchor='mm')
        f = ease((t - DUR + .6) / .6)
        if f > 0: im = Image.blend(im, Image.new('RGB', (W, H), (0, 0, 0)), f)
    return im

def main():
    out = os.path.join(HERE, 'reel-expo-en.mp4'); tmp = os.path.join(HERE, 'video-only.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): ff.stdin.write(make(n / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(['node', '-e', f"require({json.dumps(os.path.join(HERE, '..', 'music.js'))}).addMusic({json.dumps(tmp)})"], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', VOICE, '-filter_complex',
                    '[0:a]volume=0.25[m];[1:a]volume=1.5[v];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
    os.remove(tmp); print(out)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for a in sys.argv[1:]: make(float(a)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'x{a}.png'))
    else: main()
