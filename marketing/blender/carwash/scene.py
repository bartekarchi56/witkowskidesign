# "If I opened a car wash, no car would ever come just once." Fourteen shots, 30 pictures a second with motion blur, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 60] [--samples 14] [--from N --to N]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from wash import *
lin_ = lambda t, a, b: max(0., min(1., (t - a) / (b - a))); pop_ = lambda t, t0: max(.001, spring((t - t0) * 1.6)) if t > t0 else .001
bump = lambda t, t0, k=.16: 1 - k * math.exp(-9 * (t - t0)) * math.cos(20 * (t - t0)) if t > t0 else 1.
COLS = [CORAL, SUN, PINK_, '#36B98A', CR, '#7B5CFF']

@shot
def open():
    """the red car comes out of the wash, covered in soap, straight at us"""
    place(); n = dur('open'); A = Arch((0, 5, 0), 0, 1.02); C = Car(CORAL, scale=.98); fo = foam([(-.4, 0, 5.7, 1.3), (.7, .8, 5.5, .9), (-1.7, -.7, 5.5, 1.), (3.2, .8, 3.5, .8), (3.4, -.9, 3.45, .7), (1.2, -1.2, 5.2, .7)], parent=C.b); B = Bubbles(34, 3); c = cam((3.5, -48, 11), (-1.5, -45, 10), n, (0, 0, 5.6), (0, 0, 5.2))
    def f(t): u = eo((t + .45) / 1.75, 2.6); y = 13 - 16.5 * u; C.at(.3 * math.sin(t * 2), y, 0, -90 - 14 * io((t - .5) / 1.2), 14 * u, sq=1 + .03 * math.sin(t * 15) * (1 - u), lean=-3 * math.exp(-5 * max(0, t - 1.1)) * (t > 1.1)); A.at(t, 1.2, push=1 - lin_(abs(y - 4), 3, 8)); A.B.default_value = 1.6 + 1.6 * (int(t * 8) % 2); STATE['b'] = int(t * 8) % 2; B.at(t); c(t)
    UPD.append(f)
def round_(name, v, hi, cols=COLS, gold=False, pop=None):
    place(**(dict(wall='#FFB08A', floor='#FF8DA8', power=5.6, az=-52, el=30, sky='#FFE2C4') if gold else {})); n = dur(name); T = table(); A = Arch((0, 5.9, 1.0), 0, .6); r = 6.35; N = len(cols); P = [Car(c, scale=.47) for c in cols]; B = Bubbles(30, 8); w = group([box((.3, .3, 4.2), (0, 0, 2.1), M(WB, .3, coat=.6), .08)], (0, 0, 1)); H = token(1.9); H.parent = w; H.location = (0, 0, 5.2); F_ = Confetti(pop, 70) if pop is not None else None
    def f(t):
        q = t * v + .2; T.rotation_euler = (0, 0, q)
        for i, c in enumerate(P): a = q + 2 * pi * i / N; c.at(r * math.cos(a), r * math.sin(a), 1.06 + .1 * abs(math.sin(t * 9 + i)), math.degrees(a) + 90, t * v * r)
        A.at(t, 1.3, push=.35); B.at(t); H.rotation_euler = (0, 0, .25 * math.sin(t * 3)); H.scale = (bump(t, pop, .3) if pop is not None else 1,) * 3; u = io(t / n); dolly(t, n, hi[0], hi[1], (0, 0, 3.4), (0, 0, 3.2), foc=(0, -3, 2)); F_ and F_.at(t)
    UPD.append(f)
@shot
def once(): round_('once', 1.25, ((-6, -52, 32), (4, -49, 29)))
@shot
def week(): round_('week', 1.7, ((6, -50, 20), (-4, -46, 24)), gold=True, pop=rel('week', 'every') - .02)

@shot
def stamp():
    """the big stamp comes down on the card, soap flies"""
    place(wall=SUN, floor=CORAL); n = dur('stamp'); th = rel('stamp', 'stamp,') - .1; W0, H0 = 9.4, 11.95; c0, c1 = S._card('wash', 0), S._card('wash', 1); pts, r = ui.slots(10, 900, 390); k = 2; sx, sz = ((pts[0][0] + 30) / 960 - .5) * W0, (.5 - pts[0][1] / 1220) * H0; sr = r / 960 * W0
    D = group([box((W0 + .5, .45, H0 + .5), (0, .26, 0), M(CR, .4, coat=.5), .14), rquad(W0, H0, .54, (0, 0, 0), pic(lambda t: c1 if t > th else c0, paper=True, rough=.3))], (0, 1.4, 4.9), (R(-50), 0, 0)); box((W0 - 1, 1.2, 7), (0, 5.6, 3.4), M(WB, .4), .2); wd = M(AQUA, .25, coat=.9)
    st = group([lathe([(0, 0), (sr * 1.05, 0), (sr * 1.05, .5), (sr * 1.0, .9), (.8, 1.7), (.7, 3.2), (1.25, 4.3), (1.4, 5.0), (1.0, 5.8), (0, 6.0)], (0, 0, 0), wd, sub=1), cyl(sr * 1.07, .24, (0, 0, .1), M(NV, .5), .04)]); e = empty((0, 0, 0), (pi / 2, 0, 0)); e.parent = D; st.parent = e; C = Car(CORAL, scale=.0001); B = Bubbles(40, 5, burst=th, x=(-9, 9), y=(-12, 2), r=(.15, .6)); F_ = [foam([(0, 0, 0, .42)], seed=i) for i in range(9)]
    def f(t):
        h = 12 * (1 - lin_(t, th - .36, th) ** 2) if t < th else 4.4 * io((t - th - .1) / .24); q = bump(t, th, .2); m = io((t - th - .1) / .24); st.location = (sx + 3.4 * m, sz - 4.6 * m, h + .02); st.scale = (1 / math.sqrt(q),) * 2 + (q,); st.rotation_euler = (0, R(18 * m), 0); D.location.z = 4.9 - .35 * math.exp(-9 * (t - th)) * math.cos(22 * (t - th)) * (t > th); B.at(t)
        for i, g in enumerate(F_): a = i * .7; u = t - th; g.location = (sx + math.cos(a) * 7 * u, -2.2 + math.sin(a) * 4 * u - 2 * u, 7.6 + 9 * u - 16 * u * u) if u > 0 else (0, 0, -40)
        dolly(t, n, (-2, -50, 22), (1, -44, 20), (0, 0, 5.6), (-.4, 0, 5.8), foc=(0, -1, 5))
    UPD.append(f)
@shot
def phone_():
    """the phone stands in the wash bay and gets its card"""
    place(wall=PINK_, floor=AQUA); n = dur('phone'); tc = rel('phone', 'card') - .25; tl = rel('phone', 'lives') - .1; A = Arch((0, 7.5, 0), 0, 1.0, c=CORAL, b=(WB, CR)); D = device(S.slide_in('wash', tc, tl), (0, -2, 0), 6.1); B = Bubbles(30, 6); fo = foam([(-2.9, -3.6, .2, 1.1), (3.1, -3.2, .2, 1.2), (2.2, -4.4, .1, .7), (-4.1, -2.6, .1, .8)]); tp = rel('phone', 'phone.') - .05
    def f(t): u = eo(t / .55); q = bump(t, tl + .1, .05) * bump(t, tp, .07); D.location = (0, -2 + 9 * (1 - u), 0); D.rotation_euler = (0, 0, R(-26 * (1 - eo(t / 1.1)) + 5 * math.sin(t * 1.6))); D.scale = (6.1 / math.sqrt(q), 6.1 / math.sqrt(q), 6.1 * q); A.at(t, 1); B.at(t); dolly(t, n, (-4, -49, 12), (2.5, -44, 10.5), (0, 0, 5.8), (0, 0, 5.6), foc=(0, -3, 5))
    UPD.append(f)
SHOTS['phone'] = SHOTS.pop('phone_')
@shot
def free():
    """the tenth stamp, the bow, the shine"""
    place(wall=CORAL, floor=SUN); n = dur('free'); th, tf = rel('free', 'wash?') - .05, rel('free', 'Free!') - .02; D = device(S.stamps('wash', 9, [th], reward=tf), (-2.7, 0, 0), 5.7, turn=7, c=WB); C = Car(CR, scale=.66); rb = M(PINK_, .3, coat=.7); o = [torus(.75, .24, (x, 0, .5), rb, (pi / 2, R(s * 25), 0)) for x, s in ((-.8, 1), (.8, -1))] + [ball(.42, (0, 0, .4), rb)]; bw = group(o, (-.45, 0, 5.8)); bw.scale = (1.35,) * 3; bw.parent = C.b
    st = tube([(-.45, -2.0, 3.1), (-.45, -1.85, 5.1), (-.45, 0, 5.85), (-.45, 1.85, 5.1), (-.45, 2.0, 3.1)], .17, rb); st.parent = C.b; F_ = Confetti(tf, 110); B = Bubbles(16, 9)
    def f(t): u = eo((t - tf + .32) / .5); z = 2.2 * math.sin(pi * lin_(t, tf + .1, tf + .5)); C.at(10 - 6.8 * u, -5.2, z, -128, 7 * u, sq=bump(t, tf + .5, .16)); q = bump(t, th + .1, .06); D.scale = (5.7 / math.sqrt(q), 5.7 / math.sqrt(q), 5.7 * q); F_.at(t); B.at(t); dolly(t, n, (-3, -50, 12), (2, -46, 11), (0, 0, 5.2), (0, 0, 5), foc=(0, -3, 4))
    UPD.append(f)
@shot
def tue():
    """an empty Tuesday: brushes stand still, a tumbleweed of soap rolls by"""
    place(grey=.92, power=3.2, amb=.5); n = dur('tue'); A = Arch((1.2, 6, 0), 0, 1.0); im = sheet('MAY', 'TUE', size=300); G = page((-3.1, -3.5, 0), .82, lambda t: im, 9); rn = random.Random(4); W = group([ball(rn.uniform(.35, .7), (1.05 * math.cos(a) * math.cos(b), 1.05 * math.sin(a) * math.cos(b), 1.05 * math.sin(b)), M('#FFFFFF', .6), seg=16) for a, b in [(rn.uniform(0, 6.3), rn.uniform(-1.4, 1.4)) for _ in range(26)]])
    def f(t): x = 9 - 12.5 * t / n * 1.15; W.location = (x, -5.5, 1.5 + .9 * abs(math.sin(t * 5.2))); W.rotation_euler = (0, -t * 4.5, 0); A.at(0, 0); A.B.default_value = 0; dolly(t, n, (2, -50, 12), (.5, -47, 11.5), (0, 0, 5.2), foc=(0, -2, 4))
    UPD.append(f)
@shot
def double():
    """colour is back: two stamps at once, the clock runs from two to five"""
    place(wall=SUN, floor=PINK_); n = dur('double'); t1 = rel('double', 'stamps,') - .1; a, b = rel('double', 'two'), rel('double', 'five.') + .05; D = device(S.stamps('wash', 3, [t1, t1 + .2]), (-2.75, 0, 0), 5.6, turn=8, c=WB); K_, at_ = clock((3.5, -.5, 7.6), 2.75); cyl(.32, 5, (3.5, 0, 2.5), M(WB, .3, coat=.6), .05); C = Car(CORAL, scale=.5); C2 = Car('#36B98A', scale=.5); x2 = big('x2', 2.3, WB, (3.6, -5.2, 1.5), .4); B = Bubbles(30, 12, burst=t1); x2.children[0].data.body = '×2'
    def f(t): at_(2 + 3 * io((t - a) / (b - a))); q = bump(t, t1, .08); D.scale = (5.6 / math.sqrt(q), 5.6 / math.sqrt(q), 5.6 * q); x2.scale = (pop_(t, t1),) * 3; u = t / n; C.at(-15 + 34 * u, 6.6, 0, 0, 34 * u); C2.at(-23 + 34 * u, 6.6, 0, 0, 34 * u); K_.scale = (bump(t, .12, .3),) * 3; B.at(t); dolly(t, n, (3, -50, 12), (-1.5, -46, 11), (0, 0, 5.3), foc=(0, -1, 5))
    UPD.append(f)
@shot
def weeks():
    """three weeks of dust. Somebody wrote on it"""
    place(grey=.55, power=3.6, amb=.5); n = dur('weeks'); C = Car(CORAL, True, .98)
    for w, z, a in (('WASH', 2.78, -4), ('ME', 1.98, 3)): q = big(w, .98, '#FF2A08', (0, 0, 0), .03); q.children[0].data.bevel_depth = .012; q.parent = C.b; q.location = (0, -2.56, z); q.rotation_euler = (0, R(a), 0)
    DY = [sheet('MAY', str(d), size=440) for d in range(1, 23)]; G = page((3.0, 14.2, 4.7), .96, lambda t: DY[min(21, int(21.99 * lin_(t, .1, rel('weeks', 'visit?') - .1)))], 0); tv = rel('weeks', 'visit?'); rn = random.Random(2); ds = [(ball(rn.uniform(.05, .13), (0, 0, -40), M('#B59F7C', .9), seg=10), rn.uniform(-7, 7), rn.uniform(-7, -3), rn.uniform(.2, 9), rn.uniform(0, 6)) for _ in range(40)]
    def f(t):
        C.at(-.2, -2.5, 0, 0, 0, sq=1 - .05 * io(t / .6) - .04 * math.sin(max(0, t - tv) * 9) * math.exp(-4 * max(0, t - tv)), lean=-1.5); dolly(t, n, (-3, -50, 12), (-1, -43, 9), (0, 0, 5), (0, 0, 4.4), foc=(0, -5, 3))
        for o, x, y, z, a in ds: o.location = (x + .5 * math.sin(t + a), y, (z - .5 * t) % 9)
    UPD.append(f)
@shot
def writes():
    """a dark garage. The phone lights up, and so do the car's eyes"""
    place(wall='#2E4378', floor='#26305E', power=0.0, amb=.10, sky='#7E93D8'); n = dur('writes'); tw = rel('writes', 'writes') - .05; tg = rel('writes', 'Two') - .02; D = device(S.notify('wash', tw + .1, tw - .1), (-2.9, -3, 0), 5.9, turn=9, emit=1.15); C = Car(CORAL, True, .9); sl = area((-2.6, -4.4, 6), (1, -20, 5), 5, 1, '#9DB4FF', 8); wl = area((-9, 4, 14), (2, 6, 3), 7, 60, '#7F98FF'); h = [spot((0, 0, 0), (0, -30, 0), 1, '#FFE3A3', 46, .7, .5) for _ in (0, 1)]; lamp = spot((3.5, -6, 22), (3, -2, 2), 1, '#FFD08A', 36, .8, 1.); tgo = rel('writes', 'go!') - .05; B = Bubbles(14, 4, x=(-6, 7), y=(-4, 6))
    on = lambda t: 0. if t < tg else (1. if t > tg + .22 else (.25 if int((t - tg) * 30) % 3 else .9))
    def f(t):
        L = on(t); z = .9 * math.sin(pi * lin_(t, tg, tg + .3)) + 1.3 * math.sin(pi * lin_(t, tgo, tgo + .36)); a = -62 - 20 * io((t - tg) / .5); C.at(3.0, 2.2, z, a, 0, sq=bump(t, tg + .3, .12) * bump(t, tgo + .36, .14) * (.94 + .06 * L), light=.02 + 9 * L); d = V((math.cos(R(a)), math.sin(R(a)), 0)); s = V((-d.y, d.x, 0))
        for q, k in zip(h, (-1, 1)): q.location = V((3.0, 2.2, z + 2.45)) + d * 4.5 + s * 1.3 * k; q.rotation_euler = (d + V((0, 0, -.22))).to_track_quat('-Z', 'Y').to_euler(); q.data.energy = 5200 * L
        g = io((t - tw + .1) / .2); sl.data.energy = 5200 * g; lamp.data.energy = 26000 * L; STATE['l'] = round(L + 2 * g, 3); B.at(t); dolly(t, n, (-5, -50, 11), (1, -45, 10), (0, 0, 5.2), foc=(-1, -3, 5))
    UPD.append(f)
@shot
def friend():
    """a friend comes along: a stamp for each"""
    place(wall='#36B98A', floor=CR); n = dur('friend'); tf = rel('friend', 'friend?') - .1; ts, tb = rel('friend', 'stamp') - .02, rel('friend', 'both.') - .02; A, C = Car(CORAL, scale=.68), Car(SUN, scale=.68); T = [token(1.75), token(1.75, 'tok2', CR, CORAL)]; B = Bubbles(34, 15, burst=tb); hp = lambda t, a: math.sin(pi * lin_(t, a, a + .34))
    def f(t):
        u, v = eo((t + .25) / .8), eo((t - tf + .35) / .5); k = math.exp(-7 * max(0, t - tf - .1)) * (t > tf + .1); A.at(-3.05 - 9 * (1 - u) - .5 * k, -2, 1.5 * hp(t, ts), -52, 9 * u, sq=bump(t, ts + .34, .14)); C.at(3.05 + 10 * (1 - v) + .5 * k, -2, 1.5 * hp(t, tb), -128, 10 * v, sq=bump(t, tb + .34, .14))
        for o, x, t0 in zip(T, (-3.0, 3.0), (ts, tb)): s = pop_(t, t0); o.scale = (s,) * 3; o.location = (x, -1.6, 7.0 + 1.1 * eo((t - t0) / .3) + .12 * math.sin(t * 4 + x)); o.rotation_euler = (0, 0, R(200 * (1 - eo((t - t0) / .6)) + 8 * math.sin(t * 3)))
        B.at(t); dolly(t, n, (0, -49, 14), (0, -43.5, 12), (0, 0, 5.4), foc=(0, -3, 4))
    UPD.append(f)
@shot
def bday():
    """a birthday: balloons, and the wax makes it shine"""
    place(wall='#7B5CFF', floor=PINK_, power=5.4); n = dur('bday'); tb, tw, tm = rel('bday', 'birthday...'), rel('bday', 'wax') - .05, rel('bday', 'me.') - .04; C, C2 = Car(CORAL, scale=.95, dull=True), Car(CORAL, scale=.95); hats = []
    for k in (C, C2): h = group([lathe([(.95, 0), (.5, 1.25), (0, 2.5)], (0, 0, 0), M(SUN, .45, coat=.3), sub=0), ball(.34, (0, 0, 2.55), M('#FFFFFF', .7))] + [ball(.13, (.8 * (1 - z / 2.5) * math.cos(a), .8 * (1 - z / 2.5) * math.sin(a), z), M(WB, .4), seg=12) for z, a in [(.4 + .22 * i, i * 2.2) for i in range(8)]], (-.45, 0, 5.7), (R(-8), R(8), 0)); h.parent = k.b; hats.append(h)
    bl = []
    for i, (x, z, c) in enumerate(((-5.6, 7.9, SUN), (-3.9, 9.1, CR), (4.5, 9.0, PINK_), (6.1, 7.7, '#36B98A'))): g = group([ball(1.25, (0, 0, 0), M(c, .15, coat=1.), (1, 1, 1.15)), lathe([(.22, -1.62), (.06, -1.42), (0, -1.38)], (0, 0, 0), M(c, .3)), tube([(0, 0, -1.5), (.25, 0, -4), (-.1, 0, -7)], .03, M(CR, .6))], (x, 5, z)); bl.append((g, x, z, i))
    pad = group([cyl(1.25, .5, (0, 0, .25), M('#FFF6E2', .95, sheen=1.), .18), cyl(1.1, .5, (0, 0, .7), M(WB, .3, coat=.7), .14), lathe([(.5, .9), (.45, 1.6), (.7, 2.0), (.45, 2.4), (0, 2.45)], (0, 0, 0), M(WB, .3, coat=.7), sub=1)]); label('wax', ['WAX'], 230, WB, CR, 900, 420); tin = group([cyl(1.5, 1.3, (0, 0, .65), M(WB, .25, coat=.8), .1), cyl(1.55, .32, (0, 0, 1.42), M(CR, .3, coat=.6), .08), quad(1.9, .88, (0, -1.52, .68), pic('wax', paper=True))], (-4.0, -7, 0)); F_ = Confetti(tm, 110); tw4 = [(group([lathe([(0, 1.), (.1, .1), (0, 0)], (0, 0, 0), mat('#FFFFFF', .3, emit=3.), n=8)] + []), 0) for _ in ()]; sp = []
    for i, p in enumerate(((1.4, -5.6, 4.4), (-1.9, -4.9, 6.0), (3.4, -5, 5.4))): m = mat('#FFFFFF', .3, emit=3.2); g = group([lathe([(0, -1.1), (.13, 0), (0, 1.1)], (0, 0, 0), m, n=8)], p); q = lathe([(0, -1.1), (.13, 0), (0, 1.1)], (0, 0, 0), m, n=8); q.rotation_euler = (0, pi / 2, 0); q.parent = g; sp.append((g, tm + .06 * i))
    def f(t):
        sh = t >= tm - .1; a = -48 + 6 * math.sin(t * 1.2); z = 1.3 * math.sin(pi * lin_(t, tm, tm + .36)); q = bump(t, tb, .07) * bump(t, tm + .36, .13)
        for k, v in ((C, not sh), (C2, sh)): k.at(.2, -1.2, z, a, 0, sq=q); hide(k.g, not v)
        for h in hats: h.scale = (pop_(t, tb - .12),) * 3
        for g, x, z0, i in bl: g.location = (x + .2 * math.sin(t * 1.5 + i), 5, z0 - 6 * (1 - eo((t - .05 * i) / .7)) + .2 * math.sin(t * 2 + i)); g.rotation_euler = (0, R(4 * math.sin(t * 1.5 + i)), 0)
        u = eo((t - tw + .2) / .3); w = (t - tw) * 15; v = io((t - tm + .12) / .25); d = V((math.cos(R(a)), math.sin(R(a)), 0)); pad.location = V((.2, -1.2, 3.32 + 5 * (1 - u) + 7 * v)) + d * (3.0 + .35 * math.sin(w)) + V((-d.y, d.x, 0)) * (.8 * math.cos(w)); pad.rotation_euler = (0, R(5), w * 2); tin.scale = (pop_(t, tw - .15),) * 3
        for g, t0 in sp: k = math.sin(pi * lin_(t, t0, t0 + .5)); g.scale = (max(.001, k * 1.5),) * 3; g.rotation_euler = (0, R(40 * (t - t0)), 0)
        F_.at(t); dolly(t, n, (4, -51, 13), (-2, -45, 11), (0, 0, 5.4), (0, 0, 5), foc=(0, -4, 4))
    UPD.append(f)
@shot
def onlyonce():
    """anyone can do it once: a bucket, a sponge, nobody else there"""
    place(grey=.72, power=4.2); n = dur('onlyonce'); C = Car(CORAL, scale=.9); bk = group([lathe([(0, 0), (1.15, 0), (1.5, 2.3), (1.6, 2.35), (1.6, 2.5), (1.4, 2.5), (1.05, .2), (0, .2)], (0, 0, 0), M(WB, .35, coat=.5), sub=1), tube([(-1.55, 0, 2.3), (-1.2, -.5, 3.3), (0, -.7, 3.7), (1.2, -.5, 3.3), (1.55, 0, 2.3)], .08, M('#E9EDF2', .2, .9))], (-3.9, -7.0, 0)); foam([(-3.9, -7.0, 2.4, 1.1)]); sg = box((2.1, 1.3, .9), (0, 0, 0), M(SUN, .95, bump=.6, bscale=5), .22); fo = foam([(0, 0, 0, .45), (.8, 0, .1, .3)], seed=6); tc = rel('onlyonce', 'once.'); dr = [(ball(.16, (0, 0, -40), M(AQUA, .05, coat=1.), (1, 1, 1.3), 12), i) for i in range(7)]
    def f(t):
        x = 1.5 * math.sin(t * 5.2); C.at(.4, 0, 0, 0, sq=1 + .012 * math.sin(t * 10)); d = io((t - tc + .05) / .25); sg.location = (x * (1 - d) + 2.9 * d, -1.9 * (1 - d) - 6.2 * d, 5.35 * (1 - d) + .45 * d + 2.5 * math.sin(pi * d)); sg.rotation_euler = (0, R(5 * math.cos(t * 5.2)) * (1 - d), R(-20 * d)); fo.location = (x - .8 * math.cos(t * 5.2), -2.1, 4.9 - .4 * d)
        for o, i in dr: u = (t * 1.3 + i * .37) % 1; o.location = (-2.5 + i * .85, -2.6, 4.2 - 4 * u * u)
        dolly(t, n, (-2, -50, 12), (1, -48, 11), (0, 0, 4.8), foc=(0, -3, 3))
    UPD.append(f)
@shot
def end():
    """the sign, the clean car and the queue behind it"""
    place(wall=WB, floor=SUN, power=5.2, sky='#FFF0D8', tiles=False); n = dur('end'); t0 = .2; C = Car(CORAL, scale=.74); Q = [Car(c, scale=.5) for c in (CR, PINK_, '#36B98A', SUN)]; B = Bubbles(36, 21); tl = at('Timbro.') - CUT['end'][0]; fo = foam([(-5, -5, 0, .9), (5.4, -4.6, 0, 1.)])
    def f(t):
        u = eo((t + .1) / .8); C.at(0, -4.4 + 6 * (1 - u), 1.1 * math.sin(pi * lin_(t, tl, tl + .36)), -90 + 9 * math.sin(t * 1.3), 9 * u, sq=bump(t, tl + .36, .13) + .012 * math.sin(t * 9), light=.5 + 2.5 * (math.sin(t * 9) > .4) * (t > tl + .5) * (t < tl + 1.6))
        for i, c in enumerate(Q): x = (-6.4, 6.4, -2.9, 2.9)[i]; c.at(x, (3.5, 3.5, 6.5, 6.5)[i], .7 * abs(math.sin(t * 4.4 + i * 1.5)), -90 - 3 * x, 0, sq=1 + .05 * math.sin(t * 8.8 + i * 3))
        B.at(t); dolly(t, n, (0, -52, 14), (0, -49, 12.5), (0, 0, 7.6), foc=(0, -5, 3))
    UPD.append(f)
# ---- other first seconds, tested as trial reels (openings.py, cut.py: OPEN=drove or OPEN=paper)
@shot
def drove():
    """the best customer leaves our wash and drives into the one next door"""
    place(); n = dur('drove'); g = rel('drove', 'just') - .1; A = Arch((-9.5, 5, 0), 0, 1.0); Z = Arch((11, 5, 0), 0, 1.0, c=CORAL, b=(WB, CR)); C = Car(SUN, scale=.98); B = Bubbles(40, 3, x=(-16, 18)); D = [(ball(1, (0, 0, -40), M('#FFF6E2', .9), seg=16), i) for i in range(9)]; nx = rel('drove', 'wash.')
    def f(t):
        u = lin_(t, g, nx); u = u * u * (3 - 2 * u); x = -9.2 + 20 * u; v = max(0, math.sin(pi * u)); k = io((t - nx + .25) / .4); C.at(x, -3.2, 1.1 * math.sin(pi * lin_(t, nx + .08, nx + .42)) + .9 * math.sin(pi * lin_(t, .02, .36)) + .7 * math.sin(pi * lin_(t, .55, .86)), 8 * math.sin(pi * u * .9) - 62 * k - 58 * (1 - io((t - g + .35) / .4)), 21 * u, sq=(1 + .04 * math.sin(t * 16) * v) * bump(t, .36, .1) * bump(t, .86, .08), lean=5 * math.sin(2 * pi * min(1, u * 1.1)) * v)
        for o, i in D: q = t - g - .05 * i; o.location = (-13.4 + 1.1 * i - .8 * q, -3.6 + .5 * (i % 3), .5 + 1.2 * q) if 0 < q < .7 else (0, 0, -40); o.scale = (max(.01, (.35 + 1.1 * q) * (1 - q / .7)),) * 3
        A.at(t, 1.2 * (1 - .9 * io((t - g) / 1))); Z.at(t, 1.5, push=k * .4); A.B.default_value = 1.6 * (1 - .95 * io((t - g - .5) / .5)); Z.B.default_value = 1.6 + 1.8 * (int(t * 8) % 2); STATE['b'] = (int(t * 8) % 2, round(A.B.default_value, 2)); B.at(t)
        w = io((t - g - .1) / max(.2, nx - g + .1)); dolly(n, n, (0, 0, 0), (-9.2 + 1 + 19.6 * w, -46 + 1.5 * w, 10.5), (0, 0, 0), (-9.2 + 19.9 * w, 0, 5.3), foc=(-9.2 + 19.9 * w, -4, 3))
    UPD.append(f)
def papercard(wet):
    im = Image.new('RGB', (900, 1160), '#FFF9EA'); d = ImageDraw.Draw(im); d.rounded_rectangle((34, 34, 866, 1126), 44, outline=WB, width=12); d.text((450, 170), 'LOYALTY', font=ui.F('k', 112), fill=WB, anchor='mm'); d.text((450, 290), 'CARD', font=ui.F('k', 112), fill=WB, anchor='mm')
    for i in range(9):
        x, y = 200 + 250 * (i % 3), 480 + 230 * (i // 3); d.ellipse((x - 92, y - 92, x + 92, y + 92), outline=WB, width=8)
        if i < 7: d.ellipse((x - 80, y - 80, x + 80, y + 80), fill=CORAL); icon(d, 'car', x, y - 2, 74, CR, CORAL)
    if wet:
        import numpy as np; from PIL import ImageFilter
        a = np.asarray(im, np.float32); o = a.copy(); w = 1.
        for k in range(1, 26): q = .93 ** k * min(1, wet * 1.2); s = np.roll(a, int(k * 9 * wet), 0); s[:int(k * 9 * wet)] = (255, 249, 234); o = np.minimum(o, 255 - (255 - s) * q * .62)
        im = Image.fromarray(np.clip(o * (1 - .16 * wet), 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4 * wet))
    return im
@shot
def paper():
    """a paper card goes through the wash, and melts"""
    place(wall=PINK_, floor=AQUA); n = dur('paper'); g = rel('paper', "don't") - .25; A = Arch((0, 4.6, 0), 0, 1.05); P = [papercard(i / 7) for i in range(8)]; w, h, nx, nz = 6.6, 8.5, 20, 40; vs = [(0, 0, 0)] * ((nx + 1) * (nz + 1)); me = bpy.data.meshes.new('pc'); me.from_pydata(vs, [], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)]); uv = me.uv_layers.new()
    for l in me.loops: uv.data[l.index].uv = ((l.vertex_index % (nx + 1)) / nx, (l.vertex_index // (nx + 1)) / nz)
    o = bpy.data.objects.new('pc', me); bpy.context.collection.objects.link(o); add(o, pic(lambda t: P[int(7.99 * lin_(t, g, g + .9))], paper=True, rough=.6), smooth=False); [setattr(p, 'use_smooth', True) for p in me.polygons]; bpy.context.view_layer.objects.active = o
    sm = o.modifiers.new('s', 'SOLIDIFY'); sm.thickness = .14; B = Bubbles(46, 5, r=(.15, .6)); F_ = [foam([(0, 0, 0, r)], seed=i) for i, r in enumerate((1.25, .8, .95, .7, 1.05, .8))]; fx = [(-2.5, 8.2), (2.7, 7.4), (.4, 8.9), (-2.9, 4.4), (2.6, 3.4), (-.9, 6.0)]; dr = [(ball(1, (0, 0, -40), M('#CFF1FF', .08, coat=1.), seg=16), i) for i in range(26)]; rn = random.Random(4); dp = [(rn.uniform(-3.6, 3.6), rn.uniform(0, .5), rn.uniform(.1, .2)) for _ in dr]; pu = foam([(0, 0, 0, 1.0), (2.2, .3, 0, .8), (-2.3, .2, 0, .9)], seed=9)
    def f(t):
        m = io((t - g) / 1.25); c = []; fl = .1 * math.sin(t * 8 + .6) * (1 - m)
        y = z = th = 0.
        for j in range(nz + 1):
            s = j / nz; q = (.1 * (1 - m) + m * (2.35 * max(0, s - .18) ** 1.15 + .12 * math.sin(t * 13 + s * 5) * s)) + fl
            if j: y -= math.sin(q) * h / nz; z += math.cos(q) * h / nz
            for i in range(nx + 1): a = i / nx - .5; c += [a * w * (1 - .05 * m * s), y - .9 * m * s * (abs(a) * 2) ** 2 + .22 * m * math.sin(a * 11 + s * 6) * s, z - .9 * m * (abs(a) * 2) ** 2 * s + .16]
        me.vertices.foreach_set('co', c); me.update(); STATE['m'] = round(t * 30); o.location = (0, -3.2 + .6 * m, 0)
        for (x, zz), k, i in zip(fx, F_, range(6)): u = lin_(t, g - .12 + .1 * i, g + .2 + .1 * i); k.location = (x, -4.6 - 1.4 * m, zz * (1 - .32 * m) + 10 * (1 - u) ** 2) if u > 0 else (0, 0, -40)
        for (b, i), (x, d0, r) in zip(dr, dp): u = (t - g + .2 - d0); u = u % .62 if u > 0 else -1; b.location = (x, -4.9 - .05 * i, 13 - 26 * u) if 0 <= u < .52 else (0, 0, -40); b.scale = (r, r, r * 2.4)
        pu.location = (0, -5.6, .1) if t > g + .5 else (0, 0, -40); pu.scale = (io((t - g - .5) / .5) + .001,) * 3; A.at(t, 1.6, push=.6); A.B.default_value = 1.6 + 1.6 * (int(t * 8) % 2); B.at(t); dolly(t, n, (2.5, -45, 11.5), (-1.5, -42, 9.5), (0, 0, 5.9), (0, 0, 5.3), foc=(0, -4, 4))
    UPD.append(f)
if __name__ == '__main__': main()
