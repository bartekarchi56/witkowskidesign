# Inna reel: puts the Blender frames together with captions, the counter sign, the phone screens and the end screen,
# then encodes 1080x1920 30 fps with music.   python3 compose.py en|it
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FR = os.path.join(HERE, 'frames')
W, H, FPS, DUR = 1080, 1920, 30, 34
LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; K = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
F = lambda p, s: ImageFont.truetype(p, s)
GREEN, INK, PINK = (0, 153, 94), (23, 23, 28), (168, 52, 74)

T = {
 'en': [(0, 4.5, 'Meet Inna.\nShe checks every nail.'), (4.5, 8, '9 manicures done.\nThe 10th is free.'),
        (8, 12, 'But where is\nher stamp card?'), (17, 21, 'So she crosses the street...'),
        (26, 30, 'Her card lives in her phone.\nIt never gets lost.')],
 'it': [(0, 4.5, 'Lei è Inna.\nControlla ogni unghia.'), (4.5, 8, '9 manicure fatte.\nLa 10ª è gratis.'),
        (8, 12, 'Ma dov\'è la sua\ntessera timbri?'), (17, 21, 'Così attraversa la strada...'),
        (26, 30, 'La tessera vive nel telefono.\nNon si perde mai.')],
}[LANG]
TX = {'en': dict(sign1='NO CARD', sign2='NO FREE MANICURE', phone='...to the salon with Timbro', card='Nail Studio',
                 stamps='9 / 10 stamps', notif_t='Nail Studio', notif='Inna, your 10th manicure is free!', now='now',
                 end1='Comment', end3="We'll build your card for you.", end4='30 days free'),
      'it': dict(sign1='SENZA TESSERA', sign2='NIENTE MANICURE GRATIS', phone='...al salone con Timbro', card='Nail Studio',
                 stamps='9 / 10 timbri', notif_t='Nail Studio', notif='Inna, la tua 10ª manicure è gratis!', now='ora',
                 end1='Commenta', end3='Creiamo noi la tua tessera.', end4='30 giorni gratis')}[LANG]

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def caption(im, s, a=1):
    d = ImageDraw.Draw(im, 'RGBA'); f = F(K, 66); lines = s.split('\n'); y = 250
    for ln in lines:
        w = d.textlength(ln, font=f); x = (W - w) / 2
        d.rounded_rectangle((x - 28, y - 14, x + w + 28, y + 80), 24, fill=(255, 255, 255, int(235 * a)))
        d.text((x, y), ln, font=f, fill=INK + (int(255 * a),)); y += 102

def sign(im, t):
    a = ease((t - 13) / .4); d = ImageDraw.Draw(im, 'RGBA'); y0 = 300 - (1 - a) * 80
    d.rounded_rectangle((150, y0, 930, y0 + 330), 30, fill=(255, 255, 255, int(245 * a)), outline=PINK + (int(255 * a),), width=10)
    for s, yy, sz in ((TX['sign1'], 60, 96), (TX['sign2'], 190, 56)):
        f = F(K, sz); w = d.textlength(s, font=f); d.text(((W - w) / 2, y0 + yy), s, font=f, fill=PINK + (int(255 * a),))

def card(d, x, y, w, stamps=9, glow=0):
    h = int(w * .63); d.rounded_rectangle((x, y, x + w, y + h), 36, fill=GREEN)
    d.text((x + 44, y + 40), TX['card'], font=F(K, 54), fill='white')
    r = 34; gap = (w - 88 - 2 * r * 5) / 4
    for i in range(10):
        cx = x + 44 + r + (i % 5) * (2 * r + gap); cy = y + 190 + (i // 5) * 96
        full = i < stamps
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255) if full else None, outline='white', width=5)
        if full: d.text((cx, cy), '★', font=F('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 34), fill=GREEN, anchor='mm')
        elif glow: d.text((cx, cy), 'FREE' if LANG == 'en' else 'GRATIS', font=F(K, 15), fill='white', anchor='mm')
    d.text((x + 44, y + h - 70), TX['stamps'], font=F(B, 36), fill='white')

def phone(t, bg):
    im = bg.filter(ImageFilter.GaussianBlur(18)); d = ImageDraw.Draw(im, 'RGBA')
    k = ease((t - 21) / .5); px, py, pw, ph = 190, 330 + (1 - k) * 900, 700, 1420
    d.rounded_rectangle((px - 18, py - 18, px + pw + 18, py + ph + 18), 96, fill=INK)
    d.rounded_rectangle((px, py, px + pw, py + ph), 80, fill=(246, 244, 240))
    d.rounded_rectangle((px + pw / 2 - 90, py + 22, px + pw / 2 + 90, py + 70), 24, fill=INK)
    d.text((px + 60, py + 120), 'Wallet', font=F(K, 64), fill=INK)
    card(d, int(px + 50), int(py + 240), pw - 100, glow=t > 23.5)
    if t > 23.2:
        n = ease((t - 23.2) / .4); ny = py + 80 - (1 - n) * 220
        d.rounded_rectangle((px + 30, ny, px + pw - 30, ny + 200), 40, fill=(255, 255, 255, int(250 * n)), outline=(0, 0, 0, int(40 * n)), width=3)
        d.rounded_rectangle((px + 60, ny + 40, px + 140, ny + 120), 20, fill=GREEN + (int(255 * n),))
        d.text((px + 100, ny + 80), 'T', font=F(K, 50), fill=(255, 255, 255, int(255 * n)), anchor='mm')
        d.text((px + 170, ny + 38), TX['notif_t'], font=F(K, 36), fill=INK + (int(255 * n),))
        d.text((px + pw - 70, ny + 42), TX['now'], font=F(B, 28), fill=(120, 120, 120, int(255 * n)), anchor='ra')
        d.text((px + 170, ny + 92), TX['notif'], font=F(B, 31), fill=INK + (int(255 * n),))
    caption(im, TX['phone'])
    return im

def end(t):
    im = Image.new('RGB', (W, H), GREEN); d = ImageDraw.Draw(im); a = ease((t - 30) / .5)
    d.text((W / 2, 620), TX['end1'], font=F(K, 90), fill='white', anchor='mm')
    s = 1 + .04 * (1 - a); f = F(K, int(200 * s)); d.text((W / 2, 820), 'TIMBRO', font=f, fill=(255, 230, 140), anchor='mm')
    d.text((W / 2, 1060), TX['end3'], font=F(B, 56), fill='white', anchor='mm')
    d.rounded_rectangle((W / 2 - 300, 1180, W / 2 + 300, 1300), 60, fill='white')
    d.text((W / 2, 1240), TX['end4'], font=F(K, 58), fill=GREEN, anchor='mm')
    return im

def main():
    out = os.path.join(HERE, f'inna-{LANG}.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    last = None; pbg = Image.open(os.path.join(FR, f'{21 * FPS:04d}.png')).convert('RGB')
    for n in range(DUR * FPS):
        t = n / FPS
        if t >= 30: im = end(t)
        elif 21 <= t < 26: im = phone(t, pbg)
        else:
            p = os.path.join(FR, f'{n:04d}.png')
            im = Image.open(p).convert('RGB') if os.path.exists(p) else last.copy(); last = im.copy()
            if 13 <= t < 17: sign(im, t)
            for a, b, s in T:
                if a <= t < b: caption(im, s, min(1, (t - a) * 4, (b - t) * 4))
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(['node', '-e', f"require({json.dumps(os.path.join(HERE, '..', 'music.js'))}).addMusic({json.dumps(out)})"], check=True)
    print(out)

if __name__ == '__main__': main()
