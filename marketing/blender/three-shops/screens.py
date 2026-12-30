# What the phones show, second by second. Each function returns fn(t) -> PIL image, t in seconds from the start of the shot.
import math, random, os, functools
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import ui
from ui import *
cl = lambda x: max(0., min(1., x)); out = lambda x: 1 - (1 - cl(x)) ** 4; io = lambda x: (lambda c: c * c * (3 - 2 * c))(cl(x))
@functools.lru_cache(None)
def _card(shop, n, plain=False): return card(shop, n, plain=plain)
@functools.lru_cache(None)
def _base(qrc=True):
    im = Image.new('RGB', (W, H), '#0B0B0E'); d = ImageDraw.Draw(im); island(d); d.text((70, 62), '9:41', font=F('s', 46), fill='#FFFFFF'); d.text((60, 215), 'Wallet', font=F('k', 84), fill='#FFFFFF')
    if qrc: d.rounded_rectangle((W/2 - 235, 1680, W/2 + 235, 2150), 40, fill='#FFFFFF'); qr(d, W/2 - 200, 1715, 400, '#111111')
    return im
def stamps(shop, n0, hits, reward=None):
    """n0 stamps already there; one more snaps down at each time in hits: a small dip first, then down in 0.16 s, no bounce"""
    s = SHOPS[shop]; pts, r = slots(s['slots'], 900, 390)
    def f(t):
        n = n0 + sum(t >= h for h in hits); im = _base().copy(); c = _card(shop, n0 + sum(t >= h + .17 for h in hits)).copy(); d = ImageDraw.Draw(c)
        for k, h in enumerate(hits):
            x, y = pts[n0 + k]; x += 30; u = (t - h + .1) / .1
            if 0 < u < 1: rr = r * (1 - .12 * io(u)); d.ellipse((x-r-6, y-r-6, x+r+6, y+r+6), fill=s['bg']); d.ellipse((x-rr, y-rr, x+rr, y+rr), outline=s['ink'], width=6)
            u = (t - h) / .17
            if 0 <= u < 1:
                rr = r * (1.55 - .55 * out(u)); L = Image.new('RGBA', c.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.ellipse((x-rr, y-rr, x+rr, y+rr), fill=s['stamp']); icon(q, s['icon'], x, y, rr * .82, s['bg'], s['stamp'])
                L.putalpha(L.getchannel('A').point(lambda a: int(a * cl(.35 + u)))); c.alpha_composite(L)
            u = (t - h - .1) / .45
            if 0 < u < 1: rr = r * (1 + .32 * out(u)); L = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(L).ellipse((x-rr, y-rr, x+rr, y+rr), outline=s['stamp'], width=7); L.putalpha(L.getchannel('A').point(lambda a: int(a * (1 - u)))); c.alpha_composite(L)
        if reward and t > reward:
            u = out((t - reward) / .35); L = Image.new('RGBA', c.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); q.rounded_rectangle((36, 978, 60 + F('k', 54).getlength(s['reward']) + 24, 1124), 26, fill=s['stamp'])
            q.text((60, 1020), ui.T['ready'], font=F('s', 30), fill=s['bg'], anchor='lm'); q.text((60, 1080), s['reward'], font=F('k', 54), fill=s['bg'], anchor='lm'); L.putalpha(L.getchannel('A').point(lambda a: int(a * u))); c.alpha_composite(L)
        im.paste(c, (60, 370), c); return im
    return f
def slide_in(shop, t0, t1):
    """a blank card slides up into the Wallet, then takes the shop's logo and colours"""
    def f(t):
        u = out((t - t0) / .32); im = _base().copy(); c = _card(shop, 0, True).copy(); v = io((t - t1) / .5)
        if v > 0: m = Image.new('L', c.size, 0); e = int(c.size[1] * v); ImageDraw.Draw(m).rectangle((0, c.size[1] - e, c.size[0], c.size[1]), fill=255); c = Image.composite(_card(shop, 0), c, m)
        d = ImageDraw.Draw(im)
        if u < 1: d.rectangle((0, 1640, W, H), fill='#0B0B0E')
        im.paste(c, (60, int(370 + 1900 * (1 - u))), c); return im
    return f
@functools.lru_cache(None)
def _ink(w, h):
    rnd = random.Random(8); n = Image.new('L', (12, 15)); n.putdata([rnd.randrange(256) for _ in range(180)]); n = n.resize((w // 4, h // 4), Image.BICUBIC); m = Image.new('L', (7, 9)); m.putdata([rnd.randrange(256) for _ in range(63)])
    n = Image.blend(n, m.resize(n.size, Image.BICUBIC), .55); px = n.load(); cx, cy = n.size[0] * .3, n.size[1] * .25; D = math.hypot(*n.size) * .8
    for y in range(n.size[1]):
        for x in range(n.size[0]): px[x, y] = int(cl(.72 * math.hypot(x - cx, y - cy) / D + .28 * px[x, y] / 255) * 255)
    return n.resize((w, h), Image.BICUBIC)
def dye(shop, t0, sec=1.5):
    """colour spreads through the white card like dye in water"""
    def f(t):
        u = io((t - t0) / sec) * 1.15; a, b = _card(shop, 0, True), _card(shop, 0); D = _ink(*a.size); im = _base().copy(); d1 = D.point(lambda v: int(255 * cl((u - v / 255) * 9))); d2 = D.point(lambda v: int(255 * cl((u - .1 - v / 255) * 9)))
        c = a.copy(); pl = Image.new('RGBA', a.size, '#B98AA6'); pl.putalpha(a.getchannel('A')); c = Image.composite(pl, c, d1); c = Image.composite(b, c, d2); im.paste(c, (60, 370), c); return im
    return f
def scan(shop, beep, n=0):
    """camera on the QR stand; at the beep the card is there"""
    st = Image.open(f'{OUT}/{shop}-stand.png').convert('RGB'); bg = st.resize((60, 80)).filter(ImageFilter.GaussianBlur(9)).resize((W, H))
    def f(t):
        u = out((t - beep) / .32); z = 1 + .12 * io(t / max(.1, beep)); s = st.resize((int(690 * z), int(920 * z))).rotate(3 * (1 - io(t / beep)), expand=False, fillcolor=SHOPS[shop]['bg']); im = Image.blend(bg, Image.new('RGB', (W, H), '#0B0B0E'), .55); im.paste(s, ((W - s.width) // 2, 1000 - s.height // 2)); d = ImageDraw.Draw(im); island(d)
        q = 285 * z * (1.12 - .12 * io(t / beep)); cy = 1000 - s.height // 2 + s.height * .458; cx = W / 2
        for a in (-1, 1):
            for b in (-1, 1): d.line((cx + a * q, cy + b * q - b * 90, cx + a * q, cy + b * q, cx + a * q - a * 90, cy + b * q), fill='#FFD60A', width=16, joint='curve')
        d.ellipse((W/2 - 95, 1910, W/2 + 95, 2100), outline='#FFFFFF', width=14); d.ellipse((W/2 - 72, 1933, W/2 + 72, 2077), fill='#FFFFFF')
        if u > 0: L = _base().copy(); c = _card(shop, n); L.paste(c, (60, int(370 + 1500 * (1 - u))), c); im = Image.blend(im, L, cl((t - beep) / .12))
        return im
    return f
def notify(shop, t0, wake=None):
    """lock screen; the message drops in at t0, 0.3 s ease-out. wake: the screen is dark before it"""
    L = Image.open(f'{OUT}/{shop}-lock.png').convert('RGB'); N = Image.open(f'{OUT}/{shop}-note.png').convert('RGBA'); D = Image.new('RGB', (W, H), '#020204')
    def f(t):
        u = out((t - t0) / .3); im = L.convert('RGBA')
        if u > 0: n = N.copy(); n.putalpha(n.getchannel('A').point(lambda a: int(a * cl(u * 1.4)))); im.alpha_composite(n, (40, int(900 - 260 * (1 - u))))
        im = im.convert('RGB'); return im if wake is None else Image.blend(D, im, io((t - wake) / .2))
    return f
def arrive(shop, t0, n=0):
    """dark Wallet; the paper card lands and becomes the digital one"""
    def f(t):
        u = out((t - t0) / .4); im = _base().copy() if u > 0 else _base(False).copy(); c = _card(shop, n)
        if u > 0: z = .8 + .2 * u; k = c.resize((int(960 * z), int(1220 * z))); im.paste(k, ((W - k.width) // 2, 370 + (1220 - k.height) // 2), k)
        return im
    return f
def booking(t0):
    def f(t):
        w, h = 1200, 1500; im = Image.new('RGB', (w, h), '#FFF9F5'); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, 250), fill='#5B2145'); d.text((70, 125), 'TUESDAY', font=F('k', 120), fill='#FFF3EE', anchor='lm'); d.text((w - 70, 125), '18 May', font=F('s', 62), fill='#F3CFC8', anchor='rm')
        for k, (hh, nm) in enumerate((('9:00', 'ANNA'), ('10:00', 'SOFIA'), ('11:00', 'MARTA'), ('12:00', 'GIADA'))):
            y = 310 + k * 290; d.text((70, y + 125), hh, font=F('s', 64), fill='#8A6B7C', anchor='lm')
            if nm == 'SOFIA':
                u = io((t - t0) / .9); x = 330 + 800 * u; d.rounded_rectangle((330, y, 1130, y + 250), 34, outline='#C9A9B8', width=5)
                if u < 1: L = Image.new('RGB', (w, h), '#FFF9F5'); q = ImageDraw.Draw(L); q.rounded_rectangle((330, y, 1130, y + 250), 34, fill='#F3CFC8'); q.text((390, y + 95), nm, font=F('k', 84), fill='#4A1F3D', anchor='lm'); q.text((390, y + 180), 'Colour and blow-dry', font=F('s', 48), fill='#4A1F3D', anchor='lm'); im.paste(L.crop((int(x), y, 1131, y + 251)), (int(x), y)); d = ImageDraw.Draw(im)
            else: d.rounded_rectangle((330, y, 1130, y + 250), 34, fill='#EFE3E0'); d.text((390, y + 125), nm, font=F('k', 84), fill='#9A7F8C', anchor='lm')
        return im
    return f
def props():
    """printed things: calendar pages, pizza menu, parking tickets, a work laptop"""
    for n in (3, 10, 17, 24):
        im = Image.new('RGB', (1000, 1150), '#F8F1E3'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1000, 240), fill='#B5452F'); d.text((500, 125), 'MONDAY', font=F('k', 150), fill='#F8F1E3', anchor='mm'); d.text((500, 650), str(n), font=F('k', 560), fill='#14233F', anchor='mm'); d.text((500, 1050), 'MAY', font=F('k', 90), fill='#B98A3E', anchor='mm'); im.save(f'{OUT}/cal-{n}.png')
    im = Image.new('RGB', (1000, 1400), '#C8372B'); d = ImageDraw.Draw(im); d.rectangle((40, 40, 960, 1360), outline='#FBEFD9', width=10); d.text((500, 170), 'PIZZA', font=F('k', 220), fill='#FBEFD9', anchor='mm'); d.text((500, 310), 'TAKE AWAY MENU', font=F('k', 66), fill='#F2C14E', anchor='mm')
    d.ellipse((250, 380, 750, 880), fill='#D99A4E'); d.ellipse((285, 415, 715, 845), fill='#F2C14E'); rnd = random.Random(3)
    for a, r in ((0, 120), (1.3, 140), (2.5, 130), (3.7, 145), (5., 130), (0, 0)): x, y = 500 + r * math.cos(a), 630 + r * math.sin(a); d.ellipse((x - 46, y - 46, x + 46, y + 46), fill='#A62B20')
    for k, t in enumerate(('Margherita', 'Diavola', 'Quattro formaggi', 'Capricciosa')): d.text((500, 970 + k * 95), t, font=F('c', 74), fill='#FBEFD9', anchor='mm')
    im.save(f'{OUT}/pizza.png')
    im = Image.new('RGB', (700, 1200), '#FFF7D6'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 700, 190), fill='#E0A21B'); d.text((350, 95), 'PARKING', font=F('k', 120), fill='#FFFFFF', anchor='mm'); d.text((350, 300), 'TICKET', font=F('k', 110), fill='#2A2A2A', anchor='mm')
    for k in range(9): d.rectangle((70, 420 + k * 62, (620, 500, 580)[k % 3], 438 + k * 62), fill='#B8AE8E')
    for x in range(70, 630, 14): d.rectangle((x, 1010, x + random.Random(x).choice((4, 8)), 1130), fill='#2A2A2A')
    im.save(f'{OUT}/ticket.png')
    im = Image.new('RGB', (1600, 1000), '#F4F1F6'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1600, 110), fill='#3B3550'); d.text((400, 55), 'Monday: 9 meetings', font=F('k', 60), fill='#FFFFFF', anchor='lm'); rnd = random.Random(6)
    for c in range(5):
        for k in range(6):
            if rnd.random() < .85: d.rounded_rectangle((40 + c * 310, 150 + k * 138, 330 + c * 310, 272 + k * 138), 14, fill=rnd.choice(('#E9A7AE', '#B9A5D6', '#F2C98A', '#9CC3BD')))
    im.save(f'{OUT}/laptop.png')
if __name__ == '__main__': props()
