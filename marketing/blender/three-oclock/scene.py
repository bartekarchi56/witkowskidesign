# Three o'clock: a café packed at eight and empty at three. One set, eight shots, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2 OUTDIR] [--pct 55] [--samples 10]
import sys, os, math; HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE_, os.path.join(HERE_, '..', 'three-shops')]
import ui; from PIL import Image, ImageDraw
TEX_ = os.path.join(HERE_, 'out', 'tex'); os.makedirs(TEX_, exist_ok=True); ui.OUT = TEX_; ui.SHOPS['cafe'].update(sky=('#FF5F33', '#FFC94D'), bg='#2447E0'); ui.stand('cafe'); ui.lock('cafe', ['Hi Giulia! Just 1 stamp to go for', 'a free coffee. Come and see us', 'at Bar Aurora.'], 'Tuesday 12 January', '14:40')
from kit import *
import kit, screens as S; kit.TEX = S.OUT = TEX_
from cut import *
BUTTER, BLUE, CREAM, ORANGE, INK, MINT = '#FFD65C', '#2447E0', '#FFF4DF', '#FF5F33', '#1B1A22', '#1F9E77'
eo = lambda x, p=3: 1 - (1 - max(0., min(1., x))) ** p; io = lambda x: (lambda c: c * c * (3 - 2 * c))(max(0., min(1., x)))
UPD = []                                        # functions of the second within the shot, called for every frame
def spring(u): return 1 - math.exp(-6 * u) * math.cos(11 * u) if u > 0 else 0.

def sun(az=-40, el=38, power=5.2, c='#FFE9C4'):
    """sunlight through a window: the bars throw the diagonal shadows on the wall"""
    piv = empty((0, 6, 14)); l = bpy.data.lights.new('sun', 'SUN'); l.energy = power; l.color = lin(c)[:3]; l.angle = R(1.3); o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o); o.parent = piv; o.location = (0, 0, 40)
    b = mat('#222222', 1); bars = [box((1.3, 90, .3), (x, 0, 26), b, 0) for x in (-21, -7, 7, 21)] + [box((90, 1.3, .3), (0, y, 26), b, 0) for y in (-24, 0, 24)] + [box((40, 120, .3), (s * 48, 0, 26), b, 0) for s in (-1, 1)]
    for k in bars: k.parent = piv; k.visible_camera = k.visible_glossy = k.visible_diffuse = False
    def aim(az, el): piv.rotation_euler = (R(90 - el), 0, R(az))
    aim(az, el); return aim
def soft(p=1.): area((-12, -22, 26), (0, 0, 10), 16, 210 * p, '#FFF3E2'); area((16, -14, 14), (0, 0, 10), 10, 60 * p, '#DDE6FF'); world('#FFE9CC', .42 * p)

def room():
    box((90, .5, 60), (0, 12, 20), mat(BUTTER, .85), 0); box((90, 60, .5), (0, -10, -.25), mat('#F2D3B0', .7), 0)
    c = mat(BLUE, .38, coat=.3)                                                                 # the bar: rounded slats and a cream top
    for i in range(44): cyl(.52, 9.6, (-22 + i * 1.02, .15, 4.9), c, .1, v=24)
    box((46, 4.4, 9.4), (0, 2.4, 4.7), c, 0); box((47, 5.4, .75), (0, 2.1, 10.05), mat(CREAM, .25, coat=.6), .28); box((46, .5, .8), (0, -.4, .4), mat(ORANGE, .4), .1)
def clock(loc, r=2.3):
    o = [cyl(r, .5, (0, 0, 0), mat(BLUE, .3, coat=.6), .16, (pi / 2, 0, 0)), cyl(r * .86, .1, (0, -.24, 0), mat(CREAM, .45), .02, (pi / 2, 0, 0))]
    for h in range(12): a = R(90 - 30 * h); big = h % 3 == 0; k = box((.09 * r, .06, (.2 if big else .11) * r), (math.cos(a) * r * .68, -.32, math.sin(a) * r * .68), mat(INK, .5), .01, (0, pi / 2 - a, 0)); o.append(k)
    H, M = [], []
    for g, ln, w, m, y in ((H, .42, .1, INK, -.38), (M, .62, .07, ORANGE, -.44)): e = empty((0, y, 0)); b = box((w * r, .06, ln * r), (0, 0, ln * r * .42), mat(m, .4), .02); b.parent = e; g.append(e); o.append(e)
    o.append(cyl(.08 * r, .1, (0, -.5, 0), mat(INK, .4), .02, (pi / 2, 0, 0))); g = group(o, loc)
    def at(h): H[0].rotation_euler[1] = R(30 * h); M[0].rotation_euler[1] = R(360 * h)
    at(8); return g, at
def stool(x, y=-2.6):
    m = mat(ORANGE, .4, coat=.3); s = mat('#F7E9D2', .3, .0, coat=.5); return group([lathe([(0, 6.7), (1.3, 6.7), (1.55, 6.85), (1.6, 7.1), (1.5, 7.35), (1.1, 7.45), (0, 7.45)], (0, 0, 0), m, sub=1), cyl(.24, 6.6, (0, 0, 3.4), s), torus(1.0, .13, (0, 0, 2.4), s), lathe([(0, .35), (.3, .32), (1.2, .12), (1.25, 0), (0, 0)], (0, 0, 0), s, sub=1)] + [cyl(.08, 1, (math.cos(a) * .5, math.sin(a) * .5, 2.4), s, 0, (0, pi / 2, a)) for a in (0, pi / 2, pi, 3 * pi / 2)], (x, y, 0))
SK = ['#F0B48E', '#B9764C', '#7A4A30', '#F3C6A5']
def toy(shirt, tone, hairc, kind='crop', front=False):
    """little wooden customer; origin on the seat, looks to +y (front=True: looks at the camera)"""
    sk, sh, hr = mat(SK[tone], .45, sss=.05), mat(shirt, .65, sheen=.3), mat(hairc, .5); o = [lathe([(0, 0), (1.35, .02), (1.55, .5), (1.5, 1.6), (1.42, 2.7), (1.2, 3.35), (.7, 3.75), (.45, 3.9), (0, 3.95)], (0, 0, 0), sh, sub=1), cyl(.42, .7, (0, 0, 4.05), sk)]
    hd = [ball(1.08, (0, 0, 0), sk, (1, 1, 1.06))]; s = -1 if front else 1
    if kind not in ('bald', 'long'): hd.append(ball(1.17, (0, -.14 * s, .16), hr, (1, .98, 1.0)))
    if kind == 'crop': hd[-1].scale = (.99, .95, .96)
    if kind == 'bun': hd.append(ball(.52, (0, -.5 * s, 1.25), hr))
    if kind == 'long': hd.append(lathe([(0, 1.36), (.55, 1.24), (1.0, .85), (1.22, .2), (1.27, -.6), (1.2, -1.4), (.95, -1.8), (0, -1.85)], (0, -.18 * s, 0), hr, sub=1))
    if kind == 'cap': c = mat('#E8412F', .6); hd += [lathe([(1.2, 0), (1.18, .5), (.8, 1.02), (0, 1.2)], (0, 0, .3), c, sub=1), torus(1.16, .1, (0, 0, .34), c)]
    if front:
        k = mat(INK, .25, coat=.6); hd[1].location = (0, .22, .26); eyes = [ball(.115, (x, -1.02, .1), k, (1, .5, 1.25)) for x in (-.36, .36)]; hd += eyes; hd += [tube([(-.42, -1.03, -.27), (-.2, -1.13, -.2), (0, -1.13, -.27), (.2, -1.13, -.2), (.42, -1.03, -.27)], [.03, .1, .07, .1, .03], hr), ball(.17, (0, -1.1, -.04), sk)]
        hd += [tube([(x - .17, -1.0, .42), (x, -1.04, .47), (x + .17, -1.0, .42)], .045, hr) for x in (-.36, .36)]; ap = mat(ORANGE, .7); o += [lathe([(1.5, .0), (1.58, .5), (1.53, 1.6), (1.46, 2.4)], (0, -.03, 0), ap, sub=1)] + [tube([(x, -1.32, 2.3), (x * .8, -1.05, 3.2), (x * .55, -.2, 3.9)], .11, ap) for x in (-.8, .8)]
    hg = group(hd, (0, 0, 5.2)); o.append(hg)
    if not front:
        for x in (-1, 1): o += [tube([(x * 1.2, 0, 3.1), (x * 1.75, .6, 2.1), (x * 1.15, 2.1, 2.95)], [.42, .38, .3], sh), ball(.36, (x * 1.0, 2.35, 3.0), sk), tube([(x * .7, .3, .3), (x * .85, 1.7, .1), (x * .85, 1.8, -3.0)], [.62, .55, .4], mat('#2B3350', .8)), box((.75, 1.3, .5), (x * .85, 1.95, -3.35), mat(INK, .5), .2)]
    g = group(o); g['head'] = hg.name; return g
def seat_hop(g, x, t_in, t_out=None, y=-2.6):
    """drops onto the stool with a squash; leaves upwards"""
    def f(t):
        z, sq, vis = 0., 1., True
        if t_in is not None:
            u = (t - t_in) / .3; vis = u > 0
            if u < 1: z = 17 * (1 - max(0, u) ** 1.7); sq = 1.1
            else: sq = 1 - .24 * math.exp(-7 * (t - t_in - .3)) * math.cos(20 * (t - t_in - .3))
        if t_out is not None and t > t_out: v = (t - t_out) / .34; z = 24 * v ** 2; sq = 1 + .16 * min(1, v * 3); vis = v < 1.1
        g.location = (x, y, 7.4 + z); g.scale = (1 / math.sqrt(sq),) * 2 + (sq,)
        for o in [g, *g.children_recursive]: o.hide_render = not vis
    UPD.append(f)
def place_cup(x, c, d='#B9794A', t_in=None, t_out=None, y=.6):
    g = group(cup(c, d), (x, y, 10.43), (0, 0, R(-30 + 40 * (x % 2))), 1.25)
    def f(t):
        k = (spring((t - t_in) * 1.6) if t_in is not None else 1) * (1 - io((t - t_out) / .15) if t_out is not None else 1); g.scale = (1.25 * max(.001, k),) * 3
        for o in [g, *g.children_recursive]: o.hide_render = k < .02
    UPD.append(f); return g
def machine2(x, y=6.6):
    m, k, w = mat(ORANGE, .28, coat=.7), mat(INK, .4), mat(CREAM, .3, coat=.6); box((14, 3.4, .5), (x + 1, y + 2.2, 13.0), mat(CREAM, .4), .1)
    return group([box((6.4, 3, 1), (0, 0, .5), w, .2), box((6.2, 1.5, 2.6), (0, .7, 2.0), m, .3), box((6.4, 3, 1.3), (0, 0, 3.7), m, .4)] + [cyl(.5, .6, (a, -.8, 2.8), w, .08) for a in (-1.6, 1.6)] + [tube([(a, -1.2, 2.6), (a, -2.3, 2.45)], .14, k) for a in (-1.6, 1.6)] + [lathe([(0, 0), (.42, 0), (.5, .75), (.44, .75), (0, .7)], (a, .2, 4.35), w) for a in (-2.2, -1.1, 0, 1.1, 2.2)], (x, y, 13.2))
XS = (-6.75, -2.25, 2.25, 6.75); FOLK = [('#1F9E77', 0, '#3A2416', 'bun'), ('#FFF4DF', 1, '#1C1512', 'crop'), ('#F58FB0', 3, '#B5562B', 'long'), ('#E8412F', 2, '#15100E', 'cap')]
CUPS = [(CREAM, '#B9794A'), (ORANGE, '#5A3219'), (CREAM, '#8A5530'), (MINT, '#B9794A')]
def barista(x=1.2, y=6.4):
    g = toy(CREAM, 0, '#5B3420', 'crop', True); g.location = (x, y, 8.4); return g
def bar_set(cam):
    room(); soft(); aim = sun(); [stool(x) for x in XS]; machine2(-6.2); g, at = clock((5.6, 11.4, 21.2), 2.7); b = barista(); camera(0, 0, 60, fstop=9, keys=cam); return aim, at, b
CAM = [(0, (0, -58, 19.5), (0, 0, 15.4), (0, -2, 11))]
SHOTS = {}
def shot(f): SHOTS[f.__name__] = f; return f

@shot
def full():
    aim, at, b = bar_set(CAM); n = dur('full')
    for i, x in enumerate(XS): g = toy(*FOLK[i]); seat_hop(g, x, None if i != 2 else rel('full', 'stool.') - .42); place_cup(x, *CUPS[i], t_in=None if i != 2 else rel('full', 'stool.') + .02); bob(g, i)
    UPD.append(lambda t: (aim(-46 + 5 * t / n, 34), at(8 + t / 60), dolly(t, n, (0, -52, 18.6), (0, -56, 19.2))))
def bob(g, i): h = bpy.data.objects[g['head']]; UPD.append(lambda t: setattr(h, 'rotation_euler', (R(5 * math.sin(t * 2.2 + i * 1.9)), 0, R(13 * math.sin(t * 1.5 + i * 2.3)))))
def dolly(t, n, a, b, aim=(0, 0, 15.6), aim2=None, foc=None):
    u = io(t / n) * .5 + .5 * min(1, t / n); c = bpy.context.scene.camera; l = V(a).lerp(V(b), u); q = V(aim).lerp(V(aim2 or aim), u); c.location = l; c.rotation_quaternion = (q - l).to_track_quat('-Z', 'Y'); c.data.dof.focus_distance = ((V(foc) if foc else q) - l).length

@shot
def drain():
    """the hands run from eight to three, the sun crosses the wall and everybody leaves"""
    aim, at, b = bar_set(CAM); n = dur('drain'); h = bpy.data.objects[b['head']]
    for i, x in enumerate(XS): g = toy(*FOLK[i]); seat_hop(g, x, None, .12 + .17 * [2, 0, 3, 1][i]); place_cup(x, *CUPS[i], t_out=.2 + .17 * [2, 0, 3, 1][i]); bob(g, i)
    def f(t): u = io(t / 1.15); at(8 + 7 * u); aim(-41 + 82 * u, 34 + 16 * math.sin(pi * u)); h.rotation_euler = (0, 0, R(-24 * io((t - 1.2) / .4) + 48 * io((t - 1.9) / .5))); dolly(t, n, (0, -56, 19.2), (0, -58, 19.5))
    UPD.append(f)

@shot
def alone():
    """same coffee, same barista: he looks left, looks right, sighs"""
    room(); soft(); aim = sun(41, 34); machine2(-7.5); b = barista(0, 5.9); b.location.z = 8.9; h = bpy.data.objects[b['head']]; place_cup(0.1, CREAM, y=1.0); camera(0, 0, 70, fstop=5, keys=CAM); n = dur('alone'); w1, w2, w3, w4 = [rel('alone', w) for w in ('coffee.', 'barista.', '[sighs]', 'nobody')]
    def f(t):
        s = io((t - w3) / .35) - io((t - w3 - .5) / .45); d = io((t - w3 - .4) / .6); lo = -30 * io((t - w2 + .1) / .35) + 62 * io((t - w2 - .62) / .45) - 32 * io((t - w4 + .15) / .4)
        h.rotation_euler = (R(16 * d - 9 * s), 0, R(lo)); b.scale = (1 + .035 * s, 1 + .05 * s, 1 + .05 * s - .05 * d); h.location.z = 5.2 - .12 * d; aim(41 + t * .8, 34); dolly(t, n, (0, -30, 15.6), (0, -25.5, 15.2), (0, 3, 15.4), (0, 3, 15.2), foc=(0, 5, 14))
    UPD.append(f)

def cup_disc(r=1., bg=BLUE, ink=CREAM, body=None, label=None):
    im = Image.new('RGB', (600, 600), bg); d = ImageDraw.Draw(im); d.ellipse((42, 42, 558, 558), outline=ink, width=22)
    if label: d.text((300, 306), label, font=ui.F('k', 290), fill=ink, anchor='mm')
    else: ui.icon(d, 'cup', 300, 300, 210, ink, bg)
    p = f'/tmp/disc-{label}-{bg[1:]}.png'; im.save(p); m = bpy.data.materials.new('d'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p); nt.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .35; b.inputs['Coat Weight'].default_value = .4
    q = rquad(2 * r * .97, 2 * r * .97, r * .969, (0, -.121 * r, 0), m); return group([cyl(r, .24 * r, (0, 0, 0), mat(body or bg, .35, coat=.4), .06 * r, (pi / 2, 0, 0)), q])
@shot
def reason():
    """a big ×2 is stamped on three o'clock"""
    box((90, .5, 60), (0, 12, 20), mat(BUTTER, .85), 0); soft(); aim = sun(41, 34); g, at = clock((0, 11.4, 15), 6.2); at(15); d = cup_disc(2.5, ORANGE, CREAM, label='2×'); t0 = rel('reason', 'three.') + .05; camera(0, 0, 60, fstop=8, keys=CAM); n = dur('reason')
    def f(t):
        u = (t - t0 + .16) / .16; z = 0 if u >= 1 else 1 - max(0, u) ** 2; k = 1 + 1.3 * z; d.location = (4.25 - 1.5 * z, 10.75 - 11 * z, 15 + .5 * z); d.rotation_euler = (0, R(-10 + 30 * z), 0); sq = 1 - .13 * math.exp(-9 * max(0, t - t0)) * math.cos(26 * max(0, t - t0)) if u >= 1 else 1; d.scale = (k / sq, k, k / sq)
        for o in [d, *d.children_recursive]: o.hide_render = u <= 0
        j = .22 * math.exp(-9 * (t - t0)) * math.sin(45 * (t - t0)) if t > t0 else 0; g.location = (j, 11.4, 15 - j * .6); at(15 + .012 * math.sin(t * 6)); aim(41 + t, 34); dolly(t, n, (-1.0, -34, 17.8), (.6, -30, 17.3), (.5, 12, 19.6), (1.1, 12, 19.2))
    UPD.append(f)

def top(): soft(.9); box((90, .5, 60), (0, 14, 20), mat(BUTTER, .85), 0); return box((60, 22, 1), (0, 2, 9.93), mat(CREAM, .3, coat=.5), .3)
def pstand(loc, turn=0, s=2.6):
    f = pic('cafe-stand', paper=True, rough=.4); return group([box((1.56, .1, 2.08), (0, 0, 1.2), mat(BLUE, .4), .04), rquad(1.5, 2.0, .04, (0, -.056, 1.2), f), box((1.75, .75, .24), (0, 0, .12), mat(ORANGE, .4, coat=.4), .06)], loc, (0, 0, R(turn)), s)
@shot
def scan():
    top(); aim = sun(36, 40); pstand((-1.75, 2.6, 10.43), 10, 2.15); place_cup(3.1, ORANGE, '#5A3219', y=5.2); beep = rel('scan', 'scan.') + .1; p = group(phone(S.scan('cafe', beep, 5), 1.0), (0, 0, 0), (0, 0, 0), 2.65); camera(0, 0, 60, fstop=6, keys=CAM); n = dur('scan'); t0 = rel('scan', 'phone.') - .35
    def f(t):
        u = spring((t - t0) * 1.0) if t > t0 else 0; k = math.exp(-8 * (t - beep)) * math.sin(38 * (t - beep)) if t > beep else 0; p.location = (1.42 + .06 * k, -1.6, 5.2 + 7.55 * u); p.rotation_euler = (R(-4), R(9 - 12 * u + 2 * k), R(-6)); aim(36 + t, 40); dolly(t, n, (0, -20, 16.2), (.3, -18.2, 15.8), (0, 0, 14.6), (.1, 0, 14.5), foc=(0, -1.5, 13))
    UPD.append(f)

@shot
def double():
    """one coffee, two stamps: both land on the card"""
    box((90, .5, 60), (0, 7, 20), mat(ORANGE, .8), 0); box((60, 22, 1), (0, 2, 9.93), mat(CREAM, .3, coat=.5), .3); soft(.9); aim = sun(36, 40); hits = [rel('double', 'two') + .06, rel('double', 'stamps.') + .1]
    p = group(phone(S.stamps('cafe', 5, hits), 1.0), (-1.05, 1.6, 13.55), (R(-5), 0, R(5)), 3.9); box((2.6, 1.7, .4), (-1.05, 1.7, 10.6), mat(BLUE, .4, coat=.4), .12); tc = rel('double', 'coffee,') - .15; c = group(cup(CREAM, '#B9794A'), (9, -1.6, 10.43), (0, 0, R(-35)), 1.45); camera(0, 0, 60, fstop=7, keys=CAM); n = dur('double')
    pts, r = ui.slots(8, 900, 390); D = []
    for k, h in enumerate(hits):
        x, y = pts[5 + k]; x = (x + 30 + 60 - ui.W / 2) / ui.W * .7; z = -(y + 370 - ui.H / 2) / ui.H * 1.52; d = cup_disc(r / ui.W * .7 * 1.02, CREAM, BLUE); d.parent = p; D.append((d, h, x, z))
    def f(t):
        for d, h, x, z in D:
            u = (t - h + .42) / .42; w = max(0, min(1, u)); a = (1 - w); d.location = (x + 1.05 * a + .1 * math.sin(pi * w), -.06 - 2.1 * a * (1 - .3 * w), z - .75 * a + 1.0 * math.sin(pi * w) * a ** .5); d.rotation_euler = (R(-50 * a), R(360 * a * a), 0)
            for o in [d, *d.children_recursive]: o.hide_render = not 0 < u < 1.0
        k = sum(math.exp(-9 * (t - h)) * math.sin(34 * (t - h)) for h in hits if t > h); p.location.y = 1.6 + .25 * k; p.rotation_euler = (R(-5 - 3.5 * k), 0, R(5 - 6 * t / n)); q = eo((t - tc) / .5, 4); c.location = (9 - 7.0 * q, -.9, 10.43); c.rotation_euler[2] = R(120 - 155 * q); aim(36 + t, 40); dolly(t, n, (-.8, -22, 16.2), (.2, -19.2, 15.9), (0, 0, 15.6), (.1, 0, 15.5), foc=(-.7, 1.2, 14))
    UPD.append(f)

def plant(loc, s=1.):
    g = mat('#1F9E77', .45, coat=.3); o = [lathe([(0, 0), (.75, 0), (1.0, 1.5), (1.12, 1.5), (1.14, 1.85), (1.0, 1.85), (.9, 1.6), (0, 1.55)], (0, 0, 0), mat(BLUE, .5), sub=1)]; rnd = random.Random(5)
    for i in range(11):
        a = i * 2.4; ln = rnd.uniform(2.2, 3.6); tip = (math.cos(a) * ln * .62, math.sin(a) * ln * .62, 1.6 + ln); o.append(tube([(0, 0, 1.5), (tip[0] * .35, tip[1] * .35, 1.5 + ln * .7), tip], [.05, .05, .03], g)); lf = ball(.85, tip, g, (.62, .1, 1.0), 24); lf.rotation_euler = (R(35), R(20 * math.cos(a)), a + pi / 2); o.append(lf)
    return group(o, loc, (0, 0, 0), s)
@shot
def remind():
    box((90, .5, 60), (0, 14, 20), mat('#8FC3F2', .85), 0); soft(.9); aim = sun(30, 40); lathe([(0, 10.43), (7.6, 10.43), (7.9, 10.2), (7.8, 9.9), (0, 9.8)], (0, 3, 0), mat(ORANGE, .4, coat=.4), n=128, sub=1); cyl(.7, 10, (0, 3, 5), mat(CREAM, .4)); t0 = rel('remind', 'reminds') - .1; box((70, 40, .5), (0, 0, -.25), mat('#F2D3B0', .7), 0)
    p = group(phone(S.notify('cafe', t0, t0 - .12), 1.0), (-1.1, 1.2, 12.95), (R(-7), 0, R(6)), 3.1); box((1.9, 1.3, .3), (-1.1, 1.35, 10.6), mat(BLUE, .4, coat=.4), .1); plant((3.4, 4.2, 10.43), 1.0); place_cup(-4.2, CREAM, y=4.2); camera(0, 0, 60, fstop=5, keys=CAM); n = dur('remind')
    def f(t): k = math.exp(-5 * (t - t0)) * math.sin(70 * (t - t0)) if t > t0 else 0; p.rotation_euler = (R(-7), R(1.6 * k), R(6 - 5 * t / n)); p.location.x = -1.1 + .05 * k; aim(30 + 1.5 * t, 40); dolly(t, n, (-.4, -21, 16.6), (-.7, -15.5, 15.4), (0, 0, 15.1), (-.55, 0, 15.0), foc=(-1, 1, 13))
    UPD.append(f)

@shot
def refill():
    aim, at, b = bar_set(CAM); n = dur('refill'); h = bpy.data.objects[b['head']]; ts = refill_hops()
    for i, x in enumerate(XS): g = toy(*FOLK[i]); seat_hop(g, x, ts[i] - .3); place_cup(x, *CUPS[i], t_in=ts[i] + .06); bob(g, i)
    def f(t): at(15 + t / 60); aim(41 + t, 34); h.rotation_euler = (0, 0, R(sum(12 * s * (io((t - q) / .2)) for s, q in zip((-1.4, 2.4, -1.6, 1), sorted(ts))))); b.location.z = 8.4 + .55 * abs(math.sin(7 * (t - max(ts)))) * math.exp(-1.2 * (t - max(ts))) * (t > max(ts)); dolly(t, n, (0, -58, 19.5), (0, -52, 18.4))
    UPD.append(f)

@shot
def end():
    """the logo is stamped on the sunny wall above the full bar top"""
    top(); aim = sun(41, 34); d = cup_disc(2.1, '#2B2FFF', '#FFFFFF'); t0 = .28
    im = Image.new('RGB', (600, 600), '#2B2FFF'); ImageDraw.Draw(im).ellipse((96, 96, 504, 504), outline='#FFFFFF', width=34); im.save('/tmp/logo.png'); d.children[1].data.materials[0].node_tree.nodes['Image Texture'].image = bpy.data.images.load('/tmp/logo.png')
    group(phone(S.stamps('cafe', 7, []), 1.0), (-2.2, .5, 12.35), (R(-7), 0, R(8)), 2.35); box((1.5, 1.1, .3), (-2.2, .65, 10.6), mat(ORANGE, .4, coat=.4), .1); pstand((.55, 2.2, 10.43), -4, 1.7); place_cup(3.2, ORANGE, '#5A3219', y=.2); place_cup(-5.2, CREAM, y=3.0); place_cup(5.0, MINT, y=3.6); camera(0, 0, 60, fstop=7, keys=CAM)
    def f(t): t = min(t, 1.4); u = (t - t0 + .17) / .17; z = 0 if u >= 1 else 1 - max(0, u) ** 2; k = 1 + 1.6 * z; d.location = (0, 13.4 - 9 * z, 25.2); d.rotation_euler = (0, R(24 * z), 0); sq = 1 - .13 * math.exp(-8 * max(0, t - t0)) * math.cos(24 * max(0, t - t0)) if u >= 1 else 1; d.scale = (k / sq, k, k / sq); [setattr(o, 'hide_render', u <= 0) for o in [d, *d.children_recursive]]; dolly(1, 1, (0, -26, 17.6), (0, -26, 17.6), (0, 0, 17.9), foc=(0, 1, 12))
    UPD.append(f)

def cover(full):
    aim, at, b = bar_set(CAM); at(15); aim(41, 34); dolly(1, 1, (0, -56, 19.2), (0, -56, 19.2))
    if full: [(seat_hop(toy(*FOLK[i]), x, None), place_cup(x, *CUPS[i])) for i, x in enumerate(XS)]
SHOTS.update(cover_full=lambda: cover(True), cover_empty=lambda: cover(False))
if __name__ == '__main__':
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
        d = opt.get('out') or os.path.join(HERE_, 'frames', n); os.makedirs(d, exist_ok=True); ts = [round(float(x) * FPS) for x in opt['at']] if 'at' in opt else range(count(n))[::-1 if 'rev' in opt else 1]; last = None; seen = {}; done = 0
        for i in ts:
            p = os.path.join(d, f'{n}-{i / FPS:.2f}.jpg' if 'at' in opt else f'{i:04d}.jpg')
            for f in UPD: f(i / FPS)
            key = ''
            for j, (node, fn) in enumerate(LIVE):
                im = fn(i / FPS).convert('RGB'); h = hashlib.md5(im.tobytes()).hexdigest(); key += h
                if seen.get(j) != h:
                    q = os.path.join(tmp, h + '.png'); im.resize((720, 1500), 1).save(q, compress_level=1); old = node.image; node.image = bpy.data.images.load(q); seen[j] = h
                    if old: bpy.data.images.remove(old)
            bpy.context.view_layer.update(); key += repr([(o.hide_render, [round(x, 5) for r in o.matrix_world for x in r]) for o in sc.objects])
            if not ('at' not in opt and os.path.exists(p)):
                if key == last and 'at' not in opt: os.link(prev, p)
                else: sc.render.filepath = os.path.join(d, f'part{os.getpid()}.jpg'); bpy.ops.render.render(write_still=True); os.replace(sc.render.filepath, p); done += 1
            last = key; prev = p
        print('SHOT', n, len(ts), 'rendered', done, 'in', round(time.time() - t0), 's', flush=True)
