# Never forgets a birthday: a tiny crew bakes on the café counter at night. Ten shots, 30 pictures a second with motion blur, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 60] [--samples 14] [--from N --to N]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from counter import *
ui.SHOPS['cafe'].update(sky=('#5B4BE0', '#FF9EB5')); ui.stand('cafe'); ui.lock('cafe', ['Happy birthday Giulia!', 'This week your coffee', 'is on us.'], 'Friday 21 May', '8:12')
BIG = 3.05; FL = -10.
def barista(): return Actor(CREAM, 1, '#2A1A12', 'crop', '#2B3350', MINT, True, short=False, trim=MINT, scale=BIG, seed=3)
def giulia(**k): return Actor('#FF8FA8', 2, '#15100E', 'bun', '#2B3350', short=False, trim='#FFFFFF', scale=BIG, seed=1, **k)
PAL = [('#FFC93C', 0, '#8A4B2A', 'crop'), ('#1F9E77', 3, '#B5562B', 'long'), ('#FF7A4D', 1, '#1C1512', 'crop'), ('#F3E9DA', 2, '#15100E', 'crop')]
def pal(i, hat): c, t, h, k = PAL[i]; return Actor(c, t, h, k, '#3B2A4E', short=i % 2 == 0, trim='#FFFFFF', scale=BIG * .97, seed=i * 2 + 5, hat=hat)
def steam(loc, n=3):
    m = mat('#FFFFFF', .9, alpha=.16); pf = [(ball(.8, (0, 0, -99), m, seg=20), k / (2 * n)) for k in range(2 * n)]
    def f(t, L=loc):
        for o, q in pf: u = (t * .42 + q) % 1; o.location = (L[0] + .8 * math.sin(u * 5 + q * 20), L[1], L[2] + 5.5 * u); s = .5 + 1.3 * u; o.scale = (s, s, s * 1.3); hide(o, u > .93)
    return f

@shot
def know():
    """the barista slides her coffee over, just the way she likes it. but her birthday?"""
    rg = cafe(); n = dur('know'); tc, tq = rel('know', 'coffee.'), rel('know', 'birthday?'); b, g = barista(), giulia(); c = group(cup(ORANGE, '#5A3219'), (0, 0, 0), (0, 0, R(-35)), 6.4); jar((-11.2, 1.5, 0), .82); pstand((10.8, 3, 0), -14, 3.3); w = crew(4, .42); t0 = .25
    bk = [group([lathe([(0, 0), (1.3, 0), (1.5, .4), (1.45, .7), (0, .8)], (0, 0, 0), mat('#C98544', .6, bump=.4, bscale=5), sub=1)], (x, y, 0), (0, 0, x), 1.) for x, y in ((-5.6, -3.4), (-3.5, -4.6))]
    def cx(t): return -5.4 + 9.2 * eo((t - t0) / .75, 4)
    def fb(t):
        u = io((t - t0 + .15) / .2) * (1 - io((t - t0 - .75) / .35)); q = io((t - tq + .12) / .22); talk = .35 * max(0, math.sin(t * 15)) * (.5 < t < tq)
        return mix(dict(x=-6.3, y=20, z=FL, face=12 + 14 * u, lean=4 + 12 * u, al=(-34 - 34 * u, 6, 46 - 34 * u), ar=(-30, 10, 40), twist=16 * u, nod=2, turn=14, mouth=talk, brow=.2), dict(x=-6.3, y=20, z=FL, face=6, al=(-26, 44, 96), ar=(-26, 44, 96), tilt=-13, nod=-3, brow=1, mouth=.35, side=-3, lift=.1), q)
    def fg(t):
        k = io((t - tc + .1) / .25) * (1 - io((t - tq) / .3)); q = io((t - tq) / .3); return dict(x=6.2, y=20, z=FL + 1.2 * k * abs(math.sin((t - tc) * 7)), face=-16, turn=-16 + 10 * k, al=(-52 * k - 20, 14, 30 + 70 * k), ar=(-52 * k - 20, 14, 30 + 70 * k), mouth=.8 * k, brow=.6 * k + .7 * q, tilt=9 * k + 12 * q, nod=6 - 8 * k, side=4 * math.sin(t * 5) * k)
    b.play(fb); g.play(fg); w.play(lambda t: dict(x=-8.0, y=1.4, z=-4.4 + 4.4 * io((t - tq - .1) / .2), face=20, nod=-6, turn=18 * math.sin((t - tq) * 6), al=(-20, 100, 40), ar=(-20, 100, 40), brow=1, mouth=.4))
    def f(t):
        x = cx(t); v = (cx(t + .02) - cx(t - .02)) / .04; c.location = (x, 5.5, 0); c.rotation_euler = (0, R(max(-9, -v * .5)), R(-35)); p, q = path(t, [(0, (-8, -44, 9), (-4.4, 0, 9.6)), (1.25, (0, -60, 10), (0, 0, 9.9)), (tq - .1, (.4, -58, 10), (.1, 0, 9.9)), (tq + .35, (-.5, -53, 10), (-.6, 0, 10.1)), (n, (-.6, -52, 10), (-.7, 0, 10.1))]); eye(p, q, (q[0], 9, 9))
    def lights(t):
        q = io((t - tq) / .3); rg(base=1 - .35 * q, lamps=.8 + .5 * q, neon=.9 + .1 * math.sin(t * 9))
    UPD.append(lights)
    UPD.append(f)

@shot
def does():
    """their card does: somebody lives behind it"""
    rg = cafe(True, .5); sl = area((0, 1.6, 6.4), (0, -20, 3.5), 5, 2600, '#7FA0FF', 9); sp = point((0, -1.2, 9.5), 520, '#8FB0FF', 2.); n = dur('does'); a, b = rel('does', 'card') - .06, rel('does', 'does.') - .04; ph = group(phone(S.stamps('cafe', 5, [a]), 1.0), (0, 4, 5.7), (R(-9), 0, R(-3)), 7.6); wd = wood('#8A5530', '#B97C4A'); box((9, 3.6, 1.1), (0, 3.6, .55), wd, .25); box((7.6, .7, 1.8), (0, 2.1, 1.1), wd, .25); jar((-11, 8, 0), .9); rubble()
    A, B, C, D = crew(0, .46), crew(3, .44), crew(2, .44), crew(1, .4)
    A.play(lambda t: dict(x=.5, y=6.6, z=4.0 + 5.7 * rise(t, a, .36), face=4, turn=22 * math.sin((t - a) * 5.5), nod=6, al=(-20, 60, 60), ar=(-66, 4, 128), brow=.8, side=4 * math.sin(t * 5)))
    B.play(lambda t: dict(x=-1.2 - 4.2 * rise(t, b - .1, .32), y=7.4 - 2.6 * io((t - b + .1) / .3), z=0, face=24, side=-13 * rise(t, b - .1, .32), tilt=-10, turn=14, al=(-20, 30, 30), brow=.7, mouth=.3))
    C.play(lambda t: dict(x=1.2 + 4.2 * rise(t, b, .32), y=7.4 - 2.6 * io((t - b) / .3), z=0, face=-24, side=13 * rise(t, b, .32), tilt=10, turn=-14, ar=(-10, 130 * io((t - b) / .3), 40), brow=.7, mouth=.6))
    D.play(lambda t: {**run(t * 15), 'x': 12 - 13.5 * io((t - .1) / 1.7), 'y': -4.4, 'face': -82})
    can = group([lathe([(0, 0), (.9, 0), (.95, 1.9), (0, 1.9)], (0, 0, 0), mat(STEEL, .2, 1.), sub=1), tube([(.9, 0, 1.5), (1.4, 0, 1.2), (.95, 0, .5)], .1, mat(STEEL, .2, 1.))], (0, -.9, 3.2)); can.parent = D.torso
    def f(t): p, q = path(t, [(0, (4.5, -33, 7), (.6, 3, 7.2)), (.8, (0, -45, 8.4), (0, 3, 7.9)), (n, (-.7, -43.5, 8.4), (0, 3, 8))]); eye(p, q, (0, 2, 8))
    def lights(t):
        on = flick(t, .12); u = 1 + .6 * math.exp(-6 * max(0, t - a)) * (t > a); rg(base=.5, lamps=.14, led=.45, neon=.9, string=.5); sl.data.energy = 26000 * on * u; sp.data.energy = 11000 * on * u; STATE['scr'] = round(on * u, 3)
    UPD.append(lights)
    UPD.append(f)

def bed():
    """a matchbox, a napkin as a blanket, marshmallows as pillows"""
    k = mat('#2F46E8', .7); w = mat('#FFFFFF', .8); o = [box((11.6, 9.6, .3), (0, 0, .2), k, .05), box((11.6, .35, 2.1), (0, -4.7, 1.05), k, .06), box((11.6, .35, 2.1), (0, 4.7, 1.05), k, .06), box((.35, 9.6, 2.1), (-5.7, 0, 1.05), k, .06), box((.35, 9.6, 2.1), (5.7, 0, 1.05), k, .06), box((11, 9, 1.0), (0, 0, .75), w, .3), quad(9.6, 1.7, (0, -4.89, 1.05), pic(label('match', ['MATCHES'], 150, '#FFC93C', INK, 1000, 180), paper=True))]
    for x in (-3.6, 0, 3.6): q = cyl(1.35, 1.5, (x, 3.1, 2.1), mat(['#FFFFFF', '#FFD3DC', '#FFFFFF'][int(x / 3.6 + 1)], .8, sss=.1), .4, (0, pi / 2, 0)); o.append(q)
    return group(o)
def blanket():
    m1, m2 = mat('#FFFFFF', .9, sheen=.4, bump=.2, bscale=14), mat('#FF7A8F', .9, sheen=.4, bump=.2, bscale=14); nx, ny = 66, 44; vs, fs = [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = (i / nx - .5) * 12.6, (j / ny) * 6.9 - 5.3; hum = max(math.exp(-((x - q) / 1.05) ** 2) for q in (-3.6, 0, 3.6)); z = 1.5 + 1.0 * hum + .09 * math.sin(x * 2.3 + y) + .07 * math.sin(y * 3.1 - x)
            e = max(0, abs(x) - 5.7) / .6; z -= 1.5 * e ** 2 * .6; z -= 1.3 * max(0, (-4.7 - y) / .6) ** 2; vs.append((x, y, z))
    for j in range(ny):
        for i in range(nx): fs.append((j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i))
    o = merge(vs, fs, m1); o.data.materials.append(m2)
    for q, p in enumerate(o.data.polygons): p.material_index = ((q % nx) // 4 + (q // nx) // 4) % 2
    s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .16; return o

@shot
def sleep():
    """one morning, much too early, the alarm goes off next to the matchbox bed"""
    rg = cafe(True); al = point((6.4, -2.5, 10), 1, '#FF5A3A', 1.2); ml = spot((20, -16, 30), (-2.6, 0, 2), 1600, '#A9B8FF', 34, .7, 1.); n = dur('sleep'); tr = rel('sleep', 'off...') - .12; g, at_, hm = alarm_clock(3.5); at_(5); B = bed(); B.location = (-2.6, 0, 0); q = blanket(); W = [crew(i, .46) for i in (0, 3, 2)]; jar((-12.5, 9, 0), .9); mu = group(cup(LOGO, saucer=False, art=False), (-10.5, 6, 0), (0, 0, 2), 5); rubble()
    for i, w in enumerate(W):
        def fn(t, i=i):
            x = -2.6 + 3.6 * (i - 1); br = math.sin(t * 2.6 + i); lie = dict(x=x, y=-.8, z=1.7, pitch=-54, nod=20 + 2 * br, tilt=[13, -4, -14][i], shut=1, mouth=.22 + .2 * br, al=(0, 14, 0), ar=(0, 14, 0)); j = tr + .06 + .05 * i
            if t < j: return lie
            u = (t - j) / .62; a = 4 * u * (1 - u) if u < 1 else 0; e = max(0, t - j - .62); up = dict(x=x, y=-2.2, z=2.3 + 5.2 * a, face=[10, 0, -14][i], sq=1 - .16 * math.exp(-8 * e) * math.cos(16 * e) if u >= 1 else 1.05, al=(-10, 128 + 22 * math.sin(t * 34 + i), 20), ar=(-10, 128 - 22 * math.sin(t * 34 + i), 20), ll=(-34 * a, 60 * a), lr=(-14 * a, 50 * a), mouth=1, brow=1, nod=-8, turn=16 * math.sin(t * 19 + i)); return mix(lie, up, (t - j) / .16)
        w.play(fn)
    def f(t):
        on = t > tr; s = max(0, t - tr); a = 1 if on else 0; tick = math.sin(t * 6 * pi) * .8; g.location = (6.7 + .16 * a * math.sin(s * 97), 3.2, 3.95 + .5 * a * abs(math.sin(s * 23))); g.rotation_euler = (0, R(tick * .6 + 5.5 * a * math.sin(s * 71)), R(-14)); hm.rotation_euler = (0, R(34 * a * math.sin(s * 88)), 0)
        u = min(1, s / .55); q.location = (-2.6, -5.5 * eo(u) if on else 0, 3.4 * math.sin(pi * u) * a - (1.45 * eo(u) if on else 0)); q.rotation_euler = (R(-20 * math.sin(pi * u) * a), 0, 0); k = 1 + .02 * math.sin(t * 2.6); q.scale = (1, 1, k * (1 - .62 * eo(u) * a))
        sh = .22 * a * math.exp(-1.5 * s); p, z = path(t, [(0, (-3.0, -43, 15), (-.8, 0, 5.6)), (tr, (1.0, -47, 13.6), (1.1, 0, 6.2)), (tr + .3, (1.2, -58, 12), (1.1, 0, 8.2)), (n, (1.3, -57, 11.8), (1.1, 0, 8.3))]); eye((p[0] + sh * math.sin(s * 60), p[1], p[2] + sh * math.cos(s * 47)), z, (0, -.5, 3))
    def lights(t):
        s = t - tr; pl = (.5 + .5 * math.cos(s * 26)) * (s > 0) * math.exp(-.5 * max(0, s)); on = flick(t, tr + .3); rg(base=1.1, lamps=.05 + 1.05 * on, led=.25 + .8 * on, neon=.8, string=.1 + 1. * on); al.data.energy = 42000 * pl; ml.data.energy = 44000 * (1 - .5 * min(1, on)); STATE['al'] = round(pl, 3)
    UPD.append(lights)
    UPD.append(f)

@shot
def work():
    """the whole crew gets to work: the camera runs along the counter"""
    rg = cafe(True, 1.15); hs = spot((0, -14, 30), (3, -3, 0), 4600, '#FFD08A', 36, .75, 1.4); n = dur('work'); rubble(); st = mat(STEEL, .16, 1.); cr = mat('#FFF6E4', .5, sss=.1); V0 = 13.2; X = lambda t: -13.5 + V0 * t
    bowl = group([lathe([(0, 0), (2.4, 0), (2.7, .3), (4.4, 2.6), (5.0, 4.6), (5.15, 4.7), (4.9, 4.65), (4.2, 2.7), (2.4, .5), (0, .4)], (0, 0, 0), st, 96, sub=1)], (-8.5, 3, 0)); sw = lathe([(0, 1.7), (1, 1.25), (2, 1.6), (2.9, 1.3), (3.7, 1.55), (4.5, 1.25)], (0, 0, 2.4), cr, 96, lambda a, t: 1 + .05 * math.sin(3 * a + 9 * t), sub=1); sw.parent = bowl
    wh = group([tube([(0, 0, 0), (1.25 * math.cos(a), 1.25 * math.sin(a), 1.3), (.8 * math.cos(a), .8 * math.sin(a), 3.4), (.12 * math.cos(a), .12 * math.sin(a), 5.0)], .07, st) for a in [k * pi / 4 for k in range(8)]] + [cyl(.42, 5.4, (0, 0, 7.6), mat(ORANGE, .4, coat=.4), .2)], (0, 0, 0)); R1 = crew(1, .44); R2 = crew(4, .44)
    bag = lathe([(.34, -1.2), (.5, -.8), (1.5, 1.2), (2.2, 3.2), (2.1, 5.0), (1.2, 6.0), (.6, 6.5), (1.3, 7.6), (0, 7.4)], (0, 0, 0), mat('#EAF0FF', .5, sheen=.3, bump=.2, bscale=1.4), 64, lambda a, t: 1 + .05 * math.sin(5 * a + 7 * t), sub=1); nz = lathe([(.18, -2.4), (.5, -1.0), (.62, -.6)], (0, 0, 0), st, 32); bg = group([bag, nz], (0, 0, 0)); P1, P2 = crew(2, .44), crew(0, .44)
    tr = box((13, 4.6, .3), (6.6, -1.2, .16), mat('#C9CDD8', .3, .8), .1); ro = [rosette(mat([PINK, '#FFF6E4'][k % 2], .45), 1.0) for k in range(7)]; C = crew(3, .46); be = berry(1.5); be.parent = C.torso; be.location = (0, -.2, 5.9); be.scale = (1.9,) * 3; flour((17.5, 7, 0), -10); flour((-16, 8, 0), 12)
    eg = lathe([(0, 0), (.9, .2), (1.35, 1.1), (1.2, 2.2), (.6, 3.1), (0, 3.4)], (-1.6, 6.5, .1), mat('#F3C9A2', .5, bump=.05), sub=1); inst(eg, (.9, 7.4, .1), (0, R(10), 0)); jar((5.5, 9, 0), .9); E1 = crew(3, .4); sp = group([tube([(0, 0, 0), (0, 0, 8.5)], .26, wood('#B9793F', '#D7A067', axis='Z')), ball(1.1, (0, 0, 9.2), wood('#B9793F', '#D7A067', axis='Z'), (1, .45, 1.4))], (0, 0, 0)); E1.play(lambda t: {**run(t * 14 + 1), 'x': 13 + 7.5 * t, 'y': 1.5, 'face': 80, 'al': (-130, 20, 30), 'ar': (-130, 20, 30)}); sp.parent = E1.torso; sp.location = (0, -.6, 5.2); sp.rotation_euler = (R(80), 0, R(0)); sp.scale = (1.7,) * 3; sp.location = (0, 6.5, 6.1)
    H0 = V((-8.5, 3, 0))
    def spin(t): a = t * 7.5; return H0 + V((1.6 * math.cos(a), 1.6 * math.sin(a), 2.7)), a
    R1.play(lambda t: (lambda c, a: dict(x=c.x + .3, y=c.y - 1.15, z=6.6, face=180 + 14 * math.sin(a), al=(-96, 4, 24), ar=(-96, 4, 24), ll=(-20 + 40 * math.sin(a), 30), lr=(-20 - 40 * math.sin(a), 30), turn=150 * 0, side=12 * math.cos(a), nod=-10))(*spin(t)))
    R2.play(lambda t: {**cheer(t, .8 + .2 * math.sin(t * 6)), 'x': -13.4, 'y': -1.5, 'z': hops(t, [.1, .62, 1.14, 1.66], 1.)['z'], 'face': 35})
    sq = lambda t: abs(math.sin(t * 5.2)); bx = lambda t: 1.9 + 4.4 * t
    P1.play(lambda t: dict(x=bx(t) - 2.4, y=.2, z=0, face=62, lean=12 - 7 * sq(t), al=(-88, 6, 40 - 26 * sq(t)), ar=(-88, 6, 40 - 26 * sq(t)), nod=4, **{k: v for k, v in walk(t * 9).items() if k in ('ll', 'lr')}, mouth=.3 * sq(t), brow=.4))
    P2.play(lambda t: dict(x=bx(t) + 2.6, y=.2, z=0, face=-58, lean=12 - 7 * sq(t), al=(-88, 6, 40 - 26 * sq(t)), ar=(-88, 6, 40 - 26 * sq(t)), nod=4, **{k: v for k, v in walk(t * 9 + 2).items() if k in ('ll', 'lr')}))
    C.play(lambda t: {**run(t * 14.5), 'x': X(t) + 2.0 + 1.4 * math.sin(t * 2.2), 'y': -7.5, 'face': 78, 'al': (-158, 16, 26), 'ar': (-158, 16, 26), 'mouth': .5, 'brow': .5})
    def f(t):
        c, a = spin(t); wh.location = c; wh.rotation_euler = (R(9 * math.sin(a)), R(-9 * math.cos(a)), a * 1.6); sw.rotation_euler = (0, 0, a); k = sq(t); bg.location = (bx(t), 0, 3.4 + .25 * k); bg.scale = (1 + .1 * k, 1 + .1 * k, 1 - .1 * k); bg.rotation_euler = (0, R(5 * math.sin(t * 5)), 0)
        for i, r in enumerate(ro): x = 1.7 + 1.75 * i; g = max(.01, min(1, (bx(t) - x + .6) / 1.2)); r.location = (x, 0, .3); r.scale = (g,) * 3
        c = X(t); eye((c - 1.2, -33, 8.6), (c + 1.2, 0, 7.0), (c + 1.2, -5, 3))
    def lights(t):
        x = X(t); hs.location.x = x - 3; rg(base=.8, lamps=.75, led=1.1, neon=1, string=1.1)
    UPD.append(lights)
    UPD.append(f)

@shot
def cakes():
    """a cake. a VERY big cake"""
    rg = cafe(True, 1.3); L = [spot((-5, -16, 32), (0, -3, 2), 1, '#FFD9A0', 26, .5, 1.), spot((-26, -26, 32), (0, 0, 6), 1, '#FFB45C', 34, .5, 1.), spot((26, -26, 32), (0, 0, 9), 1, '#FF7FA0', 34, .5, 1.), spot((0, -34, 38), (0, 0, 11), 1, '#FFE9C4', 32, .5, 1.)]; n = dur('cakes'); t1 = rel('cakes', 'very') - .02; t2 = rel('cakes', 'big') + .02; t3 = rel('cakes', 'cake.', .9) + .0; K = Cake(); hide(K.cd, True); K.flame(0, 0); cc = cupcake(); cc.scale = (1.3,) * 3; rubble(); jar((-13, 9, 0), .9); flour((13.5, 9, 0), -12); A, B, C, D = crew(1, .44), crew(3, .44), crew(0, .44), crew(2, .44); ty = [t1, t2, t3]
    def thud(t): return max([math.exp(-9 * (t - h)) * abs(math.cos(26 * (t - h))) if t >= h else 0 for h in ty])
    def side(x, d, i):
        def fn(t):
            if t < t1 - .28: return {**dict(x=x * .56, y=-3.4, z=0, face=-d * 34, al=(-66, 26 if d > 0 else 8, 16), ar=(-66, 8 if d > 0 else 26, 16), mouth=.4, brow=.4, tilt=-6 * d), **{k: v for k, v in hops(t, [.15 + .1 * i], .9).items() if k in ('z', 'sq')}}
            u = io((t - t1 + .28) / .34); q = {**hops(t, [t1, t2 + .02, t3 + .02], 1.7, .42)}; j = {**cheer(t, 1, i), 'x': x, 'y': -4.6, 'face': -d * 16, 'nod': -24, 'turn': -d * 16, **q}; r = {**run(t * 15), 'x': x * (.56 + .44 * u), 'y': -3.4 - 1.2 * u, 'face': 90 * d}; return mix(r, j, (t - t1 - .02) / .12)
        return fn
    A.play(side(-8.0, -1, 0)); B.play(side(8.0, 1, 1)); C.play(lambda t: {**cheer(t, 1, 2), 'x': .9, 'y': -.6, 'z': K.t[2].location.z + TIER[2][1] + .15 + hops(t, [t3 + .1, t3 + .62], 1.4)['z'], 'face': -6}); D.play(lambda t: {**run(t * 14), 'x': -16 + 11 * max(0, t - t2), 'y': -8.4, 'face': 82, 'al': (-150, 14, 24), 'ar': (-150, 14, 24)}); be = berry(2.6); be.parent = D.torso; be.location = (0, -.2, 5.9)
    def f(t):
        for g, z, h in zip(K.t, K.z, ty): s = t - h; g.location.z = z + (95 * s * s if s < 0 else 0); k = 1 - .16 * math.exp(-7.5 * s) * math.cos(21 * s) if s >= 0 else 1.05; g.scale = (1 / math.sqrt(k), 1 / math.sqrt(k), k); hide(g, s < -.62)
        hide(A.open, False); hide(K.st, t < t1 - .3); u = io((t - t1 + .32) / .2); cc.location = (0, -3.6 + .6 * u, 0); q = pop_(t, .02) * (1 - u); cc.scale = (1.0 * max(.001, q),) * 3; cc.rotation_euler = (0, 0, t * .9)
        K.st.scale = (max(.001, u),) * 3; w = .32 * thud(t); p, z = path(t, [(0, (-2, -37, 6.6), (0, -3, 5.2)), (t1 - .34, (-1, -35, 6.4), (0, -3, 5.3)), (t1 + .25, (1.5, -54, 8), (0, 0, 8.6)), (t3 + .2, (2.6, -66, 10), (0, 0, 11.6)), (n, (1.4, -64, 10), (0, 0, 11.7))]); eye((p[0], p[1], p[2] + w), (z[0], z[1], z[2] + w), (0, -4, 5))
    def lights(t):
        rg(base=.7, lamps=.5 if t < t1 - .3 else .3, led=.8, neon=.9, string=.9 + .5 * (t > t3)); L[0].data.energy = 34000 if t < t1 - .3 else 0
        for l, h, c in zip(L[1:], ty, (1, 1, 1.5)): l.data.energy = 62000 * c * (t >= h) * (1 + 1.6 * math.exp(-9 * max(0, t - h)))
    UPD.append(lights)
    UPD.append(f)
def pop_(t, t0): return max(.001, spring((t - t0) * 1.6)) if t > t0 else .001

@shot
def light():
    """up on the top layer, one candle and a very long match. careful"""
    rg = cafe(True, .32); ml = point((0, 0, 0), 1, '#FF9A3C', .5); n = dur('light'); ti, tw = rel('light', 'candle.') + .1, rel('light', 'Careful...') + .16; K = Cake(); Z = K.top; w, v, u_ = crew(0, .44), crew(3, .4), crew(2, .4)
    mt = group([box((.3, .3, 5.2), (0, 0, 2.6), wood('#E4BE8C', '#F2D9B0', axis='Z'), .03), ball(.34, (0, 0, 5.25), mat('#C2321E', .7, bump=.5), (1, 1, 1.35)), group([lathe([(0, 0), (.3, .22), (.38, .55), (.22, 1.1), (.07, 1.6), (0, 1.8)], (0, 0, 0), mat('#FFA726', .3, emit=5.), sub=1)], (0, 0, 5.3))]); mf = mt.children[2]
    def fw(t):
        r = io((t - tw) / .14); a = dict(x=2.0, y=-.9, z=Z + .3, face=-66, al=(-104, 6, 16), ar=(-104, 6, 16), lean=8, nod=-8, ll=(-14, 10), lr=(10, 6), brow=.6, mouth=.18, side=2.4 * math.sin(t * 17), turn=-6); e = max(0, t - tw); b = dict(x=2.0 + .45 * r, y=-1.0, z=Z + .3 + (2.0 * max(0, 4 * (e / .4) * (1 - e / .4)) if e < .4 else 0), face=-34, al=(-12, 132 + 16 * math.sin(t * 26), 30), ar=(-12, 132 - 16 * math.sin(t * 26), 30), lean=-13, nod=-14, mouth=1, brow=1, sq=1 - .16 * math.exp(-8 * (e - .4)) if e > .4 else 1.05); return mix(a, b, r)
    w.play(fw); v.play(lambda t: dict(x=-3.35, y=-2.0, z=K.z[2] + .3 + hops(t, [tw + .08], 1.3)['z'], face=48, nod=-26, turn=8, **{k: x for k, x in mix(dict(al=(-60, 10, 110), ar=(-60, 10, 110)), cheer(t), (t - tw) / .15).items() if k in ('al', 'ar')}, mouth=.9 if t > tw else .1, brow=1))
    u_.play(lambda t: dict(x=3.5, y=-2.3, z=K.z[2] + .3 + hops(t, [tw + .14], 1.1)['z'], face=-30, nod=-26, **{k: x for k, x in mix(dict(al=(-30, 10, 100), ar=(-30, 10, 100)), cheer(t, 1, 2), (t - tw) / .15).items() if k in ('al', 'ar')}, mouth=.8 if t > tw else .1, brow=1))
    def f(t):
        up = eo((t - .08) / (ti - .1), 2); wob = 3.2 * math.sin(t * 17) * (t < ti); d = max(0, t - tw); hand = V((1.35, -1.45, Z + 2.5)); mt.location = hand + V((1.5 * d, -3 * d, 2 * d - 22 * d * d)); mt.rotation_euler = (R(12), R(18 - 40 * up + wob + 900 * d), 0); mt.scale = (.82,) * 3; hide(mt, d > .55); mf.scale = (1 + .1 * math.sin(t * 27),) * 3; hide(mf, d > .05)
        s = t - ti; k = 0 if s < 0 else min(1, s / .15) * (.7 if t < tw else .8 + 1.35 * math.exp(-2.4 * d) * min(1, d / .08)); K.flame(t, k, 1500 if t < tw else 2300); p, z = path(t, [(0, (-6, -35, Z + 1.4), (.2, 0, Z + 2.3)), (tw - .05, (-1.8, -30, Z + 2.4), (.1, 0, Z + 2.5)), (tw + .28, (0, -36, Z + 2.8), (0, 0, Z + 2.2)), (n, (.5, -35, Z + 2.8), (0, 0, Z + 2.2))]); eye(p, (z[0], z[1], z[2] + 1.0), (0, -1, Z + 1.5))
    def lights(t):
        d = max(0, t - tw); fl = 0 if t < tw else math.exp(-2.4 * d); rg(base=.42, lamps=.25, led=.35, neon=.8, string=.45 + .3 * fl); ml.location = mt.location + mt.rotation_euler.to_matrix() @ V((0, -.8, 5)); ml.data.energy = 4200 * (1 + .1 * math.sin(t * 27)) * (d < .05)
    UPD.append(lights)
    UPD.append(f)

@shot
def note():
    """one little note, folded into a plane, with a pilot"""
    rg = cafe(True, 1.2); bm = spot((0, -20, 32), (2, -2, 4), 6200, '#FFD9A0', 40, .6, 1.2); n = dur('note'); th = rel('note', 'note.') + .02; rubble(); K = Cake(loc=(-13, 11, 0)); pw = mat('#FFFFFF', .7, bump=.05); pb = mat('#DCE0FF', .7)
    def tri(*q): m = pb if q[0][2] < 0 else pw; o = merge(list(q), [tuple(range(len(q)))], m); s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .05; return o
    pl = [tri((-6, 0, 0), (6.5, .12, .1), (-6, 4.6, 1.2)), tri((6.5, -.12, .1), (-6, 0, 0), (-6, -4.6, 1.2)), tri((-6, 0, -1.8), (6.5, 0, .05), (-6, 0, .05))]; pt = quad(4.3, 1.08, (-3.3, -2.0, .62), pic(label('giu', ['For Giulia'], 150, '#FFFFFF', LOGO, 1000, 250), paper=True), (R(-90 + 14.6), 0, 0)); st = [tube([(-5.8, s * .6, .2), (0, s * .28, .2), (6, s * .03, .12)], .03, pb) for s in (-1, 1)]; P = group(pl + [pt] + st); W = [crew(i, .44) for i in (1, 4, 2)]; pil = crew(3, .44)
    def px(t): return -10 + 11.5 * max(0., min(t, th)) ** 1.5 / max(.1, th) ** .5 if t < th else -10 + 11.5 * th + 20 * (t - th) + 8 * (t - th) ** 2
    pz = lambda t: 4.5 + .15 * math.sin(t * 25) * (t < th) + (9 * (t - th) + 12 * (t - th) ** 2 if t > th else 0); pit = lambda t: -14 - 14 * io((t - th) / .25)
    for i, w in enumerate(W):
        dx, dy = [(-7.2, -2.6), (2.2, -1.6), (-3.4, 3.0)][i]
        def fn(t, i=i, dx=dx, dy=dy): x = px(min(t, th)) + dx + 5 * eo(max(0, t - th) / .5) ; r = {**run(px(min(t, th)) * 1.25 + i * 1.3), 'x': x, 'y': -2 + dy, 'face': 82, 'al': (-150, 16, 20), 'ar': (-150, 16, 20), 'mouth': .5}; return mix(r, {**cheer(t, 1, i), 'x': x, 'y': -2 + dy, 'face': 40, **hops(t, [th + .16 + .05 * i], 1.6)}, (t - th) / .16)
        w.play(fn)
    pil.play(lambda t: dict(x=px(t) - 1.2, y=-2, z=pz(t) - .85, face=90, ll=(-86, 24), lr=(-86, 24), al=(-70 - 75 * io((t - th) / .2), 10 + 60 * io((t - th) / .2), 20), ar=(-70, 10, 40), lean=8, mouth=.9, brow=1, turn=-34, pitch=0))
    def f(t): P.location = (px(t), -2, pz(t)); P.rotation_euler = (R(34 + 4 * math.sin(t * 9)), R(pit(t)), 0); c = px(min(t, th)) ; e = max(0, t - th); p, z = path(t, [(0, (c - 1.5, -47, 8.5), (c - .6, 0, 7.6)), (n, (c - 1.5, -47, 8.5), (c - .6, 0, 7.6))]); s = 9 * io(e / .7); eye((p[0] + s * .5, -47 - s * .5, 8.5), (z[0] + s * .6, 0, 7.6 + s * .2), (c, -3, 4))
    def lights(t):
        rg(base=.95, lamps=.55, led=1, neon=1, string=1); bm.location.x = px(min(t, th)) + 6 * io(max(0, t - th) / .5)
    UPD.append(lights)
    UPD.append(f)

@shot
def phone_():
    """morning at Giulia's: the plane dives into the phone. buzz"""
    rg = cafe(True, 1, '#E58FA8'); g1 = area((-3, -2, 9), (-2, -20, 4), 6, 1, '#8F7BFF', 11); g2 = point((.8, 8.5, 9.5), 1, '#B79BFF', 1.6); n = dur('phone'); tn = .3; tg = rel('phone', 'Giulia!') - .04; ph = group(phone(S.notify('cafe', tn), 1.0), (0, 0, 0), (0, 0, 0), 9.4); pw = mat('#FFFFFF', .7); o = [merge([(-3, 0, 0), (3.2, 0, 0), (-3, s * 2.2, .6)], [(0, 1, 2)], pw) for s in (-1, 1)]; P = group(o + [merge([(-3, 0, -.9), (3.2, 0, 0), (-3, 0, 0)], [(0, 1, 2)], mat('#DCE0FF', .7))]); wd = wood('#8A5530', '#B97C4A'); box((8.6, 3.4, 1), (-3.0, 1.8, .5), wd, .25); box((7.4, .7, 1.7), (-3.0, .3, 1.0), wd, .25); mu = group(cup('#FFFFFF', '#5A3219'), (8.8, 2.0, 0), (0, 0, R(-30)), 4.6); G = giulia(); W = [crew(4, .42), crew(1, .42)]; K = Confetti(tg, 110, ((-14, 14), (20, 30), (14, 34)))
    G.play(lambda t: (lambda u, k: dict(x=5.4, y=17, z=-34 + 23.6 * u + 1.0 * k * abs(math.sin((t - tg) * 8)), face=-12, turn=-20 + 10 * k, nod=16 - 20 * k, al=(-40 * k - 20, 10 + 20 * k, 110 * k + 10), ar=(-40 * k - 20, 10 + 20 * k, 110 * k + 10), mouth=k, brow=1, tilt=8 * math.sin(t * 5) * k))(rise(t, tn + .12, .42), io((t - tg) / .16)))
    for i, w in enumerate(W): w.play(lambda t, i=i: {**cheer(t, io((t - tg) / .15), i * 2), 'x': [-9.4, 4.4][i], 'y': -1.2, 'z': -5 * (1 - rise(t, tn + .3 + .12 * i, .3)) + hops(t, [tg, tg + .56, tg + 1.12, tg + 1.68], 1.4)['z'], 'face': [26, -22][i]})
    def f(t):
        u = min(1, t / tn); e = io(u); P.location = (-13 + 10 * e, -12 + 12.6 * e, 17 - 7.6 * e); P.rotation_euler = (R(30 * (1 - u)), R(28), R(40)); s = 1.35 * (1 - .8 * u ** 3); P.scale = (s,) * 3; hide(P, t >= tn); b = math.exp(-6 * (t - tn)) * math.sin(62 * (t - tn)) if t > tn else 0; ph.location = (-3.0 + .22 * b, 1.7, 8.2); ph.rotation_euler = (R(-8), R(3.2 * b), R(3)); K.at(t); p, z = path(t, [(0, (-4.6, -36, 9.6), (-3, 0, 9.0)), (tn + .1, (-3.2, -38, 9.4), (-2.6, 0, 9.2)), (tg, (.2, -50, 10.4), (.5, 0, 10.7)), (n, (.5, -48, 10.4), (.5, 0, 10.7))]); eye(p, z, (-3, 1, 8) if t < tg else (0, 4, 8))
    def lights(t):
        b = 0 if t < tn else 1 + 1.5 * math.exp(-5 * (t - tn)); on = flick(t, tg); rg(base=.55 + .3 * on, lamps=.1 + 1.1 * on, led=.25 + .8 * on, neon=.7, string=.15 + 1.1 * on); g1.data.energy = 9000 * (.5 + b); g2.data.energy = 11000 * (.35 + b); STATE['b'] = round(b, 3)
    UPD.append(lights)
    UPD.append(f)
SHOTS['phone'] = SHOTS.pop('phone_')

@shot
def party():
    """nobody celebrates alone: friends jump up behind the counter, and she blows out the candle"""
    rg = cafe(True, 1.2); fc = point((0, 8.5, 10.4), 1, '#FFA94D', 1.); CL = [spot((-22, -24, 32), (-4, 18, 8), 1, '#FF5F9A', 44, .7, 1.), spot((22, -24, 32), (4, 18, 8), 1, '#6F8BFF', 44, .7, 1.), spot((0, -30, 38), (0, 14, 8), 1, '#FFD27A', 40, .7, 1.)]; n = dur('party'); T0 = [rel('party', w) - .05 for w in ('nobody', 'celebrates')]; ta = rel('party', 'alone.') - .04; K = Cake(loc=(0, .5, 0), s=.54); G = giulia(hat=None); K2 = Confetti(ta, 150, ((-14, 14), (-6, 16), (16, 36)), 9); rubble(); F = [(pal(0, ORANGE), -8.4, 22, T0[0]), (pal(1, LOGO), 8.6, 22, T0[0] + .16), (pal(3, '#FFFFFF'), -4.6, 29, T0[1]), (pal(2, MINT), 4.9, 29, T0[1] + .14)]
    G.play(lambda t: (lambda k, b: dict(x=.2, y=17.5, z=FL + .6 + hops(t, [ta], 3, .5)['z'], lean=20 * b, nod=10 * b - 12 * k, mouth=.5 + .5 * k - .25 * b, brow=.4 + .6 * k, al=(-50, 14 + 110 * k, 90 - 60 * k), ar=(-50, 14 + 110 * k, 90 - 60 * k), turn=18 * math.sin(t * 6) * (T0[0] < t < ta - .4)))(io((t - ta) / .14), io((t - ta + .42) / .18) * (1 - io((t - ta + .06) / .12))))
    for i, (p, x, y, h) in enumerate(F): p.play(lambda t, i=i, x=x, y=y, h=h: {**cheer(t, 1, i * 1.3), 'x': x, 'y': y, 'z': FL - 24 * (1 - rise(t, h, .34)) + (3.4 if y > 25 else 0) + hops(t, [ta + .06 * i, ta + .6 + .05 * i], 2.6, .5)['z'], 'face': -1.6 * x})
    W = [(crew(1, .46), -8.2), (crew(3, .46), -5.9), (crew(0, .46), 5.9), (crew(2, .46), 8.2)]
    for i, (w, x) in enumerate(W): w.play(lambda t, i=i, x=x: {**cheer(t, .5 + .5 * io((t - ta) / .1), i * 1.7), 'x': x, 'y': -4 + .5 * (i in (0, 3)), 'face': -3 * x, **hops(t, [.1 + .13 * i, .72 + .13 * i, ta + .05 * i, ta + .55 + .05 * i], 1.4)})
    def f(t): K.flame(t, .8 if t < ta - .08 else 0, 120); K2.at(t); p, z = path(t, [(0, (-5, -46, 9), (0, 0, 8.8)), (T0[1], (-1.5, -56, 10.4), (0, 0, 10.0)), (ta, (0, -57, 10.6), (0, 0, 10.2)), (ta + .25, (.6, -64, 11), (0, 0, 11.6)), (n, (1, -62, 11), (0, 0, 11.6))]); eye(p, z, (0, 3, 9))
    def lights(t):
        on = flick(t, ta); dk = io((t - ta + .3) / .12) * (t < ta); q = max(0, t - ta); rg(base=.55 + .5 * on, lamps=(.3 + .1 * (t > T0[0]) + .1 * (t > T0[1])) * (1 - .6 * dk) * (t < ta) + 1.15 * on, led=.6 * (1 - .5 * dk) + .6 * on, neon=.9, string=.5 * (1 - .8 * dk) + 1.1 * on); fc.data.energy = 15000 * (1 - dk) * (t < ta) * (1 + .09 * math.sin(t * 23))
        for k, l in enumerate(CL): l.data.energy = 60000 * (t > ta) * (.55 + .45 * math.sin(q * 9 + k * 2.1)); l.location.x = [-22, 22, 0][k] + 6 * math.sin(q * 3 + k)
    UPD.append(lights)
    UPD.append(f)

@shot
def end():
    """the logo, the crew and their cake"""
    rg = cafe(True, 1.25, shelves=False); hl = spot((0, -26, 34), (0, 0, 2), 1, '#FFD9A0', 38, .7, 1.4); bl = point((0, 38, 17), 1, '#7F8CFF', 3.); L = coin(1.75, (0, 0, 0), (0, 0, 0), LOGO, '#FFFFFF'); K = Cake(loc=(0, 1, 0), s=.37); rubble(); n = dur('end'); W = [(crew(1, .44), -6.6, .5), (crew(3, .44), -4.5, -2), (crew(0, .44), 4.5, -2), (crew(2, .44), 6.6, .5)]; ls = at(  'birthday.', 24) - CUT['end'][0]
    for i, (w, x, y) in enumerate(W): w.play(lambda t, i=i, x=x, y=y: {**mix(dict(al=(0, 10, 16), ar=(0, 10, 16), nod=-4), {**cheer(t, 1, i)} if i in (0, 2) else dict(al=(-8, 12, 20), ar=(-14, 128 + 20 * math.sin(t * 9 + i), 30), nod=-6, mouth=.7, brow=.6, tilt=6), 1.), 'x': x, 'y': y, 'face': -2.4 * x, **hops(t, [.35 + .13 * i + 1.3 * k for k in range(5)], 1.1)})
    def f(t):
        s = max(.001, spring((t - .24) * 1.3)) if t > .24 else .001; L.scale = (s,) * 3; L.location = (0, -6, 16.55); L.rotation_euler = (0, 0, R(180 * (1 - eo((t - .24) / .6)) + 5 * math.sin(t * 1.4))); K.flame(t, .8, 60); u = eo(t / 1.2); eye((1.6 * (1 - u), -45 - 4 * u, 9.6), (0, 0, 9.6), (0, -1, 6))
    def lights(t):
        on = flick(t, .24); rg(base=.95, lamps=.55 + .5 * on, neon=.75, string=.4 + .8 * on); hl.data.energy = 52000 * on; bl.data.energy = 9000 * on
    UPD.append(lights)
    UPD.append(f)
if __name__ == '__main__': main()
