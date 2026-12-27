# Food as loyalty stamps: one transparent 3D picture each, for the example cards.
#   /opt/bpy5/bin/python scene.py kurtosz burger [--px 640] [--samples 48]     -> out/<name>.png
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'toykit'))
from counter import *
def light(k=1.):
    area((-7, -9, 11), (0, 0, 2), 6, 900 * k, '#FFE9CC'); area((9, -6, 5), (0, 0, 2), 6, 260 * k, '#FFFFFF'); area((3, 9, 9), (0, 0, 2.5), 4, 900 * k, '#FFF1DC'); world('#FFF4E4', .45)
def kurtosz():
    """a chimney cake: a coil of dough baked on a spit, rolled in cinnamon sugar, with whipped cream on top"""
    N = 5.0; n = 220; H = .8; dough = mat('#C9752F', .5, bump=.25, bscale=3., vary=.18, coat=.25); o = []
    prof = lambda k: ((1.52 + .1 * k / n) * math.cos(2 * pi * N * k / n), (1.52 + .1 * k / n) * math.sin(2 * pi * N * k / n), .42 + (N * H - .3) * k / n)
    o.append(tube([prof(k) for k in range(n + 1)], [.5 * min(1, .25 + k / 14, .25 + (n - k) / 14) for k in range(n + 1)], dough, res=10)); o.append(lathe([(1.2, .2), (1.75, .3), (1.8, 4.1), (1.2, 4.2)], (0, 0, 0), mat('#8E4A1C', .7), 64))
    rnd = random.Random(4); g = box((.075,) * 3, (0, 0, -99), mat('#FFF3DC', .3, coat=.4), .015); c = box((.07,) * 3, (0, 0, -99), mat('#7A3D17', .6), .01)
    for i in range(900):
        k = rnd.uniform(18, n - 18); x, y, z = prof(k); a = rnd.uniform(-1.25, 1.25); q = math.hypot(x, y); r = q + .5 * math.cos(a); o.append(inst(g if i % 3 else c, (x / q * r, y / q * r, z + .5 * math.sin(a)), (rnd.random() * 3, rnd.random() * 3, 0), rnd.uniform(.6, 1.35)))
    cr = mat('#FFF8EC', .42, sss=.1); m = 90; sw = lambda k: 1.32 * (1 - (k / m) ** 1.25)
    o.append(tube([(sw(k) * math.cos(k * .3), sw(k) * math.sin(k * .3), 4.2 + 1.75 * k / m) for k in range(m)], [.62 * (1 - .82 * (k / m) ** 1.3) for k in range(m)], cr, res=10)); o.append(ball(1.25, (0, 0, 4.25), cr, (1, 1, .7)))
    b = berry(.78); b.location = (.62, -.98, 4.72); b.rotation_euler = (R(18), R(16), 0); o.append(b)
    st = tube([(-.45, .1, 4.4), (-1.0, .25, 6.5)], .17, mat('#B5652B', .5, coat=.3)); o.append(st); st2 = tube([(-.45, .1, 4.4), (-1.0, .25, 6.5)], .185, mat('#5A2E18', .35, coat=.6)); st2.scale = (1, 1, 1)
    for i in range(1): st2.location = (.1, .02, 0)
    o.append(st2); camera((-.2, -30, 9.2), (0, 0, 3.05), 100, fstop=22); light(.36); return 7.3
def burger():
    o = []; bun = mat('#D98A35', .38, coat=.45, bump=.06, bscale=1.2, vary=.12); crumb = mat('#F3CF96', .7, bump=.2, bscale=6)
    lathe([(0, 0), (2.35, .0), (2.62, .25), (2.62, .75), (2.45, .92), (0, .92)], (0, 0, 0), bun, 96, sub=1); lathe([(0, .9), (2.44, .9), (2.4, 1.0), (0, 1.0)], (0, 0, 0), crumb, 96)
    # lettuce: a frilly ring that hangs over the edge
    def leaf(z, seed, r0, amp, c):
        n = 260; rnd = random.Random(seed); p = [rnd.uniform(0, 6) for _ in range(4)]; vs = []; fs = []
        for j in range(9):
            u = j / 8
            for i in range(n):
                a = 2 * pi * i / n; w = math.sin(17 * a + p[0]) + .55 * math.sin(29 * a + p[1]) + .4 * math.sin(7 * a + p[2]); vs.append(((r0 + (1.0 + .12 * math.sin(5 * a + p[3])) * u) * math.cos(a), (r0 + (1.0 + .12 * math.sin(5 * a + p[3])) * u) * math.sin(a), z + amp * w * u ** 1.6 - .26 * u ** 2.4))
        for j in range(8): fs += [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for i in range(n)]
        m = merge(vs, fs, mat(c, .4, coat=.3, sss=.05)); q = m.modifiers.new('s', 'SOLIDIFY'); q.thickness = .055
    leaf(1.2, 1, 1.95, .13, '#7CC23A')
    meat = mat('#5B2F1B', .55, bump=.9, bscale=2.6, coat=.3, vary=.25); lathe([(0, 1.3), (2.4, 1.3), (2.68, 1.5), (2.7, 1.95), (2.45, 2.2), (0, 2.22)], (0, 0, 0), meat, 120, lambda a, t: 1 + .012 * math.sin(23 * a) + .01 * math.sin(41 * a + 9 * t), sub=1)
    # cheese: a square slice whose corners melt over the edge
    n = 40; vs = []; fs = []; s = 2.55
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = -s + 2 * s * i / n, -s + 2 * s * j / n; a = R(38); r = math.hypot(x, y); k = max(0, r - 2.45); q = min(r, 2.45 + .3 * (1 - math.exp(-4 * k))) / max(r, 1e-6); x2, y2 = x * q, y * q; vs.append((x2 * math.cos(a) - y2 * math.sin(a), x2 * math.sin(a) + y2 * math.cos(a), 2.33 - 1.05 * k ** 1.15))
    for i in range(n):
        for j in range(n): q = i * (n + 1) + j; fs.append((q, q + 1, q + n + 2, q + n + 1))
    ch = merge(vs, fs, mat('#FFB21E', .28, coat=.5, sss=.08)); q = ch.modifiers.new('s', 'SOLIDIFY'); q.thickness = .13
    to = mat('#E23A26', .22, coat=.7)
    for x, y in ((-1.25, -1.05), (1.3, -1.0), (0, 1.3)): lathe([(0, 2.42), (1.32, 2.42), (1.42, 2.5), (1.42, 2.68), (1.32, 2.76), (0, 2.76)], (x, y, 0), to, 48, sub=1)
    leaf(2.92, 5, 1.85, .11, '#93D048')
    lathe([(0, 2.95), (2.4, 2.95), (2.64, 3.12), (2.7, 3.5), (2.5, 4.15), (2.0, 4.72), (1.2, 5.1), (0, 5.24)], (0, 0, 0), bun, 120, sub=1); rnd = random.Random(8); sd = ball(.13, (0, 0, -99), mat('#FFF0CE', .4, coat=.3), (.72, 1.25, .5), 16); pr = [(2.5, 4.15), (2.0, 4.72), (1.2, 5.1), (0, 5.24)]; P = []
    for _ in range(900):
        r = 2.35 * math.sqrt(rnd.random()); a = rnd.uniform(0, 2 * pi); l = (r * math.cos(a), r * math.sin(a))
        if len(P) < 74 and all((l[0] - q[0]) ** 2 + (l[1] - q[1]) ** 2 > .15 for q in P): P.append(l); u = next(((r - b[0]) / (c[0] - b[0]) * (c[1] - b[1]) + b[1] for b, c in zip(pr, pr[1:]) if c[0] <= r <= b[0]), 5.2); t = math.atan2(.55 * r, 2.1) * 1.35; inst(sd, (*l, u + .06), (0, t, a), 1.)
    camera((0, -30, 8.6), (0, 0, 2.5), 100, fstop=22); light(.38); return 6.9
if __name__ == '__main__':
    A = sys.argv[1:]; opt = {A[i][2:]: int(A[i + 1]) for i in range(len(A)) if A[i].startswith('--')}; names = [a for i, a in enumerate(A) if not a.startswith('--') and not (i and A[i - 1].startswith('--'))]
    for n in names:
        reset(); w = globals()[n](); sc = bpy.context.scene; setup('CYCLES', 100, opt.get('samples', 48)); cam = sc.camera.data; cam.type = 'ORTHO'; cam.ortho_scale = w; cam.animation_data_clear()
        sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = opt.get('px', 640); sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.look = 'None'; sc.render.filepath = os.path.join(HERE_, 'out', n + '.png'); bpy.ops.render.render(write_still=True)
