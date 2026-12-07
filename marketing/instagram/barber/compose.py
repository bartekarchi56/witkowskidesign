# Barber reel: draws captions, phone screens and the end screen on the 270x480 Blender frames
# (pixel font, no anti-aliasing), scales 4x with nearest neighbour and encodes 1080x1920 30 fps with music.
#   python3 compose.py [en|it]      (default: both)
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, S, FPS, DUR = 270, 480, 4, 30, 34
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONTS = {}
def font(n): return FONTS.setdefault(n, ImageFont.truetype(BOLD, n))
NAVY, BLUE, GOLD, INK = '#0d1a5c', '#2c52ff', '#ffd23f', '#0b0b14'
T = {
 'en': dict(c1='You give Marco a *fresh* *fade*,', c2='and on his way out he says:', see='SEE YOU IN|3 WEEKS!', weeks=['3 WEEKS', '4 WEEKS', '6 WEEKS'],
   c3='Three weeks go by. Four. Six.', c3b='His fade grows out, and he *never* comes back.', c4='He went to the *new* barber across the street.',
   c5='Your paper stamp card?', c5b='Lost in his wallet, under the receipts.', c6='With *Timbro*, his card lives in his phone\'s Wallet,',
   c6b='and every cut adds a stamp.', c7='If he\'s late coming back,', c7b='*Timbro* messages him for you:', c8='So this time, Marco comes back *before* his fade grows out.',
   shop='FADE & CO', member='MEMBER', stamps='STAMPS', reward='10th cut free', note='Marco, your fade is due ✂|Book this week: stamp 5 of 10.', now='now',
   cmt='Comment', build='We\'ll build your card for you.', free='30 days free', day='Tuesday 26 January'),
 'it': dict(c1='Fai a Marco una *sfumatura* perfetta,', c2='e uscendo ti dice:', see='CI VEDIAMO|TRA 3 SETTIMANE!', weeks=['3 SETTIMANE', '4 SETTIMANE', '6 SETTIMANE'],
   c3='Passano tre settimane. Quattro. Sei.', c3b='La sfumatura cresce, e lui *non* *torna* più.', c4='È andato dal barbiere *nuovo* di fronte.',
   c5='La tua tessera di carta?', c5b='Persa nel portafoglio, sotto gli scontrini.', c6='Con *Timbro*, la sua tessera vive nel Wallet del telefono,',
   c6b='e ogni taglio aggiunge un timbro.', c7='Se tarda a tornare,', c7b='*Timbro* gli scrive al posto tuo:', c8='Così stavolta, Marco torna *prima* che la sfumatura cresca.',
   shop='FADE & CO', member='CLIENTE', stamps='TIMBRI', reward='10° taglio gratis', note='Marco, è ora della sfumatura ✂|Prenota: timbro 5 di 10.', now='ora',
   cmt='Commenta', build='Creiamo noi la tua tessera.', free='30 giorni gratis', day='martedì 26 gennaio'),
}
CAPS = [('c1', .3, 4.3), ('c2', 4.6, 5.6), ('c3', 7.2, 9.5), ('c3b', 9.5, 11.3), ('c4', 11.6, 14), ('c5', 14.2, 15.8), ('c5b', 15.8, 17.6),
        ('c6', 17.8, 20.7), ('c6b', 20.7, 22.6), ('c7', 22.8, 24), ('c7b', 24, 26.4), ('c8', 26.6, 29.4)]
SCR = json.load(open(os.path.join(HERE, 'blender', 'screen.json')))

def words_wrap(text, fnt, maxw, d):
    lines, cur = [], []
    for w in text.split(' '):
        test = ' '.join(x.replace('*', '') for x in cur + [w])
        if cur and d.textlength(test, font=fnt) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    return lines + [cur]
def caption(im, d, text, t, t0):
    k = min(1, (t - t0) / .25); fnt = font(12)
    lines = words_wrap(text, fnt, W - 40, d); lh = 16; h = len(lines) * lh + 10
    y0 = 34 + round((1 - k) * 8)
    wmax = max(d.textlength(' '.join(x.replace('*', '') for x in l), font=fnt) for l in lines)
    x0 = (W - wmax) // 2 - 7
    d.rectangle([x0 + 2, y0 + 2, W - x0 + 2, y0 + h + 2], fill=INK)  # hard pixel shadow
    d.rectangle([x0, y0, W - x0, y0 + h], fill='#fffaf0', outline=INK)
    for i, l in enumerate(lines):
        lw = d.textlength(' '.join(x.replace('*', '') for x in l), font=fnt); x = (W - lw) / 2
        for j, w in enumerate(l):
            hi = w.startswith('*'); w = w.replace('*', '') + (' ' if j < len(l) - 1 else '')
            d.text((round(x), y0 + 5 + i * lh), w, font=fnt, fill='#d6263b' if hi else INK); x += d.textlength(w, font=fnt)

def pop(t, t0, d=.25): return 0 if t < t0 else min(1, (t - t0) / d)
def card_ui(d, L, x0, y0, x1, y1, n, t):
    w = x1 - x0; cx = (x0 + x1) / 2
    d.rectangle([x0, y0, x1, y1], fill='#0b0f1a')
    d.text((x0 + 10, y0 + 6), '9:41', font=font(9), fill='#ffffff')
    d.text((x0 + 10, y0 + 30), 'Wallet', font=font(18), fill='#ffffff')
    cy0 = y0 + 60; cy1 = cy0 + 170
    d.rectangle([x0 + 6, cy0, x1 - 6, cy1], fill='#1b1b1f', outline='#c9a24a', width=2)
    d.text((x0 + 14, cy0 + 10), L['shop'], font=font(15), fill='#c9a24a')
    d.text((x0 + 14, cy0 + 36), L['member'], font=font(8), fill='#9a9aa6'); d.text((x0 + 14, cy0 + 47), 'MARCO', font=font(13), fill='#ffffff')
    d.text((x1 - 14, cy0 + 36), L['stamps'], font=font(8), fill='#9a9aa6', anchor='ra'); d.text((x1 - 14, cy0 + 47), f'{n}/10', font=font(13), fill='#ffffff', anchor='ra')
    gw = (w - 28) / 5
    for i in range(10):
        sx = x0 + 14 + gw * (i % 5) + gw / 2; sy = cy0 + 88 + (i // 5) * (gw + 3); r = gw / 2 - 3
        k = (pop(t, 18.2 + i * .25) if i < 4 else pop(t, 21.2, .2)) if i < n else 0
        if k > 0:
            rr = r * (1.5 - .5 * k); d.rectangle([sx - rr, sy - rr, sx + rr, sy + rr], fill='#c9a24a'); d.text((sx, sy), '✂', font=font(int(r * 1.5)), fill='#1b1b1f', anchor='mm')
        else: d.rectangle([sx - r, sy - r, sx + r, sy + r], outline='#5a5a64')
    d.text((cx, cy1 - 12), L['reward'], font=font(10), fill='#c9a24a', anchor='mm')
    qs = 92; qy = cy1 + 16
    d.rectangle([cx - qs / 2 - 5, qy - 5, cx + qs / 2 + 5, qy + qs + 5], fill='#ffffff')
    import random; rnd = random.Random(5); cell = qs / 23
    for i in range(23):
        for j in range(23):
            fin = lambda a, b: a < 7 and b < 7
            if any(fin(p, q) for p, q in ((i, j), (22 - i, j), (i, 22 - j))):
                a2 = min(i, 22 - i) if (22 - i) < 7 else i; b2 = min(j, 22 - j) if (22 - j) < 7 else j
                on = a2 in (0, 6) or b2 in (0, 6) or (2 <= a2 <= 4 and 2 <= b2 <= 4)
            else: on = rnd.random() < .5
            if on: d.rectangle([cx - qs / 2 + i * cell, qy + j * cell, cx - qs / 2 + (i + 1) * cell - 1, qy + (j + 1) * cell - 1], fill='#000000')
    k = pop(t, 21.0, .6)
    if 0 < k < 1: d.rectangle([cx - qs / 2 - 7, qy - 7, cx + qs / 2 + 7, qy + qs + 7], outline='#3fd67a', width=3)
def lock_ui(d, L, x0, y0, x1, y1, t):
    cx = (x0 + x1) / 2
    for i in range(int(y1 - y0)):
        k = i / (y1 - y0); c = tuple(int(a + (b - a) * k) for a, b in ((44, 3), (82, 5), (255, 26)))
        d.line([x0, y0 + i, x1, y0 + i], fill=c)
    d.text((cx, y0 + 50), L['day'], font=font(10), fill='#dfe6ff', anchor='mm'); d.text((cx, y0 + 86), '9:41', font=font(44), fill='#ffffff', anchor='mm')
    k = pop(t, 23.0, .3)
    if k > 0:
        ny = y0 + 130 - round((1 - k) * 24); lines = L['note'].split('|')
        d.rectangle([x0 + 6, ny, x1 - 6, ny + 78], fill='#eef1f8', outline='#ffffff')
        d.rectangle([x0 + 12, ny + 8, x0 + 28, ny + 24], fill=BLUE); d.text((x0 + 20, ny + 16), 'T', font=font(11), fill='#ffffff', anchor='mm')
        d.text((x0 + 34, ny + 11), 'TIMBRO', font=font(9), fill='#555b6e'); d.text((x1 - 12, ny + 11), L['now'], font=font(9), fill='#555b6e', anchor='ra')
        y = ny + 32
        for j, line in enumerate(lines):
            for part in words_wrap(line, font(11 if j == 0 else 10), x1 - x0 - 24, d):
                d.text((x0 + 12, y), ' '.join(part), font=font(11 if j == 0 else 10), fill=INK if j == 0 else '#333'); y += 13
def end_screen(im, d, L, t):
    d.rectangle([0, 0, W, H], fill='#ffffff')
    for y in range(0, H, 6): d.line([0, y, W, y], fill='#f1f3fb')
    k = pop(t, 29.6, .3); d.text((W / 2, 150 - (1 - k) * 8), L['cmt'], font=font(20), fill=NAVY if k else '#ffffff', anchor='mm')
    k = pop(t, 30.0, .25)
    if k:
        sz = 1 + (1 - k) * .6; f = font(int(46 * sz)); d.text((W / 2, 205), 'TIMBRO', font=f, fill=NAVY, anchor='mm')
    k = pop(t, 30.6, .2)
    if k:  # pixel rubber stamp
        cx, cy, r = W / 2 + 92, 262, int(24 * (1.5 - .5 * k))
        d.rectangle([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=3); d.text((cx, cy), '✂', font=font(int(r * 1.1)), fill=BLUE, anchor='mm')
    k = pop(t, 31.1, .3)
    if k: d.text((W / 2, 310 - (1 - k) * 6), L['build'], font=font(11), fill=INK, anchor='mm')
    k = pop(t, 32.7, .3)
    if k:
        fw = d.textlength(L['free'], font=font(14)); d.rectangle([W / 2 - fw / 2 - 10, 330, W / 2 + fw / 2 + 10, 356], fill=BLUE)
        d.text((W / 2, 343), L['free'], font=font(14), fill='#ffffff', anchor='mm')
    d.text((W / 2, 455), 'timbro.witkowskidesign.com', font=font(9), fill='#6b7196', anchor='mm')

def frame(t, L):
    if t >= 29.4: im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); d.fontmode = '1'; end_screen(im, d, L, t); return im
    im = Image.open(os.path.join(HERE, 'frames', f'{min(int(t * 12), 352):04d}.png')).convert('RGB'); d = ImageDraw.Draw(im); d.fontmode = '1'
    if 17.6 <= t < 26.4:
        x0, x1, y0, y1 = round(SCR['x0']) + 1, round(SCR['x1']) - 1, round(SCR['y0']) + 1, round(SCR['y1']) - 1
        if t < 22.6: card_ui(d, L, x0, y0, x1, y1, 5 if t >= 21.2 else 4, t)
        else: lock_ui(d, L, x0, y0, x1, y1, t)
    if 5.6 <= t < 6.9:  # speech bubble
        k = pop(t, 5.6, .15); lines = L['see'].split('|'); f = font(15 if len(lines[1]) < 10 else 12)
        bw = max(d.textlength(x, font=f) for x in lines) + 16; bx, by = 150 - bw / 2 + 10, 120 - (1 - k) * 10
        d.rectangle([bx + 3, by + 3, bx + bw + 3, by + 46 + 3], fill=INK); d.rectangle([bx, by, bx + bw, by + 46], fill='#ffffff', outline=INK, width=2)
        d.polygon([(bx + 30, by + 46), (bx + 22, by + 60), (bx + 44, by + 46)], fill='#ffffff', outline=INK)
        for i, x in enumerate(lines): d.text((bx + bw / 2, by + 14 + i * 18), x, font=f, fill='#d6263b' if i else INK, anchor='mm')
    if 7.2 <= t < 11.4:  # calendar page
        i = 2 if t >= 8.9 else 1 if t >= 8.3 else 0; k = pop(t, (7.4, 8.3, 8.9)[i], .15)
        cx, cy = 200, 300 - (1 - k) * 6
        d.rectangle([cx - 46, cy, cx + 46, cy + 50], fill='#ffffff', outline=INK, width=2); d.rectangle([cx - 46, cy, cx + 46, cy + 12], fill='#d6263b', outline=INK, width=2)
        d.text((cx, cy + 31), L['weeks'][i], font=font(10 if len(L['weeks'][i]) < 9 else 8), fill=INK, anchor='mm')
    for key, t0, t1 in CAPS:
        if t0 <= t < t1: caption(im, d, L[key], t, t0)
    return im

def render(lang):
    L = T[lang]; out = os.path.join(HERE, f'barber-{lang}.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W * S}x{H * S}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for n in range(FPS * DUR): ff.stdin.write(frame(n / FPS, L).resize((W * S, H * S), Image.NEAREST).tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(['node', '-e', f"require({json.dumps(os.path.join(HERE, '..', 'music.js'))}).addMusic({json.dumps(out)})"], check=True)
    print('done', out)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'still':
        L = T[sys.argv[2]]; frame(float(sys.argv[3]), L).resize((W * 2, H * 2), Image.NEAREST).save(sys.argv[4])
    else:
        for lang in (sys.argv[1:] or ['en', 'it']): render(lang)
