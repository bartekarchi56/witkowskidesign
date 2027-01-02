# Puts the opening line on each picture and makes the overview.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
F = lambda z: ImageFont.truetype('../toykit/fonts/archivo-800-wide.ttf', z); N = '#141B3C'
T = dict(claw=('1', ['This is how most', 'cafés find customers.']), leak=('2', ['A café', 'without', 'regulars.']), ten=('3', ['The 10th coffee', "isn't free."]), wallet=('4', ['Find your café', 'in this wallet.']), wash=('5', ['Where loyalty cards', 'go to die.']))
A = []
for k, (n, L) in T.items():
    im = Image.open(f'out/raw/{k}-0.00.jpg').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 50, 2)); d = ImageDraw.Draw(im); z = 82 if n == '2' else 90
    while max(d.textlength(l, font=F(z)) for l in L) > 930: z -= 2
    for i, l in enumerate(L): d.text((75, 210 + i * z * 1.12), l, font=F(z), fill=N)
    d.ellipse((72, 80, 172, 180), fill=N); d.text((122, 130), n, font=F(58), fill='#FFFFFF', anchor='mm'); im.save(f'out/idea-{n}-{k}.jpg', quality=93); A.append(im)
b = Image.new('RGB', (5 * 560 + 40, 1040), '#FFFFFF')
for i, a in enumerate(A): b.paste(a.resize((540, 960), Image.LANCZOS), (40 + i * 560 - 10, 40))
b.save('out/ideas.jpg', quality=92)
