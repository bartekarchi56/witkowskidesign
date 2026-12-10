# Milan restaurant reel: Blender frames + kinetic text, phone screens, numbers, end card; then music and voice.
#   python3 compose.py
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FR = os.path.join(HERE, 'frames-hq')
W, H, FPS = 1080, 1920, 30
LANG = os.environ.get('REEL_LANG', 'en')          # REEL_LANG=it python3 compose.py  -> reel-milan-it.mp4
IT = LANG == 'it'
def L(en, it): return it if IT else en
DUR = 79.4 if IT else 74.6
# Italian voice (voice-it.mp3, Vittorio) is longer: each Italian second maps to a moment of the English cut,
# anchored on the words (ElevenLabs speech-to-text timestamps), so cues land on the Italian words.
WARP_IT = [(0, 0), (1.68, 2.4), (3.1, 3.7), (4.6, 4.9), (5.22, 5.2), (7.9, 7.6), (8.02, 7.7), (10.14, 10.4), (11.78, 12.7),
           (15.68, 14.4), (17.3, 16.0), (20.0, 19.5), (21.5, 21.0), (24.42, 22.8), (26.5, 24.0), (29.6, 28.0), (31.66, 31.2),
           (35.3, 34.0), (37.3, 35.9), (38.85, 37.5), (41.0, 38.8), (43.16, 40.6), (45.02, 40.8), (46.4, 41.9), (49.7, 44.2),
           (50.8, 47.0), (53.0, 48.0), (57.6, 53.2), (60.4, 57.4), (61.7, 59.0), (64.0, 60.8), (66.7, 62.6), (66.8, 62.8),
           (69.0, 64.4), (71.1, 66.6), (72.3, 67.4), (75.6, 69.5), (79.4, 74.6)]
def warp(t):
    if not IT: return t
    for (a, ea), (b, eb) in zip(WARP_IT, WARP_IT[1:]):
        if t <= b: return ea + (eb - ea) * (t - a) / (b - a)
    return WARP_IT[-1][1]
VOICE = os.path.join(HERE, 'voice-it-final.wav' if IT else 'voice-en-final.wav')
K = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
_f = {}
def F(p, s):
    if (p, s) not in _f: _f[(p, s)] = ImageFont.truetype(p, s)
    return _f[(p, s)]
BLUE, NAVY, INK, GREEN, GOLD, WHITE = (43, 50, 255), (14, 20, 64), (23, 23, 28), (31, 77, 58), (212, 167, 44), (255, 255, 255)
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def pop(x): x = max(0., min(1., x)); return max(.01, 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2)

def kinetic(im, lines, t0, t, y=260, size=96, step=.13, hold=None):
    """Big white words that pop in one by one; *word* is drawn in Timbro blue on a white chip."""
    if t < t0 or (hold and t > hold): return
    d = ImageDraw.Draw(im, 'RGBA')
    widest = max(d.textlength(l.replace('*', ''), font=F(K, size)) + size * .34 * l.count(' ') for l in lines)
    if widest > W - 110: size = int(size * (W - 110) / widest)   # longer words (Italian) shrink to fit
    f = F(K, size); i = 0
    for line in lines:
        words, hls, on = [], [], False
        for w in line.split(' '):
            st = w.startswith('*'); on = on or st; words.append(w.replace('*', '')); hls.append(on)
            if '*' in w[1:]: on = False
        ws = [d.textlength(w, font=f) for w in words]; gap = size * .34
        x = (W - sum(ws) - gap * (len(words) - 1)) / 2
        for j, (w, wd, hl) in enumerate(zip(words, ws, hls)):
            joined = hl and j + 1 < len(words) and hls[j + 1]   # one chip across a highlighted phrase
            k = (t - t0 - i * step) / .22; i += 1
            if k <= 0: x += wd + gap; continue
            a = int(255 * min(1, k)); dy = (1 - ease(k)) * 40
            if hl: d.rounded_rectangle((x - 14, y + dy - 6, x + wd + (gap + 1 if joined else 14), y + dy + size * 1.08), 18, fill=WHITE + (a,))
            d.text((x, y + dy), w, font=f, fill=(BLUE if hl else WHITE) + (a,), stroke_width=0 if hl else 6, stroke_fill=(10, 12, 30, int(a * .85)))
            x += wd + gap
        y += size * 1.22

def small(im, s, t0, t, y, size=46, col=WHITE):
    if t < t0: return
    d = ImageDraw.Draw(im, 'RGBA'); a = int(255 * ease((t - t0) / .3)); f = F(B, size)
    d.text((W / 2, y), s, font=f, fill=col + (a,), anchor='ma', stroke_width=4, stroke_fill=(10, 12, 30, int(a * .8)))

def eur(n): return '€' + (f'{n:,}'.replace(',', '.') if IT else f'{n:,}')
def money(im, t0, t, calc, total, y=1260):
    """A calculation line, then the total counting up in a white panel."""
    if t < t0: return
    d = ImageDraw.Draw(im, 'RGBA'); k = ease((t - t0) / .35)
    d.rounded_rectangle((70, y - 40 + (1 - k) * 60, W - 70, y + 360 + (1 - k) * 60), 44, fill=(255, 255, 255, int(240 * k)))
    d.text((W / 2, y + (1 - k) * 60), calc, font=F(B, 50), fill=(90, 92, 110, int(255 * k)), anchor='ma')
    n = total * ease((t - t0 - .5) / 1.3)
    d.text((W / 2, y + 80 + (1 - k) * 60), eur(int(round(n))), font=F(K, 170), fill=BLUE + (int(255 * k),), anchor='ma')
    d.text((W / 2, y + 285 + (1 - k) * 60), L('A MONTH', 'AL MESE'), font=F(K, 44), fill=INK + (int(255 * k),), anchor='ma')

_scrim = {}
def scrim(im, top=760, a=150, bottom=0):
    """Darken the top (and optionally the bottom) of a 3D shot so white words stay readable."""
    k = (top, a, bottom)
    if k not in _scrim:
        m = Image.new('L', (1, H))
        for y in range(H):
            v = a * max(0, 1 - y / top) ** 1.6 if y < top else 0
            if bottom and y > H - bottom: v = max(v, a * ((y - (H - bottom)) / bottom) ** 1.6)
            m.putpixel((0, y), int(v))
        _scrim[k] = m.resize((W, H))
    return Image.composite(Image.new('RGB', (W, H), (8, 10, 24)), im, _scrim[k])

def grade(im, col, amt):
    return Image.blend(im, Image.new('RGB', im.size, col), amt)

# ---- phone and Wallet bits ----
def phone(im, t_in, t, screen='#0b1030', y0=360):
    d = ImageDraw.Draw(im, 'RGBA'); k = ease((t - t_in) / .5); px, pw, ph = 190, 700, 1420; py = y0 + (1 - k) * 1100
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((px - 10, py + 30, px + pw + 30, py + ph + 60), 110, fill=(0, 0, 0, 120))
    im.paste(sh.filter(ImageFilter.GaussianBlur(30)), (0, 0), sh.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((px - 22, py - 22, px + pw + 22, py + ph + 22), 104, fill=(58, 60, 66))
    d.rounded_rectangle((px - 16, py - 16, px + pw + 16, py + ph + 16), 100, fill=(12, 12, 14))
    if isinstance(screen, str) and screen == 'lock':
        g = Image.new('RGB', (pw, ph)); gd = ImageDraw.Draw(g)
        for yy in range(ph): k2 = yy / ph; gd.line((0, yy, pw, yy), fill=(int(30 + 60 * k2), int(40 + 20 * k2), int(120 - 30 * k2)))
        m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), 84, fill=255); im.paste(g, (px, int(py)), m)
        fg = WHITE
    else:
        d.rounded_rectangle((px, py, px + pw, py + ph), 84, fill=screen); fg = INK if screen == '#f2f2f4' else WHITE
    d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((px + pw / 2 - 95, py + 22, px + pw / 2 + 95, py + 72), 25, fill=(0, 0, 0))
    if screen != 'lock': d.text((px + 70, py + 32), '9:41', font=F(B, 30), fill=fg)
    for i in range(4): d.rounded_rectangle((px + pw - 170 + i * 12, py + 54 - 6 - i * 5, px + pw - 162 + i * 12, py + 54), 2, fill=fg)
    d.rounded_rectangle((px + pw - 108, py + 34, px + pw - 60, py + 56), 7, outline=fg, width=3); d.rectangle((px + pw - 103, py + 39, px + pw - 72, py + 51), fill=fg)
    return d, px, py, pw, ph

def notif(d, x, y, w, title, body, a=1.0, icon=GREEN):
    f = F(M, 33); words = body.split(' '); lines = ['']
    for wd in words:
        if d.textlength((lines[-1] + ' ' + wd).strip(), font=f) > w - 190: lines.append(wd)
        else: lines[-1] = (lines[-1] + ' ' + wd).strip()
    h = 110 + 44 * len(lines)
    d.rounded_rectangle((x, y, x + w, y + h), 44, fill=(245, 245, 247, int(245 * a)))
    d.rounded_rectangle((x + 30, y + 34, x + 120, y + 124), 22, fill=icon + (int(255 * a),))
    d.text((x + 75, y + 79), 'T', font=F(K, 52), fill=GOLD + (int(255 * a),), anchor='mm')
    d.text((x + 148, y + 30), title, font=F(B, 34), fill=INK + (int(255 * a),))
    d.text((x + w - 36, y + 34), L('now', 'ora'), font=F(M, 28), fill=(130, 130, 135, int(255 * a)), anchor='ra')
    for i, ln in enumerate(lines): d.text((x + 148, y + 78 + i * 44), ln, font=f, fill=INK + (int(255 * a),))

def card(d, x, y, w, stamps, total=10, a=255, double=False):
    h = int(w * .62); d.rounded_rectangle((x, y, x + w, y + h), 34, fill=GREEN + (a,))
    d.text((x + 40, y + 34), 'TRATTORIA', font=F(K, 50), fill=GOLD + (a,))
    d.text((x + w - 40, y + 44), 'Milano', font=F(M, 30), fill=(230, 225, 210, a), anchor='ra')
    r = 30; gap = (w - 80 - 2 * r * 5) / 4
    for i in range(total):
        cx = x + 40 + r + (i % 5) * (2 * r + gap); cy = y + 165 + (i // 5) * 84
        if i < stamps:
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD + (a,))
            d.text((cx, cy), '✓', font=F('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30), fill=GREEN + (a,), anchor='mm')
        else: d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(230, 225, 210, a), width=4)
    d.text((x + 40, y + h - 62), f'{stamps} / {total}  ·  10th: free dessert', font=F(B, 30), fill=(240, 235, 220, a))

PASS = {}
def passimg(n, w):
    k = (n, w)
    if k not in PASS:
        im = Image.open(os.path.join(HERE, 'passes-it' if IT else 'passes', f'pass-{n}.png')).convert('RGBA'); PASS[k] = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return PASS[k]
def bank(d, x, y, w, col, label, a=255):
    h = int(w * .62); d.rounded_rectangle((x, y, x + w, y + h), 34, fill=col + (a,))
    d.text((x + 40, y + 40), label, font=F(B, 36), fill=(255, 255, 255, a))
    d.text((x + 40, y + h - 80), '••••  4821', font=F(M, 36), fill=(255, 255, 255, a))

# ---- background frames ----
_cache = {}
def frame(n):
    p = os.path.join(FR, f'{n:04d}.png')
    if os.path.exists(p): return Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
    return None
def still(t):
    n = round(t * FPS)
    if n not in _cache:
        im = frame(n) or Image.new('RGB', (W, H), NAVY); _cache[n] = im.filter(ImageFilter.GaussianBlur(22))
    return _cache[n].copy()
def bg(col): return Image.new('RGB', (W, H), col)

def make(t):
    n = round(t * FPS); im = frame(n)
    if im is not None and not (4.9 <= t < 7.6 or 12 <= t < 19.5 or 28 <= t < 37.5 or 41.9 <= t < 53 or t >= 66.6): im = scrim(im)
    # ---- hook
    if t < 2.4:
        kinetic(im, L(['IF I OPENED', 'A RESTAURANT', 'IN *MILAN*'], ['SE APRISSI', 'UN RISTORANTE', 'A *MILANO*']), .1, t)
    elif t < 4.9:
        kinetic(im, L(["I'D NEVER HAVE", 'AN *EMPTY* TABLE'], ['NON AVREI MAI', 'UN TAVOLO *VUOTO*']), 2.4, t)
        kinetic(im, L(['AND NOT WITH', '*DISCOUNTS*'], ['E SENZA FARE', '*SCONTI*']), 3.7, t, y=1380, size=72)
    elif t < 7.6:
        im = bg(NAVY); d = ImageDraw.Draw(im, 'RGBA')
        for i in range(3):
            k = pop((t - 5.2 - i * .3) / .35)
            if t < 5.2 + i * .3: continue
            cx = 230 + i * 310; s = 120 * k
            d.rounded_rectangle((cx - s, 760 - s * 1.2, cx + s, 760 + s * 1.2), 40, fill=WHITE if i else BLUE)
            d.text((cx, 760), str(i + 1), font=F(K, max(1, int(200 * k))), fill=BLUE if i else WHITE, anchor='mm')
        kinetic(im, L(['*3* IDEAS'], ['*3* IDEE']), 5.0, t, y=1120, size=130)
    # ---- 1: walk-past
    elif t < 12:
        kinetic(im, L(['WHEN A REGULAR', '*WALKS PAST*'], ['QUANDO UN CLIENTE', '*PASSA DAVANTI*']), 7.7, t)
    elif t < 16:
        im = still(11.9); d, px, py, pw, ph = phone(im, 12.0, t, screen='lock')
        d.text((px + pw / 2, py + 170), '12:47', font=F(K, 150), fill=WHITE, anchor='ma')
        d.text((px + pw / 2, py + 140), L('Tuesday 9 December', 'martedì 9 dicembre'), font=F(M, 34), fill=(220, 225, 255), anchor='ma')
        if t > 12.7:
            k = ease((t - 12.7) / .35); notif(d, px + 30, py + 420 - (1 - k) * 200, pw - 60, 'Trattoria', L('Passing by? Your table is ready, the pasta is on.', 'Passi di qui? Il tuo tavolo è pronto, la pasta è in pentola.'), k)
        kinetic(im, L(['*NO APP*'], ['*NESSUNA APP*']), 14.4, t, y=150, size=90)
    elif t < 19.5:
        im = still(11.9); d, px, py, pw, ph = phone(im, 16.0, t, screen='#f2f2f4', y0=360)
        if t >= 16.0:
            d.text((px + 50, py + 110), 'Wallet', font=F(K, 66), fill=INK)
            cw = pw - 60; bank(d, px + 30, py + 210, cw, (60, 64, 80), L('DEBIT', 'DEBITO')); bank(d, px + 30, py + 300, cw, (120, 40, 50), L('CREDIT', 'CREDITO'))
            k = ease((t - 16.5) / .6); pi = passimg(6, cw); top = int(py + 400 + (1 - k) * 900)
            vis = int(py + ph - 40) - top   # keep the pass inside the screen while it slides up
            if vis > 0: c = pi.crop((0, 0, pi.width, min(pi.height, vis))); im.paste(c, (px + 30, top), c)
        kinetic(im, L(["IT'S IN HIS", '*WALLET*'], ['È NEL SUO', '*WALLET*']), 16.2, t, y=110, size=92)
    elif t < 24:
        kinetic(im, L(['HE COMES IN'], ['E ENTRA']), 19.6, t, y=230, size=90, hold=20.9)
        money(im, 21.0, t, L('10 lunches × €20 × 4 weeks', '10 pranzi × €20 × 4 settimane'), 800, y=1240)
    # ---- 2: quiet nights
    elif t < 28:
        im = grade(im, (20, 40, 140), .38); kinetic(im, L(['*QUIET* NIGHTS?'], ['SERATE *VUOTE*?']), 24.1, t, y=300, size=110)
    elif t < 34:
        im = bg(NAVY); d = ImageDraw.Draw(im, 'RGBA')
        st = min(10, max(0, int((t - 28.8) / .33) + 1)) if t > 28.8 else 0
        pi = passimg(st, 580); im.paste(pi, (250, 400), pi); d = ImageDraw.Draw(im, 'RGBA')
        days = L(['MON', 'TUE', 'WED', 'THU', 'FRI'], ['LUN', 'MAR', 'MER', 'GIO', 'VEN'])
        for i, dname in enumerate(days):
            on = i < 4 and t > 31.2 + i * .15; x = 110 + i * 176
            d.rounded_rectangle((x, 1310, x + 150, 1410), 26, fill=BLUE if on else (40, 46, 90))
            d.text((x + 75, 1360), dname, font=F(K, 42), fill=WHITE if on else (110, 116, 160), anchor='mm')
        if t > 32: small(im, L('DOUBLE STAMPS MON TO THU', 'TIMBRI DOPPI DA LUNEDÌ A GIOVEDÌ'), 32, t, 1450, 50, (255, 210, 63))
        kinetic(im, L(['10 STAMPS =', '*1 FREE DESSERT*'], ['10 TIMBRI =', '*1 DOLCE GRATIS*']), 28.2, t, y=130, size=88)
    elif t < 37.5:
        im = bg(NAVY); d = ImageDraw.Draw(im, 'RGBA')
        for i in range(21):
            x = 150 + (i % 7) * 115; y = 560 + (i // 7) * 115
            d.rounded_rectangle((x, y, x + 95, y + 95), 18, fill=(40, 46, 90))
            d.text((x + 47, y + 47), str(i + 1), font=F(B, 36), fill=(150, 156, 200), anchor='mm')
            if t > 34.2 + i * .07: d.line((x + 18, y + 18, x + 77, y + 77), fill=(255, 90, 90), width=8); d.line((x + 77, y + 18, x + 18, y + 77), fill=(255, 90, 90), width=8)
        kinetic(im, L(['3 WEEKS,', '*NO VISIT?*'], ['3 SETTIMANE', '*SENZA VISITE?*']), 34.0, t, y=200, size=100)
        if t > 35.8:
            k = ease((t - 35.8) / .35); notif(d, 90, 1000 + (1 - k) * 300, W - 180, 'Trattoria', L('We miss you. Your free dessert is 2 stamps away.', 'Ci manchi. Il tuo dolce gratis è a 2 timbri.'), k)
            kinetic(im, L(['TIMBRO *REMINDS THEM*'], ['TIMBRO *GLIELO RICORDA*']), 36.1, t, y=1420, size=70)
    elif t < 41.9:
        kinetic(im, L(['100 REGULARS', '+1 VISIT A MONTH'], ['100 CLIENTI ABITUALI', '+1 VISITA AL MESE']), 37.6, t, y=230, size=88)
        money(im, 38.8, t, L('100 × 1 × €25 a head', '100 × 1 × €25 a testa'), 2500, y=1240)
        small(im, L('EXTRA', 'IN PIÙ'), 40.8, t, 1640, 64, (255, 210, 63))
    # ---- 3: birthdays
    elif t < 47:
        im = still(40.0); d, px, py, pw, ph = phone(im, 42.0, t, screen='#f2f2f4')
        d.text((px + 50, py + 120), L('Your card', 'La tua carta'), font=F(K, 60), fill=INK)
        pi = passimg(1, 360); im.paste(pi, (int(px + pw / 2 - 180), int(py + 210)), pi); d = ImageDraw.Draw(im, 'RGBA')
        d.text((px + 50, py + 720), L('Birthday', 'Compleanno'), font=F(B, 38), fill=INK)
        d.rounded_rectangle((px + 40, py + 780, px + pw - 40, py + 880), 24, fill=WHITE, outline=BLUE if t > 44 else (200, 200, 205), width=5)
        typed = L('14 March', '14 marzo')[:max(0, int((t - 44.2) / .12))] if t > 44.2 else ''
        d.text((px + 70, py + 807), typed or L('Day and month', 'Giorno e mese'), font=F(M, 40), fill=INK if typed else (160, 160, 165))
        kinetic(im, L(['ASK FOR', '*ONE DATE*'], ['CHIEDI', '*UNA DATA*']), 42.2, t, y=110, size=92)
    elif t < 53:
        im = still(40.0); d, px, py, pw, ph = phone(im, 47.0, t, screen='lock')
        d.text((px + pw / 2, py + 170), '19:30', font=F(K, 150), fill=WHITE, anchor='ma')
        d.text((px + pw / 2, py + 140), L('Friday 6 March', 'venerdì 6 marzo'), font=F(M, 34), fill=(220, 225, 255), anchor='ma')
        if t > 48.0:
            k = ease((t - 48) / .35); notif(d, px + 30, py + 420 - (1 - k) * 200, pw - 60, 'Trattoria', L("Marco, your birthday's next Friday. Bring the gang, the cake's on us.", 'Marco, venerdì è il tuo compleanno. Porta gli amici, la torta la offriamo noi.'), k)
        kinetic(im, L(['*A WEEK* BEFORE'], ['*UNA SETTIMANA* PRIMA']), 47.2, t, y=150, size=92)
    elif t < 62.6:
        kinetic(im, L(['500 CLIENTS', '≈ *40 BIRTHDAYS*', 'A MONTH'], ['500 CLIENTI', '≈ *40 COMPLEANNI*', 'AL MESE']), 53.3, t, y=220, size=86, hold=58.2)
        if t > 58.4:
            kinetic(im, L(['10 CELEBRATE', 'WITH YOU'], ['10 FESTEGGIANO', 'DA TE']), 58.4, t, y=220, size=86)
            money(im, 59.0, t, L('10 × 7 people × €25', '10 × 7 persone × €25'), 1750, y=1240)
    elif t < 66.6:
        kinetic(im, L(['NOT PER *MEAL*.'], ['NON SUL *PIATTO*.']), 62.9, t, y=200, size=104)
        kinetic(im, L(['PER *CLIENT*.'], ['SUL *CLIENTE*.']), 64.4, t, y=370, size=120)
    else:
        im = bg(BLUE); d = ImageDraw.Draw(im, 'RGBA'); k = ease((t - 66.6) / .5)
        d.text((W / 2, 420), L('COMMENT', 'COMMENTA'), font=F(K, 100), fill=WHITE, anchor='mm')
        s = pop((t - 66.9) / .4)
        d.rounded_rectangle((W / 2 - 400 * s, 520, W / 2 + 400 * s, 740), 40, fill=WHITE)
        if s > .5: d.text((W / 2, 630), 'TIMBRO', font=F(K, int(170 * min(1, s))), fill=BLUE, anchor='mm')
        if t > 67.4:
            d.text((W / 2, 860), L("We'll build your restaurant", 'Creiamo gratis la tessera'), font=F(B, 56), fill=WHITE, anchor='mm')
            d.text((W / 2, 935), L('a loyalty card, for free.', 'fedeltà del tuo ristorante.'), font=F(B, 56), fill=WHITE, anchor='mm')
        if t > 69.5:
            d.rounded_rectangle((110, 1100, W - 110, 1330), 40, fill=(255, 255, 255, 40))
            d.text((W / 2, 1170), L('Know a restaurant owner?', 'Conosci un ristoratore?'), font=F(B, 52), fill=WHITE, anchor='mm')
            d.text((W / 2, 1255), L('Send them this.', 'Mandagli questo video.'), font=F(K, 64), fill=(255, 210, 63), anchor='mm')
        d.text((W / 2, 1600), 'timbro.witkowskidesign.com', font=F(M, 40), fill=(220, 225, 255), anchor='mm')
    return im

def main():
    out = os.path.join(HERE, f'reel-milan-{LANG}.mp4'); tmp = os.path.join(HERE, 'video-only.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    last = None
    for n in range(int(DUR * FPS)):
        t = n / FPS
        try: im = make(warp(t))
        except AttributeError: im = None
        if im is None: im = last
        last = im; ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(['node', '-e', f"require({json.dumps(os.path.join(HERE, '..', 'music.js'))}).addMusic({json.dumps(tmp)})"], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', VOICE, '-filter_complex',
                    '[0:a]volume=0.25[m];[1:a]volume=1.5[v];[m][v]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
    os.remove(tmp); print(out)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:  # preview stills: python3 compose.py 1.0 13 ...
        for a in sys.argv[1:]: make(warp(float(a))).save(os.path.join(os.environ.get('PREVIEW_DIR', '/tmp'), f'c{LANG}{a}.png'))
    else: main()
