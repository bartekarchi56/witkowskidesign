# Phone screen textures for The Invisible Regular (drawn flat, mapped onto the 3D phone).
#   python3 ui.py  → tex/*.png
import os, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'tex'); os.makedirs(OUT, exist_ok=True)
F = lambda name, size: ImageFont.truetype(os.path.join(HERE, 'fonts', name + '.ttf'), size)
POP, NAVY, NAVY2, WHITE, PALE = '#2B32FF', '#07122E', '#0B1B45', '#FFFFFF', '#DCE8FF'
W, H = 900, 1900          # screen, about the phone's 0.70 x 1.46 m face

def rr(d, box, r, **kw):
    d.rounded_rectangle(box, r, **kw)

def qr(d, x, y, size, n=21, seed=7):
    rnd = random.Random(seed); c = size / n
    d.rectangle((x - 16, y - 16, x + size + 16, y + size + 16), fill=WHITE)
    for i in range(n):
        for j in range(n):
            finder = any(i in r and j in s for r, s in ((range(0, 7), range(0, 7)), (range(0, 7), range(n - 7, n)), (range(n - 7, n), range(0, 7))))
            if finder:
                a, b = (i % (n - 7) if i >= 7 else i), (j % (n - 7) if j >= 7 else j)
                on = a in (0, 6) or b in (0, 6) or (2 <= a <= 4 and 2 <= b <= 4)
            else:
                on = rnd.random() < .48
            if on:
                d.rectangle((x + j * c, y + i * c, x + (j + 1) * c, y + (i + 1) * c), fill=NAVY)

# stamp slots on the card (centres in screen pixels) - the 3D stamps are placed on these
SLOTS = [(150 + 150 * (k % 5), 640 + 150 * (k // 5)) for k in range(10)]

def wallet():
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    d.text((70, 120), 'Wallet', font=F('archivo-black', 76), fill=WHITE)
    # the card
    rr(d, (50, 280, W - 50, 1180), 46, fill=WHITE)
    rr(d, (50, 280, W - 50, 430), 46, fill=POP); d.rectangle((50, 380, W - 50, 430), fill=POP)
    d.text((100, 318), 'BAR AURORA', font=F('archivo-black', 54), fill=WHITE)
    d.text((W - 100, 330), 'TIMBRO', font=F('archivo-bold-cond', 38), fill=PALE, anchor='ra')
    d.text((100, 470), 'GIULIA', font=F('archivo-semibold', 34), fill='#5A6690')
    d.text((W - 100, 470), 'STAMPS', font=F('archivo-semibold', 34), fill='#5A6690', anchor='ra')
    for (cx, cy) in SLOTS:
        d.ellipse((cx - 56, cy - 56, cx + 56, cy + 56), outline=POP, width=7)
    d.text((W // 2, 1000), 'Free coffee at 10', font=F('archivo-semibold', 40), fill='#5A6690', anchor='mm')
    qr(d, W // 2 - 190, 1290, 380)
    d.text((W // 2, 1760), 'Show at the till', font=F('archivo-semibold', 38), fill=PALE, anchor='mm')
    im.save(os.path.join(OUT, 'wallet.png'))

def lock():
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    for y in range(H):  # soft blue glow from the bottom
        t = max(0, (y - H * .35) / (H * .65)); c = tuple(int(a + (b - a) * t * .55) for a, b in ((7, 0x2B), (18, 0x32), (46, 0xFF)))
        d.line((0, y, W, y), fill=c)
    d.text((W // 2, 230), 'Tuesday 14 January', font=F('archivo-semibold', 44), fill=PALE, anchor='mm')
    d.text((W // 2, 400), '9:41', font=F('archivo-black', 230), fill=WHITE, anchor='mm')
    im.save(os.path.join(OUT, 'lock.png'))

def notification():
    w, h = 820, 300
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rr(d, (0, 0, w - 1, h - 1), 48, fill=WHITE)
    rr(d, (36, 40, 136, 140), 26, fill=POP)
    d.ellipse((62, 66, 110, 114), outline=WHITE, width=9)
    d.text((164, 46), 'BAR AURORA', font=F('archivo-black', 38), fill=NAVY)
    d.text((w - 40, 52), 'now', font=F('archivo-semibold', 32), fill='#7A86AE', anchor='ra')
    d.text((164, 112), 'Double stamps today, Giulia.', font=F('archivo-semibold', 40), fill=NAVY)
    d.text((164, 172), 'One more and your coffee', font=F('archivo-semibold', 36), fill='#4A5680')
    d.text((164, 220), 'is on us.', font=F('archivo-semibold', 36), fill='#4A5680')
    im.save(os.path.join(OUT, 'notification.png'))

if __name__ == '__main__':
    wallet(); lock(); notification()
    print('ok', SLOTS[0], SLOTS[-1])
