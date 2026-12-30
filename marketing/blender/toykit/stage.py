# Toy sets shared by the 3D reels (inside-phone, street): light, people, props and the frame-by-frame Cycles runner.
# A film's scene.py puts its own folder first on sys.path (for its cut.py), then: from stage import *
import sys, os, math; HERE_ = os.path.dirname(os.path.abspath(sys.argv[0])); sys.path[:0] = [HERE_, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'three-shops')]
import ui; from PIL import Image, ImageDraw, ImageFont
TEX_ = os.path.join(HERE_, 'out', 'tex'); os.makedirs(TEX_, exist_ok=True); ui.OUT = TEX_; ui.SHOPS['cafe'].update(sky=('#FF5F33', '#FFC94D'), bg='#2447E0')
from kit import *
import kit, screens as S; kit.TEX = S.OUT = TEX_
from cut import *
TWOS = globals().get('TWOS', 1)
BUTTER, BLUE, CREAM, ORANGE, INK, MINT = '#FFD65C', '#2447E0', '#FFF4DF', '#FF5F33', '#1B1A22', '#1F9E77'
eo = lambda x, p=3: 1 - (1 - max(0., min(1., x))) ** p; io = lambda x: (lambda c: c * c * (3 - 2 * c))(max(0., min(1., x)))
UPD = []; SHOTS = {}; STATE = {}                # STATE: anything else that changes the picture (glow strengths), so equal frames are recognised
def shot(f): SHOTS[f.__name__] = f; return f
def spring(u): return 1 - math.exp(-6 * u) * math.cos(11 * u) if u > 0 else 0.
def hide(g, h):
    for o in [g, *g.children_recursive]: o.hide_render = h
def sun(az=-40, el=38, power=5.2, c='#FFE9C4'):
    """sunlight through a window: the bars throw the diagonal shadows on the wall"""
    piv = empty((0, 6, 14)); l = bpy.data.lights.new('sun', 'SUN'); l.energy = power; l.color = lin(c)[:3]; l.angle = R(1.3); o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o); o.parent = piv; o.location = (0, 0, 40)
    b = mat('#222222', 1); bars = [box((1.3, 90, .3), (x, 0, 26), b, 0) for x in (-21, -7, 7, 21)] + [box((90, 1.3, .3), (0, y, 26), b, 0) for y in (-24, 0, 24)] + [box((40, 120, .3), (s * 48, 0, 26), b, 0) for s in (-1, 1)]
    for k in bars: k.parent = piv; k.visible_camera = k.visible_glossy = k.visible_diffuse = False
    def aim(az, el): piv.rotation_euler = (R(90 - el), 0, R(az))
    aim(az, el); return aim
def soft(p=1.): area((-12, -22, 26), (0, 0, 10), 16, 210 * p, '#FFF3E2'); area((16, -14, 14), (0, 0, 10), 10, 60 * p, '#DDE6FF'); world('#FFE9CC', .42 * p)

def clock(loc, r=2.3):
    o = [cyl(r, .5, (0, 0, 0), mat(BLUE, .3, coat=.6), .16, (pi / 2, 0, 0)), cyl(r * .86, .1, (0, -.24, 0), mat(CREAM, .45), .02, (pi / 2, 0, 0))]
    for h in range(12): a = R(90 - 30 * h); big = h % 3 == 0; k = box((.09 * r, .06, (.2 if big else .11) * r), (math.cos(a) * r * .68, -.32, math.sin(a) * r * .68), mat(INK, .5), .01, (0, pi / 2 - a, 0)); o.append(k)
    H, M = [], []
    for g, ln, w, m, y in ((H, .42, .1, INK, -.38), (M, .62, .07, ORANGE, -.44)): e = empty((0, y, 0)); b = box((w * r, .06, ln * r), (0, 0, ln * r * .42), mat(m, .4), .02); b.parent = e; g.append(e); o.append(e)
    o.append(cyl(.08 * r, .1, (0, -.5, 0), mat(INK, .4), .02, (pi / 2, 0, 0))); g = group(o, loc)
    def at(h): H[0].rotation_euler[1] = R(30 * h); M[0].rotation_euler[1] = R(360 * h)
    at(8); return g, at
SK = ['#F0B48E', '#B9764C', '#7A4A30', '#F3C6A5']

class Person:
    """little wooden person, 9 high, origin between the feet, looks to -y. pose with legs(), arms(), head(); walk() does it all"""
    def __init__(p, shirt, tone=0, hairc='#3A2416', kind='crop', hat=None, apron=None, trousers='#2B3350', tache=False, phone=False, scale=1.):
        sk, sh, hr, k = mat(SK[tone], .45, sss=.05), mat(shirt, .65, sheen=.3), mat(hairc, .5), mat(INK, .25, coat=.6); tr = mat(trousers, .8); H = 2.7
        o = [lathe([(0, 0), (1.35, .02), (1.55, .5), (1.5, 1.6), (1.42, 2.7), (1.2, 3.35), (.7, 3.75), (.45, 3.9), (0, 3.95)], (0, 0, H), sh, sub=1), cyl(.42, .7, (0, 0, H + 4.05), sk)]
        if apron: a = mat(apron, .7); o += [lathe([(1.5, .0), (1.59, .5), (1.54, 1.6), (1.47, 2.4)], (0, -.03, H), a, sub=1)] + [tube([(x, -1.34, H + 2.3), (x * .8, -1.07, H + 3.2), (x * .55, -.2, H + 3.9)], .11, a) for x in (-.8, .8)]
        hd = [ball(1.08, (0, 0, 0), sk, (1, 1, 1.06))]
        if kind == 'long': hd += [ball(1.17, (0, .22, .26), hr, (1, .98, 1)), lathe([(0, .9), (.9, .6), (1.2, 0), (1.2, -1.0), (1.0, -1.7), (0, -1.75)], (0, .48, 0), hr, sub=1)]
        elif kind != 'bald': hd.append(ball(1.17, (0, .22, .26), hr, (1, .98, 1.)))
        if kind == 'bun': hd.append(ball(.52, (0, .55, 1.3), hr))
        if hat: c = mat(hat, .35, coat=.4); hd += [lathe([(1.28, 0), (1.25, .5), (.9, 1.05), (.35, 1.27), (0, 1.3)], (0, .06, .32), c, sub=1), lathe([(1.2, .02), (1.62, 0), (1.64, .1), (1.2, .16)], (0, -.08, .3), c, sub=1), tube([(0, -1.18, .55), (0, -.8, 1.35), (0, .06, 1.66), (0, .9, 1.35), (0, 1.25, .55)], .13, c)]
        hd += [ball(.125, (x, -1.02, .08), k, (1, .5, 1.25)) for x in (-.36, .36)] + [ball(.16, (0, -1.1, -.08), sk)]
        p.brows = [tube([(x - .17, -1.0, 0), (x, -1.04, .05), (x + .17, -1.0, 0)], .045, hr if kind != 'bald' else k) for x in (-.36, .36)]; hd += p.brows
        for b in p.brows: b.location.z = .4 if not hat else .3
        if tache: hd.append(tube([(-.42, -1.03, -.27), (-.2, -1.13, -.2), (0, -1.13, -.27), (.2, -1.13, -.2), (.42, -1.03, -.27)], [.03, .1, .07, .1, .03], hr))
        else: hd.append(tube([(-.2, -1.03, -.38), (0, -1.05, -.45), (.2, -1.03, -.38)], .04, k))
        p.hd = group(hd, (0, 0, H + 5.2)); p.lg, p.ar = [], []
        for x in (-1, 1):
            p.lg.append(group([tube([(0, 0, .3), (0, 0, -1.2), (0, 0, -2.4)], [.6, .5, .42], tr), box((.8, 1.35, .55), (0, -.22, -2.62), k, .22)], (x * .68, 0, H + .2)))
            p.ar.append(group([tube([(0, 0, .1), (x * .12, 0, -1.2), (0, -.1, -2.2)], [.42, .38, .32], sh), ball(.38, (0, -.1, -2.5), sk)], (x * 1.3, 0, H + 3.05)))
        p.body = group(o + [p.hd] + p.ar); p.g = group([p.body, *p.lg], (0, 0, 0), (0, 0, 0), scale); p.s = scale; p.phone = None
        if phone:
            L = mat('#BFD4FF', .3, emit=5.); q = group([box((.95, .12, 1.75), (0, 0, 0), mat('#15161B', .3), .05), quad(.85, 1.62, (0, .07, 0), L, (0, 0, pi))], (0, -2.35, H + 2.6), (R(-52), 0, 0)); q.parent = p.body; p.phone = q
            l = point((0, -1.75, H + 3.6), 13, '#9DBBFF', .5); l.parent = p.body; p.light = l; p.arms(-62, -62, 16)
    def arms(p, l, r, inward=0):
        for a, d, s in zip(p.ar, (l, r), (1, -1)): a.rotation_euler = (R(d), 0, R(s * inward))
    def cheer(p, l, r):
        """arms out to the sides and up, so they never cover the face: 0 = down, 150 = a V"""
        for a, d, s in zip(p.ar, (l, r), (1, -1)): a.rotation_euler = (R(-8), R(s * d), 0)
    def head(p, nod=0, turn=0, tilt=0): p.hd.rotation_euler = (R(nod), R(tilt), R(turn))
    def at(p, x, y, z=0, face=0): p.g.location = (x, y, z); p.g.rotation_euler[2] = R(face)      # face: 0 = camera, 90 = right, -90 = left, 180 = away
    def walk(p, ph, amp=30):
        s = math.sin(ph); p.lg[0].rotation_euler[0] = R(amp * s); p.lg[1].rotation_euler[0] = R(-amp * s); p.body.location.z = .28 * abs(math.cos(ph)); p.body.rotation_euler = (R(3), R(3.5 * s), 0)
    def stand(p): p.walk(0, 0); p.body.location.z = 0; p.body.rotation_euler = (0, 0, 0)
    def squash(p, k): p.g.scale = (p.s / math.sqrt(k), p.s / math.sqrt(k), p.s * k)
    def jump(p, t, t0, h=2.2, T=.42):
        """height of a hop that starts at t0, with a squash on landing; returns z"""
        u = (t - t0) / T
        if 0 < u < 1: p.squash(1.07); return h * 4 * u * (1 - u)
        p.squash(1 - .17 * math.exp(-8 * (t - t0 - T)) * math.cos(19 * (t - t0 - T)) if u >= 1 else 1); return 0.
def dolly(t, n, a, b, aim=(0, 0, 15.6), aim2=None, foc=None):
    u = io(t / n) * .5 + .5 * min(1, t / n); c = bpy.context.scene.camera; l = V(a).lerp(V(b), u); q = V(aim).lerp(V(aim2 or aim), u); c.location = l; c.rotation_quaternion = (q - l).to_track_quat('-Z', 'Y'); c.data.dof.focus_distance = ((V(foc) if foc else q) - l).length

def cup_disc(r=1., bg=BLUE, ink=CREAM, body=None, label=None):
    im = Image.new('RGB', (600, 600), bg); d = ImageDraw.Draw(im); d.ellipse((42, 42, 558, 558), outline=ink, width=22)
    if label: d.text((300, 306), label, font=ui.F('k', 290), fill=ink, anchor='mm')
    else: ui.icon(d, 'cup', 300, 300, 210, ink, bg)
    p = f'/tmp/disc-{label}-{bg[1:]}.png'; im.save(p); m = bpy.data.materials.new('d'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p); nt.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .35; b.inputs['Coat Weight'].default_value = .4
    q = rquad(2 * r * .97, 2 * r * .97, r * .969, (0, -.121 * r, 0), m); return group([cyl(r, .24 * r, (0, 0, 0), mat(body or bg, .35, coat=.4), .06 * r, (pi / 2, 0, 0)), q])
def pstand(loc, turn=0, s=2.6):
    f = pic('cafe-stand', paper=True, rough=.4); return group([box((1.56, .1, 2.08), (0, 0, 1.2), mat(BLUE, .4), .04), rquad(1.5, 2.0, .04, (0, -.056, 1.2), f), box((1.75, .75, .24), (0, 0, .12), mat(ORANGE, .4, coat=.4), .06)], loc, (0, 0, R(turn)), s)
def plant(loc, s=1.):
    g = mat('#1F9E77', .45, coat=.3); o = [lathe([(0, 0), (.75, 0), (1.0, 1.5), (1.12, 1.5), (1.14, 1.85), (1.0, 1.85), (.9, 1.6), (0, 1.55)], (0, 0, 0), mat(BLUE, .5), sub=1)]; rnd = random.Random(5)
    for i in range(11):
        a = i * 2.4; ln = rnd.uniform(2.2, 3.6); tip = (math.cos(a) * ln * .62, math.sin(a) * ln * .62, 1.6 + ln); o.append(tube([(0, 0, 1.5), (tip[0] * .35, tip[1] * .35, 1.5 + ln * .7), tip], [.05, .05, .03], g)); lf = ball(.85, tip, g, (.62, .1, 1.0), 24); lf.rotation_euler = (R(35), R(20 * math.cos(a)), a + pi / 2); o.append(lf)
    return group(o, loc, (0, 0, 0), s)
def label(name, lines, size, bg, fg, w=900, h=400, gap=1.08, border=None):
    """a printed board as texture; lines in the reels' own wide Archivo"""
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im); f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts/archivo-800-wide.ttf'), size)
    if border: d.rounded_rectangle((18, 18, w - 19, h - 19), 30, outline=border, width=10)
    for i, l in enumerate(lines): d.text((w / 2, h / 2 + (i - (len(lines) - 1) / 2) * size * gap), l, font=f, fill=fg, anchor='mm')
    im.save(f'{TEX_}/{name}.png'); return name
BLUR = globals().get('BLUR', 0)              # cut.py: BLUR = .5 gives real motion blur, the shutter is open for half a picture
def blurred(t, h):
    """poses just before and just after t become two linear keys, so Cycles can blur what moves (camera included)"""
    sc = bpy.context.scene; obs = [o for o in sc.objects if o.type != 'LIGHT']; P = []
    for q in (t - h, t + h, t):
        for f in UPD: f(q)
        P.append({o: (o.location.copy(), (o.rotation_quaternion if o.rotation_mode == 'QUATERNION' else o.rotation_euler).copy(), o.scale.copy()) for o in obs})
    far = lambda a, b: any(abs(x - y) > 1e-5 for x, y in zip(a, b))
    for o in obs:
        A, B, C = (p[o] for p in P); rp = 'rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler'
        mv = not o.hide_render and any(far(x, y) for x, y in zip(A, B)) and (A[0] - B[0]).length < 6 * max(1, 0 if o.parent is None else 1)
        if not mv:
            if o.animation_data and o.animation_data.action: o.animation_data_clear(); o.location, o.scale = C[0], C[2]; setattr(o, rp, C[1])
            continue
        if not (o.animation_data and o.animation_data.action):
            for fr in (0, 2):
                for dp in ('location', rp, 'scale'): o.keyframe_insert(dp, frame=fr)
        ac = o.animation_data.action; fcs = ac.fcurves if hasattr(ac, 'fcurves') else ac.layers[0].strips[0].channelbags[0].fcurves
        for fc in fcs:
            j = {'location': 0, rp: 1, 'scale': 2}.get(fc.data_path)
            if j is None: continue
            for kp, v in zip(fc.keyframe_points, (A[j][fc.array_index], B[j][fc.array_index])): kp.co[1] = v; kp.interpolation = 'LINEAR'
            fc.update()
    sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 2.; sc.frame_set(1)
def main():
    import time, tempfile, hashlib
    A = sys.argv[1:]; opt = {}; names = []
    while A:
        a = A.pop(0)
        if a == '--at': opt['at'] = A.pop(0).split(','); opt['out'] = A.pop(0)
        elif a.startswith('--'): opt[a[2:]] = A.pop(0)
        else: names.append(a)
    tmp = tempfile.mkdtemp()
    for n in names or CUT:
        reset(); UPD.clear(); SHOTS[n](); t0 = time.time(); sc = bpy.context.scene; c = sc.camera; c.animation_data_clear(); c.data.animation_data_clear(); c.rotation_mode = 'QUATERNION'
        setup('CYCLES', int(opt.get('pct', 55)), int(opt.get('samples', 10))); sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.look = 'None'; sc.view_settings.exposure = EXPO; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 97
        d = opt.get('out') or os.path.join(HERE_, globals().get('FRAMES', 'frames'), n); os.makedirs(d, exist_ok=True); ts = [round(float(x) * FPS) for x in opt['at']] if 'at' in opt else range(int(opt.get('from', 0)), min(count(n), int(opt.get('to', 9999)))); last = None; seen = {}; done = 0
        for i in ts:
            p = os.path.join(d, f'{n}-{i / FPS:.2f}.jpg' if 'at' in opt else f'{i:04d}.jpg')
            q_ = i // TWOS * TWOS / FPS if 'at' not in opt else i / FPS       # on twos: every pose stays for two pictures, like stop motion
            if BLUR: blurred(q_, BLUR / 2 / FPS)
            else:
                for f in UPD: f(q_)
            key = ''
            for j, (node, fn) in enumerate(LIVE):
                im = fn(q_).convert('RGBA'); im = im.resize((720, 1500), 1) if im.size == (1080, 2250) else im; h = hashlib.md5(im.tobytes()).hexdigest(); key += h
                if seen.get(j) != h:
                    q = os.path.join(tmp, h + '.png'); im.save(q, compress_level=1); old = node.image; node.image = bpy.data.images.load(q); seen[j] = h
                    if old: bpy.data.images.remove(old)
            bpy.context.view_layer.update(); key += repr([(o.hide_render, [round(x, 5) for r in o.matrix_world for x in r], round(o.data.energy, 2) if o.type == 'LIGHT' else 0) for o in sc.objects]) + repr(STATE)
            if not ('at' not in opt and os.path.exists(p)):
                if key == last and 'at' not in opt: os.link(prev, p)
                else: sc.render.filepath = os.path.join(d, f'part{os.getpid()}.jpg'); bpy.ops.render.render(write_still=True); os.replace(sc.render.filepath, p); done += 1
            last = key; prev = p
        print('SHOT', n, len(ts), 'rendered', done, 'in', round(time.time() - t0), 's', flush=True)
