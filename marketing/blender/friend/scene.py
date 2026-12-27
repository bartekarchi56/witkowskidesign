# Bring a friend, both win: a customer with a superpower. Seven shots in the covers' studio, on twos, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 55] [--samples 10] [--from N --to N]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from studio import *
class Cape:
    """a cape in the wind: a small cloth moved by hand"""
    def __init__(c, m, nx=9, nz=16):
        c.nx, c.nz = nx, nz; me = bpy.data.meshes.new('cape'); me.from_pydata([(0, 0, 0)] * (nx * nz), [], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)]); c.o = bpy.data.objects.new('cape', me); bpy.context.collection.objects.link(c.o); add(c.o, m, sub=1); md = c.o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .08
        for p in me.polygons: p.use_smooth = True
    def at(c, t, wind=1.):
        STATE['cape'] = round(t, 3); k = 0
        for j in range(c.nz):
            v = j / (c.nz - 1)
            for i in range(c.nx):
                u = i / (c.nx - 1) * 2 - 1; w = v * wind; a = math.sin(t * 13 - v * 6.5 + u * .6); c.o.data.vertices[k].co = (u * (1.2 + .9 * v) + 5.6 * w ** 1.1, .95 + .5 * v + .55 * a * v + .25 * u * v, 5.75 - 5.0 * v * (1 - .62 * w) + .5 * a * w); k += 1
        c.o.data.update()

@shot
def power():
    """the best customer, cape in the wind (the crew holds the fan); her superpower: friends"""
    studio(BUTTER_); n = dur('power'); tf = rel('power', 'Friends.') - .05; cyl(3.0, 1.3, (0, -.6, .65), mat('#FFFFFF', .4, coat=.3), .15); cyl(3.3, .5, (0, -.6, .25), mat(LOGO, .4, coat=.3), .12)
    g = giulia(1.0); g.at(0, -.6, 1.3); C = Cape(mat('#E8403A', .7, sheen=.4)); C.o.parent = g.body; W = worker(1, -5.3, -3.4, 0, 60, .7); m = mat(ORANGE, .35, coat=.5); bl = group([group([ball(.8, (0, 0, .8), mat('#FFFFFF', .4), (.42, .12, 1))], (0, 0, 0), (0, R(120 * i), 0)) for i in range(3)])
    fan = group([torus(1.75, .16, (0, 0, 0), m, (pi / 2, 0, 0)), torus(1.75, .1, (0, .5, 0), m, (pi / 2, 0, 0)), ball(.34, (0, 0, 0), m), bl, tube([(0, .3, -1.7), (0, .3, -2.9)], .16, m)], (-3.6, -4.2, 3.0), (0, 0, R(62)))
    F = [(friend(i, .84), x, y, tf + d) for i, x, y, d in ((0, -4.7, 2.6, 0), (3, 4.7, 2.6, .06), (1, -2.6, 5.6, .13), (4, 2.6, 5.6, .18), (2, 0, 7.6, .24))]
    def f(t):
        g.stand(); g.body.rotation_euler = (R(-3), 0, 0); g.cheer(38, 38) if t < tf else g.cheer(38 + 100 * io((t - tf) / .15), 38 + 100 * io((t - tf) / .15)); g.head(nod=-10, turn=-10 + 6 * math.sin(t * 2), tilt=0); g.g.location.z = 1.3 + (g.jump(t, tf, 1.0, .32) if t > tf else 0); C.at(t); bl.rotation_euler = (0, t * 37, 0); W.arms(-52, -52, 8); W.head(nod=-8, turn=-20); W.body.rotation_euler = (R(-4 + 2 * math.sin(t * 30)), 0, 0)
        for i, (p, x, y, h) in enumerate(F): r = rise(t, h, .3); up = {2.6: 0, 5.6: 2.4, 7.6: 4.6}[y]; p.stand(); p.at(x, y, -11 + (11 + up) * r, -3 * x); p.cheer(140 + 14 * math.sin(t * 13 + i), 140 - 14 * math.sin(t * 13 + i)); p.head(nod=-8)
        u = io((t - tf + .1) / .35); q = min(1, t / tf); push(1, 1, b=(0, -44 - 2 * (1 - q) - 2 * u * q, 11 + .5 * u), aim2=(0, 0, 9.2 + .1 * u))
    UPD.append(f)

@shot
def share():
    """she shares her card, and out of one come two"""
    studio(MINT_); n = dur('share'); ts, t2 = rel('share', 'shares') - .05, rel('share', 'two.') - .06; A, B = Card(6.0, lambda t: 5), Card(6.0, lambda t: 0, 'marco'); g, m, w = giulia(.66), marco(.66), worker(2, 0, 0, s=.6)
    def f(t):
        u = rise(t, t2 - .1, .3); k = io((t - ts) / .3) * (t < t2); sh = .12 * k * math.sin(t * 45); A.g.location = (-3.45 * u + sh, .6, 6.4); B.g.location = (3.45 * u - sh + .25 * k, 1.5 - .9 * u, 6.4); A.g.rotation_euler = (R(-4), R(-3 * u - 2 * k), 0); B.g.rotation_euler = (R(-4), R(3 * u + 5 * k), 0)
        g.stand(); g.at(-4.7, -3.8, g.jump(t, t2, 1.1, .32), 22); g.cheer(24, 24 + 110 * io((t - ts) / .2)); g.head(nod=-8, turn=14); r = rise(t, t2 + .05, .3); m.stand(); m.at(4.7, -3.8, -8 + 8 * r, -18); m.cheer(130, 130); m.head(nod=-8)
        w.stand(); w.at(0, -3.4, w.jump(t, t2 - .12, 1.4, .34), 0); w.cheer(26 + 110 * io((t - ts) / .25), 26 + 110 * io((t - ts) / .25)) if t < t2 - .1 else w.cheer(92, 92); w.head(nod=-10, turn=8 * math.sin(t * 9) * (t < t2)); push(t, n)
    UPD.append(f)

@shot
def stamp():
    """his first visit: a stamp and one extra. and one extra for her"""
    studio(LILAC_); n = dur('stamp'); h1, h2, h3 = rel('stamp', 'visit?') + .05, rel('stamp', 'stamp.') + .05, rel('stamp', 'she.') + .05; M = Card(6.4, lambda t: (t >= h1) + (t >= h2), 'marco'); G = Card(6.4, lambda t: 5 + (t >= h3)); M.g.location, G.g.location = (-3.5, .6, 7.4), (3.5, .6, 7.4)
    st = stamper(M.r); ro = cyl(.07, 40, (0, 0, 20), mat('#7A5A3A', .8), 0); w = worker(0, 0, 0, s=.44); m, g = marco(.7), giulia(.7); H = [(h1, M, 0), (h2, M, 1), (h3, G, 5)]
    def pos(t):
        ks = [(-9, V((-9, -4, 22)))]
        for h, c, k in H: x, z = c.slot(k); q = V((c.g.location.x + x, .4, c.g.location.z + z)); ks += [(h - .13, q + V((0, -2.6, .3))), (h, q), (h + .07, q), (h + .17, q + V((0, -2.0, .3)))]
        ks.append((h + .62, q + V((1.5, -4, 17))))
        for (a, p), (b, q) in zip(ks, ks[1:]):
            if a <= t <= b: u = (t - a) / (b - a) if b - a < .3 else io((t - max(a, b - .6)) / min(b - a, .6)); return p.lerp(q, u)
        return ks[-1][1]
    def f(t):
        p = pos(t); v = (pos(t + .04) - pos(t - .04)) / .08; st.location = p; st.rotation_euler = (R(-max(-14, min(14, v.z * .5))), R(max(-16, min(16, v.x * .9))), 0); ro.location = (p.x, p.y - 1.4, p.z + 20.4); w.at(p.x + .1, p.y - 1.9, p.z - .4, 180); w.arms(-172, -172, 6); w.head(nod=-6)
        for i, l in enumerate(w.lg): l.rotation_euler = (R(-60 + 12 * math.sin(t * 11 + i * 2)), 0, 0)
        for q, x, hs, d in ((m, -3.6, (h1, h2), 1), (g, 3.6, (h3,), -1)):
            z = 0
            for h in hs:
                if t > h: z = q.jump(t, h + .06, 1.4, .34)
            q.stand(); q.at(x, -4.2, z, 14 * d); k = max(math.exp(-3 * (t - h)) * io((t - h) / .1) if t > h else 0 for h in hs); q.cheer(26 + 115 * min(1, k * 1.8), 26 + 115 * min(1, k * 1.8)); q.head(nod=-12, turn=(10 if d > 0 else 22 if t < h3 - .3 else 0) * (-1 if d < 0 else 1))
        sh = sum(.2 * math.exp(-13 * (t - h)) * math.cos(58 * (t - h)) for h in (h1, h2, h3) if t >= h); push(t, n); bpy.context.scene.camera.location.z += sh
    UPD.append(f)

@shot
def win():
    """bring a friend, both win: high five"""
    studio(BUTTER_); n = dur('win'); tb, tw = rel('win', 'Both') - .04, rel('win', 'win.') + .02; g, m = giulia(.98), marco(.98); D = [cup_disc(1.55, bg=LOGO, label='+1') for _ in (0, 1)]; K = Confetti(tw, 90, seed=3)
    def f(t):
        u = eo(t / .7); a = io((t - tw + .22) / .18); T = .5; j = tw - T * .5
        for p, s, inner in ((g, -1, 1), (m, 1, 0)):
            x = s * (9 - 5.6 * u); p.at(x + s * -.35 * a, -1, 0, -s * 50 * (1 - io((t - .55) / .2)))
            if t < .6: p.walk(x * 1.5, 34)
            else: p.stand()
            p.g.location.z = p.jump(t, j, 2.0, T) if t > j else 0; q = [26, 26]; q[inner] = 26 + 104 * a; q[1 - inner] = 26 + 60 * a; p.cheer(*q); p.head(nod=-6, turn=-s * 26)
        for d, s, t0 in zip(D, (-1, 1), (tb, tb + .1)): k = pop(t, t0); d.scale = (k,) * 3; d.location = (s * 3.4, 1.4, 12.0 + .25 * math.sin(t * 4 + s)); d.rotation_euler = (0, 0, R(160 * (1 - eo((t - t0) / .5))))
        K.at(t); push(t, n)
    UPD.append(f)

@shot
def chain():
    """he brings a friend, she brings a friend, they bring... oh"""
    studio(MINT_, 16); n = dur('chain'); f1 = rel('chain', 'friend.') - .05; f2 = rel('chain', 'friend.', f1 + .4) - .05; tb, to = rel('chain', 'bring...') - .06, rel('chain', 'oh.') - .12; rnd = random.Random(7)
    P = [(marco(.84), -2.2, -2, -9), (giulia(.84), 2.2, -2, -9), (friend(0, .82), -5.0, -1.4, f1), (friend(3, .82), 5.0, -1.4, f2)] + [(friend(i, .8), x, y, tb + d) for i, x, y, d in ((2, -3.4, 2.2, 0), (4, 3.4, 2.2, .07), (7, 0, 2.8, .13), (6, -7.4, 1.8, .18), (1, 7.4, 1.8, .22))]
    for j, y in enumerate((6.2, -5.2, -8.4, -11.6)):
        for i in range(8 - (j > 0)): x = (i - 3.5 + .5 * (j % 2)) * 3.2 + rnd.uniform(-.3, .3); P.append((friend(rnd.randrange(8), .78), x, y + rnd.uniform(-.4, .4), to + .03 + .5 * rnd.random() * (.4 + .2 * j)))
    w = worker(1, 0, 0, s=.74)
    def f(t):
        for i, (p, x, y, h) in enumerate(P):
            r = rise(t, h, .28); hop = 0
            if r >= 1 or t > h + .28: ph = (t * 2.1 + i * .37) % 1; hop = .55 * abs(math.sin(ph * pi)) * (1 if t > f1 else .4)
            p.stand(); p.at(x, y, -9 + 9 * r + hop + (1.4 * r if y > 5 else 0), max(-24, min(24, -2.4 * x))); e = io((t - h) / .2) if h > 0 else io((t - f1) / .2); p.cheer(24 + 112 * e + 9 * math.sin(t * 11 + i), 24 + 112 * e - 9 * math.sin(t * 11 + i)); p.head(nod=-7, tilt=5 * math.sin(t * 5 + i))
        r = rise(t, to + .55, .28); w.stand(); w.at(0, -16, -9 + 9 * r); w.cheer(150 + 12 * math.sin(t * 24), 150 - 12 * math.sin(t * 24)); w.head(nod=-8, turn=22 * math.sin(t * 9))
        u = io((t - to) / .7); push(1, 1, b=(0, -46.5 - 25 * u - 6.5 * io((t - f1 + .2) / .5) * (1 - u), 12.8 + 13 * u), aim2=(0, -3 * u, 9.5 + .4 * u))
    UPD.append(f)

@shot
def chairs():
    """you will need more chairs"""
    studio(LILAC_); n = dur('chairs'); C_ = [ORANGE, MINT, '#FFFFFF', PINK, '#FFCF4A']; T_ = []
    for i, (k, x0, y, v, c) in enumerate(((0, -7.5, -1.6, 7.6, 5), (3, -15.5, -2.6, 8.6, 4), (4, 9.5, 2.4, -7.0, 4))): T_.append((worker(k, 0, 0, s=.76), x0, y, v, [chair(C_[(j + i) % 5]) for j in range(c)]))
    def f(t):
        for i, (w, x0, y, v, S_) in enumerate(T_):
            x = x0 + v * t; w.at(x, y, 0, 62 if v > 0 else -62); w.walk(abs(x) * 1.55 + i, 36); w.arms(-168, -168, 8); w.head(nod=-6); a = 0; X, Z = x, 7.3 + w.body.location.z * .76
            for j, c in enumerate(S_): a += R(2.6 * math.sin(t * 9 + i * 2 - j * .5) - .5 * (1 if v > 0 else -1)); c.location = (X, y, Z); c.rotation_euler = (0, a, R(18 if v > 0 else -18)); X += .98 * math.sin(a); Z += .98 * math.cos(a)
        push(t, n)
    UPD.append(f)

@shot
def end():
    """the logo, the two friends and the crew"""
    studio(BUTTER_); L = coin(1.95, (0, 0, 0), (0, 0, 0), LOGO, '#FFFFFF'); W = [(worker(1, 0, 0, s=.54), -5.4), (giulia(.62), -1.7), (marco(.62), 1.7), (worker(3, 0, 0, s=.54), 5.4), (worker(0, 0, 0, s=.54), -3.6), (worker(4, 0, 0, s=.54), 3.6)]
    def f(t):
        s = pop(t, .26); L.scale = (s,) * 3; L.location = (0, 0, 17.2); L.rotation_euler = (0, 0, R(180 * (1 - eo((t - .26) / .5))))
        for i, (w, x) in enumerate(W): h = .5 + .13 * i + 1.12 * int(max(0, t - .5 - .13 * i) / 1.12); w.stand(); w.at(x, -1 - .9 * (abs(x) > 5) + 1.0 * (abs(x) == 3.6), w.jump(t, h, .9, .34), -4 * x); w.cheer(145, 24) if x < 0 else w.cheer(24, 145); w.head(nod=-8)
        push(0, 1)
    UPD.append(f)
if __name__ == '__main__': main()
