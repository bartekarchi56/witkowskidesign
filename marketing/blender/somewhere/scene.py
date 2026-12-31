# "I had a card somewhere...": a customer empties a whole wallet on the counter while the queue grows.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 60] [--samples 12]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from counter import *; import sets
BIG = 3.05; FL = -10.
def hero(**k): return Actor('#FFC93C', 0, '#8A4B2A', 'long', '#3B2A4E', short=False, trim='#FFFFFF', scale=BIG, seed=1, **k)
def barista(straight=True):
    b = crew(0, BIG)
    if straight: b.smile.scale = (.8, 1, .08); b.smile.location.z = -.37
    return b
Q = [('#FF7A4D', 1, '#1C1512', 'crop'), ('#1F9E77', 3, '#B5562B', 'bun'), ('#C9A6E8', 2, '#15100E', 'crop'), ('#F3E9DA', 0, '#3A2416', 'long')]
QP = [(8.2, 29), (-8.4, 31), (4.4, 40), (-4.8, 42)]; QZ = [0, 0, 5.2, 4.2]             # the back row stands higher, so everybody is seen
def queue(m=4): return [Actor(c, t, h, k, '#2B3350', short=i % 2 == 0, trim='#FFFFFF', scale=BIG * [1, .97, 1.06, 1.08][i], seed=i * 2 + 5) for i, (c, t, h, k) in enumerate(Q[:m])]
NAMES = [('GYM', 'member since 2019', '#D9342B', '#FFFFFF'), ('VIDEO RENTAL', 'be kind, rewind', '#1D2C6B', '#FFD94A'), ('PIZZA', 'buy 10, get 1', '#FFF3DC', '#C22B1F'), ('LIBRARY', 'overdue', '#1F7A5A', '#FFF6E0'), ('CAR WASH', '5 washes', '#35A7E0', '#FFFFFF'), ('KEBAB', 'extra sauce club', '#F28C28', '#3A1B0C'), ('DENTIST', 'see you in March', '#EAF7F6', '#1F8A8A'), ('BOWLING', 'shoes included', '#6B2FA0', '#FFE27A'), ('ICE CREAM', 'summer 2016', '#FFC4D3', '#8A2347'), ('SHOE REPAIR', 'no. 0047', '#5A3A24', '#F6E3C4')]
def art(i):
    n, s, bg, fg = NAMES[i]; W, H = 1000, 630; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fp = lambda k, z: ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(kit.__file__)), '..', 'toykit', 'fonts', f'{k}.ttf'), z); z = 170
    while fp('archivo-800-wide', z).getlength(n) > 860: z -= 4
    d.rounded_rectangle((0, 0, W - 1, H - 1), 52, fill=bg); d.text((70, 170), n, font=fp('archivo-800-wide', z), fill=fg, anchor='lm'); d.text((72, 300), s, font=fp('archivo-800', 58), fill=fg, anchor='lm')
    if i % 3 == 2:
        for k in range(5): d.ellipse((72 + 172 * k, 420, 72 + 172 * k + 130, 550), outline=fg, width=9, fill=fg if k < 2 else None)
    elif i % 3 == 0: d.rectangle((0, 430, W, 530), fill=fg)
    else: [d.rectangle((72 + 13 * k, 420, 72 + 13 * k + 2 + (k * 7 % 5) * 2, 550), fill=fg) for k in range(40)]
    im.save(f'{TEX_}/card{i}.png')
for i_ in range(len(NAMES)): art(i_)
def wrong_art():
    W, H = 1000, 630; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(2); fp = lambda k, z: ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(kit.__file__)), '..', 'toykit', 'fonts', f'{k}.ttf'), z); ink = '#6A2432'
    d.rounded_rectangle((0, 0, W - 1, H - 1), 36, fill='#F6E7CB'); d.rounded_rectangle((22, 22, W - 23, H - 23), 26, outline=ink, width=7); d.text((500, 96), 'THE OTHER CAFÉ', font=fp('archivo-800-wide', 74), fill=ink, anchor='mm'); d.text((500, 172), 'across the street', font=fp('archivo-800', 50), fill=ink, anchor='mm')
    for k in range(10):
        x, y = 140 + 180 * (k % 5), 310 + 180 * (k // 5); d.ellipse((x - 74, y - 74, x + 74, y + 74), outline=ink, width=6)
        if k < 9: a, b = x + r.uniform(-9, 9), y + r.uniform(-9, 9); d.ellipse((a - 58, b - 58, a + 58, b + 58), fill='#C2413A'); d.rounded_rectangle((a - 28, b - 22, a + 18, b + 24), 9, fill='#F6E7CB'); d.arc((a + 6, b - 14, a + 36, b + 14), -90, 90, fill='#F6E7CB', width=8)
        else: d.text((x, y), 'FREE', font=fp('archivo-800', 46), fill=ink, anchor='mm')
    im.save(f'{TEX_}/wrong.png')
wrong_art()
def plastic(i, s=1.):
    """a real-size plastic card, upright, face to -y"""
    e = rquad(7, 4.4, .36, (0, -.06, 0), pic(f'card{i}', paper=True, rough=.3)); b = rquad(7, 4.4, .36, (0, .06, 0), mat(NAMES[i][2], .4), (0, 0, pi)); return group([e, b, box((6.5, .1, 3.9), (0, 0, 0), mat(NAMES[i][2], .4), .05)], (0, 0, -99), (0, 0, 0), s)
def throw(ts, src, dst, seed=3, fly=FLY):
    """cards leave src(t) at ts and land on dst = [(x, y, turn)], one on top of the other"""
    r = random.Random(seed); L = [(plastic((k * 3 + seed) % len(NAMES)), t0, d, r.uniform(2, 5), r.choice((-1, 1))) for k, (t0, d) in enumerate(zip(ts, dst))]
    def f(t):
        for k, (o, t0, (x, y, a), h, w) in enumerate(L):
            u = (t - t0) / fly
            if u < 0: o.location = (0, 0, -99); continue
            z = .12 + .13 * k; p = V(src(t0)); v = min(1, u); e = max(0, t - t0 - fly); o.location = (p.x + (x - p.x) * v, p.y + (y - p.y) * v, p.z + (z - p.z) * v ** 2 + h * 4 * v * (1 - v) * .5 + (.5 * abs(math.sin(e * 26)) * math.exp(-14 * e) if u >= 1 else 0)); o.rotation_euler = (R(-90 - 360 * (1 - v)), R(w * 40 * (1 - v)), R(a + w * 120 * (1 - v)))
    UPD.append(f); return L
def wallet():
    """an overstuffed brown wallet, opened like a book"""
    l = mat('#7A4526', .6, bump=.25, bscale=6); o = [box((1.25, .16, 1.5), (s * .62, .12 * 1, 0), l, .06, (0, 0, R(s * 16))) for s in (-1, 1)]; r = random.Random(4)
    for s in (-1, 1):
        for k in range(5): o.append(box((1.0, .05, .8), (s * .6, -.03 - .035 * k, .52 - .16 * k), mat(r.choice([q[2] for q in NAMES]), .4), .02, (0, R(r.uniform(-5, 5)), R(s * 16))))
    return group(o)
def front(night=False):
    """what the barista sees: the counter and the café door side, with room for a queue"""
    real = sets.machine; sets.machine = lambda *a, **k: empty(); rg = cafe(night, shelves=False); sets.machine = real
    for o in bpy.context.scene.objects:
        if o.parent is None and o.type != 'CAMERA' and o.location.y > 29: o.location.y += 26
        if o.type == 'MESH' and max(o.dimensions) > 150 and 58 < o.location.y < 70: o.hide_render = True
    area((-4, 6, 34), (0, 38, 4), 16, 1500 if not night else 700, '#FFE9CC' if not night else '#C9B8FF'); return rg
def holds(t, k=1.): return dict(al=(-34, -6, 78), ar=(-34, -6, 78))
def arrive(i, t, t0, stay):
    """walks in from the side and stops in the queue"""
    x, y = QP[i]; s = 1 if x > 0 else -1; u = max(0, min(1, (t - t0) / .55)); d = dict(x=x + s * 17 * (1 - eo(u, 2)), y=y, z=FL + QZ[i])
    return mix({**walk(t * 15), **d, 'face': -60 * s}, {**stay, **d}, (u - .7) / .3)
def bored(i, t):
    """each of them waits in an own way"""
    if i == 0: return dict(face=-8, side=-7 + 2 * math.sin(t * 2), turn=-14, tilt=-6, brow=.3, ar=(-24, 4, 96), al=(0, 10, 14), ll=(-6 * max(0, math.sin(t * 13)), 0))
    if i == 1: return dict(face=10, side=9 + 2 * math.sin(t * 1.7), turn=12, tilt=8, al=(-20, 42, 92), ar=(-20, 42, 92), shut=.25)
    if i == 2: return dict(face=0, lift=.15 * max(0, math.sin(t * 6)), turn=20 * math.sin(t * 2.2), nod=-6, al=(0, 9, 14), ar=(0, 9, 14), brow=.7)
    return dict(face=6, nod=8, tilt=9, shut=.5, mouth=.75 * max(0, math.sin(t * 1.6 + 1)), al=(0, 9, 14), ar=(-60, 8, 118))

@shot
def ask():
    """'I had a card somewhere...': a pat on the pockets, then the wallet opens"""
    rg = front(); h = hero(); q = queue(1); w = wallet(); w.parent = h.torso; w.scale = (1.25,) * 3; c = group(cup(ORANGE, '#5A3219'), (5.4, 1.5, 0), (0, 0, R(-35)), 6); n = dur('ask')
    def fn(t):
        k = io((t - .62) / .25); p = math.sin(t * 17); a = dict(x=0, y=19, z=FL, face=4, turn=16 * math.sin(t * 7), nod=6, brow=.8, mouth=.5 * max(0, math.sin(t * 15)), al=(-8 + 14 * p, 12, 62), ar=(-8 - 14 * p, 12, 62), side=5 * p)
        return mix(a, dict(x=0, y=19, z=FL, nod=15 - 4 * math.sin(t * 5), turn=6 * math.sin(t * 6), brow=.4, mouth=.12, lean=4, **holds(t)), k)
    h.play(fn); q[0].play(lambda t: {**bored(0, t), 'x': QP[0][0], 'y': QP[0][1], 'z': FL, 'side': -4, 'brow': .5, 'mouth': 0})
    def f(t): u = rise(t, .72, .25); w.location = (0, -2.25, 1.3 + .7 * u); w.rotation_euler = (R(-28), 0, 0); hide(w, t < .7); p, a = path(t, [(0, (0, -60, 12), (0, 0, 10.6)), (n, (0, -54, 12), (0, 0, 10.6))]); eye(p, a, (0, 17, 10))
    UPD.append(f)

@shot
def dig():
    """cards fly out of the wallet, faster and faster, and the queue fills up"""
    rg = front(); h = hero(); q = queue(); w = wallet(); w.parent = h.torso; w.scale = (1.25,) * 3; w.location = (0, -2.25, 2.0); w.rotation_euler = (R(-28), 0, 0); c = group(cup(ORANGE, '#5A3219'), (5.4, 1.5, 0), (0, 0, R(-35)), 6); n = dur('dig'); r = random.Random(6)
    def kick(t): return max([math.exp(-9 * (t - a)) * (t > a) * (1 if i % 2 else -1) for i, a in enumerate(DIG)], key=abs)
    def fn(t): k = kick(t); d = holds(t); d['al'] = (-34 - 46 * max(0, -k), 6 + 16 * max(0, -k), 78 - 34 * max(0, -k)); d['ar'] = (-34 - 46 * max(0, k), 6 + 16 * max(0, k), 78 - 34 * max(0, k)); return dict(x=.4 * math.sin(t * 3), y=19, z=FL, nod=13, turn=9 * k, twist=9 * k, lean=5, brow=.2 + .3 * io(t / n), mouth=.25 * io((t - 1.4) / .4), **d)
    h.play(fn)
    for i, p in enumerate(q): p.play((lambda t: {**bored(0, t), 'x': QP[0][0], 'y': QP[0][1], 'z': FL}) if i == 0 else (lambda t, i=i: arrive(i, t, QUEUE[i], bored(i, t))))
    throw(DIG, lambda t: (0, 11.5, 5.5), [(r.uniform(-6, 3.4), r.uniform(-9, 5), r.uniform(-28, 28)) for _ in DIG])
    def f(t): p, a = path(t, [(0, (0, -54, 12.5), (0, 0, 10.6)), (n, (0, -66, 14.5), (0, 0, 10.4))]); eye(p, a, (0, 17, 10))
    UPD.append(f)

@shot
def pile():
    """from above: gym, video rental, pizza..."""
    rg = front(); n = dur('pile'); r = random.Random(11); throw([-.9 - .1 * k for k in range(9)], lambda t: (0, 14, 8), [(r.uniform(-7, 7), r.uniform(-11, 9), r.uniform(-60, 60)) for _ in range(9)], 5); c = group(cup(ORANGE, '#5A3219'), (6.6, 8.5, 0), (0, 0, R(-35)), 6)
    L = throw(PILE, lambda t: (3 * math.sin(t * 9), 16, 12), [((-1) ** k * r.uniform(1.0, 3.6), 6.5 - 1.35 * k + r.uniform(-1, 1), r.uniform(-20, 20)) for k in range(len(PILE))], 0, .34)
    for i, (o, *_) in enumerate(L): pass
    def f(t): p, a = path(t, [(0, (1.2, -21, 50), (0, -3, 0)), (n, (-1.2, -18, 45), (0, -3, 0))]); eye(p, a, (0, -2, 1))
    UPD.append(f)

@shot
def face():
    """the barista. the day goes by"""
    rg = cafe(); n = dur('face'); b = barista(); g, at_ = clock((8.6, 40, 18.4), 4.2); r = random.Random(3); throw([-2] * 10, lambda t: (0, 0, 0), [(r.uniform(-9, 9), r.uniform(-12, 0), r.uniform(-40, 40)) for _ in range(10)], 2); c = group(cup(ORANGE, '#5A3219'), (6, 5.5, 0), (0, 0, R(-35)), 6); ev = [area((-24, -26, 30), (0, 8, 5), 13, 1, '#FF7A3A'), spot((0, -30, 34), (0, 20, 6), 1, '#A9B4FF', 40, .8, 2.)]
    def fn(t):
        s = io((t - .75) / .18) * (1 - io((t - 1.25) / .2)); d = io((t - 1.55) / .16); return dict(x=-1.2, y=20, z=FL, lift=.03 * math.sin(t * 3), nod=1 + 9 * s + 2 * d, turn=-9 * s, tilt=3 * d, shut=max(.5, 1. * (abs(t - .5) < .09), 1. * (abs(t - 1.62) < .2)), brow=-.35, al=(-18, 6, 74), ar=(-18, 6, 74))
    b.play(fn)
    def f(t):
        u = io((t - .15) / (n - .4)); at_(9 + 11.6 * u); day = 1 - io((u - .35) / .5); eve = math.exp(-((u - .55) / .2) ** 2); rg(base=.1 + .9 * day, lamps=.35 + .9 * (1 - day), led=.5 + .7 * (1 - day), neon=1.2 - .5 * day, string=.3 + 1.1 * (1 - day)); ev[0].data.energy = 26000 * eve; ev[1].data.energy = 34000 * (1 - day); STATE['d'] = round(day + 2 * eve, 3)
        p, a = path(t, [(0, (0, -58, 11.5), (0, 0, 10.4)), (n, (-.8, -49, 11.5), (-.8, 0, 10.8))]); eye(p, a, (-1, 17, 10))
    UPD.append(f)

@shot
def found():
    """night. 'FOUND IT!' and the whole queue cheers"""
    rg = front(True); n = dur('found'); h = hero(); q = queue(); k_ = plastic(0); hide(k_, True); r = random.Random(6); throw([-2] * 16, lambda t: (0, 0, 0), [(r.uniform(-8, 8), r.uniform(-11, 6), r.uniform(-60, 60)) for _ in range(16)], 3); w = group([rquad(2.3, 1.45, .08, (0, -.03, 0), pic('wrong', paper=True)), box((2.15, .04, 1.3), (0, 0, 0), mat('#F6E7CB', .7), .02)]); w.parent = h.lo[1]; w.location = (0, 0, -2.45); w.rotation_euler = (0, pi, 0); w.scale = (1.35,) * 3; sp = spot((0, -26, 40), (4, 17, 17), 1, '#FFE3A0', 26, .6, .8); cf = Confetti(UP + .08, 90, ((-11, 11), (6, 34), (14, 30)))
    def fn(t):
        k = io((t - UP + .16) / .16); j = hops(t, [UP, UP + .55], 1.6); a = dict(x=0, y=19, z=FL, nod=20, lean=7, turn=4 * math.sin(t * 9), **holds(t))
        return mix(a, dict(x=0, y=19, z=FL + j['z'], sq=j['sq'], ar=(-10, 150, 6), al=(-10, 118 + 10 * math.sin(t * 14), 20), mouth=1, brow=1, nod=-8, tilt=-6, side=-4), k)
    h.play(fn)
    for i, p in enumerate(q):
        def fq(t, i=i):
            x, y = QP[i]; sl = dict(x=x, y=y, z=FL + QZ[i], side=[-9, 8, 5, -7][i], tilt=[-14, 13, 10, -12][i], nod=12, shut=1, mouth=.25 + .15 * math.sin(t * 5 + i)); t1 = UP + .1 + .05 * i; j = hops(t, [t1 + .05, t1 + .6], 1.5); return mix(sl, {**cheer(t, 1, i), 'x': x, 'y': y, 'z': FL + QZ[i] + j['z'], 'sq': j['sq']}, (t - t1) / .15)
        p.play(fq)
    def f(t): k = io((t - UP) / .15); hide(w, t < UP - .12); cf.at(t); rg(base=.75 + .5 * k, lamps=.55 + .7 * k, neon=1, string=.5 + .9 * k); sp.data.energy = 90000 * k; STATE['k'] = round(k, 3); p, a = path(t, [(0, (0, -52, 13), (0, 0, 9.6)), (UP + .1, (.6, -61, 13), (1.0, 0, 12.6)), (n, (1.0, -57, 13), (1.0, 0, 12.6))]); eye(p, a, (0, 17, 11))
    UPD.append(f)

def held(shirt='#FFC93C', tone=0):
    """a hand and a sleeve that come up from below, thumb in front; origin = between the fingers"""
    sk = mat(SK[tone], .5, sss=.08, bump=.03, bscale=9); sh = mat(shirt, .8, sheen=.35, bump=.12, bscale=16)
    return group([ball(1.15, (0, .5, -1.7), sk, (1, .8, 1.05)), tube([(-.35, -.35, -1.5), (-.25, -.5, -.6), (-.1, -.42, .3)], [.46, .42, .36], sk), tube([(0, .6, -1), (.05, .55, .5)], [.42, .36], sk), tube([(.7, .6, -1.1), (.75, .55, .3)], [.42, .36], sk), tube([(-.7, .6, -1.1), (-.65, .5, .3)], [.42, .36], sk), tube([(0, .6, -2.4), (.8, 1, -6), (2, 2, -14)], [.95, 1.25, 1.6], sh), torus(1.0, .28, (.05, .6, -2.6), mat('#FFFFFF', .7, sheen=.3))])

@shot
def wrong():
    """the card is from the other café. the barista reads it, looks at us"""
    rg = cafe(True); n = dur('wrong'); b = barista(); c = group([rquad(8.6, 5.42, .3, (0, -.05, 0), pic('wrong', paper=True, rough=.7)), box((8.3, .08, 5.1), (0, 0, 0), mat('#F6E7CB', .7), .03)]); hd = held(); hd.location = (3.9, 0, -1.1); hd.scale = (1.05,) * 3; hd.rotation_euler = (0, R(-66), 0); g = group([c, hd]); ky = spot((-10, -34, 22), (0, -8, 3), 7000, '#FFE2B8', 26, .7, 2.); spot((0, -26, 34), (0, 20, 8), 6500, '#FFE6C8', 30, .8, 2.); r = random.Random(8); throw([-2] * 12, lambda t: (0, 0, 0), [(r.uniform(-9, 9), r.uniform(-3, 8), r.uniform(-60, 60)) for _ in range(12)], 7)
    def fn(t):
        rd = io((t - .35) / .15) * (1 - io((t - 1.12) / .16)); us = io((t - 1.12) / .16); return dict(x=0, y=20, z=FL, nod=17 * rd + 1, turn=5 * math.sin(t * 8) * rd, tilt=4 * us, brow=.5 * (1 - us) - .35 * us, shut=max(.5 * us, 1. * (1.42 < t < 1.62)), al=(-18, 6, 74), ar=(-18, 6, 74), lean=6 * rd)
    b.play(fn)
    def f(t): u = rise(t, .02, SHOWN); g.location = (13 * (1 - u) - .3, -10, 5.2 - 3 * (1 - u)); g.rotation_euler = (R(-5), R(-14 * (1 - u) + 1.5 * math.sin(t * 5)), R(3 * math.sin(t * 3))); s = io((t - 1.0) / .25); p, a = path(t, [(0, (0, -58, 10), (0, 0, 9.0)), (n, (0, -53, 10), (0, 0, 9.2))]); eye(p, a, (0, -10 + 27 * s, 8)); rg(base=.95, lamps=1.1)
    UPD.append(f)

@shot
def end():
    """the same stamps, in the phone. the barista is awake again"""
    ui.stand('cafe'); rg = cafe(True, 1.15); n = dur('end'); b = barista(False); ph = group(phone(S.stamps('cafe', 5, [PHONE]), 1.15), (0, 0, 0), (0, 0, 0), 6.6); hd = held(); hd.location = (2.5, .1, -1.6); hd.scale = (1.15,) * 3; hd.rotation_euler = (0, R(-66), 0); g = group([ph, hd]); spot((0, -26, 34), (0, 20, 8), 9000, '#FFE6C8', 30, .8, 2.); gl = point((0, -13, 6), 1, '#8FB0FF', 1.5)
    b.play(lambda t: mix(dict(x=0, y=20, z=FL, nod=6, brow=.2, al=(-18, 6, 74), ar=(-18, 6, 74), shut=.3 * (t < .3)), {**cheer(t, .75), 'x': 0, 'y': 20, 'z': FL + hop(t, PHONE + .1, 1.4)['z'], 'nod': 0, 'mouth': .8}, (t - PHONE) / .18))
    def f(t): u = rise(t, .0, .3); k = math.exp(-5 * max(0, t - PHONE)) * (t > PHONE); g.location = (14 * (1 - u) - .3, -10, 5.7 - 2 * (1 - u)); g.rotation_euler = (R(-4), R(1.2 * math.sin(t * 4)), R(5 * math.sin(t * 2.2))); gl.data.energy = 5000 + 26000 * k; STATE['g'] = round(k, 3); p, a = path(t, [(0, (0, -63, 11), (0, 0, 11.2)), (n, (0, -59, 11), (0, 0, 11.2))]); eye(p, a, (0, -10, 6)); rg(base=1, lamps=1 + .4 * k, string=1 + .8 * k)
    UPD.append(f)
if __name__ == "__main__": main()
