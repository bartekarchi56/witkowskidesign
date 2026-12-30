# "If I were a matcha café, every new customer would become my regular": the crew runs a matcha café. Sixteen shots, 30 pictures a second with motion blur, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 60] [--samples 14] [--from N --to N]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from tea import *
BIG = 3.05; FL = -10.; pop_ = lambda t, t0: max(.001, spring((t - t0) * 1.6)) if t > t0 else .001
def giulia(s=BIG): return Actor('#EE8F96', 2, '#15100E', 'bun', '#5A4636', short=False, trim='#FBF3E4', scale=s, seed=1)
PAL = [('#E9B44C', 0, '#8A4B2A', 'crop'), ('#B9C98C', 3, '#B5562B', 'long'), ('#D9805C', 1, '#1C1512', 'crop'), ('#F4EAD6', 2, '#15100E', 'crop'), ('#C96F6A', 1, '#1C1512', 'bun'), ('#F2C6BE', 0, '#3A2416', 'long')]
def pal(i, s=BIG): c, t, h, k = PAL[i]; return Actor(c, t, h, k, '#5A4636', short=i % 2 == 0, trim='#FBF3E4', scale=s * .97, seed=i * 2 + 5)
HOLD = dict(al=(-50, -9, 62), ar=(-50, -9, 62))
def held(p, g, z=2.15, y=-2.15, s=1.): g.parent = p.torso; g.location = (0, y, z); g.scale = (s,) * 3; return g
def device(fn, loc, s=6.6, tilt=-6, turn=0, emit=1.):
    """a phone standing in an oak stand"""
    wd = wood('#B98A55', '#DDBD8E'); return group([group(phone(fn, emit), (0, 0, .83), (R(tilt), 0, 0)), box((.95, .5, .13), (0, .02, .065), wd, .035), box((.8, .1, .16), (0, -.17, .16), wd, .03)], loc, (0, 0, R(turn)), s)
def qstand(loc, turn=0, s=3.6):
    wd = wood('#B98A55', '#DDBD8E', axis='Z'); return group([box((1.62, .12, 2.14), (0, 0, 1.24), wd, .05), rquad(1.46, 1.95, .04, (0, -.066, 1.24), pic('matcha-stand', paper=True, rough=.4)), box((1.8, .75, .22), (0, 0, .11), wd, .06)], loc, (0, 0, R(turn)), s)
def dress(l=True, r=True):
    if l: tin((-10.6, 5.5, 0), DEEP, 1.5)
    if r: mochi((10.2, 4.5, 0), 1.25)
def turnfoam(f, a): f.rotation_euler = (0, 0, a)
def lin_(t, a, b): return max(0., min(1., (t - a) / (b - a)))

@shot
def swirl():
    """the crew rides a whisk round a giant bowl of matcha"""
    rg = tea('day'); n = dur('swirl'); B, fo = chawan('#F1EBDA', LEAF, 7.6); S_ = .64 * 7.6; C = chasen(); C.scale = (3.5,) * 3; A = crew(1, .42); D, E_ = crew(3, .42), crew(0, .42); RN = [torus(1.0, .36, (0, 0, 0), mat(c, .3, coat=.8)) for c in (BLUSH, '#FBF6E6')]; dress(False, False); mochi((11.4, 9, 0), 1.2); tin((-11.8, 8, 0), DEEP, 1.6); rp = []
    for k in range(3): q = torus(1, .035, (0, 0, S_ + .02), mat('#D5E5A0', .4)); rp.append(q)
    w = 3.1; ph = lambda t: -1.9 + w * t
    def wk(t): a = ph(t); return V((2.1 * math.cos(a), 1.9 * math.sin(a), 2.9)), (R(-9 * math.sin(a)), R(9 * math.cos(a)), a * 1.5)
    def top(t): p, r = wk(t); a = ph(t); d = V((math.sin(R(9)) * math.cos(a), math.sin(R(9)) * math.sin(a), math.cos(R(9)))); return p + d * 10.45
    A.play(lambda t: dict(x=top(t).x, y=top(t).y, z=top(t).z - .1, face=22 * math.sin(ph(t)), side=11 * math.cos(ph(t) + .5), lean=-8 * math.sin(ph(t)), al=(-6, 92 + 16 * math.sin(t * 7), 12), ar=(-6, 92 - 16 * math.sin(t * 7), 12), ll=(-14, 20), lr=(14, 20), lift=-.12, mouth=.9, brow=.9, nod=-6))
    def ring(t, k): a = ph(t) * .62 + 2.4 + k * pi; return 5.0 * math.cos(a), 4.7 * math.sin(a), a
    for k, p in enumerate((D, E_)): p.play(lambda t, k=k: dict(x=ring(t, k)[0], y=ring(t, k)[1], z=S_ - 1.15 + .12 * math.sin(t * 8 + k * 2), face=34 * math.cos(ring(t, k)[2]) , side=6 * math.sin(t * 6 + k), **{q: v for q, v in cheer(t, .85, k * 2).items() if q not in ('side',)}))
    def f(t):
        C.location, C.rotation_euler = wk(t); turnfoam(fo, ph(t) * .45)
        for k, o in enumerate(RN): x, y, _ = ring(t, k); o.location = (x, y, S_ + .2 + .12 * math.sin(t * 8 + k * 2)); o.rotation_euler = (R(5 * math.sin(t * 6 + k)), R(5 * math.cos(t * 5 + k)), 0)
        for k, o in enumerate(rp): u = (t * 1.5 + k / 3) % 1; o.scale = (1.4 + 3.8 * u, 1.4 + 3.8 * u, .8 * (1 - u) + .02)
        p, q = path(t, [(0, (-7, -51, 24), (-.4, 0, 11.2)), (n, (2.5, -54, 21), (0, 0, 11.6))]); eye(p, q, (0, -4, 6))
    UPD.append(lambda t: rg(base=1, sun=1 + .15 * math.sin(t * 2.4), lamps=.8 + .2 * io(t / .5))); UPD.append(f)

@shot
def new():
    """every new customer: they pop up one after another, each with an iced matcha"""
    rg = tea('day'); n = dur('new'); T0 = [rel('new', w) - .1 for w in ('every', 'new', 'customer', 'become')]; tr = rel('new', 'regular.') - .04; gl = latte(); ps = [(giulia(), 0, 20, T0[0] - .15), (pal(0), -8.4, 23, T0[1]), (pal(1), 8.4, 23, T0[2]), (pal(2), -4.4, 28, T0[3]), (pal(5), 4.6, 28, T0[3] + .1)]; Pt = Petals(46, burst=tr, seed=3); W = [crew(i, .44) for i in (1, 3, 0, 2)]
    for i, (p, x, y, h) in enumerate(ps):
        held(p, gl if i == 0 else copy(gl, (0, 0, 0)), 1.95, -2.2, 1.55)
        p.play(lambda t, i=i, x=x, y=y, h=h: {**HOLD, 'x': x, 'y': y, 'z': FL - 24 * (1 - rise(t, h, .34)) + (3.4 if y > 25 else 0) + hops(t, [tr + .04 * i], 1.8)['z'], 'face': -1.5 * x, 'tilt': 7 * math.sin(t * 5 + i), 'side': 3 * math.sin(t * 5 + i), 'mouth': .8 * (t > tr) + .35 * (h < t < h + .5), 'brow': .8, 'nod': -2})
    for i, w in enumerate(W): w.play(lambda t, i=i: {**mix(dict(al=(-10, 30, 40), ar=(-10, 60 + 60 * io((t - T0[min(3, i)]) / .2), 30), nod=-14, turn=[16, 8, -8, -16][i], mouth=.4, brow=.7), cheer(t, 1, i), io((t - tr) / .12)), 'x': [-5.6, -3.4, 3.4, 5.6][i], 'y': -4 + .6 * (i in (0, 3)), 'face': [20, 12, -12, -20][i], **hops(t, [T0[min(3, i)], tr + .05 * i], 1.4)})
    def f(t): Pt.at(t); p, q = path(t, [(0, (1, -44, 9.4), (0, 0, 9.4)), (T0[3], (-1, -54, 10.6), (0, 0, 10)), (n, (.6, -60, 11.6), (0, 0, 11))]); eye(p, q, (0, 13, 9))
    UPD.append(lambda t: rg(lamps=.7 + .5 * flick(t, tr))); UPD.append(f)

@shot
def sift():
    """here's how: matcha snows into the bowl"""
    rg = tea('day', shelves=False); n = dur('sift'); B, _ = chawan(BLUSH, None, 3.2, False); W = crew(2, .4), crew(1, .4); sv = group([torus(1, .09, (0, 0, .3), mat('#D9DCE4', .2, 1.)), lathe([(.97, .3), (.93, .05), (.8, -.12), (0, -.2)], (0, 0, 0), mat('#C9CED6', .35, .7, alpha=.55), 64), powder((0, 0, .02), .78, .5)], (0, 0, 0), (0, 0, 0), 2.9); r = random.Random(4); g = ball(.055, (0, 0, -99), mat('#9CC04A', .95), seg=6); K = [(inst(g, (0, 0, -99), s=r.uniform(.5, 1.5)), 2.3 * math.sqrt(r.random()), r.uniform(0, 6.3), r.random(), r.uniform(.5, .8)) for _ in range(1100)]; pl = powder((0, 0, .85), 2.45, 1.6); bm = spot((-14, -8, 34), (0, 0, 4), 1, '#FFF2C8', 26, .8, 1.); tin((-4.9, .2, 0), DEEP, 1.05); tin((4.9, .2, 0), CLAY, 1.05); dress(False); sc = tube([(-3.4, 0, .12), (0, 0, .22), (3.0, 0, .3), (3.7, 0, .65)], [.12, .14, .3, .26], wood('#C99B58', '#E8C688')); sc.location = (-1.5, -8.2, 0); powder((3.6, -8.1, 0), 1.2, .5)
    SH = lambda t: .42 * math.sin(t * 17); H = 3.2
    for i, w in enumerate(W): w.play(lambda t, i=i: dict(x=[-4.75, 4.75][i] + .35 * SH(t), y=.2, z=H, face=[34, -34][i], al=(-116, -4 + 14 * i, 12), ar=(-116, 10 - 14 * i, 12), nod=-6, lean=8, side=5 * math.sin(t * 17), mouth=.5, brow=.7))
    def f(t):
        sv.location = (SH(t), 0, 7.35 + .1 * math.sin(t * 34)); u = min(1, .25 + .75 * t / n); pl.scale = (.55 + .45 * u, .55 + .45 * u, u)
        for o, d, a, h, v in K: k = (t / v + h) % 1; o.location = (d * math.cos(a) * (1 - .1 * k) + SH(t - k * v) * (1 - k), d * math.sin(a), 6.8 - 5.0 * k ** 1.7)
        p, q = path(t, [(0, (-5, -44, 12), (0, 0, 7.6)), (n, (2.5, -49, 12), (0, 0, 7.8))]); eye(p, q, (0, -2, 5))
    UPD.append(lambda t: (rg(base=.72, sun=.75, lamps=.7), setattr(bm.data, 'energy', 60000 * io(t / .4)))); UPD.append(f)

@shot
def scan():
    """they scan one code"""
    rg = tea('day'); n = dur('scan'); b = rel('scan', 'code,') + .22; qstand((-3.0, 5, 0), 8, 4.3); D = device(S.scan('matcha', b), (0, 0, 0), 5.9, turn=-14); A, C = crew(0, .44), crew(3, .44); fl = point((1.5, -4, 9), 1, '#E8FFC0', 1.2); dress(False)
    X = lambda t: 13 - 10.1 * eo((t + .12) / .5, 2.4)
    A.play(lambda t: mix(dict(x=X(t) + 4.6, y=-.6, face=-80, **{k: v for k, v in run(X(t) * 1.5, .8).items() if k in ('ll', 'lr', 'lift')}, lean=22, al=(-92, 8, 8), ar=(-92, 8, 8), nod=-12), dict(x=X(t) + 2.2, y=-5.2, face=-30, **{k: v for k, v in cheer(t, .9).items()}), io((t - .45) / .3)))
    C.play(lambda t: {**dict(x=-4.6, y=-3.6, face=30, al=(-10, 20, 30), ar=(-60, 40, 14), nod=-8, brow=.8, mouth=.6, turn=10), **hops(t, [b], 1.6)})
    def f(t): D.location = (X(t), 0, 0); p, q = path(t, [(0, (-3, -54, 10), (-.6, 0, 8)), (n, (.8, -51, 9.6), (.1, 0, 7.8))]); eye(p, q, (0, 1, 6)); fl.data.energy = 26000 * math.exp(-7 * max(0, t - b)) * (t > b); STATE['f'] = round(fl.data.energy, 1)
    UPD.append(lambda t: rg(lamps=.9)); UPD.append(f)

@shot
def phone_():
    """and my card is in their phone. No app: the app icon gets the boot"""
    n = dur('phone'); rg = tea('day', shelves=False); tc = rel('phone', 'card') - .3; ta = rel('phone', 'No') - .02; D = device(S.slide_in('matcha', tc, tc + .42), (0, 3, 0), 7.4); A, B = crew(1, .46), crew(4, .46); sl = area((0, 1, 8), (0, -20, 5), 5, 1, '#F6FBE8', 9)
    im = Image.new('RGB', (500, 500), '#E9E4D6'); d = ImageDraw.Draw(im); d.text((250, 250), 'APP', font=ui.F('k', 190), fill='#8C8576', anchor='mm'); im.save(f'{TEX_}/app.png'); I = group([box((3, 1.1, 3), (0, 0, 0), mat('#E9E4D6', .4, coat=.4), .5), rquad(2.3, 2.3, .4, (0, -.56, 0), pic('app', paper=True))]); Pt = Petals(30, burst=tc + .5, seed=8)
    A.play(lambda t: {**mix(dict(nod=-18, turn=24, al=(-14, 14, 60), ar=(-14, 14, 60), brow=.8), cheer(t, .9), io((t - tc - .3) / .15)), 'x': -4.9, 'y': -1.6, 'face': 14, **hops(t, [tc + .35], 1.6)})
    B.play(lambda t: {**mix(mix(dict(nod=-18, turn=-24, al=(-14, 14, 60), ar=(-14, 14, 60), brow=.8), dict(face=60, lean=-10, al=(20, 40, 20), ar=(20, 40, 20), brow=-.4, lr=(34, 40)), io((t - ta + .45) / .2)), dict(face=60, lean=-16, al=(30, 60, 20), ar=(-40, 60, 20), lr=(-84, 4), mouth=.8, brow=.6), io((t - ta + .06) / .08) * (1 - io((t - ta - .3) / .2))), 'x': 3.4 - 2.6 * io((t - ta + .85) / .3) + .9 * io((t - ta + .2) / .2), 'y': -2.4 - 4.2 * io((t - ta + .85) / .3)})
    def f(t):
        Pt.at(t); s = max(0, t - ta); a = io((t - ta + .75) / .3); I.location = (4.5 + 24 * s, -6.6, 1.5 + 9 * (1 - a) * (t < ta) + 15 * s - 22 * s * s); I.rotation_euler = (0, s * 11, 0); hide(I, a <= 0); p, q = path(t, [(0, (-4, -46, 9.4), (0, 0, 8.4)), (tc + .4, (0, -52, 10), (0, 0, 8.8)), (ta - .4, (.4, -53, 10), (.5, 0, 8.8)), (n, (1, -54, 10), (.8, 0, 8.8))]); eye(p, q, (0, 1, 6))
    def lights(t): u = math.exp(-3 * max(0, t - tc - .4)) * (t > tc + .4); sl.data.energy = 700 + 5200 * u; rg(base=.9, lamps=.8 + .3 * u)
    UPD.append(lights); UPD.append(f)
SHOTS['phone'] = SHOTS.pop('phone_')

@shot
def pour():
    """first matcha: green runs into milk over ice"""
    rg = tea('day'); n = dur('pour'); s = 8.4; G = latte(.0, False, False); G.scale = (s,) * 3; G.location = (0, 0, 0); mk = lathe([(0, .06), (.262, .06), (.27, .1), (.27 + .06 * .5, .5), (0, .505)], (0, 0, 0), mat(MILK, .3, coat=.4), 64); mk.scale = (s,) * 3; z0 = .5; mt = lathe([(.30, 0), (.302, .02), (.33, .38), (0, .382)], (0, 0, 0), ramp([(0, '#EFF0CC'), (.05, '#C9D98F'), (.14, '#93B64A'), (.38, '#6F9A33')], .07, 6.), 64)
    st = tube([(0, 0, 0), (.06, 0, 5), (-.05, 0, 10), (.0, 0, 16)], [.42, .34, .36, .44], mat('#7DA63A', .12, coat=1.)); A, B, D = crew(0, .44), crew(3, .44), crew(4, .44); mochi((9.8, 3, 0), 1.3); tin((-9.8, 5, 0), DEEP, 1.5)
    A.play(lambda t: {**cheer(t, .95), 'x': -4.7, 'y': -3, 'face': 22, **hops(t, [.1, .7], 1.3)}); B.play(lambda t: {**cheer(t, .9, 2), 'x': 4.7, 'y': -3.2, 'face': -22, **hops(t, [.35, .95], 1.3)})
    def f(t): u = .12 + .88 * io((t + .15) / (n + .1)); mt.location = (0, 0, z0 * s); mt.scale = (s, s, s * u); st.location = (0, 0, (z0 + .37 * u) * s); st.scale = (1 + .12 * math.sin(t * 31), 1 + .12 * math.sin(t * 27), 1); D.g.hide_render = True; p, q = path(t, [(0, (-3, -51, 13), (0, 0, 8.4)), (n, (1.6, -46, 12), (0, 0, 8))]); eye(p, q, (0, -2, 6))
    D.pose(dict(z=-60)); UPD.append(lambda t: rg(sun=1.1, lamps=.9)); UPD.append(f)

@shot
def stamp():
    """first stamp: one of them rides the stamp down onto the card"""
    rg = tea('day'); n = dur('stamp'); th = rel('stamp', 'stamp,') + .1; W0, H0 = 9.6, 12.2; c0, c1 = S._card('matcha', 0), S._card('matcha', 1); pts, r = ui.slots(8, 900, 390); sx, sz = ((pts[0][0] + 30) / 960 - .5) * W0, (.5 - pts[0][1] / 1220) * H0; sr = r / 960 * W0; TL = -56; D = group([box((W0 + .5, .4, H0 + .5), (0, .24, 0), mat('#F8F3DF', .4, coat=.4), .12), rquad(W0, H0, .54, (0, 0, 0), pic(lambda t: c1 if t > th - .02 else c0, paper=True, rough=.3))], (0, 1.4, 4.4), (R(TL), 0, 0)); box((W0 - 1, 1.2, 7), (0, 5.4, 3.4), wood('#B98A55', '#DDBD8E'), .2)
    wd = wood('#A8743F', '#D3A468', axis='Z'); st = group([lathe([(0, 0), (sr, 0), (sr, .5), (sr * .8, .8), (.62, 1.3), (.5, 2.2), (.8, 2.9), (.86, 3.3), (.6, 3.7), (0, 3.8)], (0, 0, 0), wd, sub=1), cyl(sr * 1.01, .22, (0, 0, .1), mat(LEAF, .5), .04)]); e = empty((0, 0, 0), (pi / 2, 0, 0)); e.parent = D; st.parent = e; J = crew(1, .44); J.g.parent = e; A, B = crew(3, .44), crew(2, .44); rip = torus(1, .1, (0, 0, 0), mat('#D5E5A0', .4, emit=.3)); rip.parent = e; Pt = Petals(26, burst=th, seed=12)
    def hz(t): return 15 * (1 - lin_(t, th - .34, th) ** 2) if t < th else 3.1 * io((t - th - .28) / .4) + .25 * math.sin(t * 5) * io((t - th - .5) / .3)
    sq = lambda t: 1 - .16 * math.exp(-10 * (t - th)) * math.cos(24 * (t - th)) if t > th else 1.06
    J.play(lambda t: dict(x=sx + 4.6 * io((t - th - .28) / .4), y=sz - 5.2 * io((t - th - .28) / .4), z=hz(t) + 3.75 * sq(t), face=0, pitch=0, sq=sq(t), al=(-8, 150 if t < th else 96, 12), ar=(-8, 150 if t < th else 96, 12), mouth=.95, brow=1, nod=10, ll=(-20, 34), lr=(8, 34), lift=-.2))
    for i, w in enumerate((A, B)): w.play(lambda t, i=i: {**mix(dict(nod=-22, al=(-20, 30, 70), ar=(-20, 30, 70), brow=1, mouth=.5), cheer(t, 1, i), io((t - th) / .12)), 'x': [-5.0, 5.0][i], 'y': -7.4, 'face': [24, -24][i], **hops(t, [th + .02 + .06 * i, th + .75 + .06 * i], 1.7)})
    def f(t): Pt.at(t); st.location = (sx + 4.6 * io((t - th - .28) / .4), sz - 5.2 * io((t - th - .28) / .4), hz(t)); k = sq(t); st.scale = (1 / math.sqrt(k), 1 / math.sqrt(k), k); u = lin_(t, th, th + .4); rip.location = (sx, sz, .12); rip.scale = (sr * (1 + 1.6 * eo(u)),) * 2 + (1 - u + .01,); hide(rip, not 0 < u < 1); p, q = path(t, [(0, (-2, -50, 25), (0, 0, 7.4)), (th, (0, -52, 26), (0, 0, 7.6)), (n, (-.6, -46, 23.5), (-.3, 0, 7.2))]); eye(p, q, (0, -1, 5))
    UPD.append(lambda t: rg(lamps=.7 + .5 * flick(t, th))); UPD.append(f)

@shot
def slow():
    """slow afternoon: everybody naps, then every matcha counts twice"""
    rg = tea('gold', shelves=False); n = dur('slow'); te = rel('slow', 'every') - .1; t1, t2 = rel('slow', 'counts') + .05, rel('slow', 'twice.') + .02; g, at_ = clock((-9.6, 4, 4.9), 4.3); [setattr(o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', lin('#5E8048')) for o in g.children[:1]]; K = cat((-7.6, -4.8, 0), 14, 1.35); B, fo = chawan('#F1EBDA', LEAF, 3.4); Z = [crew(3, .44), crew(0, .44), crew(1, .44)]; S1, S2 = seal(2.35), seal(2.35); x2 = big_('x2', 3.0, '#FBF6E6', .3); x2.data.body = '×2'; x2.data.materials.clear(); x2.data.materials.append(mat(DEEP, .35, coat=.6)); sp = spot((10, -24, 30), (3.4, 0, 6), 1, '#FFD590', 34, .7, 1.2); X = 3.6; Pt = Petals(18, burst=t2, seed=2)
    Z[0].play(lambda t: {**mix(dict(x=-11.9, y=-3.8, face=20, side=8, tilt=16, nod=16, shut=1, al=(-10, 8, 20), ar=(-10, 8, 20), lift=.05 * math.sin(t * 2.4)), dict(x=-11.9, y=-3.8, face=40, nod=-6, brow=1, mouth=.6, al=(-20, 40, 70), ar=(-20, 40, 70)), io((t - te) / .25))})
    for i, (w, x, f_) in enumerate(((Z[1], X - 4.7, 26), (Z[2], X + 4.7, -26))): w.play(lambda t, i=i, x=x, f_=f_: {**mix(dict(nod=20, tilt=[-14, 14][i], shut=1, al=(-6, 8, 14), ar=(-6, 8, 14), lean=5 + 2 * math.sin(t * 2.2 + i)), cheer(t, 1, i), io((t - te - .1 - .08 * i) / .2)), 'x': x, 'y': -3.2, 'face': f_, **hops(t, [te + .05 + .08 * i, t1 + .03, t2 + .03], 1.6)})
    def f(t):
        Pt.at(t); at_(14.9 + .1 * eo(t / te)); K.scale = (1.35, 1.35, 1.35 * (1 + .035 * math.sin(t * 2.6))); b = fall_(t, te + .15, 14, .0, .4); B.location = (X, .4, b if b is not None else -99); k = 1 - .14 * math.exp(-9 * (t - te - .15)) * math.cos(20 * (t - te - .15)) if t > te + .15 else 1; B.scale = (3.4 / math.sqrt(k), 3.4 / math.sqrt(k), 3.4 * k); turnfoam(fo, t * .6)
        for o, h, x, a in ((S1, t1, X - 2.55, -7), (S2, t2, X + 2.55, 7)): s = pop_(t, h - .05); o.scale = (s,) * 3; o.location = (x, .6, 6.3 + .12 * math.sin(t * 4 + x)); o.rotation_euler = (R(-4), R(a), R(40 * (1 - eo((t - h) / .5))))
        s = pop_(t, t2 + .12); x2.scale = (s,) * 3; x2.location = (X, .2, 10.7); p, q = path(t, [(0, (-9.6, -36, 7.4), (-8.4, 0, 6.4)), (te - .25, (-8.6, -37, 7.6), (-7.6, 0, 6.6)), (te + .35, (X - 1, -50, 9.8), (X - .1, 0, 8.4)), (n, (X, -48, 9.6), (X, 0, 8.2))]); eye(p, q, (q[0], -2, 4))
    def lights(t): sp.data.energy = 36000 * io((t - te) / .3); rg(base=.9, lamps=.35 + .7 * flick(t, te), sun=1)
    UPD.append(lights); UPD.append(f)
def fall_(t, t0, z0, z1, T=.34, b=.5):
    u = (t - t0 + T) / T
    if u < 0: return None
    if u < 1: return z1 + (z0 - z1) * (1 - u * u)
    e = (t - t0) / .2; return z1 + (b * 4 * e * (1 - e) if e < 1 else 0)

@shot
def friend():
    """she brings a friend: a stamp on both cards"""
    rg = tea('day', wall='#EBC9BE'); n = dur('friend'); tf, ts, tb = rel('friend', 'friend?') - .22, rel('friend', 'stamp') - .1, rel('friend', 'both') - .02; G, F_ = giulia(), pal(0); gl = latte(); held(G, gl, 1.95, -2.2, 1.55); held(F_, copy(gl, (0, 0, 0)), 1.95, -2.2, 1.55); P1 = device(S.stamps('matcha', 4, [tb]), (-4.6, 1.5, 0), 5.1, turn=7); P2 = device(S.stamps('matcha2', 0, [ts, tb]), (4.6, 1.5, 0), 5.1, turn=-7); A, B = crew(1, .44), crew(4, .44); l1, l2 = (area((x, -.6, 5.6), (x * .7, -20, 6), 3, 1, '#F6FBE8', 6) for x in (-4.6, 4.6))
    G.play(lambda t: {**HOLD, 'x': -4.8 - 1.0 * io((t - tf) / .3), 'y': 19, 'z': FL + .4 * abs(math.sin(t * 5)) + hops(t, [tb + .02], 2.2)['z'], 'face': 10 + 14 * io((t - tf + .3) / .3) * (1 - io((t - tf - .8) / .4)), 'turn': 20 * io((t - tf + .3) / .3) * (1 - io((t - tb + .2) / .3)), 'side': 3 * math.sin(t * 5), 'mouth': .8 * (t < tf + .2) + .8 * (t > tb), 'brow': .8})
    F_.play(lambda t: {**HOLD, 'x': 5.4 + 13 * (1 - eo((t - tf + .15) / .5)), 'y': 19.4, 'z': FL + .9 * abs(math.sin(t * 8)) * (t < tf + .4) + hops(t, [tb + .1], 2.2)['z'], 'face': -30 + 18 * io((t - tf - .3) / .3), 'turn': -16 * (1 - io((t - ts + .2) / .3)), 'side': -3 * math.sin(t * 5), 'mouth': .8 * (t > ts), 'brow': .8})
    for i, w in enumerate((A, B)): w.play(lambda t, i=i: {**mix(dict(al=(-14, 16, 50), ar=(-14, 16, 50), nod=-10, turn=[24, -24][i] * (t > .2), brow=.6, mouth=.3), dict(al=(-14, 20 + 112 * (i == 1), 14), ar=(-14, 20 + 112 * (i == 0), 14), side=[7, -7][i], mouth=.9, brow=1, nod=-8), io((t - tb + .06) / .14)), 'x': [-1.35, 1.35][i], 'y': -4.6, 'face': [12, -12][i], **hops(t, [ts, tb + .02, tb + .75], 1.7)})
    def f(t): P2.location.x = 4.6 + 12 * (1 - eo((t - tf) / .45)); p, q = path(t, [(0, (-5, -48, 9.6), (-2.4, 0, 9.4)), (tf + .3, (0, -56, 10.4), (0, 0, 9.8)), (n, (.4, -52, 10), (0, 0, 9.4))]); eye(p, q, (0, 4, 7))
    def lights(t): l1.data.energy = 5000 * math.exp(-4 * max(0, t - tb)) * (t > tb); l2.data.energy = 5000 * sum(math.exp(-4 * (t - h)) for h in (ts, tb) if t > h); STATE['l'] = round(l2.data.energy); rg(lamps=.7 + .5 * flick(t, tb))
    UPD.append(lights); UPD.append(f)

@shot
def bday():
    """birthday: a matcha crêpe cake, one candle, and the matcha is on me"""
    rg = tea('dusk', .5, shelves=False); n = dur('bday'); ti = rel('bday', 'birthday?') + .02; tm = rel('bday', 'matcha') - .05; to = rel('bday', 'me.') - .04; o = [lathe([(0, 0), (2.2, 0), (2.3, .15), (.8, .5), (.7, 1.2), (3.9, 1.5), (4.3, 1.65), (4.25, 1.78), (0, 1.7)], (0, 0, 0), mat('#F6F1E4', .2, coat=.8), 96, sub=1)]; r = random.Random(3)
    for k in range(17): q = 3.35 + r.uniform(-.06, .06); o.append(lathe([(0, 0), (q, 0), (q + .07, .1), (q, .2), (0, .2)], (r.uniform(-.04, .04), r.uniform(-.04, .04), 1.78 + .215 * k), mat(['#86A84A', '#F7F1DC'][k % 2], .75, sss=.05), 72, lambda a, t, k=k: 1 + .008 * math.sin(5 * a + k)))
    zt = 1.78 + .215 * 17; o += [lathe([(0, .1), (2.6, .08), (3.36, .0)], (0, 0, zt - .02), mat('#7C9F3E', .98, bump=.7, bscale=5), 72)]; be = berry(.62)
    for k in range(9): a = 2 * pi * k / 9; o.append(copy(be, (2.5 * math.cos(a), 2.5 * math.sin(a), zt + .02), (R(8 * math.sin(k)), R(8 * math.cos(k)), k)))
    hide(be, True); be.location = (0, 0, -99); cd = [cyl(.26, 2.6, (0, 0, 1.3), mat('#FBF6E6', .4, coat=.4), .05), tube([(0, 0, 2.55), (.04, 0, 2.95)], .045, mat('#2A2020', .8))]; fl = group([lathe([(0, 0), (.3, .22), (.38, .55), (.22, 1.1), (.07, 1.6), (0, 1.8)], (0, 0, 0), mat('#FFA726', .3, emit=5.), sub=1), ball(.2, (0, -.24, .42), mat('#FFF3C0', .3, emit=8.), (1, .8, 1.7), 20)], (.04, 0, 2.8)); o.append(group(cd + [fl], (0, 0, zt))); CK = group(o, (0, 1.5, 0), (0, 0, 0), 1.12); fk = point((-5, 8, 13), 1500, '#FFD2A8', 3.); L_ = point((-.4, -.6, 11.4), 1, '#FFB45C', .7); G = giulia(); W = [crew(i, .44) for i in (3, 0, 1, 2)]; gl = latte(); gl.scale = (4.4,) * 3; hs = spot((0, -24, 24), (0, -4, 3), 1, '#FFDCA6', 26, .8, 1.); Pt = Petals(44, burst=to, seed=6)
    G.play(lambda t: dict(x=.0, y=19, z=FL + hops(t, [to], 2.)['z'], face=0, al=(-30, 12, 104 + 6 * math.sin(t * 9)) if t < tm else (-26, 16, 60), ar=(-30, 12, 104 + 6 * math.sin(t * 9)) if t < tm else (-26, 16, 60), nod=8, tilt=8 * math.sin(t * 3.4), mouth=.85 * (t > ti + .1) * (t < tm) + .8 * (t > to), brow=1))
    gx = lambda t: -13 + 10.0 * eo((t - tm + .35) / .7, 2.4)
    for i in (0, 1): W[i].play(lambda t, i=i: mix(dict(x=gx(t) - 2.6 - 1.0 * i, y=-5.2 + [-.6, .9][i], face=80, **{k: v for k, v in run(gx(t) * 1.6 + i, .8).items() if k in ('ll', 'lr', 'lift')}, lean=22, al=(-92, 8, 8), ar=(-92, 8, 8), nod=-14, mouth=.4), {**cheer(t, 1, i), 'x': gx(t) - 1.9 + 3.9 * i, 'y': -6.0, 'face': 10, **hops(t, [to + .05 * i], 1.6)}, io((t - to + .1) / .25)))
    for i in (2, 3): W[i].play(lambda t, i=i: {**mix(dict(al=(-30, 20, 96), ar=(-30, 20, 96), nod=-14, turn=-20, brow=1, mouth=.4), cheer(t, .95, i), io((t - ti - .05) / .2)), 'x': [0, 0, 2.9, 5.0][i], 'y': [0, 0, -6.0, -4.2][i], 'face': -22, **hops(t, [ti + .06 * i, to + .05 * i], 1.4)})
    def f(t):
        Pt.at(t); k = io((t - ti) / .12); q = 1 + .09 * math.sin(t * 23) + .06 * math.sin(t * 41); hide(fl, k < .02); fl.scale = (max(.01, k * (2 - q)), max(.01, k * (2 - q)), max(.01, k * q)); fl.rotation_euler = (R(4 * math.sin(t * 9)), R(5 * math.sin(t * 13)), 0); L_.data.energy = 6200 * k * q; hs.data.energy = 30000 * io((t - tm + .2) / .4); STATE['fl'] = round(k * q + t * .001, 3); gl.location = (gx(t), -5.0, 0); p, z = path(t, [(0, (3.4, -47, 11), (.3, 0, 9.4)), (ti + .5, (1, -52, 11), (0, 0, 9.4)), (n, (-.8, -54, 10.8), (-.2, 0, 9.2))]); eye(p, z, (0, -1, 6))
    UPD.append(lambda t: rg(base=1.05, lamps=.45 + .5 * flick(t, to), win=.9)); UPD.append(f)

DAYS = {}
def day_(d):
    if d not in DAYS:
        im = Image.new('RGB', (900, 1000), '#FBF6E6'); q = ImageDraw.Draw(im); q.rectangle((0, 0, 900, 230), fill='#44702F'); q.text((450, 118), 'GIORNO' if IT else 'DAY', font=ui.F('k', 150), fill='#F8F3DF', anchor='mm'); q.text((450, 620), str(d), font=ui.F('k', 520), fill='#26351C', anchor='mm'); DAYS[d] = im
    return DAYS[d]
@shot
def quiet():
    """three weeks without her: the days fall off the calendar"""
    rg = tea('night', .55); n = dur('quiet'); D = lambda t: 1 + min(20, int(20.99 * max(0, min(1, (t - .15) / (n - .85))) ** 1.15)); wd = wood('#B98A55', '#DDBD8E'); group([box((7.4, .9, 8.2), (0, .5, 4.7), mat('#EFE8D4', .7), .12), quad(7.0, 7.8, (0, .03, 4.7), pic(lambda t: day_(D(t)), paper=True, rough=.7)), box((8.2, 2.6, .7), (0, .6, .35), wd, .15), torus(.4, .07, (-2, 0, 8.7), mat(STEEL, .2, 1.), (0, pi / 2, 0)), torus(.4, .07, (2, 0, 8.7), mat(STEEL, .2, 1.), (0, pi / 2, 0))], (-.4, 3.4, 0), (0, 0, R(-4)), 1.08); A, B = crew(1, .44), crew(0, .44); chawan(BLUSH, None, 1.9, False)[0].location = (5.6, -1.0, 0); sp = spot((-12, -26, 28), (0, 2, 5), 1, '#FFD9A2', 30, .8, 1.2); T_ = [next(t / 60 for t in range(600) if D(t / 60) >= k) for k in range(2, 22)]; pg = [(quad(7.2, 8.0, (0, 0, -99), pic((day_(k).save(f'{TEX_}/pg-{k}.png'), f'pg-{k}')[1], paper=True, rough=.8)), h) for k, h in list(enumerate(T_, 1))[::4]]
    for w, x, fa, tl in ((A, -4.4, 26, 12), (B, 3.4, -20, -12)): w.play(lambda t, x=x, fa=fa, tl=tl: dict(x=x, y=-5.6, face=fa, tilt=tl + 3 * math.sin(t * 2), nod=4, turn=-fa * 1.3 * io((t - .5) / .4) * (1 - io((t - 1.6) / .4)), al=(-46, -6, 104), ar=(-46, -6, 104), brow=.7, lift=.05 * math.sin(t * 2.2)))
    def f(t):
        for i, (o, h) in enumerate(pg):
            s = (t - h) / .48; sg = 1 if i % 2 else -1; o.location = (-.4 + sg * 10 * s, 2.4 - 6 * s, 5.1 + 7 * s - 9 * s * s) if 0 < s < 1.5 else (0, 0, -99); o.rotation_euler = (R(-24 * s), R(sg * 50 * s), R(-4 + sg * 30 * s))
        u = t / n; eye((2.4 - 2 * u, -55 + 5 * u, 10), (.0, 0, 8.2), (0, 0, 5))
    UPD.append(lambda t: (rg(base=1, lamps=.45 - .15 * io(t / n), led=.7, win=1), setattr(sp.data, 'energy', 30000))); UPD.append(f)

@shot
def hello():
    """their card says hello: the lock screen lights the dark room"""
    rg = tea('night', .3, shelves=False, lanterns=False, wall='#5E7C74'); n = dur('hello'); tw, ts = rel('hello', 'card') - .1, rel('hello', 'says') - .06; th = rel('hello', 'hello.') - .02; tg = rel('hello', 'two') - .05; tp = rel('hello', 'go.') - .1; D = device(S.notify('matcha', ts, tw), (-1.3, -1, 0), 7.4, -8, 5, 1.05); G = giulia(); sl = area((0, -2.0, 9), (1, -20, 6), 6, 1, '#E4F2D0', 10); bk = point((0, 9, 12), 1, '#D8F0B8', 2.2); J, A = crew(1, .46), crew(3, .44); mug, _ = chawan(BLUSH, None, 2.1); mug.location = (8.2, 1, 0); bl = lathe([(0, 0), (1.5, 0), (1.6, .3), (.5, .7), (.35, 4.4), (0, 4.5)], (-7.6, 9, 0), mat('#E9E2CF', .5), sub=1); sh = lathe([(1.6, 3.4), (3.0, 0), (2.94, 0), (1.55, 3.3)], (-7.6, 9, 4.3), glow('shade', '#FFD9A0', 1.5)); lp = point((-7.6, 7.8, 5.2), 700, '#FFC27A', 1.2)
    G.play(lambda t: dict(x=6.2 - .8 * io((t - ts) / .35), y=17, z=FL + .4, face=-24, lean=6 * io((t - ts) / .3), nod=8, turn=-10 * io((t - ts + .1) / .25), al=(-30, 10, 50), ar=(-30, 10, 50 + 66 * io((t - tp + .1) / .3)), mouth=.7 * (ts + .3 < t < ts + 1.1) + .8 * (t > tp), brow=io((t - ts) / .2), shut=.0))
    J.play(lambda t: dict(x=-2.6, y=.1, z=8.5 + 3.65 * rise(t, th - .05, .3), face=2, al=(-8, 14, 16), ar=(-8, 132 + 24 * math.sin(t * 13), 22), mouth=.9 * (t > th), brow=.9, tilt=8 * math.sin(t * 6.5), side=3 * math.sin(t * 6.5)))
    A.play(lambda t: {**mix(dict(al=(-14, 14, 60), ar=(-14, 14, 60), nod=-18, turn=-24, brow=.8), dict(al=(-62, 24, 16), ar=(-10, 14, 20), nod=-12, turn=-22, mouth=.7, brow=.9), io((t - tg) / .2)), 'x': 3.2, 'y': -4.4, 'face': -20, **hops(t, [ts + .04, tg], 1.2)})
    def f(t): hide(J.g, t < th - .06); J.smile.hide_render = True; p, q = path(t, [(0, (-3, -54, 10.4), (.4, 0, 9.4)), (ts, (0, -53, 10.4), (.2, 0, 9.4)), (tg, (-.9, -50, 11.2), (-.3, 0, 10.6)), (n, (-.7, -47.5, 11.2), (-.3, 0, 10.6))]); eye(p, q, (0, -1.5, 7))
    def lights(t): on = io((t - tw) / .15); pu = math.exp(-5 * max(0, t - ts)) * (t > ts); sl.data.energy = 4600 * on * (1 + pu); bk.data.energy = 5200 * on * (1 + .6 * pu); STATE['sl'] = round(on + pu, 3); rg(base=.55, led=.3, lamps=.8, win=.9)
    UPD.append(lights); UPD.append(f)

@shot
def back():
    """so they come back: morning, the lanterns go on, the crew goes wild"""
    rg = tea('day'); n = dur('back'); tb = rel('back', 'back.') - .06; G = giulia(); W = [crew(i, .44) for i in (3, 1, 0, 2)]; Pt = Petals(60, burst=tb, seed=9); B, fo = chawan('#F1EBDA', LEAF, 2.5); B.location = (0, -2, 0)
    G.play(lambda t: (lambda w: {**mix(dict(face=-70, **{k: v for k, v in run(t * 11, .7).items() if k not in ('nod', 'tilt')}, mouth=.8), {**cheer(t, .95), 'face': 0}, io((t - tb + .12) / .2)), 'x': 17 * (1 - w), 'y': 19, 'z': FL + 1.0 * abs(math.sin(t * 11)) * (t < tb - .1) + hops(t, [tb], 2.6)['z'], 'brow': .9})(eo((t + .25) / (tb + .25), 1.8)))
    for i, w in enumerate(W): w.play(lambda t, i=i: {**mix(dict(al=(-14, 18, 50), ar=(-14, 18, 50), nod=-12, turn=30 * (1 - io(t / tb)), brow=.9, mouth=.5), cheer(t, 1, i), io((t - tb + .05) / .12)), 'x': [-5.3, -3.4, 3.4, 5.3][i], 'y': -3.6 + .8 * (i in (0, 3)), 'face': [18, 10, -10, -18][i], **hops(t, [tb - .02 + .04 * i, tb + .62 + .04 * i], 1.9)})
    def f(t): Pt.at(t); turnfoam(fo, t); p, q = path(t, [(0, (4, -52, 10), (1.6, 0, 9.8)), (tb, (0, -54, 10.4), (0, 0, 9.8)), (n, (-.4, -48, 9.8), (0, 0, 9.4))]); eye(p, q, (0, 10, 8))
    UPD.append(lambda t: rg(base=.75 + .25 * io((t - tb) / .2), sun=.5 + .6 * io((t - tb) / .2), lamps=.15 + 1.0 * flick(t, tb))); UPD.append(f)

@shot
def full():
    """eight stamps later, one free matcha: a giant iced matcha drops in"""
    rg = tea('day', shelves=False); n = dur('full'); H = [rel('full', 'Eight') + .05, rel('full', 'later,') + .02]; tf = rel('full', 'free') - .02; tm = rel('full', 'matcha.') - .02; D = device(S.stamps('matcha', 6, H, reward=H[1] + .3), (0, 3, 0), 7.3); G = latte(); s = 9.6; A, B, J = crew(0, .44), crew(2, .44), crew(1, .44); Pt = Petals(80, burst=tm, seed=14); sl = area((0, 1, 8), (0, -20, 5), 5, 1, '#F6FBE8', 9); hl = spot((-8, -26, 32), (3, -3, 6), 1, '#FFE9B8', 32, .8, 1.); K = seal(2.2)
    gz = lambda t: fall_(t, tm, 30, 0, .42, .7)
    A.play(lambda t: {**mix(dict(nod=-18, turn=24, al=(-14, 14, 60), ar=(-14, 14, 60), brow=.8, mouth=.4), cheer(t, 1), io((t - H[1]) / .15)), 'x': -4.9 - .9 * io((t - tf) / .2), 'y': -2.2, 'face': 18, **hops(t, [*H, tm + .02, tm + .7], 1.5)})
    B.play(lambda t: {**mix(dict(nod=-18, turn=-24, al=(-14, 14, 60), ar=(-14, 14, 60), brow=.8, mouth=.4), cheer(t, 1, 2), io((t - H[1]) / .15)), 'x': 4.9 - 6.0 * io((t - tf) / .3), 'y': -2.2 - 4 * io((t - tf) / .3), 'face': -18, **hops(t, [H[0] + .05, H[1] + .05, tm + .06, tm + .8], 1.5)})
    def f(t):
        Pt.at(t); z = gz(t); k = 1 - .1 * math.exp(-8 * (t - tm)) * math.cos(19 * (t - tm)) if t > tm else 1.05; G.location = (2.9, -4.4, z if z is not None else -99); G.scale = (s / math.sqrt(k), s / math.sqrt(k), s * k); u = io((t - tf) / .35); D.location.x = -2.2 * u; D.rotation_euler = (0, 0, R(9 * u)); q_ = pop_(t, tm + .14); K.scale = (q_ * .62,) * 3; K.location = (2.9, -8.35, 4.6); K.rotation_euler = (R(4), 0, R(30 * (1 - eo((t - tm) / .6))))
        p, q = path(t, [(0, (-2, -48, 9.8), (0, 0, 8.6)), (H[1], (0, -48, 9.8), (0, 0, 8.6)), (tm, (.3, -58, 11), (0, 0, 9.2)), (n, (.6, -54, 10.6), (.1, 0, 8.9))]); eye(p, q, (0, -3 if t > tf else 1, 6))
    J.pose(dict(z=-80)); hide(J.g, True)
    def lights(t): u = sum(math.exp(-5 * (t - h)) for h in H if t > h); sl.data.energy = 700 + 5200 * u; on = flick(t, tm); hl.data.energy = 34000 * on; STATE['h'] = round(on + u, 3); rg(base=.85, lamps=.6 + .5 * on, sun=.8 + .2 * on)
    UPD.append(lights); UPD.append(f)

@shot
def again():
    """and the card starts again: a spin, an empty card, the next first stamp"""
    rg = tea('gold', shelves=False); n = dur('again'); tc = rel('again', 'card') - .05; te = rel('again', 'again.') - .02; fu, em, st = S.stamps('matcha', 8, [], reward=-9), S.stamps('matcha', 0, [te]), tc + .28; D = device(lambda t: fu(9.) if t < st - .02 else em(t), (0, 3, 0), 7.3); A, B = crew(3, .44), crew(1, .44); sl = area((0, 1, 8), (0, -20, 5), 5, 1, '#F6FBE8', 9); branch((9.6, 7, 0), 1.7, 7); Pt = Petals(26, seed=21, top=26)
    for i, (w, x) in enumerate(((A, -4.7), (B, 4.7))): w.play(lambda t, i=i, x=x: {**mix(mix(dict(nod=-14, al=(-14, 14, 50), ar=(-14, 14, 50), brow=.7, mouth=.3), dict(al=(-10, 88, 10), ar=(-10, 88, 10), mouth=.7, brow=.8), io((t - tc) / .12)), cheer(t, 1, i), io((t - te) / .12)), 'x': x, 'y': -2.8, 'face': [16, -16][i] + 360 * eo((t - tc) / .7, 2.4) * (1, -1)[i], **hops(t, [te + .04 * i], 1.7)})
    def f(t): Pt.at(t); D.rotation_euler = (0, 0, 2 * pi * eo((t - tc) / .8, 2.2) if t > tc else 0); p, q = path(t, [(0, (2, -51, 10), (0, 0, 8.8)), (tc + .6, (0, -50, 10), (0, 0, 8.8)), (n, (-1.2, -44, 9.8), (-.3, 0, 8.9))]); eye(p, q, (0, 1, 7))
    def lights(t): u = math.exp(-5 * max(0, t - te)) * (t > te); sl.data.energy = 700 + 5600 * u; STATE['u'] = round(u, 3); rg(base=1, lamps=.6 + .5 * flick(t, te))
    UPD.append(lights); UPD.append(f)

@shot
def regular():
    """that's how new becomes regular: the bar is full of friends"""
    rg = tea('day'); n = dur('regular'); tr = rel('regular', 'regular.') - .04; gl = latte(); L = [(giulia(), 0, 19, 0), (pal(0), -8.0, 21, 0), (pal(1), 8.0, 21, 0), (pal(2), -4.4, 27, 3.4), (pal(4), 4.6, 27, 3.4), (pal(5), -12.6, 27, 3.4), (pal(3), 12.8, 27, 3.4)]; W = [crew(i, .44) for i in (2, 1, 3, 0)]; Pt = Petals(70, burst=tr, seed=31); chawan('#F1EBDA', LEAF, 2.3)[0].location = (0, -2.4, 0)
    for i, (p, x, y, z) in enumerate(L):
        g = gl if i == 0 else copy(gl, (0, 0, 0)); held(p, g, 1.95, -2.2, 1.55); p.play(lambda t, i=i, x=x, y=y, z=z: {**HOLD, 'x': x, 'y': y, 'z': FL + z + .5 * abs(math.sin(t * 5.4 + i)) + hops(t, [tr + .05 * i], 2.)['z'], 'face': -1.5 * x, 'tilt': 8 * math.sin(t * 5.4 + i), 'side': 4 * math.sin(t * 5.4 + i), 'mouth': .5 + .4 * (t > tr), 'brow': .8})
    for i, w in enumerate(W): w.play(lambda t, i=i: {**cheer(t, .7 + .3 * (t > tr), i * 1.7), 'x': [-6.0, -3.7, 3.7, 6.0][i], 'y': -4 + .7 * (i in (0, 3)), 'face': [18, 10, -10, -18][i], **hops(t, [.15 + .1 * i, tr + .05 * i, tr + .7], 1.7)})
    def f(t): Pt.at(t); p, q = path(t, [(0, (-2, -44, 9.4), (0, 0, 9.4)), (tr, (0, -60, 12), (0, 0, 11)), (n, (.5, -64, 12.6), (0, 0, 11.6))]); eye(p, q, (0, 12, 9))
    UPD.append(lambda t: rg(base=1., lamps=.6 + .6 * flick(t, tr))); UPD.append(f)

@shot
def end():
    """the logo, the crew and the bowl"""
    rg = tea('dusk', 1.0, shelves=False, wall='#7F9A6C'); hl = spot((0, -26, 34), (0, 0, 2), 1, '#FFE2B0', 38, .7, 1.4); L = coin(1.75, (0, 0, 0), (0, 0, 0), LOGO, '#FFFFFF'); n = dur('end'); B, fo = chawan('#F1EBDA', LEAF, 3.0); B.location = (0, 0, 0); C = chasen(); C.scale = (1.35,) * 3; W = [(crew(1, .44), -5.2, .5), (crew(3, .44), -3.6, -2.4), (crew(0, .44), 3.6, -2.4), (crew(2, .44), 5.2, .5)]; Pt = Petals(46, seed=41, top=26); mochi((0, -5.6, 0), .62)
    for i, (w, x, y) in enumerate(W): w.play(lambda t, i=i, x=x, y=y: {**({**cheer(t, 1, i)} if i in (0, 2) else dict(al=(-8, 12, 20), ar=(-14, 128 + 20 * math.sin(t * 9 + i), 30), nod=-6, mouth=.7, brow=.6, tilt=6)), 'x': x, 'y': y, 'face': -2.4 * x, **hops(t, [.35 + .13 * i + 1.3 * k for k in range(5)], 1.1)})
    def f(t): Pt.at(t); a = t * 2.6; C.location = (.85 * math.cos(a), .8 * math.sin(a), 1.5); C.rotation_euler = (R(-10 * math.sin(a)), R(10 * math.cos(a)), a); turnfoam(fo, a * .5); s = max(.001, spring((t - .24) * 1.3)) if t > .24 else .001; L.scale = (s,) * 3; L.location = (0, -6, 16.55); L.rotation_euler = (0, 0, R(180 * (1 - eo((t - .24) / .6)) + 5 * math.sin(t * 1.4))); u = eo(t / 1.2); eye((1.6 * (1 - u), -45 - 4 * u, 9.6), (0, 0, 9.6), (0, -1, 6))
    def lights(t): on = flick(t, .24); hl.data.energy = 46000 * on; STATE['on'] = round(on, 3); rg(base=.8, lamps=.5 + .5 * on, win=1)
    UPD.append(lights); UPD.append(f)
if __name__ == '__main__': main()
