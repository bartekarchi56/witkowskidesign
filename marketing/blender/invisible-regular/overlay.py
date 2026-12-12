# Type for The Invisible Regular, drawn over the Blender frames (type in edit, not in Blender).
# Headlines word by word with a small scale pop, the key phrase on a Timbro blue bar,
# label pills at the bottom (white outline, blue fill when active), end pill COMMENT TIMBRO.
#   python3 overlay.py OUT_DIR   → OUT_DIR/0000.png ... (1080x1920, transparent)
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'overlay')
os.makedirs(OUT, exist_ok=True)
W, H, FPS, END = 1080, 1920, 30, 915
POP = (43, 50, 255, 255)
HEAD = ImageFont.truetype(os.path.join(HERE, 'fonts', 'archivo-black.ttf'), 86)
PILL = ImageFont.truetype(os.path.join(HERE, 'fonts', 'archivo-black.ttf'), 40)
END_F = ImageFont.truetype(os.path.join(HERE, 'fonts', 'archivo-black.ttf'), 58)
f = lambda s: round(s * FPS)

# (start, end, lines); a line is (appear_at_seconds, text); words in [brackets] sit on the blue bar
HEADLINES = [
    (0.10, 3.70, [(0.10, 'GIULIA CAME'), (0.10, '[47 TIMES]')]),
    (3.70, 5.60, [(3.76, 'YOU NEVER KNEW'), (3.76, '[HER NAME]')]),
    (5.60, 12.20, [(5.64, '1ST VISIT [27%]'), (10.80, '3RD VISIT [54%]')]),
    (12.20, 15.00, [(12.20, 'FULL ON SATURDAY.'), (13.44, 'EMPTY ON [TUESDAY.]')]),
    (15.00, 17.40, [(15.04, 'SAME GIULIA.'), (16.24, '[ONE DIFFERENCE.]')]),
    (17.40, 19.65, [(17.44, '9 STAMPS.'), (18.56, '[ONE TO GO.]')]),
    (21.92, 23.80, [(21.92, 'DOUBLE STAMPS'), (21.92, 'TODAY, [GIULIA.]')]),
    (23.84, 30.50, [(23.84, "A CAFÉ DOESN'T"), (23.84, 'LOSE CUSTOMERS.'), (26.24, '[IT FORGETS THEM.]')]),
]
# (start, end, text, x centre, active_from)
PILLS = [
    (0.6, 3.70, 'THIS YEAR', 540, 0.6),
    (12.2, 15.0, 'SATURDAY', 268, 12.2),
    (12.2, 15.0, 'TUESDAY', 812, 13.44),
    (19.65, 21.9, 'TUESDAY', 540, 19.65),
]
CTA = (27.52, 30.50, 'COMMENT TIMBRO')

TOP, MAXW = 150, 980
FONTS = {}
def font(size):
    return FONTS.get(size) or FONTS.setdefault(size, ImageFont.truetype(os.path.join(HERE, 'fonts', 'archivo-black.ttf'), size))

def ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def pop_scale(t):  # 0..1 over the pop: 0.82 → 1.07 → 1
    if t <= 0: return 0
    if t < 0.6: return 0.82 + 0.25 * ease(t / 0.6)
    return 1.07 - 0.07 * ease((t - 0.6) / 0.4)

def parse(txt):
    out, keyed = [], False
    for raw in txt.split(' '):
        k = keyed or raw.startswith('[')
        keyed = k and not raw.endswith(']')
        out.append((raw.strip('[]'), k))
    return out

CACHE = {}
def word_img(w, size):
    key = (w, size)
    if key not in CACHE:
        fnt = font(size); l, t, r, b = fnt.getbbox(w)
        im = Image.new('RGBA', (int(r) + 8, int(size * 1.4)), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((4, int(size * 0.1)), w, font=fnt, fill='white')
        CACHE[key] = im
    return CACHE[key]

def draw_headline(canvas, fr, start, lines):
    rows = [(at, parse(t)) for at, t in lines]
    size = 88
    while max(font(size).getlength(' '.join(w for w, _ in r)) for _, r in rows) > MAXW:
        size -= 2
    fnt, line_h = font(size), int(size * 1.28)
    d = ImageDraw.Draw(canvas)
    seen = {}
    for ri, (at, row) in enumerate(rows):
        y = TOP + ri * line_h
        widths = [fnt.getlength(w) for w, _ in row]; gap = fnt.getlength(' ')
        x = (W - (sum(widths) + gap * (len(row) - 1))) / 2
        boxes = []
        for (w, k), ww in zip(row, widths):
            n = seen.get(at, 0); seen[at] = n + 1          # words keep counting across lines shown together
            boxes.append((x, ww, w, k, f(at) + n * 4)); x += ww + gap
        keyed = [b for b in boxes if b[3]]
        if keyed:  # the blue bar grows from the left as the first key word lands
            x0, x1 = keyed[0][0] - 18, keyed[-1][0] + keyed[-1][1] + 18
            t = ease((fr - keyed[0][4]) / 7)
            if t > 0:
                d.rounded_rectangle((x0, y + 4, x0 + (x1 - x0) * t, y + line_h - 6), 14, fill=POP)
        for (bx, ww, w, k, f0) in boxes:
            s = pop_scale((fr - f0) / 7)
            if s <= 0:
                continue
            im = word_img(w, size)
            if abs(s - 1) > 0.005:
                im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
            a = min(1.0, (fr - f0) / 4)
            if a < 1:
                im = im.copy(); im.putalpha(im.getchannel('A').point(lambda p: int(p * a)))
            cx, cy = bx + ww / 2, y + line_h / 2
            if not k:  # soft shadow so white type reads on any frame
                blk = Image.new('RGBA', im.size, (3, 8, 30, 255))
                blk.putalpha(im.getchannel('A').point(lambda p: int(p * 0.45)))
                canvas.alpha_composite(blk, (int(cx - im.width / 2 + 3), int(cy - im.height / 2 + 5)))
            canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def draw_pill(canvas, fr, text, cx, start, active, font=PILL, y=1500, pad=34, h=78):
    t = ease((fr - f(start)) / 8)
    if t <= 0: return
    tw = font.getlength(text); w = tw + pad * 2
    s = 0.85 + 0.15 * t
    layer = Image.new('RGBA', (int(w) + 12, h + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    on = fr >= f(active)
    if on:
        fill_t = ease((fr - f(active)) / 6)
        d.rounded_rectangle((6, 6, 6 + w, 6 + h), h // 2, fill=(43, 50, 255, int(255 * fill_t)))
    d.rounded_rectangle((6, 6, 6 + w, 6 + h), h // 2, outline=(255, 255, 255, 255), width=4)
    d.text((6 + w / 2, 6 + h / 2 + 2), text, font=font, fill='white', anchor='mm')
    if s != 1:
        layer = layer.resize((int(layer.width * s), int(layer.height * s)), Image.LANCZOS)
    layer.putalpha(layer.getchannel('A').point(lambda p: int(p * t)))
    canvas.alpha_composite(layer, (int(cx - layer.width / 2), int(y + h / 2 - layer.height / 2)))

for fr in range(END + 1):
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for (a, b, lines) in HEADLINES:
        if f(a) <= fr < f(b):
            draw_headline(c, fr, a, lines)
    for (a, b, txt, cx, act) in PILLS:
        if f(a) <= fr < f(b):
            draw_pill(c, fr, txt, cx, a, act)
    if fr >= f(CTA[0]):
        draw_pill(c, fr, CTA[2], 540, CTA[0], CTA[0] + 0.25, END_F, 1430, 46, 104)
    c.save(os.path.join(OUT, f'{fr:04d}.png'), compress_level=1)
print('overlay frames', END + 1)
