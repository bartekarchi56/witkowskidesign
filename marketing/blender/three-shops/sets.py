# Rooms, furniture and the first twelve shots; the rest are in shots.py. Old note: /opt/bpy5/bin/python shots.py -- SHOT [--engine EEVEE|CYCLES] [--pct 100] [--samples 32] [--frame 0] [--out DIR]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import screens as S
A = sys.argv[(sys.argv.index('--') if '--' in sys.argv else 0) + 1:]; arg = lambda k, d: A[A.index(k) + 1] if k in A else d
NAVY, CREAM, BRASS = '#14233F', '#F4E9D4', '#B98A3E'
SHOTS = {}
def shot(f): SHOTS[f.__name__] = f; return f

# ---------------------------------------------------------------- barber
def barber_room(y=14, x0=0, z0=0):
    """mirror with bulbs, shelf, navy panelling, at distance y"""
    brass = mat(BRASS, .28, 1.); wall = mat('#12203B', .55, bump=.05)
    seen = set(bpy.data.objects); box((60, .5, 40), (0, y + .8, 12), wall, 0)
    for x in range(-24, 25, 4): box((.16, .2, 9), (x, y + .5, 4.2), mat('#0E1930', .5), .05)
    box((60, .35, .4), (0, y + .5, 8.8), brass, .1)
    box((9.4, .3, 12), (0, y + .4, 16.2), brass, .12); box((8.8, .1, 11.4), (0, y + .22, 16.2), mat('#33435E', .06, 1.), .02)
    for s in (-1, 1):
        for k in range(6): ball(.36, (s * 5.4, y, 11.2 + k * 2.05), mat('#FFC37A', .3, emit=14)); cyl(.25, .3, (s * 5.4, y + .4, 11.2 + k * 2.05), brass, rot=(pi/2, 0, 0))
    box((20, 2, .35), (0, y - .6, 9.6), wood('#3B2213', '#6B4226'), .08)
    for i, (x, h, c) in enumerate(((-3.6, 1.7, '#7A3B16'), (-2.7, 1.2, '#2E5B4C'), (-1.9, 2., '#D7C6A2'), (2.3, 1.5, '#7A3B16'), (3.1, 2.1, '#1E3B66'), (4.0, 1.1, '#B98A3E'))):
        cyl(.33, h, (x, y - .7, 9.78 + h/2), mat(c, .12, coat=1.), .1); cyl(.13, .4, (x, y - .7, 9.95 + h), brass, .03)
    for o in set(bpy.data.objects) - seen: o.location.x += x0; o.location.z += z0
def barber_back():
    """what the mirror sees behind the camera"""
    box((80, .4, 40), (0, -60, 14), mat('#2A3B5C', .7), 0); box((9, .3, 13), (-9, -59.6, 15), mat('#FFE6BF', .5, emit=2.2), 0); box((9, .3, 13), (5, -59.6, 15), mat('#FFE6BF', .5, emit=2.2), 0)
    for x in (-6, 0, 6): ball(.7, (x, -26, 21), mat('#FFC37A', .3, emit=12))
def cape(loc, c=NAVY, top=1.02, h=6.5, wide=3.7, seated=False):
    n = 9; P = [(.585, .2), (.62, .14), (.72, .0), (1.15, -.14), (1.75, -.38), (2.25, -.85), (2.6, -1.6), (2.9, -2.8), (3.2, -4.4), (wide, -h)]
    return lathe([(r, z) for r, z in P], loc, mat(c, .42, sheen=.4, bump=.03, bscale=40), 180, lambda a, t: (1 - (.74 * min(1, t * 2.4) * max(0, -math.sin(a)) ** .7 if seated else 0)) * (1 + .07 * t * t * math.sin(7 * a + 1.3) + .05 * t * math.sin(13 * a) - .12 * abs(math.sin(a)) * min(1, t * 2.2)), sub=1)

def crop(hd, c):
    """skin fade: stubble that thins out down the neck, longer combed top"""
    def line(co): return co.y > .5 + .35 * (co.z - .5) and co.z < .95 or (abs(co.x) > .66 and co.y > -.02 and co.z < .28)
    st = lambda lo, hi, p: (lambda co: 0 if line(co) else max(0, min(1, (co.z - lo) / (hi - lo))) ** p)
    fuzz(hd, c, 34000, .05, st(-.8, .1, 1.4), .02, .008, seed=3, comb=(0, 0, -.03))
    fuzz(hd, c, 16000, .11, st(-.1, .55, 1.4), .03, .008, seed=4, comb=(0, -.05, -.07), taper=True)
    fuzz(hd, c, 18000, .2, st(.25, .95, .8), .04, .009, seed=5, comb=(.03, -.12, -.05), taper=True)

@shot
def b_neck():
    """0:00 extreme close-up: the clippers climb the neckline"""
    world('#1A2540', .25); barber_room(16)
    sk = skin('light'); h = head(sk); hd = h[0]
    for o in h: o.location.z += 12.5
    dark = mat('#2C1B11', .42, spec=.8)
    crop(hd, dark)
    P = [(.56, 0), (.62, .12), (.63, .42), (.6, .46)]; lathe(P, (0, -.24, 10.62), mat('#F7F3EA', .8), sub=1)
    cape((0, -.24, 10.72))
    brass, blk = mat(BRASS, .25, 1.), mat('#15161A', .3, coat=.6)
    c = [box((.44, .34, 1.5), (0, 0, -.55), blk, .13), box((.45, .36, .5), (0, 0, .28), brass, .1), box((.5, .1, .16), (0, .08, .6), mat('#D9DCE2', .18, 1.), .02)]
    for k in range(13): c.append(box((.022, .05, .12), (-.23 + k * .038, .1, .73), mat('#E8EAEE', .15, 1.), .004))
    c.append(box((.1, .06, .3), (0, -.19, -.2), brass, .03))
    hh = hand(skin('tan'), 'fist'); hh.rotation_euler = (R(-8), R(-82), R(0)); hh.location = (.42, -.3, -.62); hh.scale = (1.05,) * 3
    sl = tube([(1.75, -.4, -.72), (3, -.8, -1.2), (5, -1.6, -2.2)], [.36, .5, .7], mat('#E9E4DA', .8, bump=.1)); c += [hh, sl]
    g = group(c, (.24, -1.02, 11.42), (R(-13), R(7), 0)); g.keyframe_insert('location', frame=0); g.location = (.2, -1.22, 12.05); g.keyframe_insert('location', frame=75)
    rnd = random.Random(5)
    for k in range(90):   # cut hairs drop from the blades and tumble through the light
        t0 = rnd.uniform(-.7, 3.7); u = max(0, min(1, t0 / 2.5)); x, y, z = .24 + rnd.uniform(-.3, .3), rnd.uniform(-1.5, -1.15), 12.1 + .6 * u; vx, vy = rnd.uniform(-.55, .45), rnd.uniform(-.7, -.1); w = [rnd.uniform(-5, 5) for _ in 'xyz']
        t = tube([(0, 0, 0), (.02, .01, .035), (.03, 0, .08)], .005, dark, res=2); t.scale = (rnd.uniform(.6, 1.2),) * 3
        for j in range(8): q = j * .1; t.location = (x + vx * q, y + vy * q, z - 5.2 * q * q - .25 * q); t.rotation_euler = [c * q for c in w]; t.keyframe_insert('location', frame=T(t0 + q)); t.keyframe_insert('rotation_euler', frame=T(t0 + q))
        show(t, t0, t0 + .7)
        x, z, y = rnd.uniform(-.5, .7), rnd.uniform(-2.2, .2), rnd.uniform(-1.9, -1.1); t = tube([(0, 0, 0), (.03, .01, .05), (.05, 0, .11)], .006, dark, res=2); t.location = (x, y, 11.9 + z); t.rotation_euler = [rnd.uniform(0, 6) for _ in 'xyz']
    area((-5, 3, 16), (0, 0, 12), 3, 110, '#FFB870'); area((5.5, 2, 14.5), (0, 0, 12), 2, 70, '#FFC98C'); area((-4, -7, 15), (0, 0, 11.6), 5, 60, '#E9EEFF'); area((.5, -3, 19), (0, -.3, 13), 4, 190, '#FFD9A8')
    for o in bpy.data.objects: o.visible_glossy = o.type != 'LIGHT' or o.location.y > -4
    camera(0, 0, keys=[(0, (-1.2, -11.6, 12.5), (.12, 0, 12.1), (.1, -.95, 11.95)), (104, (-.9, -9.8, 12.4), (.12, 0, 12.1), (.1, -.95, 12.1))], fstop=2.2)
    return dict(exposure=.35)

def barber_chair(loc, turn=0, leather='#1B2B4B'):
    l = mat(leather, .38, coat=.25, bump=.06, bscale=14); ch = mat('#D8DCE4', .16, 1.); br = mat(BRASS, .25, 1.)
    o = [cyl(2.6, .3, (0, 0, .15), ch, .1), cyl(.55, 4.6, (0, 0, 2.5), ch, .05), box((4.4, 4.2, .9), (0, .2, 5.2), l, .35), box((4.3, .85, 5.2), (0, -2.0, 8.2), l, .38), box((2.3, .7, 1.3), (0, -1.95, 11.35), l, .33)]
    for k in range(4): o.append(box((4.05, .1, .07), (0, -2.43, 6.6 + k * 1.05), mat('#101B31', .5), .03))
    for s in (-1, 1): o += [box((.75, 3.4, .5), (s * 2.55, .1, 7.3), l, .2), cyl(.14, 2., (s * 2.55, 1.2, 6.2), ch), torus(.36, .07, (s * 2.55, -2.05, 8.6), br, (0, pi/2, 0))]
    return group(o, loc, (0, 0, R(turn)))

@shot
def b_wallet():
    """0:17 to 0:23: his card in his Wallet, the shop behind"""
    world('#1A2540', .3); barber_room(24, 1.9, -4.6); barber_chair((2.6, 18, -1.5), 25); area((0, 14, 16), (1, 24, 12), 5, 260, '#FFC98C')
    p = phone('barber-wallet-5', 1.0) + grip(skin('light'), mat('#5B6B7E', .85, bump=.15)); group(p, (0, 0, 12), (R(-6), R(-4), R(7)))
    area((-3.5, 3.5, 14.5), (0, 0, 12), 2, 26, '#FFB870'); area((3.5, 2, 13.5), (0, 0, 11.6), 2, 14, '#FFC98C'); area((-2, -5, 15), (0, 0, 12), 4, 10, '#E6ECFF')
    camera(0, 0, keys=[(0, (.5, -7.4, 12.5), (0, 0, 12.12), (0, -.1, 12)), (90, (.2, -6.8, 12.45), (0, 0, 12.12), (0, -.1, 12))], fstop=2.); return dict(exposure=.3)

@shot
def b_night():
    """0:24 to 0:30: three quiet weeks, then his phone is the only light in the room"""
    world('#0A1430', .22); w = mat('#1C2744', .85); box((60, .4, 40), (0, 20, 10), w, 0); box((9, 7, .5), (0, .8, 9.6), wood('#3A2317', '#6A4730'), .12)
    fr = mat('#26324F', .6); box((8, .2, 13), (4.5, 19.7, 16), mat('#6C8FD6', .5, emit=1.1), 0)
    for x in (.5, 4.5, 8.5): box((.35, .4, 13), (x, 19.5, 16), fr)
    for z in (9.6, 16, 22.4): box((8.4, .4, .35), (4.5, 19.5, z), fr)
    for k, (x, z, a, b) in enumerate(((-5, 9.2, 7, 2.2), (-4, 11, 4, 1.4))): ball(1, (x, 13, z), mat('#3B4A73', .95, bump=.3, bscale=2), (a, 4, b))
    p = group(phone('barber-notified', 1.5), (0, 0, 10.74), (R(-9), 0, R(6))); box((1.05, .8, .16), (0, .12, 9.93), mat('#C9CCD2', .3, .8), .06); box((.4, .2, .5), (0, .3, 10.2), mat('#C9CCD2', .3, .8), .06)
    lathe([(0, .02), (.36, .02), (.4, .06), (.44, 1.2), (.415, 1.2), (.375, .1), (0, .08)], (.98, .95, 9.86), mat('#FFFFFF', .03, trans=1.), sub=1); cyl(.385, .75, (.98, .95, 10.35), mat('#DCE9FF', .02, trans=1.), .02)
    torus(.33, .075, (-.98, .25, 9.95), mat('#5B3A22', .5)); cyl(.24, .1, (-.98, -.09, 10.0), mat(BRASS, .22, 1.), .03, (R(70), 0, 0)); ball(.17, (-.98, -.15, 10.0), mat('#F4EBDD', .3, emit=.1), (1, .15, 1))
    area((7, 12, 20), (0, 0, 10), 4, 160, '#7FA2FF'); area((-5, -2, 14), (0, 0, 10), 4, 7, '#5B78C8'); point((0, -1.4, 11), .8, '#C9D8FF', .4)
    camera(0, 0, keys=[(0, (-.75, -7.2, 11.5), (0, 0, 10.85), (0, -.1, 10.9)), (120, (-.35, -4.6, 11.15), (0, 0, 10.88), (0, -.1, 10.9))], fstop=1.8); return dict(exposure=.2)

def alive(g, turn, sec, a=2., lean=0.):
    """small weight shifts, ease in and out"""
    for k, f in enumerate((-1, .6, -.3, 1)): g.rotation_euler = (R(lean * f), 0, R(turn + a * f)); g.keyframe_insert('rotation_euler', frame=T(sec * k / 3))
def person(x, y, z, turn=0, tone='light', kind='crop', hairc='#2C1B11', faces=True, **t):
    """head and torso; the neck base sits at z"""
    h = head(skin(tone)); hd = h[0]
    if faces: h += face()
    m = mat(hairc, .42, spec=.8)
    if kind == 'crop': crop(hd, m)
    elif kind == 'long': h.append(long_hair(hair_mat(hairc), t.pop('length', 2.7), sway=t.pop('sway', 0.)))
    else: h += bun(hair_mat(hairc))
    for o in h: o.location.z += 1.5; o.location.y += .1
    return group(h + (torso(**t) if t else []), (x, y, z), (0, 0, R(turn)))

@shot
def b_chair():
    """0:30: Saturday, ten a.m.; the cape settles, his face is in the mirror"""
    world('#2A3550', .35); barber_room(11); box((60, 60, .3), (0, 0, -.15), wood('#2A1A10', '#5A3A24', .3, .35), 0); barber_chair((0, 0, 0))
    barber_back(); person(0, -.35, 11.0, 0); cp = cape((0, -.45, 10.85), h=5.2, wide=3.9, seated=True)
    for f, z, sc in ((0, 13.4, (1.25, 1.25, .5)), (9, 12.2, (1.22, 1.22, .72)), (22, 10.87, (1.03, 1.03, 1.02)), (32, 10.85, (1, 1, 1))): cp.location.z = z; cp.scale = sc; cp.keyframe_insert('location', frame=f); cp.keyframe_insert('scale', frame=f)
    sh = mat('#EFE6D6', .8, bump=.1, bscale=30); ap = mat('#5A3821', .55, bump=.08)
    b = person(4.2, -.9, 13.4, 32, 'tan', 'crop', '#3A2A22', m=sh, legs=mat('#1A2233', .85), arm_l=[(-1.5, -.1, -.6), (-2.3, .5, -2.4), (-2.35, 2.0, -2.45)], arm_r=[(1.5, -.1, -.6), (2.1, .2, -2.8), (1.3, 1.7, -3.4)])
    hl = hand(skin('tan'), 'flat', -1); hl.parent = b; hl.location = (-2.35, 2.6, -2.55); hl.rotation_euler = (R(-88), R(0), R(8)); hl.scale = (.95,) * 3
    alive(b, 32, 2.5, 2.5, .6); a = lathe([(1.78, -9), (1.72, -5.6), (1.66, -4), (1.6, -2.9)], (0, -.05, 0), ap, fold=lambda a, t: 1 - .3 * abs(math.sin(a)) ** 1.5, sub=1); a.parent = b
    area((-9, 4, 17), (0, 0, 11), 4, 330, '#FFB870'); area((9, 7, 17), (0, 0, 12), 3, 260, '#FFC98C'); area((-8, -14, 20), (0, 0, 10), 8, 560, '#F2F0FF'); area((0, 2, 22), (0, 0, 12), 5, 300, '#FFE2BC'); area((0, 10, 13), (0, 0, 12.5), 3, 150, '#FFE2BC')
    camera(0, 0, keys=[(0, (-8.5, -37, 14.6), (.9, 0, 11.6), (0, -.6, 12.3)), (90, (-8, -33, 14.4), (.9, 0, 11.8), (0, -.6, 12.3))], fstop=1.6); return dict(exposure=.2)

# ---------------------------------------------------------------- salon
BLUSH, PLUM = '#EFC9C0', '#5B2145'
def salon_room():
    pl = mat('#F0D5CB', .9, bump=.12, bscale=1.2); box((70, .4, 40), (0, 14, 18), pl, 0); box((.4, 70, 40), (-13, 0, 18), pl, 0); box((70, 70, .3), (0, 0, -.15), wood('#B98A62', '#E0BC94', .35, .3, .3, 'Y'), 0)
    box((70, .25, 1.1), (0, 13.75, .55), mat('#FBF1EA', .6), .06); br = mat('#C79A5B', .24, 1.)
    n = 40; pts = [(-3.1, 6), (3.1, 6)] + [(3.1 * math.cos(pi * k / n), 15 + 3.1 * math.sin(pi * k / n)) for k in range(n + 1)]
    me = bpy.data.meshes.new('mir'); me.from_pydata([(x, 0, z) for x, z in pts], [], [tuple(range(len(pts)))]); o = bpy.data.objects.new('mir', me); bpy.context.collection.objects.link(o); o.location = (0, 13.55, 0); me.materials.append(mat('#F3ECE8', .02, 1.))
    box((80, .4, 40), (0, -60, 14), mat('#F3DCD2', .9), 0)
    for x in (-16, -4, 8): box((7, .3, 17), (x, -59.7, 14), mat('#FFFBF4', .5, emit=1.6), 0)
    e = [(x, 13.5, z) for x, z in pts]; [tube([a, b], .17, br, res=4) for a, b in zip(e, e[1:] + e[:1])]
    box((9, 2, .4), (0, 12.4, 5.3), mat('#FBF1EA', .4, coat=.3), .12)
    for x, h, c in ((-3.4, 1.6, PLUM), (-2.7, 1.1, '#C79A5B'), (3.0, 1.9, '#F7E9E2'), (3.7, 1.3, '#B56A7F')): cyl(.32, h, (x, 12.2, 5.5 + h/2), mat(c, .2, coat=.6), .08); cyl(.12, .35, (x, 12.2, 5.65 + h), br, .02)
def salon_chair(loc, turn):
    v = mat(PLUM, .62, sheen=.9, bump=.06, bscale=20); br = mat('#C79A5B', .22, 1.); o = [cyl(2.3, .22, (0, 0, .11), br, .08), cyl(.32, 4.2, (0, 0, 2.2), br), cyl(2.35, .95, (0, .2, 4.8), v, .4)]
    n = 60; vs = []; fs = []   # tub back: a curved shell
    for j in range(n + 1):
        a = R(-200 + 220 * j / n); top = 5.6 + 3.9 * max(0, math.cos((j / n - .5) * pi)) ** .7
        for r, z in ((2.35, 4.6), (2.45, top), (2.0, top), (1.95, 4.6)): vs.append((r * math.cos(a), .2 + r * math.sin(a), z))
    for j in range(n):
        for q in range(4): fs.append((j * 4 + q, j * 4 + (q + 1) % 4, j * 4 + 4 + (q + 1) % 4, j * 4 + 4 + q))
    fs += [(0, 1, 2, 3), tuple(n * 4 + q for q in (3, 2, 1, 0))]; me = bpy.data.meshes.new('tub'); me.from_pydata(vs, [], fs); t = bpy.data.objects.new('tub', me); bpy.context.collection.objects.link(t); o.append(add(t, v, .18, seg=5))
    return group(o, loc, (0, 0, R(turn)))
def window_light(p=1.):
    s = bpy.data.lights.new('sun', 'SUN'); s.energy = 4.2 * p; s.color = lin('#FFE3C2')[:3]; s.angle = R(1.2); o = bpy.data.objects.new('sun', s); bpy.context.collection.objects.link(o); o.rotation_euler = V((-.62, .5, -.6)).to_track_quat('-Z', 'Y').to_euler()
    w = mat('#FFF8F2', .7)   # window frame out of shot throws its shadow on the wall
    for z in range(5): box((.3, 18, .7), (17, -8, 6 + z * 5.4), w, 0)
    for y in range(5): box((.3, .7, 24), (17, -17 + y * 4.6, 16), w, 0)
    box((.3, 40, 12), (17, -37, 16), w, 0); box((.3, 40, 12), (17, 24, 16), w, 0); box((.3, 60, 8), (17, 0, 32), w, 0)
    area((15, -10, 17), (0, 0, 9), 12, 420 * p, '#FFF1E4'); area((-10, -22, 18), (0, 0, 8), 14, 260 * p, '#FFE4DC')
def vase(loc, s=1., seed=1):
    rnd = random.Random(seed); o = [lathe([(0, 0), (.5, 0), (.72, .4), (.78, .9), (.6, 1.45), (.3, 1.75), (.3, 2.0), (.36, 2.1), (.3, 2.08), (.24, 1.8)], (0, 0, 0), mat('#F7ECE4', .55, bump=.1), sub=1)]
    st = mat('#8A6B4E', .8); pet = mat('#E9A7AE', .6, sss=.2); pet2 = mat('#F8DDD6', .6, sss=.2)
    for k in range(9):
        a = rnd.uniform(0, 2 * pi); r = rnd.uniform(.4, 1.3); h = rnd.uniform(3.4, 5.4); top = V((r * math.cos(a), r * math.sin(a), h)); mid = V((top.x * .25, top.y * .25, 2.6)); o.append(tube([(0, 0, 1.2), mid, top], [.03, .025, .012], st, res=3))
        for j in range(9):
            f = rnd.uniform(.25, 1); c = mid.lerp(top, f) + V([rnd.uniform(-.12, .12) for _ in 'xyz']); r0 = rnd.uniform(.1, .16); mm = rnd.choice((pet, pet2)); e = rnd.uniform(0, 6)
            for q in range(5): b = e + q * 2 * pi / 5; o.append(ball(r0, c + V((math.cos(b), .15 * math.sin(3 * b), math.sin(b))) * r0 * .85, mm, (.8, .35, .8), 10))
    return group(o, loc, (0, 0, 0), s)

@shot
def s_empty():
    """0:00: her chair is empty and still turning"""
    world('#FFE9E0', .35); salon_room(); window_light(); c = salon_chair((0, 4, 0), 0); c.rotation_euler[2] = R(120); c.keyframe_insert('rotation_euler', frame=0); c.rotation_euler[2] = R(152); c.keyframe_insert('rotation_euler', frame=100)
    vase((5.6, 11.6, 0), 1.9); camera(0, 0, keys=[(0, (-1.5, -36, 11), (.4, 4, 8.6), (0, 4, 7)), (112, (-1.2, -31, 10.6), (.3, 4, 8.6), (0, 4, 7))], fstop=2.); return dict(exposure=-.35)

@shot
def s_taken():
    """0:33: the same frame, and she is back in it"""
    world('#FFE9E0', .35); salon_room(); window_light(); salon_chair((0, 4, 0), 0); vase((5.6, 11.6, 0), 1.9)
    person(0, 3.9, 10.1, 0, 'light', 'long', '#8A4322', m=mat('#F9EFE8', .85, bump=.1), woman=True, length=2.3)
    kn = mat('#2E2A33', .85, bump=.12, bscale=30); b = person(-3.3, 2.0, 12.4, -38, 'tan', 'bun', '#2A1912', m=kn, woman=True, legs=mat('#F3E8DF', .85), arm_l=[(-1.1, -.1, -.6), (-1.6, .8, -2.1), (-.1, 2.2, -1.7)], arm_r=[(1.1, -.1, -.6), (1.8, .4, -2.0), (1.35, 2.3, -1.5)]); alive(b, -38, 2.4, 2.2, .5)
    for loc, sd in (((0.1, 2.65, -1.6), 1), ((1.35, 2.75, -1.4), -1)): h = hand(skin('tan'), 'hold', sd); h.parent = b; h.location = loc; h.rotation_euler = (R(-75), 0, R(180)); h.scale = (.85,) * 3
    camera(0, 0, keys=[(0, (-1.5, -36, 11), (.4, 4, 8.6), (0, 4, 10)), (60, (-1.2, -31, 10.6), (.3, 4, 8.6), (0, 4, 10))], fstop=2.); return dict(exposure=-.35)

@shot
def s_mirror():
    """0:03: Sofia loves her colour"""
    world('#FFE9E0', .35); salon_room(); window_light(); salon_chair((0, 6.5, 0), 0)
    g = person(0, 6.4, 9.6, 0, 'light', 'long', '#8A4322', m=mat('#F9EFE8', .85, bump=.1), woman=True, length=2.6, sway=.35, arm_l=[(-1.1, -.1, -.6), (-1.6, .1, -2.4), (-1, 1.4, -3.4)], arm_r=[(1.1, -.1, -.6), (1.6, .1, -2.4), (1, 1.4, -3.4)])
    alive(g, 0, 3.7, 9, .8); h = hand(skin('tan'), 'hold', -1); h.location = (1.1, 5.2, 10.0); h.rotation_euler = (R(-20), R(35), R(170)); sl = tube([(1.25, 5.0, 9.2), (2.4, 3.6, 7.6), (4.4, 1.4, 6.2)], [.26, .34, .5], mat('#2E2A33', .85, bump=.12, bscale=30))
    gg = group([h, sl]); move(gg, [(0, (.15, 0, 0), (0, 0, 0)), (1.0, (.05, .05, .25), (0, 0, 0)), (2.0, (.12, 0, -.1), (0, 0, 0)), (2.6, (.1, .05, .1), (0, 0, 0)), (3.5, (1.6, -.6, -1.2), (0, 0, 0))])
    camera(0, 0, keys=[(0, (-4.2, -10, 12.6), (.2, 9, 11.0), (0, 6, 11.2)), (100, (-3.2, -10, 12.6), (.2, 9, 11.0), (0, 6, 11.2))], fstop=1.8); return dict(exposure=-.3)

@shot
def s_vase():
    """0:12: focus moves from the flowers to the card on her phone"""
    world('#FFE9E0', .35); salon_room(); window_light(); salon_chair((-3, 9, 0), 150); box((14, 5, .4), (0, -9, 8.2), wood('#C89B72', '#EBCBA6', .35, .4), .12)
    vase((-1.3, -8.0, 8.4), .62, 3); group(phone('salon-wallet-0', .8, '#E9D9D2'), (.22, -9.2, 9.19), (R(-14), 0, R(-10))); box((.9, .7, .12), (.22, -9.0, 8.44), mat('#C79A5B', .24, 1.), .05)
    cyl(.09, 1.3, (1.15, -10.1, 8.48), mat('#F7E9E2', .3, coat=.6), .04, (pi/2, 0, R(50)))
    camera(0, 0, keys=[(0, (1.0, -16.6, 10.2), (-.1, -9, 9.45), (-1.15, -8.2, 10.6)), (24, (.95, -16.4, 10.15), (-.1, -9, 9.45), (-1.15, -8.2, 10.6)), (48, (.85, -16.1, 10.1), (-.1, -9, 9.42), (.22, -9.2, 9.3))], fstop=1.6); return dict(exposure=-.35)

# ---------------------------------------------------------------- cafe
ESP, COB = '#3A2317', '#1F3FD6'
def cafe_room(y=16):
    box((70, .4, 40), (0, y, 16), mat('#E8D8BF', .9, bump=.1, bscale=1.5), 0); w = mat('#F3E7D3', .22, coat=.7, vary=.06, bscale=.4)
    for i in range(22):
        for j in range(5): box((1.9, .16, .9), (-21 + i * 2 + (j % 2), y - .28, 9.6 + j), w, .05)
    sh = wood('#4A2C1B', '#7E5336'); box((26, 2, .35), (0, y - 1.2, 16), sh, .08); rnd = random.Random(2)
    for i in range(20): x = -11.5 + i * 1.2; cyl(.42, rnd.choice((.8, 1.3, 1.6)), (x, y - 1.2, 16.95), mat(rnd.choice(('#F6EEDF', COB, '#6B4128', '#D9C4A0')), .3, coat=.4), .08)
    for x in (-6, 0, 6): tube([(x, y - 6, 30), (x, y - 6, 23)], .03, mat('#1A1410', .6)); lathe([(.1, 1.2), (.35, 1.1), (1.1, .1), (1.15, 0), (1.05, .05), (.3, 1.0)], (x, y - 6, 21.8), mat(COB, .3, coat=.5), sub=1); ball(.42, (x, y - 6, 22.1), mat('#FFD9A0', .3, emit=16))
def counter_front():
    m = mat('#EADFC9', .5, vary=.04, bscale=.6)
    for k in range(60): box((.62, .3, 9), (-19 + k * .64, -1.05, 4.6), m, .08)
def machine(loc, turn=0):
    ch = mat('#E6E3DC', .14, 1.); b = mat(COB, .25, coat=.8); k = mat('#17120F', .4); o = [box((7, 3.4, 1.2), (0, 0, .75), ch, .2), box((7, 1.7, 3), (0, .8, 2.6), b, .3), box((7.2, 3.3, 1.1), (0, 0, 4.4), b, .35), box((6.6, 2.8, .12), (0, 0, 5.02), ch, .05)]
    for x in (-1.9, 1.9): o += [cyl(.55, .7, (x, -.9, 3.65), ch, .1), cyl(.62, .28, (x, -.9, 3.2), ch, .05), tube([(x, -1.4, 3.2), (x, -2.4, 3.1), (x, -3.0, 2.95)], [.12, .17, .15], k), cyl(.1, .35, (x, -.9, 2.95), ch)]
    for x in (-3.1, 3.1): o.append(tube([(x, -1.4, 4.1), (x, -1.9, 3.6), (x * .97, -1.9, 1.9)], .08, ch))
    for x in (-.4, .4): o += [cyl(.35, .15, (x, -1.7, 4.45), mat('#F7F1E4', .3), .03, (pi/2, 0, 0))]
    return group(o, loc, (0, 0, R(turn)))
def morning(p=1.):
    area((-14, -4, 18), (0, 0, 10), 9, 620 * p, '#FFE2B8'); area((9, 8, 17), (0, 0, 10), 5, 300 * p, '#FFD3A0'); area((5, -14, 16), (0, 0, 10), 8, 130 * p, '#E8EEFF')
def paper_card(name, loc, rot, bend=.12):
    m = pic(name, paper=True, rough=.75); o = quad(1.7, 1.075, loc, m, rot); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=14, use_grid_fill=True)
    for v in bm.verts: v.co.y += bend * (1 - (v.co.x / .85) ** 2) + .02 * noise.noise(v.co * 2.2)
    bm.to_mesh(o.data); bm.free(); add(o); s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .022; return o

@shot
def c_fall():
    """0:00: the paper card slips out of her pocket"""
    world('#EBD9BF', .4); cafe_room(26); dn = bpy.data.materials.new('denim'); dn = mat('#2B3E63', .92, sheen=.4, bump=.45, bscale=45)
    hip = blob([('e', (0, 0, 0), (3.2, 2.2, 3.0)), ('c', (-1.3, 0, -1), (-1.5, 0, -7), 1.75, 1.5), ('c', (1.5, 0, -1), (1.8, .5, -7), 1.75, 1.5), ('e', (0, 0, 2.4), (2.6, 1.9, 1.6))], dn, .1, 10); hip.location = (-1.2, 2.2, 11.4)
    pk = lathe([(0, 0), (0, 0)], (0, 0, 0), dn) if 0 else None; st = mat('#D08A3C', .7)
    pts = [(-1.0, -.12, .9), (1.0, -.12, .9), (.95, -.1, -.9), (0, -.12, -1.35), (-.95, -.1, -.9)]; me = bpy.data.meshes.new('p'); me.from_pydata([(x, 0, z) for x, _, z in pts], [], [(0, 1, 2, 3, 4)]); p = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(p); p.location = (.15, -.32, 10.7); p.rotation_euler = (R(4), 0, R(14)); add(p, dn, 0); s = p.modifiers.new('s', 'SOLIDIFY'); s.thickness = .12; b = p.modifiers.new('b', 'BEVEL'); b.width = .04; b.segments = 3
    for ins in (.09, .17):
        q = [((1 - ins) * x, 0, (1 - ins) * z) for x, _, z in pts]; t = [tube([a, bb], .014, st, res=2) for a, bb in zip(q, q[1:] + q[:1])]
        for k in t: k.parent = p; k.location = (0, -.075, 0)
    c = paper_card('cafe-paper-7', (1.15, -1.5, 9.35), (R(-18), R(24), R(-14)), .16)
    for f, l, r in ((0, (.2, -.16, 11.5), (4, 5, 14)), (10, (.27, -.16, 12.0), (4, 9, 14)), (15, (.4, -.36, 12.3), (2, 13, 12)), (21, (.68, -.85, 12.12), (-4, 20, 4)), (36, (1.05, -1.3, 10.75), (-14, 29, -8)), (75, (1.25, -1.6, 8.3), (-34, 34, -30))): c.location = l; c.rotation_euler = [R(k) for k in r]; c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f)
    bl = lathe([(1.0, -.32), (1.03, -.3), (1.03, .3), (1.0, .32)], (-1.2, 2.2, 13.1), mat('#6B3E22', .45, coat=.3, bump=.1), sub=1); bl.scale = (2.95, 2.15, 1)
    for x, y in ((-2.6, .3), (.2, .25), (1.2, 1.0)): box((.28, .12, 1.0), (x, y - .1, 13.1), dn, .05)
    morning(.8); area((4, 5, 13), (0, 0, 10), 2, 60, '#FFD9A8')
    camera(0, 0, keys=[(0, (2.6, -17, 11.3), (.35, 0, 11.0), (.8, -.9, 10.8)), (90, (2.6, -15.6, 10.6), (.5, 0, 10.0), (1.1, -1.5, 9.6))], fstop=3.2); return dict(exposure=-.1)

def washer(card=True):
    w = mat('#F4F2EC', .25, coat=.5); ch = mat('#D7DADF', .12, 1.); dk = mat('#23262B', .4)
    me = bpy.data.meshes.new('f'); n = 96; vs = []; fs = []
    for j in range(n): a = 2 * pi * j / n; m_ = max(abs(math.cos(a)) / 4.6, abs(math.sin(a)) / 7.5); vs += [(2.6 * math.cos(a), 0, 2.6 * math.sin(a)), (math.cos(a) / m_, 0, math.sin(a) / m_), (2.45 * math.cos(a), .5, 2.45 * math.sin(a))]
    for j in range(n): k = (j + 1) % n; fs += [(j*3, j*3+1, k*3+1, k*3), (j*3+2, j*3, k*3, k*3+2)]
    me.from_pydata(vs, [], fs); f = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(f); f.location = (0, 0, 10); add(f, w)
    torus(2.55, .33, (0, -.12, 10), ch, (pi/2, 0, 0)); torus(2.2, .1, (0, -.18, 10), dk, (pi/2, 0, 0)); box((.5, .5, 1.5), (2.95, -.35, 10), ch, .18)
    box((8.8, .2, 1.5), (0, -.05, 14.6), mat('#E9E6DF', .3), .06); cyl(.55, .5, (2.6, -.3, 14.6), ch, .08, (pi/2, 0, 0)); box((2.6, .1, .75), (-2.4, -.2, 14.6), mat('#11161F', .1), .05)
    for k in range(3): ball(.09, (.2 + k * .5, -.2, 14.6), mat('#7FC4FF', .3, emit=5 if k == 0 else .4))
    dr = lathe([(2.45, 0), (2.5, 3.2), (0, 3.3)], (0, .4, 10), mat('#AEB4BD', .25, 1., bump=.0), 72); dr.rotation_euler = (-pi/2, 0, 0)
    for k in range(3): a = 2 * pi * k / 3 + .5; box((.5, 2.6, .45), (2.2 * math.cos(a), 1.9, 10 + 2.2 * math.sin(a)), mat('#C5CAD2', .3, .8), .18, (0, -a, 0))
    for c_, l, s, b in (('#4A6FB8', (-.9, 1.7, 8.8), (1.5, 1.0, .85), .5), ('#E9E0D0', (.95, 1.8, 8.7), (1.3, 1., .75), .5), ('#D9583C', (.1, 2.0, 9.1), (1.2, .7, .9), .5)):
        o = ball(1, l, mat(c_, .8, bump=.2, bscale=9), s, 96); bm = bmesh.new(); bm.from_mesh(o.data)
        for v in bm.verts: v.co *= 1 + .32 * noise.noise(v.co * 1.7 + V(l)) + .13 * noise.noise(v.co * 4.5 + V(l))
        bm.to_mesh(o.data); bm.free()
    if card:
      c = paper_card('cafe-paper-7', (.1, 1.05, 10.45), (R(-6), R(-19), R(8)), .22); c.scale = (1.25,) * 3
      c.keyframe_insert('rotation_euler', frame=0); c.rotation_euler[1] = R(-150); c.keyframe_insert('rotation_euler', frame=84)
    rnd = random.Random(3); bub = mat('#FFFFFF', .02, trans=1.)
    for k in range(120):
        a, r = rnd.uniform(-pi, 0) if k % 3 else rnd.uniform(-pi, pi), 2.15 * math.sqrt(rnd.random()); rr = rnd.uniform(.03, .14); ball(rr, (r * math.cos(a), rnd.uniform(.35, .8), 10 + r * math.sin(a)), bub, seg=16)
    g = ball(2.25, (0, .1, 10), mat('#EAF4FF', .01, trans=1., spec=.4), (1, .22, 1), 64)

@shot
def c_washer():
    """0:03: seven stamps, one wash"""
    world('#C9D3E6', .3); washer()
    area((-6, -8, 16), (0, 0, 10), 4, 190, '#FFE6C4'); area((7, -5, 12), (0, 0, 10), 3, 70, '#BFD4FF'); point((0, .9, 11.9), 26, '#E6F0FF', .4); point((-1.5, .7, 9.2), 9, '#E6F0FF', .3); area((0, -3.4, 14.6), (0, 1.2, 10), 1.5, 50, '#FFFFFF')
    camera((-1.4, -25, 11.0), (0, 0, 10.7), focus=(0, .9, 10.4), fstop=2.4); return dict(exposure=0.)

@shot
def c_bar():
    """0:21: every coffee lands with its stamp"""
    world('#EBD9BF', .4); cafe_room(20); box((70, 7, .7), (0, 2, 9.4), wood('#3E2719', '#6E4B34', .32, .5, .35), .15); counter_front(); machine((3.4, 11, 9.4), -10); box((70, 5, 2), (0, 11, 8.4), wood('#4A2C1B', '#7E5336'), .1)
    group(cup(), (.72, -.35, 9.75), (0, 0, R(-35))); group(cup(COB, '#8A5530'), (-1.8, 1.9, 9.75), (0, 0, R(20))); group(cup('#F6EEDF', '#5A3219', False), (2.9, 2.2, 9.75), (0, 0, R(80)))
    group(phone('cafe-wallet-7', .85), (-.55, -.1, 10.54), (R(-13), 0, R(12))); box((.85, .7, .1), (-.55, .1, 9.79), mat(ESP, .4), .04); tube([(-.55, .25, 9.8), (-.55, .33, 10.4)], .06, mat(ESP, .4))
    for k in range(3): s = lathe([(.5, 0)] , (0,0,0), mat('#FFFFFF')) if 0 else None
    morning(); area((2, 4, 12.5), (0, 0, 10), 1.5, 50, '#FFDDB0')
    camera(0, 0, keys=[(0, (1.1, -12.5, 13.4), (.3, 0, 10.5), (-.4, -.2, 10.5)), (100, (.2, -12.5, 13.4), (.25, 0, 10.5), (-.4, -.2, 10.5))], fstop=1.8); return dict(exposure=-.1)

@shot
def c_house():
    """0:30: the eighth stamp lands, the cup slides over"""
    world('#EBD9BF', .4); cafe_room(22); box((70, 7, .7), (0, 2, 9.4), wood('#3E2719', '#6E4B34', .32, .5, .35), .15); counter_front(); machine((-4.6, 13, 9.4), 12); box((70, 5, 2), (0, 13, 8.4), wood('#4A2C1B', '#7E5336'), .1)
    sh = mat('#F6EEDF', .85, bump=.1, bscale=30); b = person(2.4, 7.4, 14.0, 172, 'deep', 'crop', '#17100C', m=sh, arm_l=[(-1.5, -.1, -.6), (-2.2, .8, -2.6), (-1.3, 3.0, -3.6)], arm_r=[(1.5, -.1, -.6), (2.3, .5, -2.7), (1.6, 2.6, -3.9)])
    alive(b, 172, 2.9, 2, 1)
    a = lathe([(1.5, -5.6), (1.53, -4), (1.36, -2.6), (1.42, -1.7)], (0, -.02, 0), mat(COB, .7, bump=.1), sub=1); a.parent = b
    for sd, l in ((1, (1.55, 3.0, -3.95)), (-1, (-1.25, 3.4, -3.65))): h = hand(skin('deep'), 'flat', sd); h.parent = b; h.location = l; h.rotation_euler = (R(-85), 0, 0); h.scale = (.95,) * 3
    c = group(cup(), (1.0, -.2, 9.75), (0, 0, R(-40))); c.location = (1.7, 2.6, 9.75); c.keyframe_insert('location', frame=T(1.0)); c.location = (1.0, -.2, 9.75); c.keyframe_insert('location', frame=T(1.7))
    group(phone(S.stamps('cafe', 7, [.72], 1.5), .85) + grip(skin('light'), mat('#C9A24A', .9, bump=.2)), (-.55, -2.6, 11.5), (R(-10), R(5), R(8)))
    morning(); area((3, 5, 13), (0, 0, 10), 1.5, 45, '#FFDDB0')
    camera(0, 0, keys=[(0, (.6, -18, 13.2), (.35, 0, 11.75), (-.4, -2.7, 11.5)), (90, (.4, -16.8, 13.0), (.3, 0, 11.7), (-.4, -2.7, 11.5))], fstop=2.2); return dict(exposure=-.1)

