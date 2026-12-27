# Title on every cover, same place, same size family, then a picture of the profile grid (3:4 crop) to judge them together.
#   python3 title.py [RENDER_DIR] [OUT_DIR]     (OUT_DIR ../../instagram/en writes the real covers)
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from grounds import GROUND, BLUE
SRC = sys.argv[1] if len(sys.argv) > 1 else 'out/final'; OUT = sys.argv[2] if len(sys.argv) > 2 else 'out/covers'; os.makedirs(OUT, exist_ok=True)
F = '../toykit/fonts/archivo-800-wide.ttf'; TOP, SIZE, WIDE = 315, 116, 965       # Instagram's grid cuts 240 px at the top and at the bottom
GRID = ['inside-phone', 'street', 'three-oclock', 'friend', 'double', 'dominoes', 'birthday', 'review', 'three-cafes']
def line(s, sz):
    f = ImageFont.truetype(F, sz); tr = -.035 * sz; return f, tr, sum(f.getlength(c) + tr for c in s) - tr
def title(im, name):
    g, a, b = GROUND[name]; cols = ('#FFFFFF', '#FFD65C') if g == BLUE else ('#16151C', '#2B2FFF'); d = ImageDraw.Draw(im); y = TOP
    sz = SIZE
    for q in (a, b): assert line(q, sz)[2] <= WIDE, (name, q, 'is too long: shorten the words, never the letters')
    for s, c in zip((a, b), cols):
        f, tr, w = line(s, sz); x = 540 - w / 2
        for ch in s: d.text((x, y + sz * .8), ch, font=f, fill=c, anchor='ls'); x += f.getlength(ch) + tr
        y += int(sz * 1.06)
    return im
if __name__ == '__main__':
    W, HH, G = 360, 480, 4; n = [k for k in GRID if os.path.exists(f'{SRC}/{k}-0.00.jpg')]; sheet = Image.new('RGB', (3 * W + 2 * G, 3 * HH + 2 * G), 'white')
    for i, k in enumerate(GRID):
        if k not in n: continue
        im = title(Image.open(f'{SRC}/{k}-0.00.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 40, 2)), k); im.save(f'{OUT}/reel-{k}-cover.png')
        sheet.paste(im.crop((0, 240, 1080, 1680)).resize((W, HH), Image.LANCZOS), ((i % 3) * (W + G), (i // 3) * (HH + G)))
    os.makedirs('out', exist_ok=True); sheet.save('out/grid.jpg', quality=93); print(len(n), 'covers')
