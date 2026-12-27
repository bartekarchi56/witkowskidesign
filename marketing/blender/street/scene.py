# The street: dusk, everybody on their phone, one lock screen lights up by the café door. Eight shots, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 55] [--samples 10] [--from N --to N]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from stage import *; import random
LOGO, WARM, COOL = '#2B2FFF', '#FFB45C', '#9DBBFF'; DOOR = 4.6
ui.lock('cafe', ['You are near Bar Aurora:', '2 stamps to go for a', 'free coffee.'], 'Friday 21 May', '19:42')
def sky():
    im = ui.grad(400, 1200, '#1B1F5E', '#FF9E7A').convert('RGB'); a = ui.grad(400, 700, '#1B1F5E', '#6A4AA8'); b = ui.grad(400, 500, '#6A4AA8', '#FF9E7A'); im.paste(a, (0, 0)); im.paste(b, (0, 700)); im.save(f'{TEX_}/sky.png'); quad(220, 130, (0, 60, 45), pic('sky', 1.0))
def house(x, w, h, c, seed, shop=True, y=6.0):
    rnd = random.Random(seed); m = mat(c, .8); fr = mat(CREAM, .6); on = [mat(k, .4, emit=e) for k, e in ((WARM, 2.2), ('#FFD08A', 1.5))]; off = mat('#2A2F66', .2, coat=.5)
    box((w, 8, h), (x, y + 4, h / 2), m, .12); box((w + .5, 8.6, .6), (x, y + 4, h + .2), mat(CREAM, .7), .1); n = max(2, round(w / 4.6)); z = 12.4 if shop else 3.4
    while z < h - 1.6:
        for i in range(n):
            X = x + (i - (n - 1) / 2) * w / n; box((1.9, .3, 2.7), (X, y - .02, z), fr, .06); box((1.5, .3, 2.3), (X, y - .08, z), rnd.choice(on + [off] * 2), 0); box((2.2, .6, .2), (X, y - .2, z - 1.45), fr, .04)
        z += 4.6
def street(glow=.35, other=True, lamps=True):
    """the whole block; returns glow(v): 0 closed-looking, 1 the brightest place in town"""
    sky(); box((160, 60, 1), (0, -36, -.62), mat('#3A3F6B', .55, coat=.25), 0); box((160, 13.5, 1), (0, 0, -.5), mat('#8C86B0', .8), .08); box((160, .5, 1.02), (0, -6.9, -.5), mat('#C9C3DE', .7), .06)
    for i in range(-9, 10): box((.05, 13.2, .02), (i * 4.2, 0, .005), mat('#6E6896', .9), 0); box((3, .35, .02), (i * 7, -20, -.11), mat(CREAM, .8), 0)
    if other:
        house(-15.2, 15.6, 20.5, '#E8877C', 3); house(15.2, 15.6, 18, '#5F9EA6', 5); house(-31, 15, 17, '#E3B261', 8); house(31, 15, 21, '#C56C86', 9)
        for x, c, t in ((-15.2, '#7A3B4C', 'SHOES'), (15.2, '#274F5C', 'BOOKS')): box((11, .4, 6.4), (x, 5.95, 4.2), mat(c, .5, coat=.3), .1); box((9.6, .3, 4.6), (x, 5.8, 4.1), mat('#262B58', .15, coat=.6), .05); quad(8, 1.6, (x, 5.6, 9.2), pic(label('s' + t, [t], 90, c, CREAM, 900, 180), paper=True))
    w = mat('#FFE0A8', .75); Y = 6.4                                     # the café: wall with a big window and an open door
    for (a, b, z0, z1) in ((-7.3, -6.3, 0, 8.4), (2.3, 3.0, 0, 8.4), (6.2, 7.3, 0, 8.4), (-6.3, 2.3, 0, 1.9), (-7.3, 7.3, 8.4, 16)): box((b - a, .8, z1 - z0), ((a + b) / 2, Y, (z0 + z1) / 2), w, 0)
    box((15.1, 8.6, .6), (0, 10, 16.2), mat(CREAM, .7), .1); box((9.0, .9, .3), (-2, Y - .3, 1.95), mat(BLUE, .4, coat=.4), .06)
    for x in (-4.4, 0, 4.4): box((1.9, .3, 2.7), (x, 5.98, 13), mat(CREAM, .6), .06); box((1.5, .3, 2.3), (x, 5.92, 13), mat('#FFD08A', .4, emit=1.6), 0)
    box((14, .3, 8.4), (0, 14, 4.2), mat('#F08A4B', .8), 0); box((14.2, 8, .2), (0, 10.4, .1), mat('#9A5B34', .5), 0); box((14.2, 8, .2), (0, 10.4, 8.4), mat(CREAM, .8), 0); [box((.2, 8, 8.4), (x, 10.4, 4.2), mat('#F6B26B', .8), 0) for x in (-7, 7)]
    box((8.4, 1.6, 3.2), (-2.4, 11, 1.7), mat(BLUE, .4, coat=.4), .1); box((9, 2, .3), (-2.4, 11, 3.4), mat(CREAM, .3), .08); box((2.6, 1.3, 1.7), (-4.6, 11.2, 4.4), mat('#DADCE6', .25, .7), .2); box((6.5, .8, .2), (-2, 13.5, 6.2), mat('#7A4526', .5), .03)
    for i in range(6): cup_ = group(cup([ORANGE, CREAM, MINT][i % 3]), (-4.6 + i, 13.4, 6.3), (0, 0, 0), .55)
    b = Person(CREAM, 1, '#2A1A12', 'crop', apron=ORANGE, tache=True, scale=.62); b.at(-1.4, 12.4)
    bar = [mat(ORANGE, .6), mat(CREAM, .6)]; [box((1.46, 3.6, .16), (-6.57 + 1.46 * i, 4.5, 8.7), bar[i % 2], .04, ) for i in range(10)]
    for o in bpy.context.collection.objects[-10:]: o.rotation_euler[0] = R(24)
    [box((1.46, .14, .8), (-6.57 + 1.46 * i, 2.85, 7.65), bar[i % 2], .05) for i in range(10)]
    sg = pic(label('sign', ['BAR AURORA'], 104, BLUE, CREAM, 1000, 200), 1.0); quad(8.6, 1.72, (0, 5.7, 10.55), sg); box((9, .3, 2.1), (0, 5.88, 10.55), mat(BLUE, .4, coat=.4), .1)
    bm = mat('#FFE2A8', .3, emit=6.).copy(); [ball(.2, (-7 + i, 2.6 + .1 * (i % 2), 8.0 - .55 * math.sin(pi * ((i % 7) / 7))), bm) for i in range(15)]
    L = [point((-3, 9, 7.4), 60, WARM, .6), point((DOOR, 9.2, 7.2), 50, WARM, .6), spot((-2, 8.6, 6.5), (-2.4, -5, 0), 230, WARM, 95, .7, 1.), spot((DOOR, 9.5, 6.5), (DOOR, -4, 0), 230, WARM, 70, .7, .8)]; P0 = [l.data.energy for l in L]
    for x in (-9.2, 9.6) if lamps else (): cyl(.16, 12.5, (x, -4.6, 6.2), mat(INK, .4), .02); lathe([(0, 1.0), (.5, .8), (.75, .1), (.8, 0), (0, 0)], (x, -4.6, 12.5), mat(INK, .4), sub=1); ball(.5, (x, -4.6, 12.4), mat('#FFE2A8', .3, emit=7.)); spot((x, -4.6, 12), (x * .75, -2, 0), 260, '#FFC98A', 110, .8, .5)
    area((-18, -34, 34), (0, 0, 5), 20, 330, '#9AA0FF'); area((22, -20, 16), (0, 0, 5), 14, 110, '#FF9E7A'); world('#7C78D8', .5); si = sg.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; bi = bm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    def g(v):
        STATE['g'] = round(v, 3); si.default_value = .25 + 1.05 * v; bi.default_value = .3 + 9 * v
        for l, p in zip(L, P0): l.data.energy = p * (.12 + 1.15 * v)
    g(glow); g.barista = b; return g
LOOK = [('#FF7A59', 1, '#2A1A12', 'bun'), ('#6FD3B5', 2, '#15100E', 'crop'), ('#FFD65C', 0, '#8A4B2A', 'long'), ('#9FB4FF', 3, '#1C1512', 'bald'), ('#FF9EB5', 0, '#3A2416', 'crop'), ('#F3E9DA', 2, '#15100E', 'long'), ('#4F6BFF', 1, '#B5562B', 'crop'), ('#C58BFF', 0, '#2A1A12', 'bun')]
def someone(i, phone=True, s=.62): c, t, h, k = LOOK[i % 8]; return Person(c, t, h, k, trousers=['#2B3350', '#3B2A4E', '#23474A'][i % 3], phone=phone, scale=s)
def stroll(p, x, y, v, t, x0=None, nod=24):
    """walk along the pavement at speed v (sign = direction); legs follow the ground covered"""
    d = v * t; p.at(x + d, y, 0, 90 if v > 0 else -90); p.walk(abs(d) * 2 * pi / 3.1 + x * 2.1, 28); p.head(nod=nod)
def glide(p, pts, t0, v, t):
    """walk a path of points at speed v from second t0; returns distance still to go"""
    d = max(0, t - t0) * v; d0 = d
    for (a, b), (c, e) in zip(pts, pts[1:]):
        L = math.hypot(c - a, e - b)
        if d <= L: break
        d -= L
    else: d = L
    u = d / L; f = math.degrees(math.atan2(c - a, -(e - b))); p.at(a + (c - a) * u, b + (e - b) * u, 0, f); p.walk(d0 * 2 * pi / 3.1, 28 if d0 > 0 and u < 1 else 0); return L - d
def cam(fstop=6): camera(0, 0, 60, fstop=fstop, keys=[(0, (0, -52, 9), (0, 0, 10), (0, 0, 5))])

@shot
def pass_by():
    """every evening they walk right past you"""
    street(.3); W = [(someone(0), -9, -2.6, 3.4), (someone(1), 8.5, .2, -3.0), (someone(2), -15, .4, 3.5), (someone(3), 14.5, -3.4, -3.5), (someone(6), -3.2, .8, 3.1), (someone(5), 3.5, -2.2, -3.2)]; cam(); n = dur('pass_by')
    def f(t): [stroll(p, x, y, v, t) for p, x, y, v in W]; dolly(t, n, (-3, -54, 9.5), (2, -48, 8.5), (-.6, 0, 11.4), (.4, 0, 10.8), foc=(0, -1, 5))
    UPD.append(f)

@shot
def heads():
    """heads down, eyes on their phones: walking along with them"""
    street(.3, lamps=False); V0 = 3.3; W = [(someone(2), -11, -3.2, V0), (someone(6), -14.4, -1.4, V0), (someone(4), -7.6, -1.0, V0), (someone(1), 13, .8, -3.0), (someone(3), 7, 1.2, -3.0)]; cam(3); n = dur('heads')
    def f(t):
        for p, x, y, v in W: stroll(p, x, y, v, t, nod=30)
        c = -11 + V0 * t; dolly(1, 1, (c + 8.5, -17, 5.6), (c + 8.5 - 1.2 * t / n, -17 + .8 * t / n, 5.6), (c + .6, -2.6, 5.5), foc=(c, -3.2, 4.8))
    UPD.append(f)

@shot
def signs():
    """so stop shouting from the window: the signs come down"""
    g = street(.45); n = dur('signs'); td = rel('signs', 'Be') - .12; S_ = []
    for i, (tx, x, z, w, h, bg, fg, a) in enumerate((('SALE!', -4.4, 6.6, 3.7, 1.75, '#FFD65C', '#E03A1E', -7), ('COME IN!', -.2, 6.3, 4.2, 1.7, '#E03A1E', CREAM, 5), ('HEY!', -4.6, 4.2, 3.2, 1.9, MINT, CREAM, 6), ('LOOK!', -.6, 4.0, 3.8, 1.9, '#FF9EB5', INK, -5), ('OPEN!!!', 4.6, 9.0, 3.9, 1.6, '#FFD65C', INK, 8), ('OVER HERE', -5.2, 12.4, 4.4, 1.7, '#FF7A59', CREAM, -6), ('PLEASE?', 1.6, 12.8, 4.2, 1.7, '#8FD8BF', INK, 5))):
        nm = label(f'b{i}', [tx], 150 if len(tx) < 6 else 112 if len(tx) < 9 else 96, bg, fg, 800, int(800 * h / w), border=fg); o = group([box((w, .18, h), (0, 0, 0), mat(bg, .5), .06), quad(w - .12, h - .12, (0, -.1, 0), pic(nm, paper=True))]); S_.append((o, x, 5.0 if z < 8 else 2.3 if i == 4 else 5.2, z, a, td + .07 * [0, 2, 1, 3, 5, 4, 6][i], h))
    b = Person(CREAM, 1, '#2A1A12', 'crop', apron=ORANGE, tache=True, scale=.62); b.at(4.6, 1.8); g.barista.at(0, 40); W = [(someone(0), -9.5, -3.2, 3.1), (someone(1), 9.0, -1.4, -2.9), (someone(5), -17, -1.6, 3.2)]; cam()
    def f(t):
        for p, x, y, v in W: stroll(p, x, y, v, t)
        for i, (o, x, y, z, a, t0, h) in enumerate(S_):
            s = max(0, t - t0); zz = z - 32 * s * s; fl = h / 2 + .1; on = zz <= fl; k = 1 + .05 * math.sin(t * 15 + i * 2) * (s == 0); o.location = (x, y - 3.4 * min(1, s * 2) if y > 3 else y - 1.4 * min(1, s * 2), max(zz, .12 + .05 * i) if on else zz); o.rotation_euler = (R(-88 * io(s / .5)), R(a + 5 * math.sin(t * 13 + i) * (s == 0)), R(a * io(s / .5))); o.scale = (k,) * 3
            if s > 0: o.location.z = max(.15 + .1 * i, z - 32 * s * s)
        u = io((t - td) / .25); sh = 12 * math.sin(t * 17); b.g.location.z = .55 * abs(math.sin(t * 9)) * (1 - u); b.cheer(130 + sh - 112 * u - sh * u, 130 - sh - 112 * u + sh * u); b.head(nod=8 * u, turn=16 * math.sin(t * 5) * (1 - u))
        dolly(t, n, (.4, -44, 8.5), (.2, -39, 8), (-.4, 0, 9.8), (0, 0, 9.4), foc=(0, 2, 5))
    UPD.append(f)

@shot
def near():
    """they come near: rings of light around the café door, and somebody walks into them"""
    street(.55); n = dur('near'); m = mat('#7C9BFF', .3, emit=5.); RG = [torus(1, .035, (DOOR - 3, 1, .1), m) for _ in range(3)]; A = someone(2); W = [(someone(3), 12.5, -4.2, -2.6), (someone(4), 6, -2.6, 3.0)]; cam()
    def f(t):
        stroll(A, -9.5, -2.0, 3.3, t); [stroll(p, x, y, v, t) for p, x, y, v in W]
        for i, r in enumerate(RG): u = (t * .75 + i / 3) % 1; k = 1.5 + 9.5 * u; r.scale = (k, k, 1.2 * (1 - u) + .1); r.location.z = .06
        dolly(t, n, (-4, -40, 27), (-2, -36, 24), (-.6, 0, 7.4), (-.2, 0, 7.2), foc=(-2, -1, 3))
    UPD.append(f)

@shot
def lights():
    """and their card lights up"""
    street(.7); t0 = rel('lights', 'lights') - .04; n = dur('lights'); lk = S.notify('cafe', t0 + .05); dim = lambda t: lk(t).point(lambda q: int(q * (.1 + .9 * io((t - t0) / .18)))); p = group(phone(dim, 1.25), (0, 0, 0), (0, 0, 0), 5.0); c, t_, _, _ = LOOK[2]; sk, sh = mat(SK[t_], .45, sss=.05), mat(c, .65, sheen=.3)
    H = [group([ball(.72, (x * 2.05, .15, -1.8), sk, (1, 1, 1.15)), tube([(x * 1.95, -.05, -1.4), (x * 1.74, -.42, -1.0), (x * 1.55, -.46, -.72)], [.34, .3, .24], sk), tube([(x * 2.1, .3, -2.2), (x * 2.7, .9, -4.6), (x * 3.4, 1.4, -8.5)], [.72, .9, 1.05], sh)]) for x in (-1, 1)]; G = group([p, *H], (0, -14, 8.6), (R(-8), 0, 0)); L = area((0, -21, 11), (0, -14, 8), 5, 0, WARM); W = [(someone(1), 9, 0, -2.6), (someone(5), -8, 1, 2.8)]; cam(1.4)
    def f(t):
        s = t - t0; b = math.exp(-7 * s) * math.sin(60 * s) if s > 0 else 0; G.location = (.12 * b, -14, 8.3 + .1 * math.sin(t * 2.1)); G.rotation_euler = (R(-8), R(1.6 * b + .8 * math.sin(t * 1.3)), 0); L.data.energy = 260 * io(s / .2); [stroll(q, x, y, v, t) for q, x, y, v in W]
        dolly(t, n, (0, -31, 10.4), (0, -28.7, 10.4), (0, -14, 10.5), (0, -14, 10.5), foc=(0, -14.3, 8.6))
    UPD.append(f)

@shot
def turn():
    """one stops; one turns around"""
    street(.75, lamps=False); n = dur('turn'); ts, tt = rel('turn', 'stops.') + .05, rel('turn', 'turns') + .02; A, B = someone(2), someone(6); W = [(someone(3), 9.5, -4.0, -2.6), (someone(1), -16, .6, 3.0)]; WM = mat(WARM, .3, emit=5.); A.phone.children[1].data.materials[0] = WM; A.light.data.color = lin(WARM)[:3]; A.light.data.energy *= 2.4; cam(4)
    def f(t):
        [stroll(p, x, y, v, t) for p, x, y, v in W]; s = io((t - ts + .1) / .2); d = 3.2 * min(t, ts); stroll(A, -4.7, -2.0, 3.2, min(t, ts))
        if t > ts - .1: A.walk((d * 2 * pi / 3.1) + -4.7 * 2.1, 28 * (1 - s)); A.head(nod=26 - 34 * io((t - ts - .35) / .2), turn=-38 * io((t - ts - .35) / .2)); A.at(-4.7 + d, -2.0, 0, 90 - 38 * io((t - ts - .3) / .25)); A.body.rotation_euler[0] = R(3 - 9 * math.sin(pi * max(0, min(1, (t - ts) / .3))))
        x = 1.6 + 3.0 * min(t, tt); u = io((t - tt) / .32); back = max(0, t - tt - .4); B.at(x - 3.4 * back, -1.2, 0, 90 - 180 * u); ph = (3.0 * min(t, tt) + 3.4 * back) * 2 * pi / 3.1; B.walk(ph, 28 if back > 0 or t < tt else 28 * (1 - u) if u < .5 else 10); B.head(nod=26 * (1 - u) - 4 * u, turn=-30 * math.sin(pi * u))
        v = io((t - tt + .55) / .6); dolly(1, 1, (-2.2 + 6 * v, -31, 6.6), (-2.2 + 6 * v, -31, 6.6), (-2.2 + 6 * v, 0, 8.4), foc=(-2.4 + 6 * v, -1.8, 5))
    UPD.append(f)

@shot
def busy():
    """suddenly it is the busiest door on the street"""
    g = street(.6); n = dur('busy'); ts = rel('busy', 'suddenly,'); IN = [someone(i, False) for i in (4, 7, 1)]; X = (-5.0, -2.6, 0.2); P = [(0, [(-8, -3), (3.2, -1.6), (DOOR, 3), (DOOR, 12)], -.5, 4.6), (1, [(11, -2.4), (6, -1.8), (DOOR, 3), (DOOR, 12)], -.2, 4.4), (2, [(-11, -.6), (2.6, -.4), (DOOR, 3), (DOOR, 12)], .3, 4.9), (5, [(13, .4), (6.4, .2), (DOOR, 3), (DOOR, 12)], .5, 4.4), (6, [(-13, -3.6), (2.6, -2.4), (DOOR, 3), (DOOR, 12)], .5, 5.0), (3, [(12, -4.4), (6.2, -3.0), (DOOR, 2.4)], 1.0, 4.2), (4, [(-13, -1.8), (.8, -2.6)], .9, 4.8), (7, [(14, -2.6), (7.0, -4.0)], 1.0, 4.2)]; Q = [(someone(i, False), a, t0, v) for i, a, t0, v in P]; cam()
    def f(t):
        g(.6 + .4 * spring((t - ts) * 1.4)); [(p.at(x, 8.2, 0, 180 if i != 1 else 20), p.stand(), p.head(turn=20 * math.sin(t * 2 + i))) for i, (p, x) in enumerate(zip(IN, X))]
        for p, a, t0, v in Q:
            if glide(p, a, t0, v, t) <= 0 and len(a) == 2: p.stand(); p.g.location.z = .35 * abs(math.sin(t * 7)); p.cheer(120, 120)
            else: s = 20 * math.sin((t - t0) * 9); p.arms(s, -s)
            p.head(nod=-6); hide(p.g, p.g.location.y > 10.5)
        dolly(t, n, (2.4, -36, 8), (0, -52, 9.5), (1.6, 0, 9.2), (0, 0, 11.4), foc=(1, 0, 5))
    UPD.append(f)

@shot
def end():
    """the moon turns over: it was the logo all along"""
    g = street(1.); t0 = .28; im = Image.new('RGB', (600, 600), LOGO); ImageDraw.Draw(im).ellipse((96, 96, 504, 504), outline='#FFFFFF', width=34); im.save(f'{TEX_}/logo.png'); mm = mat('#FFF0CC', .6, emit=1.5); md = cyl(3.45, .5, (0, .35, 0), mm, .12, (pi / 2, 0, 0)); fr = cyl(3.6, .5, (0, -.2, 0), mat(LOGO, .35, coat=.3, emit=.35), .12, (pi / 2, 0, 0)); a = [(math.cos(k * pi / 48), math.sin(k * pi / 48)) for k in range(96)]; me = rquad(7.1, 7.1, 3.54, (0, -.47, 0), pic('logo', 1.0)); D = group([md, fr, me], (0, 6, 38)); W = [(someone(0, False), -8, -2.4, 1.4), (someone(1, False), 9, -1.4, -1.3), (someone(5), -14, .4, 1.6)]; cam()
    def f(t): u = eo((t - t0) / .55, 4); D.rotation_euler = (0, 0, R(180 + 180 * u)); D.scale = (1 + .08 * math.sin(pi * min(1, max(0, (t - t0) / .4))),) * 3; [stroll(p, x, y, v, t, nod=-4 if p.phone is None else 24) for p, x, y, v in W]; dolly(1, 1, (0, -72, 13), (0, -72, 13), (0, 0, 23.2), foc=(0, 0, 8))
    UPD.append(f)
if __name__ == '__main__': main()
