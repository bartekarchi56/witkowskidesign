# Covers: a picture of the film, dark, one white and one amber line, same place and size as all our covers.   python3 cover.py
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = ['../covers']
from PIL import Image, ImageDraw; import grade
from title import line; os.chdir(H)
SETS = {'reel-night-wash': ('story', 100, 'If I opened', 'a car wash'), 'reel-night-wash-drove': ('drove', 44, 'Your regular', 'drove past'), 'reel-night-wash-paper': ('paper', 8, 'Paper cards', "can't swim")}
if __name__ == '__main__':
    os.makedirs('out/covers', exist_ok=True)
    for n, (shot, i, a, b) in SETS.items():
        p = f'out/cover/{shot}-{i / 30:.2f}.jpg'; im = grade.grade(Image.open(p if os.path.exists(p) else f'frames/{shot}/{i:04d}.jpg'), i / 30, shot); d = ImageDraw.Draw(im); y = 315
        for s, c in ((a, '#FFFFFF'), (b, '#FFBE5C')):
            f, tr, w = line(s, 116); assert w <= 965, s; x = 540 - w / 2
            for ch in s: d.text((x, y + 93), ch, font=f, fill=c, anchor='ls'); x += f.getlength(ch) + tr
            y += 123
        im.save(f'out/covers/{n}-cover.png')
