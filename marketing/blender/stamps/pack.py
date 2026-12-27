# Stamp pictures (the stamp, the round mark) and the name as a plain wordmark, for the two example cards in print/.   python3 pack.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(H, '../../../print'); F = lambda s: ImageFont.truetype(os.path.join(H, '../toykit/fonts/archivo-800-wide.ttf'), s)
def word(lines, size, c, out):
    f = F(size); x = ImageFont.truetype(os.path.join(H, '../toykit/fonts/archivo-800-wide-ext.ttf'), size); pick = lambda ch: x if ch in 'ąćęłńśźżĄĆĘŁŃŚŹŻ' else f; w = int(max(sum(pick(ch).getlength(ch) for ch in l) for l in lines)); im = Image.new('RGBA', (w + 8, int(size * 1.02 * len(lines) + size * .3)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        px = 2
        for ch in l: d.text((px, i * size * 1.02 + size), ch, font=pick(ch), fill=c, anchor='ls'); px += pick(ch).getlength(ch) - size * .02
    im.crop(im.getbbox()).save(out)
for name, kit, bg, cream in (('kurtosz', 'podwalek', '#A3203B', '#FFF1DF'), ('burger', 'burgerstrefa', '#17130F', '#FFC531')):
    A = f'{P}/kit-{kit}/art'; m = Image.open(f'{H}/out/{name}.png'); b = m.getbbox(); m = m.crop(b); s = max(m.size); q = Image.new('RGBA', (int(s * 1.04),) * 2, (0, 0, 0, 0)); q.paste(m, ((q.width - m.width) // 2, (q.height - m.height) // 2)); q = q.resize((360, 360), 1); q.save(f'{A}/stamp.png')
    k = Image.new('RGBA', (360, 360), bg); t = q.resize((270, 270), 1); k.paste(t, (45, 45), t); k.save(f'{A}/mark.png'); word(['PodWałek'] if kit == 'podwalek' else ['BURGER STREFA'], 120, cream, f'{A}/name.png')
