# People with elbows, knees, blinking eyes and a mouth, for the detailed 3D reels (marketing/instagram/STYLE.md).
# A pose is a function of time that returns a dict; Actor.play() softens every channel a little (arms and head follow the body a moment later), so nothing snaps.
from stage import *; from crew import coin, cap, LOGO, NAVY, WHITE, CREW
import zlib
REST = dict(x=0., y=0., z=0., face=0., pitch=0., lean=0., side=0., twist=0., sq=1., al=(0., 9., 14.), ar=(0., 9., 14.), ll=(0., 0.), lr=(0., 0.), nod=0., turn=0., tilt=0., mouth=0., brow=0., lift=0., shut=0.)
LAG = dict(x=.0, y=.0, z=.0, face=.07, pitch=.03, lean=.06, side=.06, twist=.06, sq=.0, lift=.0, al=.085, ar=.085, ll=.02, lr=.02, nod=.08, turn=.09, tilt=.1, mouth=.05, brow=.05, shut=.02)
W_ = [math.exp(-((k - 3) / 1.7) ** 2) for k in range(7)]; W_ = [w / sum(W_) for w in W_]
def cy(a, r, z): return (r * math.sin(R(a)), -r * math.cos(R(a)), z)                # a point on the round body: angle 0 = front
class Actor:
    def __init__(p, shirt, tone=0, hairc='#3A2416', kind='crop', trousers='#2B3350', apron=None, tache=False, capped=False, short=True, trim=None, scale=1., hat=None, seed=0, belt=False):
        p.s = scale; p.seed = seed; sk = mat(SK[tone], .5, sss=.08, bump=.03, bscale=9); dk = mat(['#D98F6C', '#96593A', '#5C341F', '#DDA283'][tone], .55, sss=.05); sh = mat(shirt, .8, sheen=.35, bump=.12, bscale=16); tr = mat(trousers, .85, sheen=.2, bump=.14, bscale=22); hr = mat(hairc, .55, bump=.35, bscale=5); k = mat('#17151C', .12, coat=1.); w = mat('#FFFFFF', .3, emit=.4); tm = mat(trim or shirt, .7, sheen=.3)
        H = 2.75; o = [lathe([(0, .1), (1.16, .12), (1.36, .5), (1.38, 1.4), (1.3, 2.3), (1.18, 3.0), (.86, 3.5), (.5, 3.72), (0, 3.76)], (0, 0, 0), sh, sub=1), cyl(.4, .7, (0, 0, 3.85), sk), torus(.52, .15, (0, 0, 3.72), tm)]
        for s in (-1, 1): q = box((.62, .12, .4), cy(s * 27, .74, 3.62), tm, .05, (R(-32), 0, R(s * 27))); o.append(q)
        o += [ball(.07, cy(0, r, z), mat('#E9E6DD', .3), (1, .5, 1), 16) for r, z in ((1.14, 3.12), (1.24, 2.78))]
        if apron:
            a = mat(apron, .75, sheen=.3, bump=.1, bscale=20); st = mat('#C9CCFF', .7); vs = []; fs = []; n = 28
            for j, (r, z, wd) in enumerate([(1.62, -.75, 78), (1.55, 0, 76), (1.5, .6, 74), (1.46, 1.35, 66), (1.4, 1.95, 44), (1.31, 2.75, 36)]):
                for i in range(n + 1): vs.append(cy(wd * (2 * i / n - 1), r + .03 * math.sin(i * 1.3) * (j < 2), z))
            for j in range(5): fs += [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for i in range(n)]
            me = bpy.data.meshes.new('ap'); me.from_pydata(vs, [], fs); q = bpy.data.objects.new('ap', me); bpy.context.collection.objects.link(q); add(q, a, sub=1); m = q.modifiers.new('t', 'SOLIDIFY'); m.thickness = .09; o.append(q)
            o += [tube([cy(s * 33, 1.33, 2.7), cy(s * 40, 1.12, 3.3), cy(s * 60, .7, 3.75), cy(s * 130, .6, 3.8)], .09, a) for s in (-1, 1)] + [tube([cy(s * 70, 1.5, 1.3), cy(s * 110, 1.42, 1.25), cy(s * 180, 1.42, 1.2)], .08, a) for s in (-1, 1)]
            for s in (-1, 1): o.append(ball(.11, cy(s * 32, 1.38, 2.62), mat('#E8C36A', .25, .9), (1, .6, 1), 16))
            pk = [cy(x, 1.6, z) for x, z in ((-34, 1.05), (-33, .35), (-26, .16), (26, .16), (33, .35), (34, 1.05))]; o.append(tube(pk, .035, st)); o.append(tube([cy(x, 1.58, 1.06) for x in range(-34, 35, 17)], .05, st))
            pc = tube([(-.62, -1.62, .7), (-.7, -1.6, 1.55)], .075, mat('#FFC93C', .4)); o += [pc, ball(.08, (-.7, -1.6, 1.56), mat('#FF8FA0', .5), (1, 1, 1.2), 12)]
        if belt: o.append(torus(1.4, .1, (0, 0, .95), mat('#7A4526', .5)))
        eyes = []; hd = [ball(1.08, (0, 0, 0), sk, (1.02, 1, 1.05))] + [ball(.24, (s * 1.08, .08, -.05), sk, (.55, .8, 1.15), 24) for s in (-1, 1)] + [ball(.12, (s * 1.18, .02, -.05), dk, (.4, .8, 1.2), 16) for s in (-1, 1)]
        for x in (-.37, .37): e = group([ball(.155, (0, 0, 0), k, (1, .55, 1.3), 32), ball(.05, (.05, -.085, .09), w, seg=12), ball(.026, (-.05, -.085, -.07), w, seg=10)], (x, -.99, .1)); eyes.append(e); hd.append(e)
        p.eyes = eyes; hd += [ball(.2, (x, -.86, -.27), mat(['#F29A80', '#C4694A', '#8A4030', '#F5A08C'][tone], .7), (1, .35, .62), 20) for x in (-.62, .62)]; hd.append(ball(.17, (0, -1.1, -.1), sk, (1, .95, .9)))
        if kind == 'long': hd += [ball(1.18, (0, .22, .26), hr, (1.02, .98, 1)), lathe([(0, .9), (.9, .6), (1.2, 0), (1.22, -1.0), (1.05, -1.7), (.7, -1.9), (0, -1.8)], (0, .5, 0), hr, sub=1, fold=lambda a, t: 1 + .035 * math.sin(11 * a) * t)]
        elif kind != 'bald': hd.append(ball(1.17, (0, .22, .26), hr, (1.02, .98, 1.)))
        if kind == 'bun': hd += [ball(.52, (0, .55, 1.32), hr), torus(.36, .08, (0, .5, 1.02), mat(ORANGE, .5), (R(-12), 0, 0))]
        if kind == 'crop' and not capped: hd += [ball(.42, (x, -.72, .92 + .06 * i), hr, (1.1, .8, .55), 24) for i, x in enumerate((-.45, .1, .5))]
        if capped:
            hd += cap(); dc = mat('#2024C8', .6); hd += [tube([(1.29 * math.cos(a), .1 + 1.29 * math.sin(a), .62), (1.17 * math.cos(a), .1 + 1.17 * math.sin(a), 1.3), (.5 * math.cos(a), .1 + .5 * math.sin(a), 1.86)], .018, dc) for a in (R(30), R(90), R(150), R(210), R(330))]
        if hat: hd.append(group([lathe([(.74, 0), (0, 1.8)], (0, 0, 0), mat(hat, .5)), ball(.22, (0, 0, 1.82), mat('#FFFFFF', .8, bump=.6)), torus(.55, .05, (0, 0, .46), mat('#FFFFFF', .5)), torus(.32, .05, (0, 0, 1.03), mat('#FFFFFF', .5))], (0, .12, 1.22), (R(-7), R(6), 0)))
        p.brows = [group([tube([(-.17, 0, -.02), (0, -.04, .05), (.17, 0, -.02)], .05, hr if kind != 'bald' else k)], (x, -1.0, .42)) for x in (-.37, .37)]; hd += p.brows
        p.smile = tube([(-.24, -.98, -.36), (-.12, -1.03, -.45), (0, -1.05, -.48), (.12, -1.03, -.45), (.24, -.98, -.36)], .038, mat('#5A2020', .5)); p.open = group([ball(.25, (0, 0, 0), mat('#4A1418', .5), (1, .3, 1), 28), ball(.15, (0, -.045, -.1), mat('#E8606A', .5), (1.05, .3, .6), 20), box((.27, .05, .07), (0, -.075, .15), mat('#FFFFFF', .3), .02)], (0, -.99, -.45)); hd += [p.smile, p.open]
        if tache: hd.append(tube([(-.44, -1.0, -.3), (-.2, -1.13, -.21), (0, -1.14, -.27), (.2, -1.13, -.21), (.44, -1.0, -.3)], [.03, .11, .08, .11, .03], hr))
        p.hd = group(hd, (0, 0, 4.92)); p.up, p.lo, p.hands, p.th, p.sn = [], [], [], [], []
        for s in (-1, 1):
            fa = sk if short else sh; hand = group([ball(.33, (0, 0, -.18), sk, (.85, 1, 1.05), 28), tube([(-s * .12, -.2, -.08), (-s * .2, -.42, -.2)], [.13, .1], sk)] + [tube([(0, y, -.35), (0, y * 1.1 - .02, -.62)], [.11, .09], sk) for y in (-.17, .0, .17)], (0, 0, -1.2))
            lo = group([tube([(0, 0, .02), (0, 0, -.6), (0, 0, -1.15)], [.31, .3, .23], fa), hand] + ([] if short else [torus(.25, .07, (0, 0, -1.08), tm)]), (s * .06, 0, -1.25)); up = group([ball(.46, (0, 0, 0), sh, (1, 1, 1), 28), tube([(0, 0, .05), (s * .04, 0, -.6), (s * .06, 0, -1.25)], [.45, .4, .31], sk if short else sh), lo] + ([lathe([(.44, .1), (.5, -.3), (.49, -.66), (.42, -.68)], (s * .03, 0, 0), sh, sub=1), torus(.465, .05, (s * .035, 0, -.64), tm)] if short else []), (s * 1.24, 0, 3.0)); p.up.append(up); p.lo.append(lo); p.hands.append(hand)
            sn = group([tube([(0, 0, .02), (0, 0, -.6), (0, 0, -1.12)], [.42, .4, .4], tr), torus(.4, .07, (0, 0, -1.08), tr), lathe([(0, .0), (.52, .02), (.55, .16), (.5, .2), (0, .2)], (0, -.2, -1.5), mat('#F4F1EA', .5), sub=1), ball(.5, (0, -.22, -1.24), mat('#23212B', .4, coat=.3), (.98, 1.45, .62), 32), ball(.2, (0, -.62, -1.02), mat('#F4F1EA', .5), (1, .6, .3), 16)], (0, 0, -1.2)); sn.children[2].scale = (1, 1.42, 1); th = group([ball(.52, (0, 0, 0), tr, seg=28), tube([(0, 0, .1), (0, 0, -.6), (0, 0, -1.2)], [.56, .5, .43], tr), sn], (s * .62, 0, .15)); p.th.append(th); p.sn.append(sn)
        p.torso = group(o + [p.hd] + p.up); p.hip = group([p.torso] + p.th, (0, 0, H)); p.g = group([p.hip], (0, 0, 0), (0, 0, 0), scale); p.H = H; p.fn = None
    def pose(p, d, t=0.):
        q = dict(REST); q.update(d); p.g.location = (q['x'], q['y'], q['z']); p.g.rotation_euler = (R(q['pitch']), 0, R(q['face'])); k = q['sq']; p.g.scale = (p.s / math.sqrt(k), p.s / math.sqrt(k), p.s * k); p.hip.location.z = p.H + q['lift']
        p.torso.rotation_euler = (R(q['lean']), R(q['side']), R(q['twist'])); p.hd.rotation_euler = (R(q['nod']), R(q['tilt']), R(q['turn']))
        for i, s in ((0, -1), (1, 1)): a = q['al' if i == 0 else 'ar']; p.up[i].rotation_euler = (R(a[0]), R(-s * a[1]), 0); p.lo[i].rotation_euler = (R(-a[2]), 0, 0)
        for i, l in enumerate((q['ll'], q['lr'])): p.th[i].rotation_euler = (R(l[0]), 0, 0); p.sn[i].rotation_euler = (R(l[1]), 0, 0)
        b = (t + p.seed * 1.37) % 2.9; c = max(q['shut'], 1 - abs(b - .09) / .09 if b < .18 else 0)
        for e in p.eyes: e.scale = (1 + .12 * c + .1 * q['brow'], 1, max(.1, 1 - .92 * c + .16 * q['brow']))
        for x, b_ in zip((-1, 1), p.brows): b_.location.z = .42 + .16 * q['brow'] - .05 * c; b_.rotation_euler = (0, R(-x * 9 * q['brow']), 0)
        m = max(0., min(1., q['mouth'])); p.open.scale = (.55 + .55 * m, 1, max(.02, m)); hide(p.open, m < .12); p.smile.hide_render = m >= .12
    def play(p, fn):
        p.fn = fn
        def f(t):
            S = {}; out = {}
            for ch, lag in LAG.items():
                acc = None
                for k, w in enumerate(W_ if lag else [1.]):
                    tt = t - lag * (.35 * k if lag else 0)
                    if tt not in S: S[tt] = {**REST, **fn(tt)}
                    v = S[tt][ch]; v = v if isinstance(v, tuple) else (v,); acc = [w * x for x in v] if acc is None else [a + w * x for a, x in zip(acc, v)]
                out[ch] = tuple(acc) if isinstance(REST[ch], tuple) else acc[0]
            p.pose(out, t)
        UPD.append(f); return p
# ---- pieces of poses, to be merged:  {**run(ph), 'x': 3}
def mix(a, b, u):
    A, B = {**REST, **a}, {**REST, **b}; u = max(0., min(1., u)); return {k: tuple(x + (y - x) * u for x, y in zip(A[k], B[k])) if isinstance(REST[k], tuple) else A[k] + (B[k] - A[k]) * u for k in REST}
def run(ph, amp=1.):
    """ph in steps: one full cycle = 2 pi"""
    s, c = math.sin(ph), math.cos(ph); kn = lambda q: 12 + 78 * max(0, math.sin(q - 1.9)) * amp
    return dict(ll=(-46 * s * amp, kn(ph) * amp), lr=(46 * s * amp, kn(ph + pi) * amp), al=(52 * s * amp, 12, 78 * amp), ar=(-52 * s * amp, 12, 78 * amp), lean=14 * amp, twist=9 * s * amp, side=3 * s * amp, lift=.34 * abs(c) * amp - .12, nod=-9 * amp, tilt=-3 * s)
def walk(ph): d = run(ph, .55); d.update(al=(26 * math.sin(ph), 8, 22), ar=(-26 * math.sin(ph), 8, 22), lean=3, nod=-2); return d
def hop(t, t0, h=2., T=.46):
    """a jump with a crouch before, a stretch in the air and a soft landing. returns z, squash, bend (0..1 legs folded), air (0..1)"""
    u = (t - t0) / T
    if u < 0: c = io((t - t0 + .2) / .17); return dict(z=0., sq=1 - .17 * c, lift=0.)
    if u < 1: a = 4 * u * (1 - u); return dict(z=h * a, sq=1 + .1 * (1 - u) * min(1, u * 8), ll=(-38 * a, 62 * a), lr=(-20 * a, 48 * a))
    e = t - t0 - T; return dict(z=0., sq=1 - .17 * math.exp(-9 * e) * math.cos(17 * e))
def hops(t, ts, h=1.6, T=.46):
    """several jumps in a row"""
    r = dict(z=0., sq=1.)
    for q in ts:
        if t > q - .2: r = hop(t, q, h, T)
    return r
def cheer(t, k=1., ph=0.): s = 13 * math.sin(t * 11 + ph); return dict(al=(-8, 9 + (138 + s) * k, 14 + 16 * k), ar=(-8, 9 + (138 - s) * k, 14 + 16 * k), nod=-9 * k, side=3 * math.sin(t * 5.5 + ph) * k, tilt=5 * math.sin(t * 5.5 + ph + .7) * k, mouth=.9 * k, brow=.8 * k)
def crew(i, s=.42, **k):
    t, h, kd, ta = CREW[i % 5]; return Actor(WHITE, t, h, kd, NAVY, LOGO, ta, True, True, LOGO, s, seed=i * 1.7 + .4, belt=False, **k)
def rise(t, t0, T=.3):
    """0 to 1 with a small hop past the end, for somebody popping up"""
    u = max(0., min(1., (t - t0) / T)); return 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2
