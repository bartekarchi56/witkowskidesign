# Empty Thursday reel (Italian): Blender frames + kinetic text, phone screens, the real Caffè Aurora pass,
# numbers, end card; then the lo-fi bed and the voice (voice-it.mp3, Vittorio). Cues are on the voice's words.
#   python3 compose.py            -> reel-giovedi-it.mp4
#   python3 compose.py 1.0 8 ...  -> preview stills in $PREVIEW_DIR
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FR = os.path.join(HERE, 'frames')
W, H, FPS = 1080, 1920, 30
DUR = 49.6
VOICE = os.path.join(HERE, 'voice-it.mp3')
K = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s)
    return _f[(p, s)]
BLUE, NAVY, INK, GOLD, WHITE, YEL, RED = (43, 50, 255), (14, 20, 64), (23, 23, 28), (224, 184, 74), (255, 255, 255), (255, 210, 63), (255, 77, 77)
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def pop(x): x = max(0., min(1., x)); return max(.01, 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2)

def kinetic(im, lines, t0, t, y=260, size=96, step=.13, hold=None):
    """Big white words that pop in one by one; *word* is drawn in Timbro blue on a white chip."""
    if t < t0 or (hold and t > hold): return
    d = ImageDraw.Draw(im, 'RGBA')
    widest = max(d.textlength(l.replace('*', ''), font=F(K, size)) + size * .34 * l.count(' ') for l in lines)
    if widest > W - 110: size = int(size * (W - 110) / widest)
    f = F(K, size); i = 0
    for line in lines:
        words, hls, on = [], [], False
        for w in line.split(' '):
            st = w.startswith('*'); on = on or st; words.append(w.replace('*', '')); hls.append(on)
            if '*' in w[1:]: on = False
        ws = [d.textlength(w, font=f) for w in words]; gap = size * .34
        x = (W - sum(ws) - gap * (len(words) - 1)) / 2
        for j, (w, wd, hl) in enumerate(zip(words, ws, hls)):
            joined = hl and j + 1 < len(words) and hls[j + 1]
            k = (t - t0 - i * step) / .22; i += 1
            if k <= 0: x += wd + gap; continue
            a = int(255 * min(1, k)); dy = (1 - ease(k)) * 40
            if hl: d.rounded_rectangle((x - 14, y + dy - 6, x + wd + (gap + 1 if joined else 14), y + dy + size * 1.08), 18, fill=WHITE + (a,))
            d.text((x, y + dy), w, font=f, fill=(BLUE if hl else WHITE) + (a,), stroke_width=0 if hl else 6, stroke_fill=(10, 12, 30, int(a * .85)))
            x += wd + gap
        y += size * 1.22

def small(im, s, t0, t, y, size=46, col=WHITE):
    if t < t0: return
    d = ImageDraw.Draw(im, 'RGBA'); a = int(255 * ease((t - t0) / .3))
    d.text((W / 2, y), s, font=F(B, size), fill=col + (a,), anchor='ma', stroke_width=4, stroke_fill=(10, 12, 30, int(a * .8)))

def money(im, t0, t, calc, total, y=1260):
    if t < t0: return
    d = ImageDraw.Draw(im, 'RGBA'); k = ease((t - t0) / .35); o = (1 - k) * 60
    d.rounded_rectangle((70, y - 40 + o, W - 70, y + 360 + o), 44, fill=(255, 255, 255, int(240 * k)))
    d.text((W / 2, y + o), calc, font=F(B, 48), fill=(90, 92, 110, int(255 * k)), anchor='ma')
    n = total * ease((t - t0 - 1.4) / 1.3)
    d.text((W / 2, y + 80 + o), '€' + str(int(round(n))), font=F(K, 170), fill=BLUE + (int(255 * k),), anchor='ma')
    d.text((W / 2, y + 285 + o), 'AL MESE', font=F(K, 44), fill=INK + (int(255 * k),), anchor='ma')

_scrim = {}
def scrim(im, top=760, a=150):
    if (top, a) not in _scrim:
        m = Image.new('L', (1, H))
        for y in range(H): m.putpixel((0, y), int(a * max(0, 1 - y / top) ** 1.6) if y < top else 0)
        _scrim[(top, a)] = m.resize((W, H))
    return Image.composite(Image.new('RGB', (W, H), (8, 10, 24)), im, _scrim[(top, a)])
def grade(im, col, amt): return Image.blend(im, Image.new('RGB', im.size, col), amt)

# ---- phones ----
def phone(im, t_in, t, screen='#0b1030', y0=360):
    k = ease((t - t_in) / .5); px, pw, ph = 190, 700, 1420; py = y0 + (1 - k) * 1100
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((px - 10, py + 30, px + pw + 30, py + ph + 60), 110, fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(30)); im.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((px - 22, py - 22, px + pw + 22, py + ph + 22), 104, fill=(58, 60, 66))
    d.rounded_rectangle((px - 16, py - 16, px + pw + 16, py + ph + 16), 100, fill=(12, 12, 14))
    if screen == 'lock':
        g = Image.new('RGB', (pw, ph)); gd = ImageDraw.Draw(g)
        for yy in range(ph): k2 = yy / ph; gd.line((0, yy, pw, yy), fill=(int(30 + 60 * k2), int(40 + 20 * k2), int(120 - 30 * k2)))
        m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), 84, fill=255); im.paste(g, (px, int(py)), m)
        fg = WHITE
    else:
        d.rounded_rectangle((px, py, px + pw, py + ph), 84, fill=screen); fg = INK
    d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((px + pw / 2 - 95, py + 22, px + pw / 2 + 95, py + 72), 25, fill=(0, 0, 0))
    if screen != 'lock': d.text((px + 70, py + 32), '14:12', font=F(B, 30), fill=fg)
    for i in range(4): d.rounded_rectangle((px + pw - 170 + i * 12, py + 54 - 6 - i * 5, px + pw - 162 + i * 12, py + 54), 2, fill=fg)
    d.rounded_rectangle((px + pw - 108, py + 34, px + pw - 60, py + 56), 7, outline=fg, width=3); d.rectangle((px + pw - 103, py + 39, px + pw - 72, py + 51), fill=fg)
    return d, px, py, pw, ph

def sun_icon(d, cx, cy, r, col, a=255):
    """Caffè Aurora's sun: a half disc over a line, with rays."""
    import math
    d.pieslice((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=col + (a,))
    d.rounded_rectangle((cx - r * 1.25, cy + r * .2, cx + r * 1.25, cy + r * .42), 4, fill=col + (a,))
    for k in range(5):
        an = math.radians(200 + k * 35); x0, y0 = cx + r * 1.3 * math.cos(an), cy + r * 1.3 * math.sin(an); x1, y1 = cx + r * 1.7 * math.cos(an), cy + r * 1.7 * math.sin(an)
        d.line((x0, y0, x1, y1), fill=col + (a,), width=max(3, int(r * .18)))

def notif(d, x, y, w, title, body, a=1.0):
    f = F(M, 34); lines = ['']
    for wd in body.split(' '):
        if d.textlength((lines[-1] + ' ' + wd).strip(), font=f) > w - 190: lines.append(wd)
        else: lines[-1] = (lines[-1] + ' ' + wd).strip()
    h = 110 + 46 * len(lines)
    d.rounded_rectangle((x, y, x + w, y + h), 44, fill=(245, 245, 247, int(245 * a)))
    d.rounded_rectangle((x + 30, y + 34, x + 120, y + 124), 22, fill=(255, 255, 255, int(255 * a)), outline=(225, 225, 230, int(255 * a)), width=2)
    sun_icon(d, x + 75, y + 86, 20, BLUE, int(255 * a))
    d.text((x + 148, y + 30), title, font=F(B, 34), fill=INK + (int(255 * a),))
    d.text((x + w - 36, y + 34), 'ora', font=F(M, 28), fill=(130, 130, 135, int(255 * a)), anchor='ra')
    for i, ln in enumerate(lines): d.text((x + 148, y + 78 + i * 46), ln, font=f, fill=INK + (int(255 * a),))

PASS = {}
def passimg(n, w):
    if (n, w) not in PASS:
        im = Image.open(os.path.join(HERE, 'passes', f'pass-{n}.png')).convert('RGBA'); PASS[(n, w)] = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return PASS[(n, w)]
def bank(d, x, y, w, col, label):
    h = int(w * .62); d.rounded_rectangle((x, y, x + w, y + h), 34, fill=col)
    d.text((x + 40, y + 40), label, font=F(B, 36), fill=WHITE); d.text((x + 40, y + h - 80), '••••  4821', font=F(M, 36), fill=WHITE)

# The owner's Timbro app: double stamps, Thursday, 15 to 18.
def app_double(im, t):
    d, px, py, pw, ph = phone(im, 6.1, t, screen='#f4f4f6')
    x0 = px + 50
    d.text((x0, py + 110), 'Timbri doppi', font=F(K, 64), fill=INK)
    d.text((x0, py + 195), 'Ogni visita vale 2 timbri.', font=F(M, 34), fill=(110, 110, 118))
    # switch
    cy = py + 330; d.rounded_rectangle((px + 30, cy - 60, px + pw - 30, cy + 60), 32, fill=WHITE)
    d.text((x0 + 10, cy), 'Attivi', font=F(B, 40), fill=INK, anchor='lm')
    on = ease((t - 7.45) / .25); sx = px + pw - 200
    d.rounded_rectangle((sx, cy - 36, sx + 130, cy + 36), 36, fill=tuple(int(a + (b - a) * on) for a, b in zip((210, 210, 216), BLUE)))
    kx = sx + 36 + 58 * on; d.ellipse((kx - 30, cy - 30, kx + 30, cy + 30), fill=WHITE)
    # days
    dy = py + 470; d.text((x0, dy), 'Giorni', font=F(B, 36), fill=(110, 110, 118))
    for i, ch in enumerate('LMMGVSD'):
        cx = px + 95 + i * 86; cyy = dy + 105; sel = i == 3 and t > 9.5
        s = pop((t - 9.5) / .3) if i == 3 and t > 9.5 else 1
        r = 36 * (s if sel else 1)
        d.ellipse((cx - r, cyy - r, cx + r, cyy + r), fill=BLUE if sel else WHITE, outline=None if sel else (215, 215, 222), width=3)
        d.text((cx, cyy), ch, font=F(K, 34), fill=WHITE if sel else INK, anchor='mm')
    # hours
    hy = py + 720; d.text((x0, hy), 'Orario', font=F(B, 36), fill=(110, 110, 118))
    for j, (lab, val, tt) in enumerate((('Dalle', '15:00', 10.2), ('Alle', '18:00', 10.8))):
        bx = px + 30 + j * (pw - 60) / 2 + (8 if j else 0); bw = (pw - 60) / 2 - 8
        d.rounded_rectangle((bx, hy + 60, bx + bw, hy + 200), 28, fill=WHITE, outline=BLUE if t > tt else (215, 215, 222), width=4 if t > tt else 2)
        d.text((bx + 30, hy + 80), lab, font=F(M, 30), fill=(130, 130, 138))
        d.text((bx + 30, hy + 120), val if t > tt else '--:--', font=F(K, 54), fill=INK if t > tt else (190, 190, 196))
    if t > 11.2:
        k = ease((t - 11.2) / .3)
        d.rounded_rectangle((px + 30, py + ph - 200, px + pw - 30, py + ph - 90), 34, fill=BLUE + (int(255 * k),))
        d.text((px + pw / 2, py + ph - 145), 'Salvato ✓' if t > 11.6 else 'Salva', font=F(K, 42), fill=WHITE + (int(255 * k),), anchor='mm')

# ---- background frames ----
_cache = {}
def frame(n):
    p = os.path.join(FR, f'{n:04d}.png')
    return Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS) if os.path.exists(p) else None
def still(t, blur=22):
    n = round(t * FPS)
    if (n, blur) not in _cache:
        im = frame(n) or Image.new('RGB', (W, H), NAVY); _cache[(n, blur)] = im.filter(ImageFilter.GaussianBlur(blur))
    return _cache[(n, blur)].copy()
def bg(col): return Image.new('RGB', (W, H), col)

def make(t):
    n = round(t * FPS); im = frame(n)
    im = scrim(im) if im is not None else bg(NAVY)
    # ---- hook: the empty café on a Thursday afternoon
    if t < 3.0:
        im = grade(im, (30, 50, 120), .22)
        kinetic(im, ['IL GIOVEDÌ', 'IL TUO BAR', 'È *VUOTO*?'], .1, t, step=.28)
    elif t < 6.0:
        im = grade(still(2.9, 18), (14, 20, 64), .45); d = ImageDraw.Draw(im, 'RGBA')
        kinetic(im, ['NON FARE', '*SCONTI*'], 3.05, t, y=300, size=110)
        if t > 3.5:   # a discount tag, crossed out
            s = pop((t - 3.5) / .3); cx, cy = W / 2, 1000
            d.rounded_rectangle((cx - 230 * s, cy - 120 * s, cx + 230 * s, cy + 120 * s), 40, fill=YEL)
            d.text((cx, cy), '-20%', font=F(K, max(1, int(150 * s))), fill=INK, anchor='mm')
            if t > 3.9:
                k = ease((t - 3.9) / .2); d.line((cx - 260, cy + 150, cx - 260 + 520 * k, cy + 150 - 300 * k), fill=RED, width=26)
        kinetic(im, ['FAI *COSÌ*'], 4.64, t, y=1360, size=120)
    # ---- the owner turns on double stamps, Thursday 15-18
    elif t < 12.0:
        im = grade(still(2.9), (14, 20, 64), .35); app_double(im, t)
        kinetic(im, ['*TIMBRI DOPPI*'], 6.9, t, y=150, size=96, hold=8.95)
        kinetic(im, ['SOLO IL *GIOVEDÌ*'], 8.97, t, y=150, size=96)
    # ---- a message to every customer
    elif t < 18.2:
        im = grade(still(2.9), (14, 20, 64), .35); d, px, py, pw, ph = phone(im, 12.0, t, screen='lock')
        d.text((px + pw / 2, py + 140), 'giovedì 10 dicembre', font=F(M, 34), fill=(220, 225, 255), anchor='ma')
        d.text((px + pw / 2, py + 190), '14:12', font=F(K, 150), fill=WHITE, anchor='ma')
        if t > 14.7:
            k = ease((t - 14.7) / .35); notif(d, px + 30, py + 440 - (1 - k) * 200, pw - 60, 'Caffè Aurora', 'Oggi timbri doppi, dalle 15 alle 18. Ti aspettiamo!', k)
        kinetic(im, ['UN MESSAGGIO', 'A *TUTTI* I CLIENTI'], 12.1, t, y=110, size=86)
    # ---- it lands on the card in Wallet, no app
    elif t < 23.0:
        im = grade(still(2.9), (14, 20, 64), .35); d, px, py, pw, ph = phone(im, 18.2, t, screen='#f2f2f4')
        d.text((px + 50, py + 110), 'Wallet', font=F(K, 66), fill=INK)
        cw = pw - 60; bank(d, px + 30, py + 210, cw, (60, 64, 80), 'DEBITO'); bank(d, px + 30, py + 300, cw, (120, 40, 50), 'CREDITO')
        k = ease((t - 18.6) / .6); pi = passimg(8, cw); top = int(py + 400 + (1 - k) * 900)
        vis = int(py + ph - 40) - top
        if vis > 0: c = pi.crop((0, 0, pi.width, min(pi.height, vis))); im.paste(c, (px + 30, top), c)
        kinetic(im, ['ARRIVA NEL', '*WALLET*'], 18.3, t, y=110, size=92, hold=20.7)
        kinetic(im, ['*NESSUNA APP*', 'DA SCARICARE'], 20.78, t, y=110, size=92)
    # ---- 2 coffees from the reward: double stamps fill the card
    elif t < 25.2:
        im = bg(NAVY); d = ImageDraw.Draw(im, 'RGBA')
        full = t > 24.35; pi = passimg(10 if full else 8, 620)
        s = pop((t - 24.35) / .25) if full else 1; pw2 = int(620 * (1 + .04 * (1 - min(1, (t - 24.35) / .4))) if full else 620)
        im.paste(pi, (int(W / 2 - 310), 470), pi); d = ImageDraw.Draw(im, 'RGBA')
        if full:
            r = 110 * s; cx, cy = 190, 500
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=YEL); d.text((cx, cy), '×2', font=F(K, max(1, int(110 * s))), fill=INK, anchor='mm')
        kinetic(im, ['A *2 CAFFÈ*', 'DAL PREMIO'], 23.0, t, y=130, size=96)
    # ---- the regular and a colleague walk in
    elif t < 28.2:
        kinetic(im, ['E SI PORTA', 'UN *COLLEGA*'], 26.15, t, y=230, size=100)
    # ---- the café is full: the numbers
    elif t < 37.2:
        im = grade(im, (255, 170, 80), .06)
        kinetic(im, ['+30 CAFFÈ', 'OGNI *GIOVEDÌ*'], 28.2, t, y=200, size=96, hold=34.2)
        kinetic(im, ['DAL GIORNO', 'PIÙ *VUOTO*'], 34.28, t, y=200, size=96)
        money(im, 30.1, t, '30 caffè × €3,50 × 4 giovedì', 420, y=1260)
    # ---- the café at dusk
    elif t < 41.4:
        kinetic(im, ['IL GIOVEDÌ', 'NON ERA *VUOTO*.'], 37.2, t, y=180, size=96)
        kinetic(im, ['MANCAVA', 'UN *MOTIVO*.'], 39.25, t, y=470, size=120)
    # ---- end card
    else:
        im = bg(BLUE); d = ImageDraw.Draw(im, 'RGBA')
        d.text((W / 2, 420), 'COMMENTA', font=F(K, 100), fill=WHITE, anchor='mm')
        s = pop((t - 41.8) / .4)
        d.rounded_rectangle((W / 2 - 400 * s, 520, W / 2 + 400 * s, 740), 40, fill=WHITE)
        if s > .5: d.text((W / 2, 630), 'TIMBRO', font=F(K, int(170 * min(1, s))), fill=BLUE, anchor='mm')
        if t > 42.6:
            d.text((W / 2, 860), 'Creiamo gratis la tessera', font=F(B, 56), fill=WHITE, anchor='mm')
            d.text((W / 2, 935), 'fedeltà del tuo bar.', font=F(B, 56), fill=WHITE, anchor='mm')
        if t > 45.7:
            d.rounded_rectangle((110, 1100, W - 110, 1330), 40, fill=(255, 255, 255, 40))
            d.text((W / 2, 1170), 'Conosci un barista?', font=F(B, 52), fill=WHITE, anchor='mm')
            d.text((W / 2, 1255), 'Mandagli questo video.', font=F(K, 64), fill=YEL, anchor='mm')
        d.text((W / 2, 1600), 'timbro.witkowskidesign.com', font=F(M, 40), fill=(220, 225, 255), anchor='mm')
    return im

def main():
    out = os.path.join(HERE, 'reel-giovedi-it.mp4'); tmp = os.path.join(HERE, 'video-only.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-profile:v', 'high', '-level', '4.0', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): ff.stdin.write(make(n / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(['node', '-e', f"require({json.dumps(os.path.join(HERE, '..', 'music.js'))}).addMusic({json.dumps(tmp)})"], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', VOICE, '-filter_complex',
                    '[0:a]volume=0.25[m];[1:a]volume=1.5,apad[v];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out], check=True)
    os.remove(tmp); print(out)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        for a in sys.argv[1:]: make(float(a)).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'g{a}.png'))
    else: main()
