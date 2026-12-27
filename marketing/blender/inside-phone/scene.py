# Inside the phone: a night shift of tiny workers builds the loyalty card. Nine shots, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 55] [--samples 10] [--from N --to N]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from stage import *; import random
ui.stand('cafe'); LILAC, HAT, LOGO = '#C9B2FF', '#FFC93C', '#2B2FFF'
CX, CZ, CW, CH = 0, 11.6, 13.4, 17.03                                      # the giant card on the back wall
pts, SR_ = ui.slots(8, 900, 390)
def slot(k): x, y = pts[k]; return CX + ((x + 30) / 960 - .5) * CW, CZ + (.5 - y / 1220) * CH
RS = SR_ / 960 * CW
def cardpic(n=lambda t: 0, paint=None, logo=None, glow=None):
    """the giant card at second t: n stamps; paint(t) 0..1 = how far the blue has come down; logo(t) = is the logo on"""
    bg = ui.SHOPS['cafe']['bg']; cr = ui.SHOPS['cafe']['ink']; seen = {}
    def f(t):
        k = (n(t), round(paint(t), 3) if paint else 1, logo(t) if logo else True, glow(t) if glow else 0)
        if k in seen: return seen[k]
        c = ui.card('cafe', k[0]); d = ImageDraw.Draw(c)
        if not k[2]: d.rectangle((40, 40, 640, 172), fill=bg)
        if k[3]: d.rounded_rectangle((36, 978, 480, 1124), 26, fill=cr); d.text((60, 1020), 'REWARD READY', font=ui.F('s', 30), fill=bg, anchor='lm'); d.text((60, 1080), 'Free coffee', font=ui.F('k', 54), fill=bg, anchor='lm')
        if k[1] < 1: g = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle((0, 0, 959, 1219), 54, fill='#E9E1F7'); y = int(1220 * k[1]); m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rectangle((0, 0, 960, y), fill=255); c = Image.composite(c, g, m)
        seen.clear(); seen[k] = c; return c
    return f
def bigcard(fn):
    r = rquad(CW, CH, .75, (CX, 7.0, CZ), pic(fn, paper=True, rough=.35)); box((CW + .7, .7, CH + .7), (CX, 7.42, CZ), mat(CREAM, .4, coat=.3), .32); return r
def factory(lit=1.):
    """the room behind the glass: lilac walls, pipes, lamps, a work floor"""
    box((60, .5, 60), (0, 10, 20), mat(LILAC, .85), 0); box((60, 40, .5), (0, -4, -.25), mat('#8F78D6', .6, coat=.2), 0)
    for x in (-1, 1): box((.5, 40, 60), (x * 15.5, -4, 20), mat('#B79CF7', .85), 0)
    p, q = mat(ORANGE, .3, coat=.6), mat(MINT, .35, coat=.5)
    for x, m in ((-10.2, p), (10.2, p), (-12.0, q), (12.0, q)): cyl(.42, 60, (x, 9.2, 20), m, 0); [torus(.5, .16, (x, 9.2, z), m) for z in (3, 14, 25)]
    for i in range(7): box((3.2, .2, 1.0), (-12 + i * 4, -11.9, .52), mat(INK if i % 2 else HAT, .5), 0)
    lamps = []
    for x in (-8, 0, 8):
        lathe([(0, 1.6), (.35, 1.5), (.5, 1.1), (1.7, .25), (1.85, 0), (1.6, .08), (0, .9)], (x, 1.5, 24.4), mat(BLUE, .35, coat=.5), sub=1); cyl(.06, 12, (x, 1.5, 32), mat(INK, .5), 0); e = mat('#FFF1CC', .3, emit=9.).copy(); ball(.62, (x, 1.5, 24.6), e)
        s = spot((x, 1.5, 24), (x * .8, .5, 0), 520 * lit, '#FFE7BF', 95, .8, .8); lamps.append((e.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], s.data, 520 * lit * 10))
    k = area((-10, -24, 24), (0, 2, 9), 14, 300, '#FFF3E2'); f = area((14, -20, 12), (0, 2, 8), 10, 70, '#D9DEFF'); world('#D9CCFF', .42)
    def power(v, amb=None):
        """v: three lamp levels 0..1, amb: general light"""
        amb = max(v) if amb is None else amb; STATE['l'] = (tuple(round(q, 3) for q in v), round(amb, 3))
        for (e, s, p0), q in zip(lamps, v): e.default_value = .15 + 9 * q; s.energy = p0 * q
        k.data.energy = 3000 * (.05 + .95 * amb); f.data.energy = 700 * (.35 + .65 * amb); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .1 + .32 * amb
    power((1, 1, 1)); return power
CREW = [(0, '#3A2416', 'crop', True), (2, '#15100E', 'bun', False), (1, '#1C1512', 'crop', False), (3, '#B5562B', 'long', False), (0, '#5B3420', 'crop', False), (2, '#15100E', 'crop', True)]
def worker(i, x, y, z=0, face=0, s=.62):
    t, h, k, ta = CREW[i % 6]; p = Person([CREAM, '#8FD8BF', '#FFB3A0', '#BFD4FF', '#FFE08A', CREAM][i % 6], t, h, k, hat=HAT, apron=ORANGE, trousers=ORANGE, tache=ta, scale=s); p.at(x, y, z, face); return p
def bigstamp():
    """a rubber stamp as big as a car, pressing towards +y; origin at the rubber"""
    w = mat('#B9793F', .4, coat=.5); o = [cyl(RS * 1.12, .3, (0, .0, 0), mat(CREAM, .5), .08, (pi / 2, 0, 0)), cyl(RS * 1.3, .5, (0, -.4, 0), mat(ORANGE, .35, coat=.5), .12, (pi / 2, 0, 0)), lathe([(0, 0), (.62, 0), (.48, .8), (.42, 1.5), (.75, 2.2), (.85, 2.75), (.55, 3.25), (0, 3.35)], (0, 0, 0), w, sub=1)]
    o[2].rotation_euler = (pi / 2, 0, 0); o[2].location = (0, -.6, 0); return group(o)
def rope(): return cyl(.07, 40, (0, 0, 20), mat('#7A5A3A', .8), 0)
def cam(fstop=8): camera(0, 0, 60, fstop=fstop, keys=[(0, (0, -52, 14), (0, 0, 14), (0, 3, 10))])
def bump(z): bpy.context.scene.camera.location.z += z
# --- outside ---------------------------------------------------------------------------------------------------------------------
def counter():
    soft(.9); box((90, .5, 60), (0, 14, 20), mat('#8FE0C4', .85), 0); box((60, 22, 1), (0, 2, 9.93), mat(CREAM, .3, coat=.5), .3); return sun(36, 40)
def cupo(x, y, c=ORANGE, d='#5A3219', s=1.25): return group(cup(c, d), (x, y, 10.43), (0, 0, R(-30)), s)

@shot
def dive():
    """one scan, and the camera falls into the screen"""
    aim = counter(); pstand((-2.35, 3.4, 10.43), 10, 2.0); cupo(3.6, 6); bp = rel('dive', 'scan?') + .02; p = group(phone(S.scan('cafe', bp, 0), 1.0), (.9, -1.6, 13.2), (R(-4), 0, R(-5)), 3.0); cam(6); n = dur('dive')
    def f(t):
        u = eo((t + .25) / .7); p.location = (1.0, -1.6, 6.5 + 6.6 * u); p.rotation_euler = (R(-4), R(6 * (1 - u)), R(-5)); v = max(0, (t - bp - .22) / (n - bp - .22)) ** 2.2; aim(36 + t, 40); a = V((0, -21, 16.4)).lerp(V((.3, -19, 16)), min(1, t / 2)).lerp(V((1.02, -3.4, 13.1)), v)
        q = V((0, 0, 15)).lerp(V((1.0, -1.6, 13.1)), io(v * 3 + t * .02)); c = bpy.context.scene.camera; c.location = a; c.rotation_quaternion = (q - a).to_track_quat('-Z', 'Y'); c.data.dof.focus_distance = max(.5, (V((1, -1.6, 13)) - a).length)
    UPD.append(f)

@shot
def wake():
    """dark; the lamps clack on one by one and the crew jumps to its feet"""
    power = factory(); bigcard(cardpic(paint=lambda t: 0)); n = dur('wake'); up = rel('wake', 'wakes'); L = [rel('wake', 'night'), rel('wake', 'shift'), up]; W = [worker(i, x, -2.2 - .6 * (i % 2)) for i, x in enumerate((-6.6, -2.3, 2.3, 6.6))]; cam(8)
    def f(t):
        power([io((t - l) / .07) * (.75 if t - l < .12 else 1) for l in L], .04 + .96 * sum(io((t - l) / .1) for l in L) / 3)
        for i, w in enumerate(W):
            j = up + .05 + .09 * [1, 0, 2, 3][i]; z = w.jump(t, j, 1.9, .4); u = io((t - j + .06) / .15); w.g.location.z = z; br = math.sin(t * 3 + i) * 2
            w.head(nod=(34 + br) * (1 - u), tilt=(12 if i % 2 else -12) * (1 - u), turn=(i - 1.5) * -10 * u); r = 8 + 135 * u * (1 - io((t - j - .5) / .3)); w.cheer(r, r); w.body.rotation_euler[0] = R(7 * (1 - u))
        dolly(t, n, (0, -46, 11.5), (0, -52, 12.5), (0, 3, 12.8), (0, 3, 13.2), foc=(0, -2, 5))
    UPD.append(f)

@shot
def build():
    """a roller paints the card, the logo is hung"""
    factory(); tp, tl = rel('build', 'Your'), rel('build', 'logo.') + .12; pa = lambda t: io((t - .35) / (tp + .75 - .35)); bigcard(cardpic(paint=pa, logo=lambda t: t >= tl)); n = dur('build')
    rl = group([cyl(.8, CW + .3, (0, 0, 0), mat(BLUE, .3, coat=.6), .1, (0, pi / 2, 0)), cyl(.18, CW + 2.4, (0, 0, 0), mat(INK, .4), 0, (0, pi / 2, 0))]); ro = [rope(), rope()]; riders = [worker(1, -3.4, 0, s=.5), worker(4, 3.4, 0, s=.5)]; pl = box((CW + 1.5, 1.8, .3), (0, 0, 0), mat('#B9793F', .5), .06)
    dk = cup_disc(.72, CREAM, BLUE); lx, lz = (106 / 960 - .5) * CW, CZ + (.5 - 106 / 1220) * CH; lr = rope(); A, B = worker(0, -4.6, -2.4), worker(2, 4.8, -2.2); cam(8)
    def f(t):
        z = CZ + CH / 2 - CH * pa(t); rl.location = (0, 5.9, z); rl.rotation_euler = (R(-900 * pa(t)), 0, 0); pz = z - 3.6 + 40 * io((t - tp - 1.0) / .6) ** 2; pl.location = (0, 4.6, pz)
        for r, x in zip(ro, (-CW / 2 - .5, CW / 2 + .5)): r.location = (x, 4.7, pz + 20)
        for i, w in enumerate(riders): w.at(-3.4 + 6.8 * i, 4.3, pz + .15, 180); a = -128 + 14 * math.sin(t * 9 + i * 2); w.arms(a, a + 10, 0); w.head(nod=-10)
        hide(rl, pa(t) > .995)
        u = eo((t - tl + .5) / .5, 2); dk.location = (lx, 6.8 - 2.6 * (1 - u), lz + 13 * (1 - u)); dk.rotation_euler = (0, R(24 * (1 - u)), 0); hide(dk, not tl - .5 < t < tl + .02); lr.location = (lx, 6.2 - 2.6 * (1 - u), dk.location.z + 20.6); hide(lr, not tl - .5 < t < tl + .1)
        for w, s0 in ((A, 1), (B, -1)): w.g.location.z = w.jump(t, tl + .06, 2.0); on = tl < t < tl + .6; w.head(nod=-24, turn=s0 * 28); w.cheer(145 if on else 14 + 8 * math.sin(t * 7 + s0), 145 if on else 14 - 8 * math.sin(t * 7 + s0))
        dolly(t, n, (0, -52, 14.5), (0, -49, 14.5), (0, 3, 13.4), (0, 3, 13.8), foc=(0, 5, 12))
    UPD.append(f)

class Rider:
    """the big stamp on its rope, with somebody riding it, from slot to slot"""
    def __init__(r, hits, leave=True): r.leave = leave; r.hits = hits; r.st = bigstamp(); r.ro = rope(); r.w = worker(0, 0, 0, s=.5)
    def pos(r, t, first=(9, -3.5, 21)):
        ks = [(-9, V(first))]
        for h, k in r.hits: x, z = slot(k); g = V((x, 6.6, z)); ks += [(h - .13, g + V((0, -3.0, .35))), (h, g), (h + .07, g), (h + .17, g + V((0, -2.2, .3)))]
        if r.leave: ks.append((h + .62, g + V((1.5, -4, 17))))
        for (a, p), (b, q) in zip(ks, ks[1:]):
            if a <= t <= b: u = (t - a) / (b - a) if b - a < .3 else io((t - max(a, b - .55)) / min(b - a, .55)); return p.lerp(q, u)
        return ks[-1][1]
    def at(r, t):
        p = r.pos(t); v = (r.pos(t + .04) - r.pos(t - .04)) / .08; r.st.location = p; r.st.rotation_euler = (R(-max(-14, min(14, v.z * .5))), R(max(-16, min(16, v.x * .9))), 0); r.ro.location = (p.x, p.y - 1.6, p.z + 20.5)
        w = r.w; w.at(p.x, p.y - 2.1, p.z - .95, 180); w.arms(-172, -172, 6); w.head(nod=-6, turn=max(-40, min(40, v.x * 2)))
        for i, l in enumerate(w.lg): l.rotation_euler = (R(-68 + 10 * math.sin(t * 11 + i * 2)), 0, 0)
def shake(t, hits, a=.16): return sum(a * math.exp(-13 * (t - h)) * math.cos(58 * (t - h)) for h, _ in hits if t >= h)
def n_at(hits, n0=0): return lambda t: n0 + sum(t >= h for h, _ in hits)

@shot
def stamp():
    """every coffee: one very big stamp"""
    factory(); hits = [(rel('stamp', 'stamp.') + .06, 0)]; bigcard(cardpic(n_at(hits))); r = Rider(hits); n = dur('stamp'); P = [(-5.4, -1.5, 150), (5.4, -1.2, 205), (1.6, -2.6, 185)]; W = [worker(3, 0, 0), worker(2, 0, 0), worker(5, 0, 0)]; cam(8); h = hits[0][0]
    def f(t):
        r.at(t); u = io((t - h + .7) / .3) * (t < h + .55)
        for i, (w, (x, y, a)) in enumerate(zip(W, P)): w.at(x, y, w.jump(t, h + .03 + .05 * i, 1.5, .36), a); w.head(nod=-26); w.cheer(10 + 135 * u, 10 + 135 * u)
        dolly(t, n, (0, -50, 13.5), (-.9, -40, 15.2), (0, 3, 15.2), (-1.4, 3, 16.0), foc=(0, 5, 14)); bump(shake(t, hits, .35))
    UPD.append(f)

@shot
def count():
    """and they count every single one: two to seven, faster and faster"""
    factory(); T = [rel('count', 'they') - .06, rel('count', 'count') + .05, rel('count', 'every') + .05, rel('count', 'single') + .02, rel('count', 'one.') + .02, rel('count', 'one.') + .36]; hits = [(t, k + 1) for k, t in enumerate(T)]; bigcard(cardpic(n_at(hits, 1))); r = Rider(hits, False); n = dur('count'); cam(8)
    W = [worker(1, -5, -.5), worker(4, 5, -.5)]
    def f(t):
        r.at(t)
        for i, w in enumerate(W): w.at((-5, 5)[i], -.5, .5 * abs(math.sin(t * 8 + i)), (155, 205)[i]); w.head(nod=-28); w.cheer(*((140, 12) if i == 0 else (12, 140)))
        dolly(t, n, (-1, -37, 15.5), (.8, -35, 14.8), (0, 3, 15.6), (.3, 3, 15.2), foc=(0, 5, 14)); bump(shake(t, hits))
    UPD.append(f)

def envelope():
    im = Image.new('RGB', (900, 600), '#FFF4DF'); d = ImageDraw.Draw(im); d.line((0, 0, 450, 330, 900, 0), fill='#DCC9A6', width=12); d.ellipse((375, 240, 525, 390), fill=BLUE); ui.icon(d, 'cup', 450, 315, 62, '#FFF4DF', BLUE); d.text((450, 500), 'Hi Giulia!', font=ui.F('k', 92), fill=INK, anchor='mm'); im.save(f'{TEX_}/envelope.png')
    return group([box((6, .35, 4), (0, 0, 0), mat(CREAM, .6), .1), quad(5.8, 3.85, (0, -.185, 0), pic('envelope', paper=True))])
@shot
def note():
    """been away too long: somebody jumps on the plank and a letter flies off to the lock screen"""
    factory(); bigcard(cardpic(lambda t: 7)); n = dur('note'); tj = rel('note', 'little') - .05; e = envelope(); pl = box((11, 2.2, .35), (0, 0, 0), mat('#B9793F', .5, coat=.3), .08); cyl(.85, 2.6, (0, -3, .85), mat(BLUE, .35, coat=.5), .1, (pi / 2, 0, 0)); J = worker(5, 4.6, -3, s=.68); C = worker(3, -6.2, 1.6); D = worker(2, .9, 1.4); cam(8)
    def f(t):
        u = io((t - tj) / .07); a = -11 * (1 - 2 * u); pl.location = (0, -3, 1.85); pl.rotation_euler = (0, R(a), 0); v = max(0, t - tj - .03)
        ez = 3.4 if v == 0 else 3.75 + 62 * v - 14 * v * v; e.location = (-3.4 + 3.0 * v, -3.0 - 4 * v, ez); e.rotation_euler = (R(-6 - 16 * v), R(a if v == 0 else 11 - 30 * v), R(10 * v)); hide(e, ez > 45)
        q = (t - tj + .55) / .55; jz = 2.85 if q <= 0 else (2.85 + 6.5 * 4 * q * (1 - q) - 1.4 * q if q < 1 else 1.45); J.at(4.4, -3, jz); fly = 0 < q < 1; J.cheer(140 if fly else 20, 140 if fly else 20); J.squash(1.08 if fly else 1 - .2 * math.exp(-8 * (t - tj)) * math.cos(18 * (t - tj)) if q >= 1 else 1 - .12 * io((t - tj + .8) / .2)); g = io((t - tj) / .2); J.head(nod=-20 * g, turn=30 * g)
        wv = 135 + 18 * math.sin(t * 16) if t > tj + .1 else 12; C.head(nod=-30 * g, turn=30); D.head(nod=-30 * g, turn=-35); C.cheer(12, wv); D.cheer(wv, 12)
        dolly(t, n, (0, -46, 10.5), (0, -46, 11.5), (0, 0, 10.4), (0, 0, 11.4), foc=(0, -3, 6))
    UPD.append(f)

@shot
def free():
    """number eight: the free coffee comes down"""
    factory(); h = rel('free', 'eight...') + .02; hits = [(h, 7)]; bigcard(cardpic(n_at(hits, 7), glow=lambda t: t > h + .15)); r = Rider(hits); n = dur('free'); tc = rel('free', 'free') + .08; C = group(cup(ORANGE, '#5A3219'), (0, -4.5, 0), (0, 0, R(-32)), 3.3); X = (-6.6, 6.7, -4.6, 5.0); W = [worker([1, 4, 3, 2][i], x, (-4.6, -4.2, -.6, -.4)[i]) for i, x in enumerate(X)]; cam(8); rnd = random.Random(4)
    cf = [(box((.42, .05, .26), (0, 0, 0), mat(rnd.choice([ORANGE, BLUE, HAT, MINT, CREAM]), .5), 0), rnd.uniform(-9.5, 9.5), rnd.uniform(-9, 4), rnd.uniform(20, 40), rnd.uniform(6, 10), rnd.uniform(0, 6)) for _ in range(120)]
    def f(t):
        r.at(t); u = (t - tc) / .22; z = 30 * (1 - max(0, u) ** 1.8) if u < 1 else 0; sq = 1 - .2 * math.exp(-8 * (t - tc - .22)) * math.cos(19 * (t - tc - .22)) if u >= 1 else 1.06; C.location.z = .1 + z; C.scale = (3.3 / math.sqrt(sq),) * 2 + (3.3 * sq,); hide(C, u <= 0)
        for i, w in enumerate(W):
            z = 0
            for k in range(4):
                j = tc + .24 + .05 * i + .5 * k
                if t >= j or k == 0: z = w.jump(t, j, 2.4, .42)
            w.g.location.z = z; g = io((t - h) / .15); s = 12 * math.sin(t * 15 + i) * g; w.cheer(12 + 130 * g + s, 12 + 130 * g - s); w.head(nod=-8, turn=(-1 if X[i] > 0 else 1) * 14)
        for o, x, y, z0, v, ph in cf: s = t - h - .05; o.location = (x + .5 * math.sin(s * 5 + ph), y, z0 - v * max(0, s) * 1.6); o.rotation_euler = (s * 7 + ph, s * 5, ph); o.hide_render = s < 0
        dolly(t, n, (0, -46, 12), (0, -51, 12.5), (0, 0, 11.6), (0, 0, 11.4), foc=(0, -2, 8)); bump(shake(t, [(h, 0), (tc + .22, 0)], .3))
    UPD.append(f)

@shot
def outside():
    """all you see is this: a quiet phone on a counter. It giggles once"""
    aim = counter(); pstand((-2.7, 4.2, 10.43), 10, 1.8); cupo(3.3, 2.2, CREAM, '#B9794A'); p = group(phone(S.stamps('cafe', 8, [], reward=-1), 1.0), (.1, .4, 12.95), (R(-6), 0, R(-4)), 3.0); box((1.9, 1.3, .3), (.1, .55, 10.6), mat(ORANGE, .4, coat=.4), .1); cam(5); n = dur('outside'); tj = rel('outside', 'this.') + .22
    def f(t): k = math.exp(-6 * (t - tj)) * math.sin(52 * (t - tj)) if t > tj else 0; p.rotation_euler = (R(-6), R(2.6 * k), R(-4)); p.location = (.1 + .06 * k, .4, 12.95 + .18 * abs(k)); aim(36 + t, 40); dolly(t, n, (.2, -17, 15.6), (.1, -20.5, 16), (0, 0, 14.6), (0, 0, 14.9), foc=(0, .4, 13))
    UPD.append(f)

@shot
def end():
    """the logo on the wall; the crew has come out to wave"""
    aim = counter(); d = cup_disc(2.1, LOGO, '#FFFFFF'); im = Image.new('RGB', (600, 600), LOGO); ImageDraw.Draw(im).ellipse((96, 96, 504, 504), outline='#FFFFFF', width=34); im.save(f'{TEX_}/logo.png'); d.children[1].data.materials[0].node_tree.nodes['Image Texture'].image = bpy.data.images.load(f'{TEX_}/logo.png'); t0 = .28
    group(phone(S.stamps('cafe', 8, [], reward=-1), 1.0), (0, 1.2, 12.35), (R(-7), 0, 0), 2.35); box((1.5, 1.1, .3), (0, 1.35, 10.6), mat(ORANGE, .4, coat=.4), .1); X = (-3.5, -1.95, 1.95, 3.5); W = [worker([5, 1, 3, 2][i], x, (-.2, -.9, -.9, -.2)[i], 10.43, s=.27) for i, x in enumerate(X)]; cam(8)
    def f(t):
        u = (t - t0 + .17) / .17; z = 0 if u >= 1 else 1 - max(0, u) ** 2; k = 1 + 1.6 * z; d.location = (0, 13.4 - 9 * z, 25.2); d.rotation_euler = (0, R(24 * z), 0); s = 1 - .13 * math.exp(-8 * max(0, t - t0)) * math.cos(24 * max(0, t - t0)) if u >= 1 else 1; d.scale = (k / s, k, k / s); hide(d, u <= 0)
        for i, w in enumerate(W): j = .75 + .16 * i; w.g.location.z = 10.43 + w.jump(t, j, .9, .36); hide(w.g, t < j); a = 135 + 20 * math.sin(t * 9 + i); w.cheer(*((12, a) if i % 2 else (a, 12))); w.head(nod=-6, tilt=7 * math.sin(t * 3 + i))
        dolly(1, 1, (0, -26, 17.6), (0, -26, 17.6), (0, 0, 17.9), foc=(0, 0, 12))
    UPD.append(f)
if __name__ == '__main__': main()
