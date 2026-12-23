# Instagram covers -> out/cover-FILM.jpg (1080x1920; everything that matters sits in the 3:4 middle the profile grid shows).
#   /opt/bpy5/bin/python cover.py render barber [--draft]     then   python3 cover.py type barber
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE); os.makedirs('out', exist_ok=True)
# shot, second, zoom, how far down the picture moves (share of its height), label, headline rows ([ ] = on a bar), letter colour, bar, letters on the bar
C = dict(barber=('b_neck', .55, .86, .17, 'FOR BARBERS', ("HE’LL", '[FORGET YOU]'), '#FFFFFF', '#D9A441', '#14233F'),
         salon=('s_empty', 1.2, .6, .2, 'FOR HAIR SALONS', ('THEY STOP', '[BOOKING]'), '#3E1230', '#5B2145', '#FFF3EE'),
         cafe=('c_washer', .9, .95, .1, 'FOR CAFÉS', ('7 STAMPS.', '[ONE WASH.]'), '#14224F', '#1F3FD6', '#FFFFFF'))
def shot(k, draft):
    s, t, z, dn = C[k][:4]
    from shots import SHOTS, setup, reset, bpy
    reset(); ex = SHOTS[s]() or {}; setup('CYCLES', 30 if draft else 100, 12 if draft else 96, **ex); sc = bpy.context.scene; f = t * 30; sc.frame_set(int(f), subframe=f % 1)
    d = sc.camera.data; d.animation_data and [d.animation_data.action.fcurves.remove(c) for c in list(getattr(d.animation_data.action, 'fcurves', [])) if c.data_path == 'lens']; d.lens *= z; d.shift_y = dn
    if k == 'cafe':   # plain front behind the headline: no display, knob or lamps
        for o in sc.objects:
            if o.type == 'MESH' and sum((o.matrix_world @ v.co).z for v in o.data.vertices) / max(1, len(o.data.vertices)) > 13.6: o.hide_render = True
    im = sc.render.image_settings; im.file_format = 'PNG'; sc.render.filepath = os.path.abspath(f'stills/cover-{k}.png'); bpy.ops.render.render(write_still=True)
def type_(k):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
    *_, label, rows, ink, bar, on = C[k]; FT = '../invisible-regular/fonts/archivo-black.ttf'; im = Image.open(f'stills/cover-{k}.png').convert('RGB').resize((1080, 1920), 1)
    hi = im.resize((270, 480), Image.BOX).point(lambda v: max(0, int((v - 170) * 1.9))).filter(ImageFilter.GaussianBlur(9)).resize((1080, 1920), 3).point(lambda v: int(v * .3)); im = ImageChops.screen(im, hi)
    X, y = 72, 318; lf = ImageFont.truetype(FT, 50); light = ink == '#FFFFFF'
    size = 220
    while max(ImageFont.truetype(FT, size).getlength(r.strip('[]')) + (72 if r[0] == '[' else 0) for r in rows) > 1080 - 2 * X: size -= 2
    F = ImageFont.truetype(FT, size); H = int(size * 1.2)
    def draw(d, c=None):
        d.text((X + 4, y), label, font=lf, fill=c or ink, anchor='ls')
        for i, r in enumerate(rows):
            if r[0] != '[': d.text((X, y + 44 + H * i + H / 2), r, font=F, fill=c or ink, anchor='lm')
    if light: sh = Image.new('L', im.size, 0); draw(ImageDraw.Draw(sh), 170); im.paste('#000000', (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); draw(d)
    for i, r in enumerate(rows):
        if r[0] == '[': r = r.strip('[]'); t = y + 44 + H * i; w = int(F.getlength(r)) + 72; m = Image.new('L', (w * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 4 - 1, H * 4 - 1), 96, fill=255); im.paste(bar, (X, t + 8), m.resize((w, H), 1)); d.text((X + 36, t + 8 + H / 2), r, font=F, fill=on, anchor='lm')
    im.save(f'out/cover-{k}.jpg', quality=94, subsampling=0)
if __name__ == '__main__':
    for k in [a for a in sys.argv[2:] if a in C]: shot(k, '--draft' in sys.argv) if sys.argv[1] == 'render' else type_(k)
