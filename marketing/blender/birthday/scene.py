# Never forgets a birthday: the crew bakes for Giulia. Nine shots in the covers' studio, on twos, Cycles.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at 1.2,2 OUTDIR] [--pct 55] [--samples 10] [--from N --to N]
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit')]
from studio import *
ui.SHOPS['cafe'].update(sky=('#5B4BE0', '#FF9EB5')); ui.lock('cafe', ['Happy birthday Giulia!', 'This week your coffee', 'is on us.'], 'Friday 21 May', '8:12')

@shot
def know():
    """the barista knows her coffee by heart, but her birthday?"""
    studio(BUTTER_); n = dur('know'); tc, tq = rel('know', 'coffee.'), rel('know', 'birthday?') - .05
    box((8.6, 3, 4.3), (-1.6, 1.5, 2.15), mat('#FFFFFF', .5), .2); box((9.2, 3.6, .4), (-1.6, 1.5, 4.5), mat('#B9793F', .45, coat=.4), .12); box((6.4, .1, 2.2), (-1.6, -.05, 2.2), mat(MINT, .5), .1)
    b = Person(CREAM, 1, '#2A1A12', 'crop', apron=MINT, trousers='#2B3350', tache=True, scale=.98); g = giulia(.92); c = group(cup(ORANGE, '#5A3219'), (0, 0, 0), (0, 0, R(-30)), 1.7); q = big('?', 5.4, ORANGE, (-3.0, 3.2, 11.6)); push_ = rel('know', 'know')
    def f(t):
        u = eo((t - push_) / .7); c.location = (-3.4 + 4.6 * u, .3, 4.7); k = io((t - tq) / .18); b.at(-3.4, 4.4, 0, 26 - 26 * k); b.stand(); b.head(nod=-4 + 3 * math.sin(t * 5) * (1 - k), turn=16 * (1 - k), tilt=-14 * k)
        if k: b.cheer(58 * k, 58 * k)
        else: b.arms(-20, -20 - 60 * u * (1 - io((t - push_ - .8) / .3)))
        g.at(4.6, -1.6, 0, -46); z = g.jump(t, tc, .8, .3); g.g.location.z = z; g.cheer(20, 20 + 110 * io((t - tc) / .2) * (1 - io((t - tq) / .2))); g.head(nod=-6, turn=-6, tilt=10 * k)
        s = pop(t, tq); q.scale = (s,) * 3; q.rotation_euler = (0, R(8 * math.sin((t - tq) * 7)), 0); push(t, n, b=(0, -46.5, 12.8))
    UPD.append(f)

@shot
def does():
    """whispered: the crew lives behind the card, and it knows"""
    studio(LILAC_); n = dur('does'); a, b = rel('does', 'card') - .06, rel('does', 'does.') - .04; C = Card(7.4, lambda t: 6); W = [worker(0, 0, 0, s=.8), worker(3, 0, 0, s=.78), worker(2, 0, 0, s=.78)]
    def f(t):
        C.g.location = (0, .8, 5.4); C.g.rotation_euler = (R(-3), R(-3 + 1.5 * math.sin(t * 3)), 0); u, v, w = rise(t, a), rise(t, b), rise(t, b + .1)
        W[0].at(.4, 3.0, 1.0 + 5.7 * u); W[0].arms(-6, -128, 24); W[0].head(nod=2, tilt=8)
        W[1].at(-3.0 - 2.6 * v, 2.2, 0, 10); W[1].body.rotation_euler = (0, R(-10 * v), 0); W[1].head(tilt=-8 * v, turn=10); W[2].at(3.0 + 2.6 * w, 2.2, 0, -10); W[2].body.rotation_euler = (0, R(10 * w), 0); W[2].head(tilt=8 * w, turn=-10); push(t, n)
    UPD.append(f)

@shot
def alarm():
    """one morning the giant alarm clock goes off, and the whole crew runs"""
    studio(MINT_); n = dur('alarm'); tr = rel('alarm', 'off...') - .04; tg = rel('alarm', 'gets') - .1; c, at_ = clock((0, 0, 0), 4.3); at_(7); bl = mat(ORANGE, .3, coat=.6)
    bells = [lathe([(1.45, 0), (1.4, .5), (.9, 1.15), (0, 1.4)], (0, 0, 0), bl, sub=1) for _ in (0, 1)]; ham = group([tube([(0, 0, -1.3), (0, 0, .3)], .13, mat(INK, .4)), ball(.38, (0, 0, .4), mat(INK, .4))], (0, 0, 5.2)); feet = [tube([(x * 2.6, 0, -3.4), (x * 3.3, -.1, -4.9)], [.36, .28], mat(INK, .4)) for x in (-1, 1)]
    for b, x in zip(bells, (-1, 1)): b.location = (x * 2.5, 0, 4.0); b.rotation_euler = (0, R(x * 32), 0)
    G = group([c, *bells, ham, *feet], (0, 2.4, 5.1)); W = [(worker(1, 0, 0, s=.74), -5.2, -1.6, -1), (worker(4, 0, 0, s=.74), 5.2, -1.6, 1), (worker(3, 0, 0, s=.74), -1.6, -4.4, 1)]
    def f(t):
        on = t > tr; s = t - tr; a = math.exp(-.35 * s) if on else 0; G.location = (.22 * a * math.sin(s * 71), 2.4, 5.1 + .3 * a * abs(math.sin(s * 40))); G.rotation_euler = (0, R(5 * a * math.sin(s * 53)), 0); ham.rotation_euler = (0, R(38 * a * math.sin(s * 60)), 0)
        for i, (w, x, y, d) in enumerate(W):
            w.stand(); go = tg + .12 * i; j = tr + .05 * i
            if t < j: w.at(x, y, 0, 0); w.arms(-4, -4); w.head(nod=20 + 3 * math.sin(t * 2.4 + i), tilt=12 * d); w.body.rotation_euler = (0, R(5 * d), 0); w.squash(1)
            elif t < go: w.at(x, y, 0, 0); w.g.location.z = w.jump(t, j, 3.0, .36) + (w.jump(t, j + .5, 1.2, .26) if t > j + .5 else 0); w.cheer(140 + 14 * math.sin(t * 30), 140 - 14 * math.sin(t * 30)); w.head(nod=-14, turn=18 * math.sin(t * 16))
            else: q = (t - go) * 11; w.squash(1); w.at(x + d * q, y, 0, 78 * d); w.walk(q * 1.7 + 1, 44); sw = 46 * math.sin(q * 1.7 + 1); w.arms(sw, -sw); w.head(nod=-6)
        push(t, n, b=(0, -46, 12.7))
    UPD.append(f)

@shot
def cakes():
    """a cake. a VERY big cake"""
    studio(BUTTER_); n = dur('cakes'); t1, t2 = rel('cakes', 'big') + .04, rel('cakes', 'cake.', .9) + .04; G, a, b, c, fl = cake(); hide(c, True); s_, *_, sf = cake(); s_.scale = (.2,) * 3; W = [(worker(2, 0, 0, s=.76), -4.9, 1), (worker(0, 0, 0, s=.76), 4.9, -1)]
    def f(t):
        for o, h, z0 in ((a, t1, 0), (b, t2, 3.45)): s = t - h; o.location.z = z0 + (150 * s * s if s < 0 else 0); k = 1 - .2 * math.exp(-8 * s) * math.cos(20 * s) if s >= 0 else 1.06; o.scale = (1 / math.sqrt(k), 1 / math.sqrt(k), k); hide(o, s < -.45)
        G.location = (0, 1.5, 0); s_.location = (0, .6, 0); q = pop(t, .12); s_.scale = (.24 * q,) * 3; hide(s_, t >= t1)
        for w, x, d in W:
            w.stand(); w.at(x, -3.6, 0, 40 * d if t < t1 - .3 else 16 * d); z = w.jump(t, t1, 1.9, .32) + (w.jump(t, t2, 1.3, .3) if t > t2 else 0); w.g.location.z = z; u = io((t - t1 + .28) / .2)
            w.arms(-34, -34, 10) if u <= 0 else w.cheer(140 * u, 140 * u); w.head(nod=8 * (1 - u) - 18 * u, turn=22 * d * (1 - u) + 20 * d * u * 1)
        sh = sum(.35 * math.exp(-10 * (t - h)) * math.cos(50 * (t - h)) for h in (t1, t2) if t >= h); push(t, n); bpy.context.scene.camera.location.z += sh
    UPD.append(f)

@shot
def light():
    """one candle, one very long match. careful"""
    studio(LILAC_); n = dur('light'); ti, tw = rel('light', 'candle.') + .42, rel('light', 'Careful...') + .16; G, a, b, c, fl = cake(); G.location = (0, 1.5, 0); w = worker(0, 0, 0, s=.58); v = worker(3, 0, 0, s=.5)
    m = group([cyl(.09, 3.4, (0, 0, 1.7), mat('#E9C79A', .6), .02), ball(.2, (0, 0, 3.4), mat('#E03A1E', .5), (1, 1, 1.4)), group([lathe([(0, 0), (.2, .15), (.24, .35), (.1, .7), (0, .95)], (0, 0, 0), mat('#FFB52E', .3, emit=2.2), sub=1)], (0, 0, 3.4))]); mf = m.children[2]
    def f(t):
        u = eo(t / .5); x = 5.4 - 2.2 * u; r = io((t - tw) / .16); w.stand(); w.at(x, .6, 6.5 + w.jump(t, tw, 1.1, .3), -80 + 40 * r); w.head(nod=-10 - 8 * r, turn=-8 - 24 * r)
        if r <= 0: w.arms(-92, -92, 12)
        else: w.cheer(135 + 10 * math.sin(t * 28), 135)
        wob = 4 * math.sin(t * 13) * (t < ti); up = eo((t - .3) / .5); m.location = (x - 1.15, .5, 9.6 - .3 * up); m.rotation_euler = (R(-14), R(-20 - 32 * up + wob), 0); m.location.z -= 30 * max(0, t - tw) ** 2; m.rotation_euler[1] += 9 * max(0, t - tw); hide(m, t > tw + .45); mf.scale = (1 + .2 * math.sin(t * 25),) * 3
        s = t - ti; k = 0 if s < 0 else .7 + .12 * math.sin(t * 21) if t < tw else 1 + 1.5 * math.exp(-2.2 * (t - tw)) * min(1, (t - tw) / .1) + .1 * math.sin(t * 21); fl.scale = (max(.001, k), max(.001, k), max(.001, k * (1.15 if t > tw else 1)))
        v.stand(); v.at(-4.2, -.6, 3.5 + v.jump(t, tw + .06, 1.0, .3), 34); v.head(nod=-20, turn=8); v.cheer(50 + 90 * r, 50 + 90 * r); push(t, n, (0, -38, 15), (0, -35.5, 14.6), (0, 0, 10.4))
    UPD.append(f)
def envelope():
    im = Image.new('RGB', (900, 600), '#FFFFFF'); d = ImageDraw.Draw(im); d.line((0, 0, 450, 330, 900, 0), fill='#C9CBE0', width=12); d.ellipse((375, 240, 525, 390), fill=LOGO); d.ellipse((408, 273, 492, 357), outline='#FFFFFF', width=13); d.text((450, 500), 'For Giulia', font=ui.F('k', 92), fill=INK, anchor='mm'); im.save(f'{TEX_}/envelope.png')
    return group([box((6, .35, 4), (0, 0, 0), mat('#FFFFFF', .6), .1), quad(5.8, 3.85, (0, -.185, 0), pic('envelope', paper=True))])

@shot
def note():
    """three of them carry one little note, which is not little, and throw it to her phone"""
    studio(MINT_); n = dur('note'); th = rel('note', 'note.') - .02; e = envelope(); W = [worker(i, 0, 0, s=.66) for i in (1, 4, 2)]
    def f(t):
        x = -8.5 + 8.5 * eo(t / max(.1, th - .1), 2); s = max(0, t - th); z0 = 0
        for i, w in enumerate(W):
            w.at(x + (i - 1) * 3.6, -1.2 - .3 * (i == 1), 0, 26 * (1 - io((t - th + .25) / .2)))
            if t < th - .12: w.walk(x * 1.6 + i, 26); z0 = max(z0, w.body.location.z)
            else: w.stand(); w.squash(1 - .16 * io((t - th + .12) / .1) * (t < th)); w.g.location.z = w.jump(t, th, 1.5, .34) if t > th else 0
            w.cheer(160, 160); w.head(nod=-16)
        e.location = (x, -1.4 - 26 * s * s, 8.2 + .5 * z0 + 17 * s - 6 * s * s); e.rotation_euler = (R(-6 - 60 * s), R(3 * math.sin(t * 11) + 60 * s), 0); push(t, n)
    UPD.append(f)

@shot
def phone_():
    """the phone comes up through the floor: happy birthday, Giulia"""
    studio(BUTTER_); n = dur('phone'); tn = .12; tg = rel('phone', 'Giulia!'); p = group(phone(S.notify('cafe', tn + .16), 1.75), (0, 0, 0), (0, 0, 0), 10.2); W = [worker(1, 0, 0, s=.62), worker(3, 0, 0, s=.62)]; K = Confetti(tg, 80, (3, 7))
    def f(t):
        u = rise(t, -.12, .34); b = math.exp(-7 * (t - tn - .2)) * math.sin(50 * (t - tn - .2)) if t > tn + .2 else 0; p.location = (.1 * b, 1.4, 5.0 - 14 * (1 - u)); p.rotation_euler = (R(-3), R(-2 + 1.5 * b), 0)
        for i, w in enumerate(W): d = 1 - 2 * i; r = rise(t, .3 + .1 * i, .28); w.stand(); w.at(-5.5 * d, -3.6, -7 + 7 * r + w.jump(t, tg + .06 * i, 1.6, .34) + (w.jump(t, tg + .9 + .08 * i, 1.0, .3) if t > tg + .9 else 0), 18 * d); k = io((t - tg) / .15); w.cheer(24 + 120 * k, 24 + 120 * k); w.head(nod=-8, turn=14 * d)
        K.at(t); push(t, n, (0, -46.5, 12.6), (0, -41.5, 12))
    UPD.append(f)
SHOTS['phone'] = SHOTS.pop('phone_')

@shot
def party():
    """nobody celebrates alone: friends jump out from everywhere"""
    studio(LILAC_); n = dur('party'); g = giulia(.92); T0 = [rel('party', w) - .05 for w in ('nobody', 'celebrates')]; ta = rel('party', 'alone.') - .04
    F = [(friend(0, .84, ORANGE), -4.6, 1.6, T0[0]), (friend(1, .84, MINT), 4.6, 1.6, T0[0] + .2), (friend(3, .8, '#FFFFFF'), -2.5, 4.2, T0[1]), (friend(2, .8, ORANGE), 2.5, 4.2, T0[1] + .2), (worker(2, 0, 0, s=.6), -4.9, -4.2, ta), (worker(0, 0, 0, s=.6), 4.9, -4.2, ta + .06)]
    c = group(cup(ORANGE, '#5A3219'), (0, 0, 0), (0, 0, 0), 1.35); k_, fl = candle(.6, .12); fl.scale = (.62,) * 3; k_.location = (0, 0, .55); k_.parent = c; K = Confetti(ta, 90, seed=9)
    def f(t):
        g.stand(); g.at(0, -1.6, g.jump(t, ta, 1.4, .36)); g.arms(-44, -44, 20); g.head(nod=6 * (1 - io((t - T0[0]) / .2)), turn=20 * math.sin(t * 5) * (T0[0] < t < ta)); c.location = (0, -3.7, 3.55 + g.g.location.z); fl.scale = (.62, .62, .62 + .1 * math.sin(t * 23))
        for i, (p, x, y, h) in enumerate(F):
            r = rise(t, h, .3); p.stand(); up = 1.7 if y > 4 else 0; p.at(x, y, -10 + (10 + up) * r + (p.jump(t, ta + .1 + .07 * i, 1.3, .34) if t > ta + .1 + .07 * i else 0), -3 * x); p.cheer(140 + 12 * math.sin(t * 12 + i), 140 - 12 * math.sin(t * 12 + i)); p.head(nod=-8, tilt=6 * math.sin(t * 6 + i))
        K.at(t); push(t, n)
    UPD.append(f)

@shot
def end():
    """the logo, the crew and their cake"""
    studio(BUTTER_); L = coin(1.95, (0, 0, 0), (0, 0, 0), LOGO, '#FFFFFF'); G, *_, fl = cake(); G.scale = (.42,) * 3; W = [(worker(1, 0, 0, s=.54), -5.4), (worker(3, 0, 0, s=.54), -3.4), (worker(0, 0, 0, s=.54), 3.4), (worker(4, 0, 0, s=.54), 5.4)]
    def f(t):
        s = pop(t, .26); L.scale = (s,) * 3; L.location = (0, 0, 17.2); L.rotation_euler = (0, 0, R(180 * (1 - eo((t - .26) / .5)))); G.location = (0, -1, 0); fl.scale = (1, 1, 1 + .15 * math.sin(t * 19))
        for i, (w, x) in enumerate(W): h = .5 + .14 * i + 1.12 * int(max(0, t - .5 - .14 * i) / 1.12); w.stand(); w.at(x, -1.6 - .8 * (i in (0, 3)), w.jump(t, h, .9, .34), -4 * x); w.cheer(24 if x < 0 else 145, 145 if x < 0 else 24) if abs(x) < 4 else w.cheer(145, 24) if x < 0 else w.cheer(24, 145); w.head(nod=-8)
        push(0, 1)
    UPD.append(f)
if __name__ == '__main__': main()
