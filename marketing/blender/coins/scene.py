# What one more coffee is worth: the tiny crew counts coins on the café counter. Eleven shots, 30 pictures a second with motion blur, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 60] [--samples 14] [--from N --to N]
# The sum on screen: 1 more coffee a month x 100 regulars x 4 euros = 400 a month, 4,800 a year (sales, an example, not a promise).
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from counter import *
ui.SHOPS['cafe'].update(sky=('#5B4BE0', '#FF9EB5')); ui.stand('cafe')
BIG = 3.05; FL = -10.; CR, CH = 1.5, .26; pop_ = lambda t, t0: max(.001, spring((t - t0) * 1.6)) if t > t0 else .001
def giulia(s=BIG): return Actor('#FF8FA8', 2, '#15100E', 'bun', '#2B3350', short=False, trim='#FFFFFF', scale=s, seed=1)
PAL = [('#FFC93C', 0, '#8A4B2A', 'crop'), ('#1F9E77', 3, '#B5562B', 'long'), ('#FF7A4D', 1, '#1C1512', 'crop'), ('#F3E9DA', 2, '#15100E', 'crop'), ('#E8506A', 1, '#1C1512', 'bun'), ('#C2497A', 0, '#3A2416', 'long'), ('#FFD9A8', 2, '#1C1512', 'bald')]
def pal(i, s=BIG): c, t, h, k = PAL[i]; return Actor(c, t, h, k, '#3B2A4E', short=i % 2 == 0, trim='#FFFFFF', scale=s * .97, seed=i * 2 + 5)
def fuse(objs):
    """several objects become one mesh, so hundreds of copies stay light"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); out = []
    for o in objs: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); q = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(q); out.append(q)
    for o in objs: bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in out]; bpy.context.view_layer.objects.active = out[0]; bpy.ops.object.join(); return out[0]
def euro(r=CR, h=CH):
    """a gold and silver coin lying flat, origin on the floor; turned 90 degrees around x its face looks at the camera"""
    g, s = mat('#FFC72E', .3, .45, coat=.3), mat('#F1F3F8', .28, .45, coat=.3); o = []
    rim = lathe([(0, 0), (r * .95, 0), (r, .05), (r, h - .05), (r * .95, h), (r * .9, h), (r * .87, h - .035), (r * .66, h - .035), (r * .64, h - .01)], (0, 0, 0), g, 144, lambda a, t: 1 + .012 * (math.cos(48 * a) > 0) * (.2 < t < .4)); core = cyl(r * .645, .02, (0, 0, h - .015), s, 0, v=72); o += [rim, core, cyl(r * .645, .02, (0, 0, .004), s, 0, v=72)]
    for z, f in ((h - .005, 0), (.0, pi)): t = big_('€', r * 1.15, '#F2B21E', .035); t.data.materials.clear(); t.data.materials.append(mat('#D9930A', .35, .3)); t.location = (0, 0, z); t.rotation_euler = (f, 0, 0); o.append(t)
    c = fuse(o); c.location = (0, 0, -99); return c
def fall(t, t0, z0, z1, T=.34, b=.8):
    """drops from z0, lands on z1 at t0, one small bounce"""
    u = (t - t0 + T) / T
    if u < 0: return None
    if u < 1: return z1 + (z0 - z1) * (1 - u * u)
    e = (t - t0) / .2; return z1 + (b * 4 * e * (1 - e) if e < 1 else 0)
def put(o, p, r=(0, 0, 0)): o.location = p or (0, 0, -99); o.rotation_euler = r
def sign(text, w, h, size, bg='#FFFFFF', fg=LOGO, stick=0., back_=None):
    n = label('s-' + ''.join(c if c.isalnum() else str(ord(c)) for c in text) + bg[1:], [text], size, bg, fg, int(w * 180), int(h * 180), border=fg); o = [box((w + .16, .2, h + .16), (0, 0, 0), mat(back_ or fg, .45, coat=.3), .08), quad(w, h, (0, -.115, 0), pic(n, paper=True))]
    if stick: o.append(tube([(0, .02, -h / 2 + .1), (0, .02, -h / 2 - stick)], .13, wood('#B9793F', '#D7A067', axis='Z')))
    return group(o)
def heap(n, R_=6.2, H_=3.6, seed=5, c0=(0, 0), hole=0.):
    """resting places of coins thrown on a pile: (x, y, z, rotation), lowest first"""
    q = random.Random(seed); out = []
    for i in range(n):
        while True:
            a, d = q.uniform(0, 2 * pi), R_ * math.sqrt(q.random())
            if d > hole: break
        top = H_ * (1 - d / R_) ** 1.1; z = top * math.sqrt((i + 1) / n) + .05; k = min(1, z / .7); out.append((c0[0] + d * math.cos(a), c0[1] + .8 * d * math.sin(a), z, (R(q.uniform(-34, 34) * k), R(q.uniform(-34, 34) * k), q.uniform(0, 6))))
    return sorted(out, key=lambda p: p[2])
def tower(c, n, x, y, z=0, seed=1, j=.07):
    q = random.Random(seed); return [inst(c, (x + q.uniform(-j, j), y + q.uniform(-j, j), z + CH * k), (0, 0, q.uniform(0, 6))) for k in range(n)]
_leds = {}
def led(s, on=1.):
    """the green figures of the till"""
    if (s, on) not in _leds:
        im = Image.new('RGB', (900, 330), '#07120E'); d = ImageDraw.Draw(im); d.rounded_rectangle((14, 14, 885, 315), 34, outline='#17342A', width=8); d.text((450, 168), s, font=ui.F('k', 235), fill=tuple(int(v * on) for v in (120, 255, 190)), anchor='mm'); _leds[(s, on)] = im
    return _leds[(s, on)]
class Till:
    """a cash register as big as a house; drawer(u) 0 = shut, 1 = open; screen(t) gives the text"""
    def __init__(c, loc, screen, s=1.):
        bl, cr, dk, st = mat('#2F3BE6', .32, coat=.7), mat(CREAM, .35, coat=.5), mat('#15183F', .6), mat(STEEL, .2, 1.); o = [box((10.4, 7, .7), (0, 0, .35), dk, .15), box((10.4, 7, .6), (0, 0, 3.7), bl, .2), box((.5, 7, 3.4), (-4.95, 0, 2), bl, .15), box((.5, 7, 3.4), (4.95, 0, 2), bl, .15), box((10.2, .5, 3.4), (0, 3.2, 2), bl, .1), box((9.6, 5.8, 1.2), (0, .5, 5.0), cr, .3, (R(24), 0, 0)), box((9.6, 4.6, 2.0), (0, 1.0, 4.4), cr, .3), box((1.6, 1.0, 5.0), (0, 2.9, 7.2), bl, .2), box((8.2, 1.3, 3.4), (0, 2.7, 10.0), bl, .45), rquad(7.4, 2.71, .2, (0, 2.03, 10.0), pic(screen, 1.7))]
        c.keys = []
        for i in range(5):
            for j in range(3): k = cyl(.62, .5, (-3.4 + 1.7 * i, -1.35 + 1.55 * j, 5.13 + .69 * j), mat(ORANGE if i == 4 else '#FFFFFF', .35, coat=.5), .12, (R(24), 0, 0)); c.keys.append(k); o.append(k)
        dr = [box((9.3, .5, 2.5), (0, -3.5, 2.0), bl, .2), box((9.0, 6.2, .2), (0, -.3, .95), dk, .05), box((.25, 6.2, 1.5), (-4.4, -.3, 1.6), dk, .05), box((.25, 6.2, 1.5), (4.4, -.3, 1.6), dk, .05), box((2.2, .3, .35), (0, -3.85, 2.3), st, .12)] + [box((.2, 6.0, 1.2), (x, -.3, 1.5), dk, .05) for x in (-1.5, 1.5)]
        c.d = group(dr); c.g = group(o + [c.d], loc, (0, 0, 0), s)
    def open(c, u): c.d.location.y = -5.2 * u
def clone(p):
    """a standing copy of a posed person that shares every mesh"""
    def cp(o, par):
        q = o.copy(); bpy.context.collection.objects.link(q); q.parent = par
        for k in o.children: cp(k, q)
        return q
    return cp(p.g, None)
@shot
def coffee():
    """one more coffee: four of them push it in. how much is it worth?"""
    rg = cafe(); n = dur('coffee'); tc, tq = rel('coffee', 'coffee.'), rel('coffee', 'worth?') - .06; C = group(cup(ORANGE, '#5A3219'), (0, 0, 0), (0, 0, 0), 6.6); G = giulia(); jar((9.5, 7, 0), .8); pstand((-10.5, 5, 0), 14, 3.2)
    P = [crew(0, .44), crew(2, .44), crew(3, .44)]; T = crew(1, .44); s = sign('€ ?', 4.2, 2.7, 330, '#FFC93C', INK, 1.6); s.parent = T.torso; s.location = (0, -.7, 9.4); s.scale = (1 / .44,) * 3; te = 1.05
    def cx(t): return -9.5 + 10.1 * eo((t + .1) / (te + .1), 2.2)
    for i, w in enumerate(P):
        def fn(t, i=i):
            a = dict(x=cx(t) - 5.6 - .9 * i, y=[-1.2, .6, -2.8][i], face=80, **{k: v for k, v in run(cx(t) * 1.5 + i, .8).items() if k in ('ll', 'lr', 'lift')}, lean=24, al=(-92, 8, 8), ar=(-92, 8, 8), nod=-14, mouth=.3); b = dict(x=[-3.4, -1.2, -5.0][i], y=[-6.6, -7.4, -5.0][i], face=[14, 4, 22][i], tilt=12 * (-1) ** i, al=(-20, 44, 96), ar=(-20, 44, 96), nod=-8, brow=1, mouth=.3); return mix(a, b, io((t - te - .05 - .1 * i) / .5))
        w.play(fn)
    T.play(lambda t: dict(x=5.0, y=-4.0, z=-9 + 9 * rise(t, tq, .3), face=-10, al=(-60, 10, 118), ar=(-60, 10, 118), brow=.8, mouth=.5, side=3 * math.sin(t * 6), nod=-4))
    G.play(lambda t: dict(x=4.6, y=21, z=FL + .5 * abs(math.sin(t * 5)) * (t < 1.6), face=-10, nod=8, turn=10 - 14 * io((t - tq) / .2), tilt=10 * io((t - tq) / .25), al=(-52, 14, 100), ar=(-52, 14, 100), mouth=.7 * (t < tq), brow=.7))
    def f(t):
        x = cx(t); v = (cx(t + .02) - cx(t - .02)) / .04; C.location = (x, 0, 0); C.rotation_euler = (0, R(-min(5, v * .35) + 4 * math.exp(-7 * max(0, t - te)) * math.sin(22 * (t - te)) * (t > te)), 0); p, q = path(t, [(0, (-7, -46, 8), (-5.2, 0, 7.6)), (te + .1, (0, -56, 9.6), (-.2, 0, 9.4)), (tq - .1, (.2, -55, 9.6), (0, 0, 9.4)), (tq + .3, (.8, -51, 9.4), (.4, 0, 9.3)), (n, (1, -50, 9.4), (.5, 0, 9.3))]); eye(p, q, (q[0], -1, 5))
    def lights(t): q = io((t - tq) / .3); rg(base=1 - .3 * q, lamps=.8 + .55 * q, neon=.9 + .1 * math.sin(t * 9))
    UPD.append(lights); UPD.append(f)

@shot
def till():
    """let's count: a jump on the big key, and the drawer flies open"""
    rg = cafe(True, .9, shelves=False); n = dur('till'); tk = rel('till', 'count.') - .02; M = Till((0, 3, 0), lambda t: led('0.00', 1. if t > tk else .45)); gl = point((0, -1.6, 2.6), 1, '#FFD27A', 1.); J = crew(1, .42); A = crew(3, .44); B = crew(0, .44); rubble_ = jar((-10, 9, 0), .9)
    k = M.keys[4]; kz = k.location.copy(); X = 3.4
    J.play(lambda t: {**dict(x=X, y=1.75, face=-10, nod=6), **{'z': 5.55 + hops(t, [tk - .5], 3.4, .48)['z'] - .3 * io((t - tk) / .06), 'sq': hops(t, [tk - .5], 3.4, .48)['sq']}, 'al': (-10, 20 + 120 * (tk - .5 < t < tk), 20), 'ar': (-10, 20 + 120 * (tk - .5 < t < tk), 20), 'mouth': .8, 'brow': .8})
    A.play(lambda t: dict(x=-2.8, y=2.4 - 5.2 * eo((t - tk) / .22), z=-1.2 + 2.4 * rise(t, tk + .04, .25), face=6, al=(-8, 30 + 116 * io((t - tk) / .16), 20), ar=(-8, 30 + 116 * io((t - tk) / .16), 20), nod=-10, mouth=.9, brow=1))
    B.play(lambda t: {**dict(x=6.3, y=-6, face=-30, brow=1, al=(-30, 40, 70), ar=(-30, 40, 70), mouth=.6 * (t > tk)), **hops(t, [tk + .06], 1.6)})
    def f(t):
        u = max(0, t - tk); o = 0 if t < tk else 1 - math.exp(-16 * u) * math.cos(20 * u); M.open(o); k.location = kz - V((0, 0, .3 * io((t - tk) / .05) * (1 - .6 * io((t - tk - .15) / .2)))); hide(A.g, t < tk)
        for q in (A.open,): hide(q, t < tk)
        A.smile.hide_render = True; p, q = path(t, [(0, (4, -36, 11), (2.2, 0, 8)), (tk - .05, (1.6, -45, 10.6), (.7, 0, 8)), (tk + .25, (0, -54, 11), (0, 0, 8.6)), (n, (-.3, -53, 11), (0, 0, 8.6))]); eye(p, q, (q[0], -2, 5))
    def lights(t): on = flick(t, tk); rg(base=.75, lamps=.55 + .5 * on, led=.7, neon=.9, string=.4 + .8 * on); gl.data.energy = 3200 * on
    UPD.append(lights); UPD.append(f)

@shot
def one():
    """one regular, one more time: she drops four coins on the counter"""
    rg = cafe(); n = dur('one'); c = euro(); L = [rel('one', 'Four') + .04 + .16 * i for i in range(4)]; K = [inst(c, (0, 0, -99)) for _ in range(4)]; G = giulia(); tb, tm = rel('one', 'back,') - .05, rel('one', 'time') - .08; A, B = crew(0, .44), crew(3, .44); jar((-11, 6, 0), .85); pstand((10.6, 4, 0), -14, 3.2); rnd = random.Random(3)
    s = sign('+1', 3.6, 2.5, 330, '#FFFFFF', LOGO, 1.6); s.parent = B.torso; s.location = (0, -.7, 9.4); s.scale = (1 / .44,) * 3
    def fg(t):
        w = io((t + .3) / 1.25); g = io((t - L[0] + .55) / .35); a = dict(x=20 - 17.6 * w, y=20, z=FL + .9 * abs(math.sin(t * 7)) * (1 - io((t - .85) / .2)), face=-24 * (1 - w) - 6, nod=4, brow=.6, mouth=.7 * (tb - .1 < t < tb + .8), al=(-8, 9 + 30 * w, 20), ar=(-8, 14 + 126 * io((t - tb + .15) / .2) + 16 * math.sin(t * 13) * (t > tb), 24), side=3 * math.sin(t * 5))
        return mix(a, dict(x=1.6, y=17.5, z=FL, face=-2, lean=16, nod=12, al=(-74, 4, 40), ar=(-20, 12, 60), mouth=.35, brow=.4, turn=6), g)
    G.play(fg); LA = L + [L[3] + .5]
    A.play(lambda t: {**mix(dict(x=-4.6, y=-3.4, face=26 + 130 * 0, nod=-14, turn=14, al=(-8, 12 + 126 * (t < L[0] - .6) , 24 + 14 * math.sin(t * 12)), mouth=.5, brow=.6), dict(x=-4.9, y=-3.6, face=34, nod=-4, al=(-60, 30, 60), ar=(-60, 30, 60), mouth=.7, brow=1), io((t - L[0] + .3) / .25)), **hops(t, [q + .02 for q in L], .7, .15)})
    B.play(lambda t: {**dict(x=5.0, y=-3.8, face=-12, al=(-60, 10, 118), ar=(-60, 10, 118), brow=.8, mouth=.5, side=3 * math.sin(t * 6), nod=-4), 'z': -9 + 9 * rise(t, tm, .3)})
    def f(t):
        for i, o in enumerate(K): z = fall(t, L[i], 8.6, CH * i, .28, .5); put(o, None if z is None else (.0 + [0, .1, -.08, .05][i], -4, z), (R(20 * max(0, 1 - (t - L[i] + .28) / .28)), 0, i * 1.3))
        p, q = path(t, [(0, (5, -52, 11), (3, 0, 10.6)), (1.0, (0, -57, 10.4), (.4, 0, 9.8)), (L[0] - .3, (0, -55, 10), (.2, 0, 9.6)), (L[1], (-.2, -49, 9.4), (0, 0, 9.5)), (n, (-.4, -48, 9.2), (0, 0, 9.5))]); eye(p, q, (0, -1, 6))
    def lights(t): rg(base=.95, lamps=.7 + .5 * io((t - L[0]) / .2), neon=.9 + .1 * math.sin(t * 9), string=.8 + .4 * io((t - tm) / .2))
    UPD.append(lights); UPD.append(f)

@shot
def little():
    """not much: four coins under a lamp"""
    rg = cafe(True, .3); n = dur('little'); c = euro(); tower(c, 4, 0, -4, seed=2); lp = spot((0, -8, 26), (0, -4, 0), 1, '#FFD9A0', 30, .6, .8); A, B = crew(4, .44), crew(1, .44); tn = rel('little', 'much.'); fly = None
    A.play(lambda t: dict(x=-3.6, y=-3.8, face=18 + 26 * (1 - io((t - .1) / .2)), al=(-22, 20 + 40 * io((t - .12) / .18), 40 + 56 * io((t - .12) / .18)), ar=(-22, 20 + 40 * io((t - .12) / .18), 40 + 56 * io((t - .12) / .18)), tilt=14 * io((t - .12) / .2), nod=2, brow=.9, lift=.12 * io((t - .12) / .2)))
    B.play(lambda t: dict(x=3.7, y=-3.6, face=-34, nod=22, turn=-6 + 34 * io((t - tn) / .2), lean=10, al=(-12, 6, 10), ar=(-88, 0, 26 + 10 * math.sin(t * 16)), brow=-.3))
    def f(t): u = t / n; eye((1.2 - .8 * u, -40 + 5 * u, 6.8), (0, 0, 6.2), (0, -4, 2))
    def lights(t): on = flick(t, .06); rg(base=1.15, lamps=.55, led=.6, neon=.9, string=.5); lp.data.energy = 90000 * on
    UPD.append(lights); UPD.append(f)

@shot
def many():
    """now make it a hundred: the counter fills up"""
    rg = cafe(True, 1.35, shelves=False); n = dur('many'); T0 = [rel('many', w) - .06 for w in ('make', 'hundred', 'regulars.')]; W = [crew(i, .44) for i in (1, 3, 0, 2)]; fr = area((0, -30, 26), (0, 20, 8), 20, 1, '#FFD9B0'); G = giulia(); PS = [pal(i) for i in range(7)]
    lead = [(PS[0], -8.0, 23, T0[0]), (PS[1], 8.4, 23, T0[0] + .1), (PS[2], -4.2, 27, T0[0] + .2), (PS[4], 5.0, 27, T0[0] + .3)]; G.play(lambda t: {**cheer(t, .75, 1), 'x': 0, 'y': 18, 'z': FL + hops(t, [T0[1], T0[2] + .1], 1.6)['z']})
    for i, (p, x, y, h) in enumerate(lead): p.play(lambda t, i=i, x=x, y=y, h=h: {**cheer(t, .9, i * 1.3), 'x': x, 'y': y, 'z': FL - 24 * (1 - rise(t, h, .3)) + (1.6 if y > 25 else 0) + hops(t, [T0[2] + .05 * i], 2)['z'], 'face': -1.4 * x})
    cl = []
    for i, p in enumerate((PS[3], PS[5], PS[6])):
        p.pose({**cheer(.4 + i, 1, i)}); cl.append(p)
    r = random.Random(4); crowd = []
    for row, (y, z, m) in enumerate(((31, 4.6, 6), (35, 8.0, 7), (39, 11.4, 8))):
        for k in range(m): x = (k - (m - 1) / 2) * 5.0 + r.uniform(-.5, .5); crowd.append((clone(cl[(k + row) % 3]), x, y, z, T0[1] + .1 * row + .025 * k + (.1 if row else 0), r.uniform(0, 6)))
    for p in cl: p.g.location = (0, 0, -300)
    for i, w in enumerate(W): w.play(lambda t, i=i: {**cheer(t, .5 + .5 * io((t - T0[1]) / .1), i * 1.7), 'x': [-7.6, -4.9, 4.9, 7.6][i], 'y': -4 + .6 * (i in (0, 3)), 'face': [20, 12, -12, -20][i], **hops(t, [.1 + .1 * i, T0[1] + .06 * i, T0[2] + .05 * i], 1.4)})
    def f(t):
        for g, x, y, z, h, a in crowd: g.location = (x, y, FL + z - 30 * (1 - rise(t, h, .34)) + .7 * abs(math.sin(t * 6 + a))); g.rotation_euler = (0, R(4 * math.sin(t * 6 + a)), R(-1.4 * x))
        p, q = path(t, [(0, (-3, -44, 9), (0, 0, 9)), (T0[1], (-1, -56, 11), (0, 0, 10)), (T0[2], (0, -66, 13), (0, 0, 13)), (n, (.6, -69, 13.4), (0, 0, 13.6))]); eye(p, q, (0, 14, 9))
    def lights(t): a, b = flick(t, T0[1]), flick(t, T0[2]); rg(base=.6 + .35 * b, lamps=.5 + .4 * a + .4 * b, led=1, neon=1, string=.5 + .8 * a); fr.data.energy = 14000 * (.4 + .6 * a + .5 * b)
    UPD.append(lights); UPD.append(f)

@shot
def rain():
    """four hundred euros: it rains coins, and the till counts them"""
    rg = cafe(True, 1.3, shelves=False); n = dur('rain'); tm = rel('rain', 'month!') - .04; N = 230; c = euro(); hp = heap(N, 7.6, 4.6, 5, (.6, -2.2)); r = random.Random(8); T = [.12 + 2.05 * (i / N) ** .85 + r.uniform(-.05, .05) for i in range(N)]; K = [(inst(c, (0, 0, -99)), p, h, r.uniform(-4, 4)) for p, h in zip(hp, T)]
    M = Till((0, 9.5, 0), lambda t: led('€%d' % (400 if t > 1.35 else int(400 * io(t / 1.35) / 7) * 7)), 1.0); M.open(.0); sp = spot((-10, -24, 30), (0, 0, 2), 1, '#FFC65C', 50, .7, 1.2)
    um = group([lathe([(0, 2.3), (1.2, 2.15), (2.5, 1.5), (3.4, .45), (3.45, .3)], (0, 0, 0), mat(ORANGE, .5, coat=.2), 64, lambda a, t: 1 - .05 * abs(math.sin(4 * a)) * t, sub=1), tube([(0, 0, 2.5), (0, 0, -3.6)], .11, mat(STEEL, .3, .9)), ball(.2, (0, 0, 2.5), mat('#FFFFFF', .3))]); A, B, Cc = crew(0, .44), crew(3, .44), crew(1, .46)
    A.play(lambda t: {**dict(x=-5.4, y=-8.2, face=16, al=(-30, 30, 50), ar=(-66, 0, 100), nod=-14, brow=1, mouth=.8, side=2 * math.sin(t * 9)), **hops(t, [tm], 1.2)})
    B.play(lambda t: {**dict(x=-3.6, y=-8.4, face=-14, al=(-40, 26, 90), ar=(-40, 26, 90), nod=-12, brow=1, mouth=.6, tilt=8 * math.sin(t * 8)), **hops(t, [tm + .06], 1.2)})
    Cc.play(lambda t: {**cheer(t, 1, 2), 'x': 2.6, 'y': -5.6, 'z': -5.2 + 5.8 * rise(t, tm, .28), 'face': -8}); hat = inst(c, (0, 0, -99))
    def f(t):
        for i, (o, p, h, w) in enumerate(K):
            z = fall(t, h, 27 + (i % 7), p[2], .5, .7)
            if z is None: put(o, None); continue
            u = max(0, 1 - (t - h + .5) / .5); put(o, (p[0] * (1 - .25 * u), p[1], z), (p[3][0] + w * u * 2.2, p[3][1] + w * u * 1.4, p[3][2]))
        um.location = (-4.5, -8.4, 5.4 + hops(t, [tm], 1.2)['z']); k = sum(math.exp(-30 * (t - h)) for h in T if t > h and int(h * 97) % 6 == 0); um.rotation_euler = (R(4 + 2 * math.sin(t * 14)), R(3 * math.sin(t * 11)), t * .4); hz = -5.2 + 5.8 * rise(t, tm, .28); put(hat, (2.6, -5.6, hz + 4.55), (R(10), R(8 * math.sin(t * 9)), 0)); hide(hat, t < tm); hide(Cc.g, t < tm)
        Cc.smile.hide_render = True
        p, q = path(t, [(0, (-3, -48, 8), (-.6, 0, 9)), (1.3, (0, -58, 10.6), (0, 0, 9.6)), (tm, (.4, -57, 10.6), (0, 0, 9.6)), (n, (.8, -54, 10), (.2, 0, 9.2))]); eye(p, q, (0, -3, 5))
    def lights(t): g = 1 + .25 * math.sin(t * 17) * (t < 2.3); on = flick(t, tm); rg(base=.75, lamps=.8 + .3 * on, led=1, neon=1, string=.8 + .5 * on); sp.data.energy = 34000 * io(t / .3) * g
    UPD.append(lights); UPD.append(f)

@shot
def year():
    """and in a year: twelve months, twelve steps of the same height, up a spiral of coins"""
    rg = cafe(True, 1.1, shelves=False); n = dur('year'); c = euro(); a0, a1 = -62, 236; RR = 6.0; ST = 3; dt = .135; t0 = .1; TK = [t0 + dt * k for k in range(12)]; te = TK[-1]; hl = spot((-4, -26, 36), (0, 0, 5), 1, '#FFD08A', 44, .7, 1.4); bk = area((0, 30, 20), (0, 0, 6), 14, 700, '#7F8CFF'); cols = []; P = []
    for k in range(12):
        a = R(a0 + (a1 - a0) * k / 11); x, y = RR * math.cos(a), RR * math.sin(a) + .5; e = empty((x, y, 0))
        for q in tower(c, ST * (k + 1), 0, 0, seed=k): q.parent = e
        cols.append(e); P.append((x, y, CH * ST * (k + 1)))
    W = crew(1, .4); fl = sign('€4,800', 5.4, 2.1, 188, '#FFC93C', INK); fp = tube([(0, 0, 0), (0, 0, 5.2)], .13, wood('#B9793F', '#D7A067', axis='Z')); F_ = group([fl, fp]); fl.location = (2.9, 0, 4.0); tf = te + .12
    B1, B2 = crew(3, .44), crew(4, .44); heapc = [inst(c, p[:3], p[3]) for p in heap(46, 3.4, 1.3, 9, (0, .5))]
    def wk(t):
        k = (t - TK[0] - .1) / dt; i = max(0, min(11, int(math.floor(k)))); j = min(11, i + 1); u = max(0., min(1., k - i)); A, B = P[i], P[j]
        if k < 0: s = max(0, 1 + (t - TK[0] - .1) / .2); A = (P[0][0] + 4, P[0][1] - 3.5, 0); B = P[0]; u = min(1, s) if s > 0 else 0
        v = io(u); z = A[2] + (B[2] - A[2]) * v + (.9 * 4 * u * (1 - u) if k < 11 else 0); h = math.degrees(math.atan2(B[0] - A[0], -(B[1] - A[1]))) if k < 11 else -8; return (A[0] + (B[0] - A[0]) * v, A[1] + (B[1] - A[1]) * v, z), h, k
    # the heading turns with the spiral without jumping from 180 to -180
    def hd(t):
        k = max(0, min(11, (t - TK[0] - .1) / dt)); a = a0 + (a1 - a0) * k / 11; return a + 180
    def fw(t):
        p, h, k = wk(t); q = io((t - te - .1) / .2); return mix({**run(t * 30, .8), 'x': p[0], 'y': p[1], 'z': p[2], 'face': hd(t), 'mouth': .5}, {**cheer(t, 1), 'x': p[0], 'y': p[1], 'z': p[2] + hops(t, [tf + .3, tf + .95], .9)['z'], 'face': 360, 'ar': (-8, 30, 30)}, q)
    W.play(fw)
    for i, (w, x) in enumerate(((B1, -.6), (B2, 1.0))): w.play(lambda t, i=i, x=x: {**mix(dict(nod=-14, turn=[40, -40][i] * math.cos(min(3.1, t * 1.9)) * (t < 9), al=(-10, 20, 30), ar=(-10, 20, 30), brow=.8, mouth=.4), cheer(t, 1, i), io((t - tf) / .2)), 'x': x, 'y': -9.4 + .5 * i, 'face': [14, 4][i], **hops(t, [tf + .05 * i, tf + .6 + .05 * i, tf + 1.2], 1.2)})
    def f(t):
        for k, e in enumerate(cols): u = rise(t, TK[k], .24); e.location.z = -(CH * ST * (k + 1) + .4) * (1 - u) if t > TK[k] else -60
        s = pop_(t, tf); F_.scale = (s,) * 3; F_.location = (P[11][0] + .9, P[11][1] - .5, P[11][2]); F_.rotation_euler = (0, R(3 * math.sin(t * 4)), 0); q = wk(t)[0]
        p, z = path(t, [(0, (5, -44, 8), (2.4, 0, 6.6)), (1.1, (3, -58, 12), (0, 0, 8.4)), (te, (-1, -62, 13), (0, 0, 9.4)), (tf + .3, (-.6, -61, 13), (0, 0, 9.6)), (n, (-.2, -58, 12.4), (-.1, 0, 9.4))]); eye(p, z, (0, -1, 6))
    def lights(t): on = flick(t, tf); rg(base=.8, lamps=.5 + .4 * on, neon=.95, string=.5 + .8 * on); hl.data.energy = 26000 + 30000 * on
    UPD.append(lights); UPD.append(f)

@shot
def why():
    """but why would they come back? the crew has no idea"""
    rg = cafe(True, .35); n = dur('why'); m = glow('q', '#FF6F9C', 9.); q = big_('?', 9., '#FFFFFF', .5); q.data.materials.clear(); q.data.materials.append(m); q.location = (0, 6, 8.0); pl = point((0, 2.6, 6), 1, '#FF5F8F', 2.); wl = point((0, 9, 7), 1, '#FF5F8F', 3.); tw = rel('why', 'why') - .05; c = euro(); W = [(crew(0, .46), -4.4), (crew(1, .46), 0), (crew(2, .46), 4.4)]
    for i, (w, x) in enumerate(W):
        tower(c, 3, x, -4.2, seed=i + 3)
        w.play(lambda t, i=i, x=x: (lambda k: dict(x=x, y=-4.2, z=CH * 3, face=-2 * x, tilt=[15, -14, 15][i] * k, turn=[14, 0, -14][i] * (1 - k) + 5 * math.sin(t * 3 + i), nod=-4, al=(-20, 10 + 34 * k, 20 + 76 * k) if i != 1 else (-14, 8, 16), ar=(-20, 10 + 34 * k, 20 + 76 * k) if i != 1 else (-52 * k, 0, 20 + 118 * k), brow=.9 * k, lift=.1 * k))(io((t - tw - .12 * i) / .22)))
    def f(t): u = t / n; q.rotation_euler = (pi / 2, 0, R(10 * math.sin(t * 2.6))); eye((-1.6 + 1.6 * u, -45 + 4 * u, 7.6), (0, 0, 7.4), (0, -4, 4))
    def lights(t): on = flick(t, tw); rg(base=.95, lamps=.7, led=.6, neon=.7, string=.5); GLOW['q'][1].default_value = 9 * on + .05; STATE['q'] = round(on, 3); pl.data.energy = 9000 * on; wl.data.energy = 9000 * on
    UPD.append(lights); UPD.append(f)

@shot
def near():
    """the closer the free coffee, the faster she comes back: laps around the card, each one quicker"""
    rg = cafe(True, .6); n = dur('near'); tr = rel('near', 'return.') - .02; H = [.62, 1.72, 2.52, tr]; ph = group(phone(S.stamps('cafe', 4, H, reward=tr + .12), 1.0), (0, 4, 6.3), (R(-7), 0, 0), 7.4); wd = wood('#8A5530', '#B97C4A'); box((6.6, 3.4, .9), (0, 3.6, .45), wd, .25); box((5.8, .7, 1.4), (0, 2.1, .9), wd, .25); sl = area((0, 1.4, 7), (0, -20, 3), 5, 1, '#7FA0FF', 9); wm = spot((0, -26, 30), (0, 0, 3), 1, '#FFC98A', 44, .8, 1.4); G = giulia(.46); A, B = crew(3, .42), crew(0, .42); cf = group(cup(ORANGE, '#5A3219'), (2.9, -6.4, 0), (0, 0, 0), 1.9); K2 = Confetti(tr + .05, 110, ((-11, 11), (-8, 3), (12, 26)), 6)
    kx = [(-.3, -.72), (H[0], 0), (H[1], 1), (H[2], 2), (H[3], 3)]; sl_ = [.7, .82, 1.05, 1.5, 0]        # laps done and speed (laps a second) at each stamp: smooth in between
    def lap(t):
        if t >= H[3]: return 3.
        for (a, p), (b, q), v, w in zip(kx, kx[1:], sl_, sl_[1:]):
            if t < b: d = b - a; u = (t - a) / d; w = w or 1.6; return (2 * u ** 3 - 3 * u * u + 1) * p + (u ** 3 - 2 * u * u + u) * d * v + (3 * u * u - 2 * u ** 3) * q + (u ** 3 - u * u) * d * w
        return 3.
    def pos(t): a = 2 * pi * lap(t); return (5.9 * math.sin(a), 3.4 - 9.4 * math.cos(a) * (.84 if math.cos(a) < 0 else 1))
    def fg(t):
        x, y = pos(t); a = 2 * pi * lap(t); v = (lap(t + .02) - lap(t - .02)) / .04; dx, dy = 7.0 * math.cos(a), 9.4 * math.sin(a); h = 90 + math.degrees(a) + 0 * dx * dy; e = 1 - io((t - tr - .02) / .16); return mix({**run(lap(t) * 40, min(1.1, .6 + .3 * v)), 'x': x, 'y': y, 'face': h, 'mouth': .4 + .3 * v, 'side': 5 * min(2, v), 'brow': .5}, {**cheer(t, 1), 'x': 0, 'y': pos(9)[1], 'face': 360 * 3, **hops(t, [tr + .1], 2.0)}, 1 - e)
    G.play(fg)
    lk = lambda t, x: max(-55, min(55, (pos(t)[0] - x) * 6))
    A.play(lambda t: {**mix(dict(x=-4.2, y=2.6, face=0, turn=lk(t, -4.2), nod=-2, al=(-12, 16, 30), ar=(-12, 16, 30), brow=.6, tilt=6 * math.sin(t * 5)), {**cheer(t, 1), 'x': -4.2, 'y': 2.6}, io((t - tr) / .15)), **hops(t, [tr + .04], 1.4)})
    B.play(lambda t: {**mix(dict(x=4.2, y=2.6, face=0, turn=lk(t, 4.2), nod=-2, al=(-12, 16, 30), ar=(-66, 6, 110), brow=.6, tilt=-6 * math.sin(t * 5)), {**cheer(t, 1, 2), 'x': 4.2, 'y': 2.6}, io((t - tr) / .15)), **hops(t, [tr + .1], 1.4)})
    def f(t): K2.at(t); cf.scale = (1.9 * pop_(t, tr + .05),) * 3; hide(cf, t < tr + .05); p, q = path(t, [(0, (-3, -44, 8), (-.4, 0, 7.8)), (H[1], (0, -53, 9.4), (0, 0, 8.6)), (tr, (0, -56, 10), (0, 0, 9.0)), (tr + .25, (0, -53, 9.6), (0, 0, 8.8)), (n, (.2, -52, 9.5), (0, 0, 8.8))]); eye(p, q, (0, -1, 6))
    def lights(t):
        u = sum(math.exp(-6 * (t - h)) for h in H if t > h); on = flick(t, tr); rg(base=.6 + .3 * on, lamps=.35 + .5 * on, led=.7, neon=.9, string=.5 + .8 * on); sl.data.energy = 15000 * (1 + .9 * u); wm.data.energy = 16000 + 26000 * on; STATE['s'] = round(u, 2)
    UPD.append(lights); UPD.append(f)

@shot
def price():
    """and the card? fifteen coins, next to the four hundred: same coins, same scale"""
    rg = cafe(True, 1., shelves=False); n = dur('price'); c = euro(); tl, tm = rel('price', 'Fifteen') + .1, rel('price', 'month.') - .08; X0 = -3.4; ST = tower(c, 14, X0, -4, seed=3); SX = [(o.location.copy(), o.rotation_euler.copy()) for o in ST]; ts = [-.15 + .085 * i for i in range(14)]; last = inst(c, (0, 0, -99)); q = random.Random(2)
    for k, (x, y) in enumerate(((3.2, 4), (7.0, 5), (4.6, 8.6), (8.4, 9.4))): tower(c, 100, x, y, seed=k + 9, j=.1)
    s1 = sign('€15', 3.0, 1.9, 170, '#FFFFFF', LOGO, 1.2); s2 = sign('€400', 4.2, 1.9, 178, '#FFC93C', INK); A, B, D = crew(1, .44), crew(3, .44), crew(4, .44); pa = spot((-10, -24, 24), (X0, -4, 2), 1, '#FFD9A0', 26, .6, 1.); pb = spot((16, -20, 34), (5, 5, 10), 1, '#FFC65C', 40, .7, 1.4); ph = group(phone(lambda t: ui_card(), 1.), (X0 - 2.0, 3.6, 5.2), (R(-7), 0, R(8)), 6.0); sl = area((X0 - 1.6, .8, 6), (X0, -20, 3), 4, 380, '#7FA0FF', 6)
    z15 = CH * 14
    A.play(lambda t: {**dict(x=X0 + 2.7, y=-4.4, face=-40 + 30 * io((t - tl - .2) / .25), lean=8 * (t < tl), al=(-30, 26 + 60 * abs(math.sin(t * 9)) * (t < tl), 50), ar=(-30, 26 + 60 * abs(math.cos(t * 9)) * (t < tl), 50), nod=-8, brow=.7, mouth=.6), 'z': 2.2 * 0 + hops(t, [tl - .32, tl + .5], 1.3, .3)['z']})
    B.play(lambda t: dict(x=X0 - 3.1, y=-4.6, face=24, nod=-4 - 12 * io((t - tm) / .2), turn=24 * io((t - tm) / .2), al=(-30, 20 + 24 * io((t - tm) / .2), 60), ar=(-30, 20 + 24 * io((t - tm) / .2), 60), brow=io((t - tm) / .2), mouth=.8 * io((t - tm) / .2)))
    D.play(lambda t: dict(x=4.2, y=-2.6, face=170 - 150 * io((t - tm - .35) / .25), nod=-26 + 26 * io((t - tm - .3) / .2), al=(-20, 30, 80), ar=(-20, 30, 80), brow=1, mouth=.5))
    def f(t):
        [put(o, None if fall(t, h, l.z + 5, l.z, .2, .25) is None else (l.x, l.y, fall(t, h, l.z + 5, l.z, .2, .25)), e) for o, h, (l, e) in zip(ST, ts, SX)]; z = fall(t, tl, z15 + 2.4, z15, .22, .3); put(last, None if z is None else (X0, -4, z)); a = pop_(t, tl + .12); s1.scale = (a,) * 3; s1.location = (X0, -4.2, z15 + CH + 2.1); b = pop_(t, tm + .1); s2.scale = (b,) * 3; s2.location = (4.9, 1.9, 5.6); s2.rotation_euler = (0, R(-4), 0)
        p, z = path(t, [(0, (X0 - 1.5, -37, 7), (X0 + .2, 0, 6.2)), (tl + .35, (X0 - .6, -34, 6.6), (X0 + .3, 0, 5.8)), (tm + .4, (.6, -62, 12), (.9, 0, 9.8)), (n, (.8, -63, 12.2), (.9, 0, 10))]); eye(p, z, (z[0], -3, 5))
    def lights(t): on = flick(t, tm + .05); rg(base=.55 + .3 * on, lamps=.4 + .5 * on, led=1, neon=.95, string=.4 + .9 * on); pa.data.energy = 30000; pb.data.energy = 60000 * on
    UPD.append(lights); UPD.append(f)
_uc = []
def ui_card():
    if not _uc: im = S._base().copy(); k = S._card('cafe', 6); im.paste(k, (60, 370), k); _uc.append(im)
    return _uc[0]

@shot
def end():
    """the logo, the crew and what they counted"""
    rg = cafe(True, 1.25, shelves=False); hl = spot((0, -26, 34), (0, 0, 2), 1, '#FFD9A0', 38, .7, 1.4); bl = point((0, 38, 17), 1, '#7F8CFF', 3.); L = coin(1.75, (0, 0, 0), (0, 0, 0), LOGO, '#FFFFFF'); c = euro(); n = dur('end'); W = [(crew(1, .44), -6.6, .5), (crew(3, .44), -4.5, -2), (crew(0, .44), 4.5, -2), (crew(2, .44), 6.6, .5)]
    for p in heap(60, 3.4, 1.2, 4, (0, 1.2)): inst(c, p[:3], p[3])
    tower(c, 9, -1.9, .6, seed=1); tower(c, 6, 1.9, .2, seed=2); tower(c, 12, .3, 2.6, seed=3)
    for i, (w, x, y) in enumerate(W): w.play(lambda t, i=i, x=x, y=y: {**mix(dict(al=(0, 10, 16), ar=(0, 10, 16), nod=-4), {**cheer(t, 1, i)} if i in (0, 2) else dict(al=(-8, 12, 20), ar=(-14, 128 + 20 * math.sin(t * 9 + i), 30), nod=-6, mouth=.7, brow=.6, tilt=6), 1.), 'x': x, 'y': y, 'face': -2.4 * x, **hops(t, [.35 + .13 * i + 1.3 * k for k in range(5)], 1.1)})
    D = [(inst(c, (0, 0, -99)), x, y, .5 + .33 * k, k) for k, (x, y) in enumerate(((-2.6, -3.4), (2.9, -3.8), (.4, -4.4), (-1.2, -5.2), (1.7, -5.4), (-3.4, -5.6), (3.8, -5.9)))]
    def f(t):
        s = max(.001, spring((t - .24) * 1.3)) if t > .24 else .001; L.scale = (s,) * 3; L.location = (0, -6, 16.55); L.rotation_euler = (0, 0, R(180 * (1 - eo((t - .24) / .6)) + 5 * math.sin(t * 1.4)))
        for o, x, y, h, k in D: z = fall(t, h, 26, .0, .5, .9); u = max(0, 1 - (t - h + .5) / .5); put(o, None if z is None else (x, y, z), (u * 5, u * 3, k))
        u = eo(t / 1.2); eye((1.6 * (1 - u), -45 - 4 * u, 9.6), (0, 0, 9.6), (0, -1, 6))
    def lights(t): on = flick(t, .24); rg(base=.95, lamps=.55 + .5 * on, neon=.75, string=.4 + .8 * on); hl.data.energy = 52000 * on; bl.data.energy = 9000 * on
    UPD.append(lights); UPD.append(f)
if __name__ == '__main__': main()
