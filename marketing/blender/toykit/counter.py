# A café counter as big as a landscape: the tiny crew works among real cups, tools and cakes. 1 unit is about 12 mm, a worker is 4 high.
from actor import *; import random
PINK, BERRY, CHOC, STEEL = '#FF9DB0', '#E0243A', '#4B2A1C', '#D9DCE4'
def merge(vs, fs, m, loc=(0, 0, 0), sub=0):
    me = bpy.data.meshes.new('m'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('m', me); bpy.context.collection.objects.link(o); o.location = loc; return add(o, m, sub=sub)
def inst(o, loc, rot=(0, 0, 0), s=1.):
    """a light copy that shares the mesh"""
    q = o.copy(); bpy.context.collection.objects.link(q); q.location = loc; q.rotation_euler = rot; q.scale = (s,) * 3 if not isinstance(s, tuple) else s; q.parent = None; return q
GLOW = {}
def glow(n, c, e):
    """a light source you can see; its strength can change during the shot"""
    m = bpy.data.materials.new(n); m.use_nodes = True; I = m.node_tree.nodes['Principled BSDF'].inputs; I['Base Color'].default_value = I['Emission Color'].default_value = lin(c); I['Emission Strength'].default_value = e; GLOW[n] = (m, I['Emission Strength'], e); return m
def flick(t, t0):
    """an old lamp switched on at t0: on, off, on"""
    s = t - t0; return 0. if s < 0 else (1.25 if s < .06 else .12 if s < .13 else .9 if s < .18 else .35 if s < .23 else 1 + .35 * math.exp(-7 * (s - .23)))
def cafe(night=False, warm=1., wall=None, shelves=True):
    """counter, back bar, shelves, window and light"""
    rnd = random.Random(3); wd = [wood(a, b, .38, .16, .35) for a, b in (('#8A5530', '#B97C4A'), ('#7E4B29', '#AE7142'), ('#935C35', '#C38752'))]
    for i in range(11): box((90, 4.94, 1.6), (rnd.uniform(-4, 4), -41 + 5 * i + 2.5, -.8), wd[i % 3], .09)
    wl = mat(wall or ('#F6CF7E' if not night else '#8C7FC8'), .9, bump=.12, bscale=.5); box((160, 1, 110), (0, 46, 30), wl, 0); box((160, 12, 16), (0, 38, -9.5), mat('#2C3BC4', .5, coat=.3), .3); box((160, 13, 1.2), (0, 37.8, -1.2), wood('#5A3520', '#8A5836', scale=.15), .2)
    t = mat('#FFF6E6' if not night else '#B9B4E6', .25, coat=.6, vary=.05, bscale=.3); tl = box((4.7, .4, 2.2), (0, 0, -90), t, .12)
    for i in range(24):
        for j in range(4): inst(tl, (-56 + 4.9 * i + 2.4 * (j % 2), 45.3, 1.2 + 2.4 * j))
    sh = wood('#6B3F25', '#9A643E', scale=.15); cs = [ORANGE, CREAM, MINT, LOGO, PINK, '#FFC93C']; mg = [group(cup(c, saucer=False, art=False), (0, 0, -90)) for c in cs]
    for z in (17, 26) if shelves else ():
        box((60, 5, .9), (-22, 42.5, z), sh, .15)
        for i in range(15):
            x = -50 + 4 * i + rnd.uniform(-.5, .5)
            if rnd.random() < .62:
                g = rnd.choice(mg); e = empty((x, 42.3, z + .45), (0, 0, rnd.uniform(-.8, .8))); e.scale = (3.3,) * 3
                for c in g.children: q = c.copy(); bpy.context.collection.objects.link(q); q.parent = e
            else: h = rnd.uniform(3.4, 5.6); lathe([(0, 0), (.95, 0), (1, .2), (1, h * .6), (.4, h * .78), (.36, h), (0, h)], (x, 42.3, z + .45), mat(rnd.choice(['#2F6B4F', '#8A3B2A', '#D9A441', '#3B4FA8']), .15, coat=.8))
    import sets; sets.COB = '#2B3FD0'; sets.machine((-17, 37, -.6), 6).scale = (2.7,) * 3
    for x, y in ((-14, 30), (15, 30)): tube([(x, y, 60), (x, y, 33)], .09, mat('#1A1410', .6)); lathe([(.3, 3.4), (1, 3.1), (3.4, .3), (3.5, 0), (3.2, .15), (.9, 2.9)], (x, y, 29.6), mat(ORANGE, .3, coat=.5), sub=1); ball(1.2, (x, y, 30.4), glow('bulb', '#FFE0A8', 10.))
    s = ui.grad(300, 420, '#141A5C', '#6A56C8') if night else ui.grad(300, 420, '#8FD0FF', '#FFF1D0'); d = ImageDraw.Draw(s)
    if night: d.ellipse((60, 70, 130, 140), fill='#FFF4D0'); [d.ellipse((x, y, x + 5, y + 5), fill='#E8E4FF') for x, y in ((190, 60), (240, 140), (160, 200), (50, 230), (220, 260))]
    s.save(f'{TEX_}/win-{night}.png'); quad(15, 21, (22, 45.2, 21), pic(f'win-{night}', 1.5)); fr = mat(CREAM, .6)
    for q, l in (((16.6, .9, 1.1), (22, 45, 31.8)), ((17.6, 2.4, 1.1), (22, 44.4, 10.2)), ((1.1, .9, 22), (14.2, 45, 21)), ((1.1, .9, 22), (29.8, 45, 21)), ((.6, .7, 21), (22, 45, 21)), ((15.6, .7, .6), (22, 45, 21))): box(q, l, fr, .1)
    plant((31, 40, -.6), 2.6)
    # light that plays along: rig(base, lamps, led, neon, string), each 0 = off, 1 = normal
    nm = glow('neon', '#FF5F8F', 14.); nb = glow('neon2', '#6FA0FF', 14.); X, Y, Z = 11.4, 44.6, 13.6
    tube([(X - 2.2, Y, Z + 1.6), (X - 2.0, Y, Z - .6), (X - .9, Y, Z - 1.9), (X + .9, Y, Z - 1.9), (X + 2.0, Y, Z - .6), (X + 2.2, Y, Z + 1.6), (X, Y, Z + 1.62)], .2, nm, True); tube([(X + 2.1, Y, Z + 1.0), (X + 3.3, Y, Z + .7), (X + 2.9, Y, Z - .5), (X + 1.9, Y, Z - .6)], .2, nm); tube([(X - 2.8, Y, Z - 2.8), (X + 2.8, Y, Z - 2.8)], .2, nb)
    for q in (-1, 0, 1): tube([(X + q * 1.1, Y, Z + 2.6), (X + q * 1.1 + .4, Y, Z + 3.3), (X + q * 1.1 - .3, Y, Z + 4.1), (X + q * 1.1 + .2, Y, Z + 4.9)], .17, nb)
    sm = glow('string', '#FFD79A', 16.); [ball(.42, (-34 + 2.6 * k, 37, 34.4 - 3.2 * math.sin(pi * ((k % 9) / 9))), sm, seg=20) for k in range(27)]
    if night:
        base = [area((30, 20, 34), (0, 0, 4), 14, 1900, '#6F80FF'), area((-20, -34, 20), (0, 0, 6), 22, 1000, '#9A8CFF'), area((0, 20, 24), (0, 46, 14), 16, 260, '#A58CFF')]; W0 = .2; world('#5B54C0', W0)
        lamps = [spot((-7, -6, 36), (0, -1, 0), 6200 * warm, '#FFC27A', 62, .9, 2.2), area((16, -22, 20), (0, 0, 5), 8, 1500 * warm, '#FFB878')]
    else:
        base = [area((-26, -28, 34), (0, 2, 5), 13, 3300, '#FFE2B4'), area((26, -26, 18), (0, 0, 8), 18, 900, '#DCE4FF'), area((20, 26, 26), (0, 4, 8), 9, 1500, '#FFFFFF')]; W0 = .3; world('#FFF3E0', W0)
        l = bpy.data.lights.new('sun', 'SUN'); l.energy = 4.6; l.color = lin('#FFD9A0')[:3]; l.angle = R(1.); o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o); o.rotation_euler = (V((30, 46, 14)) - V((-20, -30, 50))).to_track_quat('-Z', 'Y').to_euler(); base.append(o); bk = mat('#222222', 1); dv = (V((30, 46, 14)) - V((-20, -30, 50))).normalized()      # sunbeams with the shadow of a window frame on the wall
        for a in range(-7, 8): q = box((1.5, 160, .4), V((4 + a * 13, 46, 14)) - dv * 90, bk, 0, (0, 0, R(-34))); q.visible_camera = q.visible_glossy = q.visible_diffuse = False
        lamps = [spot((-7, -6, 36), (0, -1, 0), 2400 * warm, '#FFC27A', 62, .9, 2.2)]
    lamps += [point((x, y, 27.6), 520, '#FFB766', 1.4) for x, y in ((-14, 30), (15, 30))] + [spot((x, y, 29), (x * .9, y + 12, 0), 1500, '#FFB766', 95, .8, 1.5) for x, y in ((-14, 30), (15, 30))]
    led = [area((-22, 41.6, z - .7), (-22, 46, z - 9), 56, 420, '#FFB45C', .8) for z in ((17, 26) if shelves else ())]; neon = [point((X, 40, Z), 330, '#FF5F8F', 1.6), point((X, 40, Z - 3), 150, '#6FA0FF', 1.2)]; strg = [area((0, 34, 32), (0, 44, 24), 40, 420, '#FFCB8A', 2)]
    GR = dict(base=base, lamps=lamps, led=led, neon=neon, string=strg); P0 = {k: [o.data.energy for o in v] for k, v in GR.items()}; bg = bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]
    def rig(**k):
        for n, v in {**dict(base=1., lamps=1., led=1., neon=1., string=1.), **k}.items():
            v = max(0., v); STATE[n] = round(v, 3)
            for o, p in zip(GR[n], P0[n]): o.data.energy = p * v
            if n == 'base': bg.default_value = W0 * (.25 + .75 * v)
            for m in dict(lamps=['bulb'], neon=['neon', 'neon2'], string=['string']).get(n, ()): GLOW[m][1].default_value = GLOW[m][2] * (.02 + .98 * v)
    rig()
    camera(0, 0, 60, fstop=1.6, keys=[(0, (0, -46, 9), (0, 0, 9), (0, 0, 5))]); return rig
def eye(p, q, foc=None): dolly(1, 1, p, p, q, foc=foc or q)
def path(t, ks):
    """camera through (time, position, aim) with soft starts and stops"""
    if t <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if t < b[0]: u = io((t - a[0]) / (b[0] - a[0])); return [tuple(x + (y - x) * u for x, y in zip(a[i], b[i])) for i in (1, 2)]
    return ks[-1][1:]
def berry(s=1.):
    """a strawberry, tip up"""
    m = mat(BERRY, .22, coat=.7, sss=.05); o = [lathe([(0, 0), (.55, .02), (.82, .3), (.8, .75), (.5, 1.35), (.2, 1.68), (0, 1.74)], (0, 0, 0), m, 32, sub=1)]; sd = mat('#FFD97A', .4); b = ball(.045, (0, 0, -99), sd, (.8, .8, 1.3), 8)
    for j, (r, z) in enumerate(((.81, .35), (.8, .7), (.64, 1.05), (.42, 1.4))):
        for i in range(9 - 2 * (j == 3) - (j == 2)): a = i * 2 * pi / (9 - 2 * (j == 3) - (j == 2)) + j * .35; o.append(inst(b, (r * math.cos(a), r * math.sin(a), z), s=(.8, .8, 1.3)))
    return group(o, scale=s)
def copy(g, loc, rot=(0, 0, 0), s=1.):
    e = empty(loc, rot); e.scale = (s,) * 3
    for c in g.children: q = c.copy(); bpy.context.collection.objects.link(q); q.parent = e
    return e
def drip(r, z, m, seed, amp=1.5):
    """icing that runs down the edge of a tier"""
    rnd = random.Random(seed); n = 220; k = 17; hs = [rnd.uniform(.15, 1.) for _ in range(k)]; vs = []; fs = []
    def L(i): a = i / n * k; j = int(a) % k; u = a - int(a); return .35 + amp * hs[j] * math.sin(pi * u) ** 2.2
    prof = [(r - 1.0, .16, 0), (r - .3, .2, 0), (r + .04, .1, 0), (r + .17, -.12, .0), (r + .17, 0, .55), (r + .2, 0, .86), (r + .13, 0, 1.), (r - .05, .03, 1.)]
    for (q, dz, f) in prof:
        for i in range(n): a = 2 * pi * i / n; l = L(i); vs.append((math.cos(a) * q, math.sin(a) * q, z + dz - f * l))
    for j in range(len(prof) - 1): fs += [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for i in range(n)]
    o = merge(vs, fs, m); return [o, cyl(r - .9, .2, (0, 0, z + .06), m, 0)]
def rosette(m, r=.62):
    return lathe([(0, 0), (r, .03), (r * 1.05, .25 * r), (r * .8, .7 * r), (r * .42, 1.1 * r), (.02, 1.62 * r)], (0, 0, -99), m, 40, lambda a, t: 1 + .13 * math.cos(6 * a + 5 * t) * min(1, (1 - t) * 3 + .2), sub=0)
def sprinkle(n, area_, seed=1, s=1.):
    """area_(rnd) -> location, up angles"""
    rnd = random.Random(seed); ms = [mat(c, .4) for c in (ORANGE, LOGO, '#FFFFFF', MINT, '#FFC93C')]; b = [tube([(-.17 * s, 0, 0), (.17 * s, 0, 0)], .06 * s, m, res=3) for m in ms]; out = []
    for o in b: o.location = (0, 0, -99)
    for _ in range(n): l, e = area_(rnd); q = b[rnd.randrange(5)].copy(); bpy.context.collection.objects.link(q); q.location = l; q.rotation_euler = e; out.append(q)
    return out
TIER = [(6.4, 4.3), (4.6, 3.7), (2.9, 2.9)]; BASE = 2.3
def tier3(i, name=None):
    """one decorated layer, origin on its floor"""
    r, h = TIER[i]; sp = mat([PINK, '#FFF3DE', PINK][i], .62, bump=.1, bscale=2.); ic = mat(['#FFF9EE', LOGO, '#FFF9EE'][i], .28, coat=.5); o = [lathe([(0, 0), (r, 0), (r, .1), (r, h * .5), (r, h - .1), (r - .1, h), (0, h)], (0, 0, 0), sp, 96)] + drip(r, h, ic, i + 4, [1.7, 1.3, 1.2][i])
    ro = rosette(mat(['#FFF9EE', PINK, '#FFF9EE'][i], .45), [.72, .56, .46][i]); n = [34, 31, 24][i]
    for k in range(n): a = 2 * pi * k / n; o.append(inst(ro, ((r + .1) * math.cos(a), (r + .1) * math.sin(a), .02), (0, 0, a)))
    ry = TIER[i + 1][0] if i < 2 else 0
    if i < 2:
        be = berry(.62 if i == 0 else .52); m = [15, 12][i]
        for k in range(m): a = 2 * pi * (k + .5) / m; q = copy(be, ((ry + r) / 2 * math.cos(a), (ry + r) / 2 * math.sin(a), h + .3), (R(8 * math.sin(k)), R(8 * math.cos(k * 2)), k), [.95, .72][i]); o.append(q)
        hide(be, True)
    o += sprinkle([90, 60, 30][i], lambda rnd: (lambda a, z: ((r * math.cos(a), r * math.sin(a), z), (0, rnd.uniform(-1.4, 1.4), a + pi / 2)))(rnd.uniform(0, 2 * pi), rnd.uniform(.9, h - 1.6)), i + 1, 1.05)
    if name:
        q = lathe([(0, .3), (2.15, .28), (2.35, .12), (2.35, 0), (0, 0)], (0, 0, 0), mat(CHOC, .3, coat=.5), 64); q.scale = (1.15, .52, 1); q.rotation_euler = (pi / 2, 0, 0); q.location = (0, -r - .12, h * .5); o.append(q); t = big_(name, 1.25, '#FFF9EE', .06); t.location = (0, -r - .46, h * .5); o.append(t)
    return group(o)
def big_(s, size, c, depth=.1):
    k = bpy.data.curves.new('txt', 'FONT'); k.body = s; k.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts/archivo-800-wide.ttf'), check_existing=True); k.size = size; k.extrude = depth; k.bevel_depth = .03 * size; k.bevel_resolution = 3; k.align_x = 'CENTER'; k.align_y = 'CENTER'; k.materials.append(mat(c, .4, coat=.3)); o = bpy.data.objects.new('txt', k); bpy.context.collection.objects.link(o); o.rotation_euler = (pi / 2, 0, 0); return o
def stand_():
    m = mat('#FFFFFF', .15, coat=.9); o = [lathe([(0, 0), (3.0, 0), (3.1, .2), (1.3, .7), (.9, 1.2), (1.4, 1.8), (4, 2.0), (7.6, 2.05), (7.8, 2.25), (7.7, BASE), (0, BASE)], (0, 0, 0), m, 96, sub=1)]; sc = ball(.36, (0, 0, -99), m, seg=16)
    return group(o + [inst(sc, (7.75 * math.cos(2 * pi * k / 40), 7.75 * math.sin(2 * pi * k / 40), 2.1)) for k in range(40)])
def candle_(h=3., r=.36):
    c = [cyl(r, h, (0, 0, h / 2), mat('#FFFFFF', .4, coat=.4), .05)]; st = mat(LOGO, .4)
    c.append(tube([(1.0 * r * math.cos(a), 1.0 * r * math.sin(a), .1 + (h - .2) * a / (pi * 6)) for a in [k * pi / 5 for k in range(31)]], .085, st)); c.append(tube([(0, 0, h - .05), (.05, 0, h + .4)], .05, mat('#2A2020', .8)))
    fl = group([lathe([(0, 0), (.3, .22), (.38, .55), (.22, 1.1), (.07, 1.6), (0, 1.8)], (0, 0, 0), mat('#FFA726', .3, emit=5.), sub=1), ball(.2, (0, -.24, .42), mat('#FFF3C0', .3, emit=8.), (1, .8, 1.7), 20)], (.05, 0, h + .2)); return group(c + [fl]), fl
class Cake:
    def __init__(c, name='Giulia', loc=(0, 0, 0), s=1.):
        c.st = stand_(); c.t = [tier3(0, name), tier3(1), tier3(2)]; c.cd, c.fl = candle_(); c.g = group([c.st, *c.t, c.cd], loc, (0, 0, 0), s); c.z = [BASE, BASE + TIER[0][1], BASE + TIER[0][1] + TIER[1][1]]; c.top = c.z[2] + TIER[2][1]
        for q, z in zip(c.t, c.z): q.location.z = z
        c.cd.location.z = c.top + .1; c.l = point((0, 0, 0), 1, '#FFB45C', .7); c.s = s; c.loc = V(loc)
    def flame(c, t, k=1., p=260):
        f = 1 + .09 * math.sin(t * 23) + .06 * math.sin(t * 41); hide(c.fl, k < .02); c.fl.scale = (max(.01, k * (2 - f)), max(.01, k * (2 - f)), max(.01, k * f)); c.fl.rotation_euler = (R(4 * math.sin(t * 9)), R(5 * math.sin(t * 13)), 0); c.l.location = c.loc + V((-.4, -1.5, c.top + 4.4)) * c.s; c.l.data.energy = 10 * p * k * f; STATE['fl'] = round(k * f, 3)
def cupcake():
    pr = lathe([(1.5, 0), (2.1, 2.0), (2.0, 2.05), (0, 2.0)], (0, 0, 0), mat(LOGO, .6), 96, lambda a, t: 1 + .035 * math.sin(24 * a)); vs = [(lambda q: (q * (1.95 - .24 * i / 40 * 7.6) * 1, 0))(1) for i in range(1)]
    sw = tube([((1.75 * (1 - k / 52)) * math.cos(k * .55), (1.75 * (1 - k / 52)) * math.sin(k * .55), 2.25 + 2.3 * k / 52) for k in range(50)], [.62 * (1 - .75 * k / 52) for k in range(50)], mat(PINK, .45)); b = berry(.6); b.location = (0, 0, 4.3)
    return group([pr, sw, b, ball(1.6, (0, 0, 2.3), mat(PINK, .45), (1, 1, .8))] + sprinkle(26, lambda r: (lambda a, k: ((1.95 * (1 - k) * math.cos(a) + .3 * math.cos(a), 1.95 * (1 - k) * math.sin(a) + .3 * math.sin(a), 2.55 + 2.1 * k), (r.random(), r.random(), r.random() * 6)))(r.uniform(0, 6.3), r.uniform(0, .75)), 9, .9))
def alarm_clock(r=3.2):
    c, at_ = clock((0, 0, 0), r); bl = mat(ORANGE, .25, coat=.8); ink = mat(INK, .35, coat=.4); o = [c]
    for h in range(60):
        if h % 5: a = R(6 * h); o.append(box((.035 * r, .05, .05 * r), (math.cos(a) * r * .76, -.31, math.sin(a) * r * .76), ink, 0, (0, pi / 2 - a, 0)))
    for x in (-1, 1): b = lathe([(1.12, 0), (1.12, .3), (.85, .85), (.35, 1.14), (0, 1.18)], (0, 0, 0), bl, sub=1); b.location = (x * 1.95, 0, r + .1); b.rotation_euler = (0, R(x * 33), 0); o += [b, tube([(x * 1.35, 0, r * .75), (x * 1.95, 0, r + .25)], .12, ink), tube([(x * r * .6, 0, -r * .72), (x * r * .8, -.1, -r * 1.12)], [.3, .2], ink)]
    hm = group([tube([(0, 0, -1), (0, 0, .5)], .1, ink), ball(.3, (0, 0, .6), ink)], (0, 0, r + .9)); o += [hm, tube([(-.9, 0, r + 1.9), (0, 0, r + 2.7), (.9, 0, r + 1.9)], .16, ink)]; g = group(o); return g, at_, hm
def rubble():
    """what lies around when somebody bakes"""
    f = mat('#FFF8EC', .95, bump=.4, bscale=3.); rnd = random.Random(8)
    for x, y, r in ((-7, -7, 2.6), (8, -5, 2.0), (3, -10, 1.5), (-2, -4, 1.2)): lathe([(0, .07), (r * .7, .05), (r, .0)], (x, y, .005), f, 60, lambda a, t: 1 + .22 * math.sin(3 * a + x) + .12 * math.sin(7 * a))
    sprinkle(70, lambda q: ((q.uniform(-13, 13), q.uniform(-15, 6), .07), (0, 0, q.uniform(0, 3))), 5, 1.3)
def flour(loc, turn=0):
    n = label('flour', ['FLOUR'], 150, '#FFFFFF', LOGO, 700, 500, border=LOGO); b = box((5.4, 3.4, 7.6), (0, 0, 3.8), mat('#F7EEDC', .85, bump=.35, bscale=1.2), .4); return group([b, box((5.2, 1.1, 1.5), (0, 0, 8.2), mat('#F7EEDC', .85, bump=.35, bscale=1.2), .25, (R(12), 0, 0)), quad(4.2, 3.0, (0, -1.72, 4.0), pic(n, paper=True, rough=.8))], loc, (0, 0, R(turn)))
def jar(loc, s=1.):
    g = bpy.data.materials.new('glass'); g.use_nodes = True; b = g.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = (.9, .97, 1, 1); b['Roughness'].default_value = .05; b['Alpha'].default_value = .22; b['Coat Weight'].default_value = 1
    o = [lathe([(0, .05), (2.0, .05), (2.2, .4), (2.2, 4.4), (1.8, 5.0), (1.8, 5.4)], (0, 0, 0), g, sub=1), cyl(1.95, .9, (0, 0, 5.7), mat(ORANGE, .4, coat=.4), .15)] + sprinkle(230, lambda r: (lambda a, q: ((q * math.cos(a), q * math.sin(a), r.uniform(.3, 3.6)), (r.random() * 3, r.random() * 3, r.random() * 3)))(r.uniform(0, 6.3), 1.95 * math.sqrt(r.uniform(.45, 1))), 3, 2.0); return group(o, loc, (0, 0, 0), s)
class Confetti:
    def __init__(c, t0, n=120, box_=((-13, 13), (-8, 12), (16, 34)), seed=4):
        r = random.Random(seed); c.t0 = t0; ms = [mat(k, .5, emit=.15) for k in (ORANGE, LOGO, '#FFFFFF', PINK, MINT, '#FFC93C')]; b = [box((.62, .04, .36), (0, 0, -99), m, 0) for m in ms]; c.p = []
        for _ in range(n): x = r.uniform(*box_[0]); c.p.append((inst(r.choice(b), (0, 0, -99)), x, r.uniform(*box_[1]) if abs(x) > .75 * box_[0][1] else r.uniform(27, 36), r.uniform(*box_[2]), r.uniform(5, 9), r.uniform(0, 6), r.uniform(4, 9)))
    def at(c, t):
        s = t - c.t0
        for o, x, y, z, v, a, w in c.p:
            if s < 0: o.location = (0, 0, -99); continue
            u = eo(s / .55, 2); h = z * u - v * max(0, s - .4) ** 1.15 * .8; k = .3 + .7 * u; fl = h > .06; o.location = (x * k + .8 * math.sin(s * 2.6 + a), y, max(.05, h)); o.rotation_euler = (s * w + a, s * w * .7, a) if fl else (0, 0, a)
