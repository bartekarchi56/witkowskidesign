# On-screen words. python3 type.py -> stills with type for approval (stills/final/*.jpg)
import os; from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FT = os.path.join(HERE, '..', 'invisible-regular', 'fonts', 'archivo-black.ttf')
BAR = dict(b=('#D9A441', '#14233F'), s=('#5B2145', '#FFF3EE'), c=('#1F3FD6', '#FFFFFF'))
def lines(im, shop, rows, y=250, size=104, dark=False):
    """rows: plain text, or [text] on the colour bar. Kept inside x 60..850, y 230..1440."""
    f = ImageFont.truetype(FT, size)
    while max(f.getlength(r.strip('[]')) for r in rows) > 780: size -= 2; f = ImageFont.truetype(FT, size)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); top = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(top); h = int(size * 1.22)
    for i, r in enumerate(rows):
        t = r.strip('[]'); yy = y + i * h; w = f.getlength(t)
        if r[0] == '[': d.rounded_rectangle((60, yy, 60 + w + 48, yy + h - 8), 16, fill=BAR[shop][0]); d.text((84, yy + (h - 8) / 2), t, font=f, fill=BAR[shop][1], anchor='lm')
        else: d.text((64, yy + (h - 8) / 2), t, font=f, fill='#3A1A30' if dark else '#FFFFFF', anchor='lm'); None if dark else ds.text((64, yy + (h - 8) / 2 + 4), t, font=f, fill=(0, 0, 0, 170), anchor='lm')
    im = Image.alpha_composite(im.convert('RGBA'), sh.filter(ImageFilter.GaussianBlur(14))); return Image.alpha_composite(im, top)
STILLS = {
 'b_neck': (['HIS MEMORY', "[DOESN'T]"], 0), 'b_wallet': (['[5 OF 6]'], 0), 'b_night': (['[1 TO GO]'], 0), 'b_chair': (['SATURDAY,', '[10 A.M.]'], 0),
 's_empty': (['THEY STOP', '[BOOKING]'], 0), 's_mirror': (['SHE EVEN', '[HUGGED YOU]'], 0), 's_vase': (['STAY', '[IN SIGHT]'], 0), 's_taken': (['TUESDAY:', '[TAKEN]'], 0, 1060),
 'c_fall': (['THEY LOSE', '[THE CARD]'], 0), 'c_washer': (['[7 STAMPS. GONE.]'], 0, 450), 'c_bar': (['[7 OF 8]'], 0), 'c_house': (['ON THE', '[HOUSE]'], 0)}
if __name__ == '__main__':
    os.makedirs('stills/final', exist_ok=True)
    for k, (rows, dk, *y) in STILLS.items():
        p = f'stills/{k}_C.png'
        if os.path.exists(p): lines(Image.open(p).resize((1080, 1920), Image.LANCZOS), k[0], rows, *y, dark=dk).convert('RGB').save(f'stills/final/{k}.jpg', quality=93)
