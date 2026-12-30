# Phone screens and printed paper for the three films. python3 ui.py -> tex/*.png
import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = dict(stamps='STAMPS', free='FREE', free_k=.5, reward='REWARD', name='NAME', now='now', scan='SCAN FOR YOUR CARD', noapp='No app to download', ready='REWARD READY')     # the words on card, note and stand: a film in another language updates them
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'tex'); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(HERE, '..', 'invisible-regular', 'fonts')
F = lambda n, s: ImageFont.truetype(os.path.join(FD, {'k': 'archivo-black', 'c': 'archivo-bold-cond', 's': 'archivo-semibold'}[n] + '.ttf'), s)
W, H = 1080, 2250
SHOPS = {
 'barber': dict(name='BARBER NINE', bg='#14233F', ink='#F4E9D4', stamp='#D9A441', slots=6, reward='Free haircut', who='MARCO', icon='scissors', sky=('#0A1326', '#1C3157')),
 'salon': dict(name='SALON LUNA', bg='#F3CFC8', ink='#4A1F3D', stamp='#7A2F5E', slots=6, reward='Free blow-dry', who='SOFIA', icon='moon', sky=('#4A2A48', '#E9B9AE')),
 'cafe': dict(name='BAR AURORA', bg='#1F3FD6', ink='#FBF3E4', stamp='#FBF3E4', slots=8, reward='Free coffee', who='GIULIA', icon='cup', sky=('#2A1A12', '#7A5236')),
}
def grad(w, h, a, b):
    A, B = [tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) for c in (a, b)]
    im = Image.new('RGB', (1, h)); im.putdata([tuple(int(x + (y - x) * j / h) for x, y in zip(A, B)) for j in range(h)])
    return im.resize((w, h))
def icon(d, kind, x, y, r, c, bg):
    if kind == 'scissors':
        for s in (-1, 1):
            d.line((x - s * r * .5, y - r * .75, x + s * r * .28, y + r * .3), fill=c, width=max(3, int(r * .15)))
            cx, cy = x + s * r * .38, y + r * .52
            d.ellipse((cx - r * .24, cy - r * .24, cx + r * .24, cy + r * .24), outline=c, width=max(3, int(r * .13)))
    elif kind == 'moon':
        d.ellipse((x - r * .6, y - r * .6, x + r * .6, y + r * .6), fill=c)
        d.ellipse((x - r * .2, y - r * .75, x + r * .9, y + r * .4), fill=bg)
    elif kind == 'bowl':                                                        # a matcha bowl with a leaf above it
        d.pieslice((x - r * .68, y - r * .62, x + r * .68, y + r * .62), 0, 180, fill=c); d.rounded_rectangle((x - r * .26, y + r * .5, x + r * .26, y + r * .74), int(r * .06) + 1, fill=c)
        L = [(x + r * (.62 * u - .31) * .8 + s * r * .17 * math.sin(math.pi * u), y - r * .16 - r * .56 * u + s * r * .17 * math.sin(math.pi * u) * .6) for s, U in ((1, range(0, 13)), (-1, range(12, -1, -1))) for u in (k / 12 for k in U)]; d.polygon(L, fill=c)
    else:
        d.rounded_rectangle((x - r * .55, y - r * .3, x + r * .3, y + r * .5), int(r * .22), fill=c)
        d.ellipse((x + r * .1, y - r * .18, x + r * .62, y + r * .3), outline=c, width=max(3, int(r * .13)))
def slots(n, w, y0):
    per = 3 if n == 6 else 4; gx = w / (per + .35); r = gx * .39
    return [(w / 2 + (k % per - (per - 1) / 2) * gx, y0 + (k // per) * gx * .98) for k in range(n)], r
def card(shop, n, w=960, h=1220, plain=False):
    s = SHOPS[shop]; bg = '#FFFFFF' if plain else s['bg']; ink = '#C9C9CE' if plain else s['ink']
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 54, fill=bg)
    d.ellipse((56, 56, 156, 156), fill=ink); icon(d, s['icon'], 106, 106, 46, bg, ink)
    d.text((184, 106), s['name'], font=F('k', 58), fill=ink, anchor='lm')
    d.text((w - 60, 92), T['stamps'], font=F('s', 28), fill=ink, anchor='rm'); d.text((w - 60, 132), f'{n} / {s["slots"]}', font=F('k', 42), fill=ink, anchor='rm')
    d.line((56, 200, w - 56, 200), fill=ink, width=2)
    pts, r = slots(s['slots'], w - 60, 390)
    for k, (x, y) in enumerate(pts):
        x += 30
        if k < n and not plain:
            d.ellipse((x - r, y - r, x + r, y + r), fill=s['stamp']); icon(d, s['icon'], x, y, r * .82, s['bg'], s['stamp'])
        else:
            d.ellipse((x - r, y - r, x + r, y + r), outline=ink, width=5)
            if k == s['slots'] - 1: d.text((x, y), T['free'], font=F('k', int(r * T['free_k'])), fill=ink, anchor='mm')
    d.text((60, h - 200), T['reward'], font=F('s', 30), fill=ink, anchor='lm'); d.text((60, h - 140), s['reward'], font=F('k', 54), fill=ink, anchor='lm')
    d.text((w - 60, h - 200), T['name'], font=F('s', 30), fill=ink, anchor='rm'); d.text((w - 60, h - 140), s['who'], font=F('k', 54), fill=ink, anchor='rm')
    return im
def qr(d, x, y, size, fg, n=25, seed=9):
    rnd = random.Random(seed); c = size / n
    for i in range(n):
        for j in range(n):
            f = None
            for a, b in ((0, 0), (0, n - 7), (n - 7, 0)):
                u, v = i - a, j - b
                if -1 <= u <= 7 and -1 <= v <= 7: f = 0 <= u <= 6 and 0 <= v <= 6 and (u in (0, 6) or v in (0, 6) or (2 <= u <= 4 and 2 <= v <= 4))
            if f if f is not None else rnd.random() < .47:
                d.rectangle((x + j * c, y + i * c, x + (j + 1) * c + .5, y + (i + 1) * c + .5), fill=fg)
def island(d): d.rounded_rectangle((W/2 - 150, 40, W/2 + 150, 118), 39, fill='#000000')
def wallet(shop, n, plain=False):
    im = Image.new('RGB', (W, H), '#0B0B0E'); d = ImageDraw.Draw(im); island(d)
    d.text((70, 62), '9:41', font=F('s', 46), fill='#FFFFFF'); d.text((60, 215), 'Wallet', font=F('k', 84), fill='#FFFFFF')
    c = card(shop, n, plain=plain); im.paste(c, (60, 370), c)
    d.rounded_rectangle((W/2 - 235, 1680, W/2 + 235, 2150), 40, fill='#FFFFFF'); qr(d, W/2 - 200, 1715, 400, '#111111')
    im.save(f'{OUT}/{shop}-wallet-{"plain" if plain else n}.png')
def lock(shop, body, day, clock):
    s = SHOPS[shop]; im = grad(W, H, *s['sky']); d = ImageDraw.Draw(im); island(d)
    d.text((W/2, 330), day, font=F('s', 58), fill='#FFFFFF', anchor='mm'); d.text((W/2, 520), clock, font=F('k', 270), fill='#FFFFFF', anchor='mm')
    im.save(f'{OUT}/{shop}-lock.png')
    w, h = 1000, 400; n = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(n)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 70, fill='#F7F6F4')
    d.rounded_rectangle((44, 48, 164, 168), 30, fill=s['bg']); icon(d, s['icon'], 104, 108, 48, s['ink'], s['bg'])
    d.text((196, 78), s['name'], font=F('k', 46), fill='#16161A', anchor='lm'); d.text((w - 50, 78), T['now'], font=F('s', 38), fill='#85858C', anchor='rm')
    for i, l in enumerate(body): d.text((196, 142 + i * 62), l, font=F('s', 48), fill='#16161A', anchor='lm')
    n.save(f'{OUT}/{shop}-note.png'); c = im.convert('RGBA'); c.alpha_composite(n, (40, 900)); c.convert('RGB').save(f'{OUT}/{shop}-notified.png')
def paper(shop, n, extra=0):
    """old paper loyalty card, landscape, n inked stamps"""
    w, h = 1360, 860; im = Image.new('RGB', (w, h), '#F2E7D2'); d = ImageDraw.Draw(im); rnd = random.Random(4); ink = '#3A2A20'
    d.text((w/2, 130), 'LOYALTY CARD', font=F('k', 88), fill=ink, anchor='mm'); d.text((w/2, 215), 'collect them all, get one free', font=F('s', 40), fill=ink, anchor='mm')
    s = SHOPS[shop]; per = s['slots'] // 2; gx = 1160 / per
    for k in range(s['slots']):
        x, y = w/2 + (k % per - (per - 1)/2) * gx, 390 + (k // per) * 260; r = 105
        d.ellipse((x-r, y-r, x+r, y+r), outline=ink, width=5)
        if k < n:
            t = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); td = ImageDraw.Draw(t); c = (178, 42, 38, 225)
            td.ellipse((50, 50, 250, 250), outline=c, width=12); icon(td, s['icon'], 150, 150, 74, c, (0, 0, 0, 0))
            t = t.rotate(rnd.uniform(-30, 30)); im.paste(t, (int(x - 150 + rnd.uniform(-12, 12)), int(y - 150 + rnd.uniform(-12, 12))), t)
    im.save(f'{OUT}/{shop}-paper-{n}.png')
def stand(shop):
    s = SHOPS[shop]; w, h = 900, 1200; im = Image.new('RGB', (w, h), s['bg']); d = ImageDraw.Draw(im)
    d.text((w/2, 130), s['name'], font=F('k', 84), fill=s['ink'], anchor='mm'); d.rounded_rectangle((130, 230, 770, 870), 40, fill='#FFFFFF'); qr(d, 175, 275, 550, '#111111')
    d.text((w/2, 970), T['scan'], font=F('k', 58), fill=s['ink'], anchor='mm'); d.text((w/2, 1060), T['noapp'], font=F('s', 50), fill=s['ink'], anchor='mm'); im.save(f'{OUT}/{shop}-stand.png')
if __name__ == '__main__':
    for s in SHOPS:
        for n in range(SHOPS[s]['slots'] + 1): wallet(s, n)
        wallet(s, 0, True); stand(s); card(s, SHOPS[s]['slots']).save(f'{OUT}/{s}-card.png')
    paper('barber', 5); paper('cafe', 7); paper('cafe', 3); paper('cafe', 0)
    lock('barber', ['Hi Marco! Just 1 stamp to go for', 'a free haircut. Come and see us', 'at Barber Nine.'], 'Friday 21 May', '21:07')
    lock('salon', ['Hi Sofia! Just 2 stamps to go for', 'a free blow-dry. Come and see us', 'at Salon Luna.'], 'Wednesday 9 June', '19:40')
    lock('cafe', ['Just 1 stamp to go for a free', 'coffee! See you at Bar Aurora.'], 'Thursday 20 May', '8:12')
