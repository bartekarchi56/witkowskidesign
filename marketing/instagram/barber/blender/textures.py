# Small pixel textures for the Blender sets (shown with Closest filtering).
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); os.makedirs(D, exist_ok=True)
B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(s): return ImageFont.truetype(B, s)
def txt(d, xy, s, fnt, fill, anchor='mm'):
    d.fontmode = '1'; d.text(xy, s, font=fnt, fill=fill, anchor=anchor)
im = Image.new('RGB', (16, 16)); d = ImageDraw.Draw(im)
for y in range(2):
    for x in range(2): d.rectangle([x * 8, y * 8, x * 8 + 7, y * 8 + 7], fill='#e9e3d6' if (x + y) % 2 else '#1f1f24')
im.resize((16, 16)).save(f'{D}/checker.png')
for name, text, bg, fg in (('sign-old', 'BARBER', '#173a37', '#7fa9a3'), ('sign-new', 'NEW BARBER', '#2a0f2a', '#ff4fb4')):
    im = Image.new('RGB', (80, 20), bg); d = ImageDraw.Draw(im); txt(d, (40, 10), text, font(11 if len(text) < 8 else 9), fg)
    if name == 'sign-new': d.rectangle([1, 1, 78, 18], outline='#ff4fb4')
    im.save(f'{D}/{name}.png')
im = Image.new('RGB', (136, 80), '#f1e6c8'); d = ImageDraw.Draw(im)
txt(d, (68, 13), 'STAMP CARD', font(14), '#7a2b1f'); d.line([12, 26, 123, 26], fill='#c9b48a', width=2)
for i in range(10):
    x, y = 18 + (i % 5) * 25, 42 + (i // 5) * 22
    d.ellipse([x - 8, y - 8, x + 8, y + 8], width=2, outline='#9a7b52', fill='#c22a2a' if i < 3 else None)
im.save(f'{D}/paper-card.png')
im = Image.new('RGB', (24, 56), '#fbfbf6'); d = ImageDraw.Draw(im)
for y in range(6, 52, 5): d.line([4, y, 4 + (y * 7) % 15, y], fill='#a8a8a8')
d.line([4, 46, 19, 46], fill='#555'); im.save(f'{D}/receipt.png')
print('ok')
