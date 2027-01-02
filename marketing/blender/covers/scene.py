# Reel covers, all in one style (marketing/instagram/STYLE.md): the crew in blue and white, one giant thing, one flat colour.
#   /opt/bpy5/bin/python scene.py NAME ... --at 0 out [--pct 100] [--samples 24]      then: python3 title.py
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
from stage import *; import random
ui.stand('cafe'); from grounds import GROUND
from crew import *; from counter import big_, group; HAT = '#FFC93C'
def studio(name):
    """floor and wall in one piece of one colour, soft light from the left"""
    m = mat(GROUND[name][0], .8); vs, fs = [], []; prof = [(-60, 0), (9, 0)] + [(9 + 7 * math.sin(R(q)), 7 - 7 * math.cos(R(q))) for q in range(9, 91, 9)] + [(16, 70)]
    for y, z in prof: vs += [(-60, y, z), (60, y, z)]
    for i in range(len(prof) - 1): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new('cyc'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('cyc', me); bpy.context.collection.objects.link(o); add(o, m)
    area((-15, -26, 28), (0, 0, 6), 13, 5200, '#FFF1DC'); area((18, -20, 14), (0, 0, 7), 12, 1300, '#E4E9FF'); area((0, 8, 30), (0, 2, 8), 10, 1500, '#FFFFFF'); world('#FFFFFF', .5)
    camera(0, 0, 60, fstop=11, keys=[(0, (0, -48.5, 13), (0, 0, 9.5), (0, -1, 6))])
def cover(name):
    def deco(f):
        def g(): studio(name); f()
        SHOTS[name] = g; return g
    return deco
def star(r, m, loc, d=.9):
    pts = [(math.cos(R(90 + 36 * k)) * r * (1 if k % 2 == 0 else .5), math.sin(R(90 + 36 * k)) * r * (1 if k % 2 == 0 else .5)) for k in range(10)]; vs = [(x, y, z) for y in (-d / 2, d / 2) for x, z in pts]; me = bpy.data.meshes.new('star'); me.from_pydata(vs, [], [tuple(range(10)), tuple(range(19, 9, -1))] + [(k, k + 10, (k + 1) % 10 + 10, (k + 1) % 10) for k in range(10)]); me.update(); import bmesh
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free(); o = bpy.data.objects.new('star', me); bpy.context.collection.objects.link(o); add(o, m, bevel=.22, seg=5); o.location = loc; return o

@cover('inside-phone')
def _():
    group(phone(S.scan('cafe', 99, 0), 1.0), (0, .4, 5.9), (R(-3), 0, R(-5)), 6.6)
    a = worker(0, .1, 2.6, 7.3, 0, .8); a.cheer(140, 140); a.head(nod=-4)
    b = worker(1, -5.5, -.8, 0, 28); b.arms(-80, -80, 14); b.head(turn=8, nod=-10); c = worker(2, 5.4, -.8, 0, -28); c.cheer(20, 152); c.head(turn=-6, nod=-8)
@cover('street')
def _():
    p = Person('#FF8FA0', 3, '#B5562B', 'long', trousers='#2B3350', phone=True, scale=1.28); p.at(1.9, 0, 0, 48); p.walk(1.2, 32); p.head(nod=24)
    w = worker(4, -4.9, -.6, 1.1, 22, .78); w.cheer(148, 148); w.head(nod=-8, turn=10)
    g = group([box((5.6, .3, 2.5), (0, 0, 0), mat(CREAM, .5), .12), quad(5.3, 2.2, (0, -.17, 0), pic(label('hey', ['HEY!'], 230, HAT, INK, 900, 374), paper=True))], (-4.9, -.9, 9.6), (0, R(-6), 0))
@cover('three-oclock')
def _():
    g, at_ = clock((0, 2, 6.3), 5.9); at_(3)
    a = worker(0, -4.7, -2.6, 0, 8, .82); a.head(nod=-8, tilt=-10, turn=26); a.arms(-6, -6)
    b = worker(1, 4.9, -2.8, 0, -8, .82); b.arms(-6, -6); b.head(nod=-8, tilt=10, turn=-26)
@cover('dominoes')
def _():
    for i in range(4):
        q = group([box((4.6, 1.0, 8.6), (0, 0, 4.3), mat(ORANGE if i == 3 else BLUE, .35, coat=.5), .3)] + [group([cup_disc(1.5, bg=ORANGE if i == 3 else BLUE)], (0, -.55, 5.8))], (-1.5 + 2.2 * i, -1.5 + 1.7 * i, 0), (R(0), R(14 - 3 * i), R(-32)))
    w = worker(2, -6.2, -2.6, 0, 62, .84); w.arms(-86, -86, 6); w.body.rotation_euler[0] = R(14); w.head(nod=-6, turn=-22)
@cover('double')
def _():
    for x, z, r in ((-3.8, 10.4, -10), (3.8, 10.4, 10)): d = cup_disc(3.6, bg=LOGO); d.location = (x, .4, z); d.rotation_euler = (0, R(r), 0)
    for i, x in ((1, -3.7), (4, 3.7)): w = worker(i, x, -.4, 0, 0, .78); w.cheer(158, 158); w.head(nod=-14)
@cover('birthday')
def _():
    c = [lathe([(0, 0), (5.2, 0), (5.3, .3), (5.3, 3.2), (5.0, 3.5), (0, 3.5)], (0, 1.5, 0), mat('#FFB3C1', .5), sub=1), lathe([(0, 3.4), (3.4, 3.4), (3.5, 3.7), (3.5, 6.2), (3.2, 6.5), (0, 6.5)], (0, 1.5, 0), mat(CREAM, .5), sub=1), cyl(.42, 3.2, (0, 1.5, 8.0), mat(LOGO, .4, coat=.4), .06), lathe([(0, 0), (.42, .3), (.5, .7), (.25, 1.3), (0, 1.8)], (0, 1.5, 9.8), mat('#FFB52E', .3, emit=2.2), sub=1)]
    for k in range(20): a = k * 2 * pi / 20; ball(.46, (5.2 * math.cos(a), 1.5 + 5.2 * math.sin(a), 3.45), mat(CREAM, .5)); ball(.34, (3.4 * math.cos(a), 1.5 + 3.4 * math.sin(a), 6.45), mat('#FF8FA0', .5))
    a = worker(3, -5.0, -4.4, 0, 22, .74); a.cheer(160, 24); a.head(nod=-10); b = worker(2, 5.0, -4.4, 0, -22, .74); b.cheer(24, 160); b.head(nod=-10); d = worker(0, 2.1, .2, 6.5, -10, .5); d.cheer(120, 120)
@cover('friend')
def _():
    c = pic(lambda t: ui.card('cafe', 6), paper=True, rough=.35); g = group([box((7.7, .5, 9.7), (0, .3, 0), mat(CREAM, .4, coat=.3), .3), rquad(7.2, 9.15, .4, (0, 0, 0), c)], (0, .8, 6.3), (R(-4), R(-5), 0))
    a = worker(0, -4.7, -1.8, 0, 26, .84); a.cheer(24, 128); a.head(turn=14, nod=-4); b = Person('#FF8FA0', 1, '#1C1512', 'bun', trousers='#2B3350', scale=.84); b.at(4.8, -1.8, 0, -26); b.cheer(128, 24); b.head(turn=-14, nod=-4)
@cover('review')
def _():
    s = star(6.4, mat('#FFC21F', .3, coat=.6), (0, 1.2, 8.0), 1.9); s.rotation_euler = (0, R(-7), R(-4))
    a = worker(1, -4.6, -2.0, 0, 26, .82); a.arms(-100, -100, 10); a.head(nod=-14); b = worker(4, 4.7, -2.0, 0, -26, .82); b.cheer(140, 30); b.head(nod=-14)
@cover('three-cafes')
def _():
    for x, c, y in ((-5.2, ORANGE, 1.2), (0, MINT, 2.0), (5.2, '#FF8FA0', 1.2)):
        box((4.9, 3.4, 9.4), (x, y, 4.7), mat(c, .6), .14); box((1.6, .2, 4.4), (x + 1.2, y - 1.75, 2.2), mat(INK, .4), .05); box((1.9, .2, 2.6), (x - 1.0, y - 1.75, 3.2), mat('#FFD08A', .4, emit=.9), .05)
        for k in range(6): box((.86, 1.8, .28), (x - 2.15 + .86 * k, y - 2.3, 6.0), mat(INK if k % 2 == 0 else CREAM, .5), .05, (R(24), 0, 0))
        d = cup_disc(1.4, bg=LOGO); d.location = (x, y - 2.0, 8.0)
    for i, x in ((0, -5.2), (3, 0), (2, 5.2)): w = worker(i, x * .98, -4.6, 0, -x * 3, .46); w.cheer(150 if i == 3 else 20, 150 if i != 0 else 20); w.head(nod=-8)
@cover('coins')
def _():
    g, w = mat('#FFC72E', .3, .3, coat=.4), mat('#F6F3EA', .3, .2, coat=.5); r = 4.9
    def coin(r, h, loc, rot):
        """a gold and cream coin with a euro sign, its face up"""
        t = big_('\u20ac', r * 1.15, '#F2A91E', .12); t.location = (0, 0, h); t.rotation_euler = (0, 0, 0)
        rim = lathe([(0, 0), (r * .96, 0), (r, .1), (r, h - .1), (r * .96, h), (r * .88, h), (r * .85, h - .12), (0, h - .12)], (0, 0, 0), g, 144, lambda a, t: 1 + .01 * (math.cos(60 * a) > 0) * (.15 < t < .4))
        return group([rim, cyl(r * .66, .1, (0, 0, h - .06), w, .03), t], loc, rot)
    coin(r, 1.3, (0, 2.0, 4.95), (R(86), 0, R(-9)))
    q = random.Random(4)
    for x, y, n in ((-6.6, 1.2, 3), (6.7, 1.0, 6)):
        for k in range(n): coin(1.75, .55, (x + q.uniform(-.12, .12), y + q.uniform(-.1, .1), .56 * k), (0, 0, q.uniform(0, 6)))
    a = worker(3, -4.9, -3.0, 0, 26, .78); a.arms(-100, -100, 10); a.head(nod=-14); b = worker(0, 4.9, -3.0, 0, -26, .78); b.cheer(150, 30); b.head(nod=-14); d = worker(2, .2, 1.4, 9.95, -6, .5); d.cheer(130, 130)
@cover('matcha')
def _():
    sys.path.append(os.path.join(H, '..', 'matcha')); import tea
    b, f = tea.chawan('#FBF6E6', '#4F7F2C', 7.0); b.location = (0, 1.2, 0); w = tea.chasen(); w.scale = (3.3,) * 3; w.location = (1.3, 1.6, 3.0); w.rotation_euler = (R(-4), R(12), .4); g = tea.latte(); g.scale = (.001,) * 3; g.location = (0, 0, -40)
    for x, y, c in ((-2.5, -.3, '#F2A9A0'),): torus(1.05, .38, (x, y, 4.62), mat(c, .3, coat=.8))
    d = worker(3, -2.5, -.3, 3.35, 14, .46); d.cheer(150, 150); d.head(nod=-8)
    a = worker(0, -5.0, -4.6, 0, 22, .74); a.cheer(140, 24); a.head(turn=10, nod=-10); c = worker(1, 5.0, -4.6, 0, -22, .74); c.cheer(24, 140); c.head(turn=-10, nod=-10)
@cover('somewhere')
def _():
    import importlib.util as iu; q = iu.spec_from_file_location('somewhere_', os.path.join(H, '..', 'somewhere', 'scene.py')); M = iu.module_from_spec(q); M.FLY = .42; q.loader.exec_module(M)
    l = mat('#7A4526', .6, bump=.2, bscale=2); li = mat('#5C3119', .7); st = mat('#E0A870', .7)
    box((11.6, 1.0, 7.2), (0, 1.9, 3.6), li, .45); box((11.6, .9, 5.4), (0, -.2, 2.7), l, .45); box((3.0, .5, 1.7), (4.6, -.75, 3.6), l, .3); ball(.42, (3.9, -1.05, 3.6), mat('#E8C36A', .25, .9), (1, .5, 1))
    for k in range(13): box((.5, .08, .1), (-5.1 + .85 * k, -.68, 4.95), st, .03)
    for i, (x, z, a, y) in enumerate(((-3.6, 7.4, -24, 1.2), (3.7, 7.2, 22, 1.25), (-1.6, 8.6, -9, .9), (1.9, 8.3, 12, .7), (.1, 7.0, -3, .45), (-3.0, 5.9, -13, .4), (3.2, 5.8, 9, .35))):
        p = M.plastic([4, 6, 0, 7, 1, 5, 3][i], .86); p.location = (x, y, z); p.rotation_euler = (R(-3), R(a), 0)
    for i, (x, y, a) in enumerate(((-3.0, -5.4, 18), (2.6, -6.2, -24))): p = M.plastic([8, 2][i], .5); p.location = (x, y, .06 + .05 * i); p.rotation_euler = (R(-90), 0, R(a))
    a = worker(0, -5.4, -2.6, 0, 26, .8); a.arms(-6, -6); a.head(nod=-6, tilt=-10, turn=24); b = Person('#FF7A4D', 1, '#1C1512', 'bun', trousers='#2B3350', scale=.8); b.at(5.3, -2.6, 0, -26); b.cheer(128, 24); b.head(nod=-8, turn=-20, tilt=8)
@cover('car-wash')
def _():
    import importlib.util as iu; q = iu.spec_from_file_location('wash_', os.path.join(H, '..', 'carwash', 'wash.py')); M = iu.module_from_spec(q); q.loader.exec_module(M)
    c = M.Car(M.CORAL, scale=1.52); c.at(.2, 2.2, 0, -106)
    M.foam([(-.4, 0, 5.7, 1.4), (.9, .7, 5.5, 1.), (-1.8, -.7, 5.5, 1.1), (1.3, -1.2, 5.3, .8), (3.3, .8, 3.5, .8), (3.4, -.9, 3.45, .7)], parent=c.b); M.foam([(-6.2, -1.2, .3, 1.2), (-5.0, -2.0, .2, .8), (6.3, -1.0, .3, 1.3), (5.2, -2.2, .2, .7)])
    a = worker(0, -5.1, -5.4, 0, 26, .7); a.cheer(150, 30); a.head(turn=10, nod=-10); b = worker(1, 5.1, -5.4, 0, -26, .7); b.cheer(30, 150); b.head(turn=-10, nod=-10)
if __name__ == '__main__': main()
