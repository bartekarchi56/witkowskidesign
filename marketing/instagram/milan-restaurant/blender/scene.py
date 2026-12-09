# Milan restaurant reel: a stylised trattoria (outside at X=0, dining room at X=30, long table at X=45),
# a regular who walks past, diners, a waiter with a cake. Everything is posed per frame in Python.
#   xvfb-run -a blender -b --factory-startup -P blender/scene.py -- first last
import bpy, os, sys, math
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'inna', 'blender'))
from inna import part, empty, mat, hexc, setup_render, MATS
MATS_ALL = lambda: MATS
OUT = os.path.join(HERE, '..', 'frames'); os.makedirs(OUT, exist_ok=True)
FPS = 30; D = math.radians
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
F0, F1 = (int(argv[0]), int(argv[1])) if len(argv) >= 2 else (0, 0)

bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = FPS
setup_render(sc, 1080, 1920); sc.display.render_aa = '5'
W = bpy.data.worlds.new('w'); sc.world = W
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam

def box(n, a, b, col, sub=0):
    a, b = Vector(a), Vector(b); return part(n, 'cube', None, (a + b) / 2, (b - a) / 2, col, sub=sub, smooth=bool(sub))
def text(n, s, at, size, col, rot=(D(90), 0, 0), font='InterDisplay-Black.otf'):
    cu = bpy.data.curves.new(n, 'FONT'); cu.body = s; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .01
    cu.font = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/' + font)
    o = bpy.data.objects.new(n, cu); sc.collection.objects.link(o); o.location = at; o.rotation_euler = rot; cu.materials.append(mat(col)); return o

# ---------------- outside: the trattoria ----------------
CREAM, GREEN, GOLD, BLUE, WIN = '#efe3cb', '#1f4d3a', '#d4a72c', '#2B32FF', '#ffcf7a'
WINM = mat(WIN)
box('street', (-12, -14, -.02), (12, -2.1, 0), '#6d6863')
box('walk', (-12, -2.1, 0), (12, 0, .12), '#c9c1b3')
box('curb', (-12, -2.2, 0), (12, -2.05, .14), '#a39b8e')
for i in range(-11, 12, 2): box(f'line{i}', (i, -8.1, 0), (i + 1.1, -7.9, .005), '#e8e2d6')
box('facade', (-3, 0, 0), (3, .4, 5.2), CREAM)
box('cornice', (-3.05, -.08, 5.0), (3.05, .4, 5.2), '#e2d3b4')
box('front', (-1.75, -.1, .12), (1.75, 0, 2.75), GREEN)
for s in (-1, 1):
    box(f'win{s}', (s * .55 if s > 0 else -1.5, -.12, .6), (1.5 if s > 0 else -.55, -.09, 2.35), WIN)
    for k in range(2):  # mullions
        x = s * (.55 + (k + 1) * .95 / 3); box(f'mul{s}{k}', (x - .02, -.14, .6), (x + .02, -.11, 2.35), GREEN)
    part(f'pot{s}', 'cyl', None, (s * 2.15, -.35, .32), (.2, .2, .2), '#b5603f')
    part(f'bush{s}', 'sphere', None, (s * 2.15, -.35, .75), (.32, .32, .36), '#3f7d3a')
box('door', (-.42, -.13, .12), (.42, -.1, 2.4), '#5b3a24')
box('doorwin', (-.32, -.15, 1.2), (.32, -.12, 2.25), WIN)
box('openbg', (.95, -.17, 1.85), (1.35, -.15, 2.1), '#1fae5b')
text('opentxt', 'OPEN', (1.15, -.18, 1.975), .13, '#ffffff')
for k in range(9):  # striped awning
    x0 = -1.9 + k * 3.8 / 9
    o = box(f'aw{k}', (x0, -.55, -.01), (x0 + 3.8 / 9, .55, .01), '#ffffff' if k % 2 else '#2B4BA8')
    o.location = (0, -.42, 3.05); o.rotation_euler = (D(-28), 0, 0)
    box(f'val{k}', (x0, -.93, 2.7), (x0 + 3.8 / 9, -.9, 2.88), '#ffffff' if k % 2 else '#2B4BA8')
text('sign', 'TRATTORIA', (0, -.03, 3.75), .5, GOLD, font='InterDisplay-ExtraBold.otf')
for x in (-2, 0, 2):  # upper floor
    box(f'uw{x}', (x - .35, -.03, 4.0), (x + .35, 0, 4.85), '#7a9aa6')
    for s in (-1, 1): box(f'sh{x}{s}', (x + s * .38 - .16, -.05, 3.98), (x + s * .38 + .16, -.02, 4.87), GREEN)
    box(f'bal{x}', (x - .45, -.25, 3.9), (x + .45, 0, 3.95), '#2a2a2a')
box('nbL', (-7, .2, 0), (-3, .6, 4.6), '#c46a4a'); box('nbR', (3, .2, 0), (7, .6, 5.6), '#d9a35b')
for x in (-6, -4.4, 4, 5.6):
    for z in (1.2, 3.0) if abs(x) > 3 else ():
        box(f'nw{x}{z}', (x - .35, .15, z), (x + .35, .2, z + .9), '#5d7782')
part('lampP', 'cyl', None, (2.7, -1.75, 1.6), (.04, .04, 1.6), '#2a2a2a')
part('lampH', 'sphere', None, (2.7, -1.75, 3.25), (.16, .16, .2), '#ffe2a0')
part('bistro', 'cyl', None, (-2.4, -1.1, .85), (.32, .32, .02), '#e8e2d6'); part('bistroL', 'cyl', None, (-2.4, -1.1, .5), (.03, .03, .35), '#2a2a2a')
bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.035, major_segments=64, minor_segments=8)
RING = bpy.context.object; RING.location = (0, -1.05, .14); RING.data.materials.append(mat(BLUE))
bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.02, major_segments=64, minor_segments=8)
RING2 = bpy.context.object; RING2.location = (0, -1.05, .14); RING2.data.materials.append(mat('#7f86ff'))

# ---------------- people ----------------
SKINS = ['#f2c4a0', '#e0a882', '#c98b62', '#f5d0b0', '#a86f4c']
def person(n, coat, skin='#f2c4a0', hair='#3b2a20', legs='#2a2a2e', long_hair=False, scarf=None, apron=False):
    P = {}; r = empty(n, (0, 0, 0)); P['root'] = r
    for s in (-1, 1):
        h = empty(f'{n}h{s}', (s * .1, 0, .86), r); P[f'hip{s}'] = h
        part(f'{n}l{s}', 'cyl', h, (s * .1, 0, .47), (.075, .075, .4), legs)
        part(f'{n}f{s}', 'sphere', h, (s * .1, -.05, .05), (.08, .14, .055), '#1c1c20')
        part(f'{n}Sth{s}', 'cyl', h, (s * .1, 0, .65), (.08, .08, .21), legs)
        part(f'{n}Ssh{s}', 'cyl', h, (s * .1, .21, .44), (.07, .07, .21), legs, rot=(D(90), 0, 0))
        part(f'{n}Sft{s}', 'sphere', h, (s * .1, .44, .38), (.08, .055, .14), '#1c1c20')
    b = empty(f'{n}b', (0, 0, .86), r); P['body'] = b
    part(f'{n}t', 'sphere', b, (0, 0, 1.2), (.23, .15, .38), coat)
    if apron: part(f'{n}ap', 'cube', b, (0, -.13, 1.0), (.17, .03, .25), '#1c1c20', sub=1)
    if scarf: part(f'{n}sc', 'cyl', b, (0, 0, 1.5), (.12, .11, .05), scarf)
    for s in (-1, 1):
        a = empty(f'{n}a{s}', (s * .23, 0, 1.43), b); P[f'arm{s}'] = a
        part(f'{n}u{s}', 'cyl', a, (s * .26, 0, 1.2), (.06, .06, .24), coat)
        part(f'{n}k{s}', 'sphere', a, (s * .27, 0, .93), (.055, .055, .06), skin)
    hd = empty(f'{n}hd', (0, 0, 1.52), b); P['head'] = hd
    part(f'{n}n', 'cyl', hd, (0, 0, 1.56), (.06, .06, .05), skin)
    part(f'{n}hh', 'sphere', hd, (0, 0, 1.73), (.15, .145, .165), skin)
    part(f'{n}hr', 'sphere', hd, (0, .025, 1.79), (.158, .15, .13), hair)
    if long_hair: part(f'{n}lh', 'sphere', hd, (0, .07, 1.62), (.16, .1, .2), hair)
    for s in (-1, 1):
        part(f'{n}e{s}', 'sphere', hd, (s * .055, -.135, 1.74), (.018, .01, .024), '#17171c')
        part(f'{n}ch{s}', 'sphere', hd, (s * .085, -.12, 1.68), (.025, .008, .015), '#f08a7a')
    part(f'{n}no', 'sphere', hd, (0, -.15, 1.7), (.02, .02, .025), skin)
    part(f'{n}m', 'sphere', hd, (0, -.138, 1.64), (.035, .008, .012), '#8a3a3a')
    P['objs'] = [o for o in bpy.data.objects if o.name.startswith(n) and o.type == 'MESH']
    P['legs'] = [o for o in P['objs'] if o.name.startswith((f'{n}l', f'{n}f')) and not o.name.startswith(f'{n}lh')]
    P['sit'] = [o for o in P['objs'] if o.name.startswith(f'{n}S')]
    P['seated'] = False
    return P

def place(P, at, rz=0, seated=False):
    P['root'].location = Vector(at) + Vector((0, 0, -.38 if seated else 0)); P['root'].rotation_euler = (0, 0, D(rz))
    for s in (-1, 1): P[f'hip{s}'].rotation_euler = (D(-88) if seated else 0, 0, 0)
    P['seated'] = seated
def show(P, v):
    for o in P['objs']: o.hide_render = not v or (o in P['legs'] if P['seated'] else o in P['sit'])

MAN = person('man', '#22305e', '#f2c4a0', '#4a3022', scarf='#b23a48')
PHONE = part('phone', 'cube', MAN['arm1'], (.27, -.05, .86), (.04, .008, .075), '#5a7cff')

# ---------------- dining room ----------------
X = 30
def room(x0, name):
    box(f'{name}floor', (x0 - 7, -6, -.02), (x0 + 7, 4, 0), '#9a6a43')
    for k in range(-7, 7): box(f'{name}pl{k}', (x0 + k, -6, 0), (x0 + k + .03, 4, .004), '#7d5434')
    box(f'{name}wall', (x0 - 7, 3, 0), (x0 + 7, 3.3, 4), CREAM)
    box(f'{name}wains', (x0 - 7, 2.95, 0), (x0 + 7, 3, 1.1), '#6b3f27')
    box(f'{name}wallL', (x0 - 7, -6, 0), (x0 - 6.8, 3.3, 4), '#e6d6b8')
    box(f'{name}shelf', (x0 - 2.6, 2.7, 1.9), (x0 + 2.6, 3, 1.95), '#6b3f27')
    for k in range(14):
        part(f'{name}bt{k}', 'cyl', None, (x0 - 2.4 + k * .37, 2.85, 2.13), (.05, .05, .17), ['#2f5d3a', '#7a1f2b', '#2f5d3a', '#c9a227'][k % 4])
    for k, xx in enumerate((-4.2, 3.6)):
        box(f'{name}pic{k}', (x0 + xx - .5, 2.93, 2.2), (x0 + xx + .5, 2.95, 2.9), GOLD)
        box(f'{name}picin{k}', (x0 + xx - .42, 2.92, 2.27), (x0 + xx + .42, 2.93, 2.83), ['#b5603f', '#4f7a8a'][k])
    for xx in (-3, 0, 3):
        part(f'{name}cord{xx}', 'cyl', None, (x0 + xx, .6, 3.4), (.01, .01, .6), '#2a2a2a')
        part(f'{name}lamp{xx}', 'cone', None, (x0 + xx, .6, 2.7), (.28, .28, .16), GOLD)
        part(f'{name}bulb{xx}', 'sphere', None, (x0 + xx, .6, 2.55), (.08, .08, .08), '#fff1c4')
room(X, 'R')
def legs4(n, x0, y0, x1, y1, h=.44, col='#5a3420'):
    for i, (lx, ly) in enumerate(((x0, y0), (x1 - .04, y0), (x0, y1 - .04), (x1 - .04, y1 - .04))):
        box(f'{n}lg{i}', (lx, ly, 0), (lx + .04, ly + .04, h), col)
def table(n, at, rx=.45, ry=.45, round_=True):
    x, y = at
    if round_: part(f'{n}top', 'cyl', None, (x, y, .76), (rx, ry, .03), '#c0392b'); part(f'{n}cl', 'cyl', None, (x, y, .79), (rx * .78, ry * .78, .004), '#f3ede2')
    else: box(f'{n}top', (x - rx, y - ry, .73), (x + rx, y + ry, .79), '#c0392b'); box(f'{n}cl', (x - rx * .9, y - ry * .55, .79), (x + rx * .9, y + ry * .55, .795), '#f3ede2')
    part(f'{n}leg', 'cyl', None, (x, y, .38), (.05, .05, .38), '#2a2a2a')
    part(f'{n}wine', 'cyl', None, (x + .12, y + .05, .9), (.035, .035, .11), '#2f5d3a')
TABLES = [(X + dx, dy) for dy in (1.5, -.3) for dx in (-2.4, 0, 2.4)]
DINERS = []
import random; random.seed(4)
COATS = ['#e07a5f', '#3d405b', '#81b29a', '#f2cc8f', '#6d597a', '#457b9d', '#e9c46a', '#264653', '#b56576', '#2a9d8f', '#f4a261', '#8d99ae']
HAIRS = ['#2b1d14', '#5a3a22', '#c9a227', '#17171c', '#8a4b2a']
for i, (x, y) in enumerate(TABLES):
    table(f'T{i}', (x, y))
    for j, (dy, rz) in enumerate(((.7, 0), (-.7, 180))):
        box(f'T{i}ch{j}', (x - .22, y + dy - .2, .44), (x + .22, y + dy + .2, .5), '#6b3f27'); legs4(f'T{i}ch{j}', x - .21, y + dy - .19, x + .21, y + dy + .19)
        by = y + dy + (.17 if rz == 0 else -.21); box(f'T{i}bk{j}', (x - .22, by, .5), (x + .22, by + .04, 1.0), '#6b3f27')
        k = len(DINERS); p = person(f'd{k}_', COATS[k % len(COATS)], random.choice(SKINS), random.choice(HAIRS), long_hair=k % 2 == 0)
        place(p, (x, y + dy * 1.05, 0), rz, seated=True); p['seat'] = (x, y + dy * 1.05); DINERS.append(p)

# ---------------- long table (birthday) ----------------
L = 45
room(L, 'B')
table('LT', (L, .8), 1.6, .45, round_=False)
GUESTS = []
SEATS = ((L - 1.24, 1.5, 0), (L - .62, 1.5, 0), (L, 1.5, 0), (L + .62, 1.5, 0), (L + 1.24, 1.5, 0), (L - 2.05, .8, 90), (L + 2.05, .8, -90))
for k, (x, y, rz) in enumerate(SEATS):
    p = person(f'g{k}_', COATS[(k * 5 + 1) % len(COATS)], SKINS[k % len(SKINS)], HAIRS[k % len(HAIRS)], long_hair=k % 2 == 1, scarf='#c9a227' if k == 2 else None)
    place(p, (x, y, 0), rz, seated=True); show(p, True); GUESTS.append(p)
    ux, uy = round(-math.sin(D(rz)), 3), round(math.cos(D(rz)), 3)   # direction behind the guest
    box(f'gch{k}', (x - .22, y - .2, .44), (x + .22, y + .2, .5), '#6b3f27'); legs4(f'gch{k}', x - .21, y - .19, x + .21, y + .19)
    bx, by = x + ux * .19, y + uy * .19
    box(f'gbk{k}', (bx - (.02 if ux else .22), by - (.22 if ux else .02), .5), (bx + (.02 if ux else .22), by + (.22 if ux else .02), 1.0), '#6b3f27')
WAITER = person('wt', '#ffffff', '#e0a882', '#17171c', legs='#1c1c20', apron=True)
CAKE = empty('cake', (0, 0, 0))
part('ctray', 'cyl', CAKE, (0, 0, 0), (.25, .25, .01), '#c0c6cc')
part('cbase', 'cyl', CAKE, (0, 0, .08), (.18, .18, .07), '#fff3e0')
part('ctop', 'cyl', CAKE, (0, 0, .155), (.185, .185, .012), '#f28fad')
for k in range(5):
    a = k / 5 * 2 * math.pi; cx, cy = .1 * math.cos(a), .1 * math.sin(a)
    part(f'cnd{k}', 'cyl', CAKE, (cx, cy, .22), (.008, .008, .05), '#9ad0ec')
    part(f'fl{k}', 'sphere', CAKE, (cx, cy, .29), (.012, .012, .025), '#ffd23f')

# ---------------- motion ----------------
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return Vector(a).lerp(Vector(b), k)
TGT = [Vector()]
def look(pos, tgt, lens):
    TGT[0] = Vector(tgt)
    cam.location = pos; cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
def walk(P, t, speed=1.0, amp=24):
    ph = t * 2 * math.pi * speed
    for s in (-1, 1):
        P[f'hip{s}'].rotation_euler = (D(amp * s * math.sin(ph)), 0, 0)
        P[f'arm{s}'].rotation_euler = (D(-amp * .8 * s * math.sin(ph)), 0, 0)
    return abs(math.sin(ph)) * .03
def still(P):
    for s in (-1, 1): P[f'hip{s}'].rotation_euler = (0, 0, 0); P[f'arm{s}'].rotation_euler = (0, 0, 0)
def chat(P, t, k, cheer=0.):
    P['head'].rotation_euler = (D(4 * math.sin(t * 1.7 + k)), 0, D(14 * math.sin(t * .9 + k * 2)))
    P['body'].rotation_euler = (D(3 * math.sin(t * 2.3 + k)), 0, 0)
    for s in (-1, 1):   # forearms resting on the table; a cheer lifts them up and out
        talk = 10 * max(0, math.sin(t * 1.1 + k * 3 + s)) ** 4
        up = cheer * (78 + 10 * math.sin(t * 7 + k + s))
        P[f'arm{s}'].rotation_euler = (D(-60 - talk - up), 0, D(s * 28 * cheer))
def pop(x):
    if x <= 0: return 0.
    x = min(1., x); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
ORDER = [8, 9, 6, 7, 10, 11, 2, 3, 0, 1, 4, 5]
def mood(sky, night=False):
    W.color = hexc(sky)[:3]
    mat(WIN).diffuse_color = hexc('#ffd36b' if night else WIN)
    mat(CREAM).diffuse_color = hexc('#9d927f' if night else CREAM)
    mat('#c9c1b3').diffuse_color = hexc('#6f6a66' if night else '#c9c1b3')
    mat('#6d6863').diffuse_color = hexc('#3a3d4a' if night else '#6d6863')

# shots: (start, end, render?) between them the compose script draws 2D screens
SHOTS = [(0, 2.4), (2.4, 4.9), (7.6, 12), (19.5, 24), (24, 28), (37.5, 41.9), (53, 62.6), (62.6, 66.6)]
def pose(t):
    show(MAN, 7.6 <= t < 22.8); PHONE.hide_render = not (10.8 <= t < 20.6)
    for r in (RING, RING2): r.hide_render = not (8.5 <= t < 24)
    if 8.5 <= t < 24:
        k = ((t - 8.5) % 1.4) / 1.4; RING.scale = (1, 1, 1); RING2.scale = (1 + k * .6,) * 3
    for i, p in enumerate(DINERS):
        if 24 <= t < 28: v = 1. if i in (8, 9) else 0.
        elif t < 4.9: v = pop((t - 3.3 - ORDER.index(i) * .07) / .3)
        else: v = 1.
        show(p, v > 0); p['root'].scale = (max(v, .001),) * 3
        chat(p, t, i)
    cheer = ease((t - 58.6) / .6) if t > 58.6 else 0
    for i, p in enumerate(GUESTS):
        chat(p, t, i * 1.3, cheer)
        if cheer: p['root'].location.z = -.36 + .03 * abs(math.sin(t * 7 + i))
    # the regular
    if 7.6 <= t < 12:
        x = -3.8 + 3.5 * ease((t - 7.6) / 3.4) if t < 11 else -.3
        place(MAN, (x, -1.25, .12), 90)
        if t < 11: MAN['root'].location.z += walk(MAN, t, 1.1)
        else: still(MAN)
        if t >= 10.8:
            k = ease((t - 10.8) / .5); MAN['arm1'].rotation_euler = (D(-120 * k), 0, D(-40 * k)); MAN['head'].rotation_euler = (D(18 * k), 0, D(-10 * k))
        else: MAN['head'].rotation_euler = (0, 0, D(12 * math.sin(t * 2)))
    elif 19.5 <= t < 22.8:
        still(MAN)
        if t < 20.6:
            place(MAN, (-.3, -1.25, .12), 90); k = 1 - ease((t - 20.1) / .5)
            MAN['arm1'].rotation_euler = (D(-120 * k), 0, D(-40 * k)); MAN['head'].rotation_euler = (D(18 * k), 0, D(-10 * k))
        else:
            k = ease((t - 20.6) / .5); y = -1.25 + 1.15 * ease((t - 21) / 1.7)
            x = -.3 + .3 * ease((t - 20.8) / 1)
            place(MAN, (x, y, .12), 90 + 90 * k)
            MAN['root'].location.z += walk(MAN, t, 1.1); MAN['head'].rotation_euler = (0, 0, 0)
    # waiter and cake
    show(WAITER, t >= 53)
    if t < 58.4:
        x = L - 4.2 + 3.89 * ease((t - 54.2) / 4.0); place(WAITER, (x, 2.25, 0), -90 + 0)
        if t < 58.2: WAITER['root'].location.z += walk(WAITER, t, 1.0, 18)
        for s in (-1, 1): WAITER[f'arm{s}'].rotation_euler = (D(-75), 0, 0)
        CAKE.location = Vector((x, 2.25 - .42, 1.32)) ; CAKE.rotation_euler = (0, 0, 0)
        WAITER['root'].rotation_euler = (0, 0, D(0))
    else:
        place(WAITER, (L - .31, 2.25, 0), 0); still(WAITER)
        k = ease((t - 58.4) / .6); CAKE.location = lerp((L - .31, 1.83, 1.32), (L, .75, .8), k) + Vector((0, 0, .45 * math.sin(math.pi * k)))
        for s in (-1, 1): WAITER[f'arm{s}'].rotation_euler = (D(-75 * (1 - k)), 0, 0)
    # camera and mood
    if t < 2.4: mood('#f2a978'); look(lerp((0, -10.5, 1.6), (0, -7.2, 1.9), ease(t / 2.4)), (0, 0, 2.2), 30)
    elif t < 4.9: look(lerp((X - .6, -4.7, 2.2), (X - .2, -4.1, 2.0), ease((t - 2.4) / 2.5)), (X, .4, 1.0), 22)
    elif t < 12: mood('#bfe0f5'); look(lerp((-1.6, -8.0, 1.7), (-.6, -7.0, 1.7), ease((t - 7.6) / 4.4)), lerp((-1.6, 0, 2.0), (-.3, 0, 2.0), ease((t - 7.6) / 4.4)), 30)
    elif t < 24: mood('#bfe0f5'); look(lerp((2.6, -7.4, 1.7), (2.0, -6.6, 1.7), ease((t - 19.5) / 4.5)), (-.2, -.4, 1.5), 30)
    elif t < 28: look(lerp((X + 3.4, -2.6, 1.75), (X + 2.8, -2.0, 1.6), ease((t - 24) / 4)), (X, -.3, 1.05), 30)
    elif t < 41.9: look(lerp((X - 5.6, -4.6, 2.9), (X - 4.9, -3.9, 2.7), ease((t - 37.5) / 4.4)), (X + .4, .6, .8), 22)
    elif t < 62.6:
        k = ease((t - 58.6) / 4); look(lerp((L - .3, -4.4, 1.9), (L, -2.7, 1.6), k), lerp((L, .9, 1.05), (L, .8, .95), k), lerp((24, 0, 0), (28, 0, 0), k).x)
    else: mood('#1E2A78', night=True); look(lerp((0, -5.2, 1.7), (0, -12, 2.8), ease((t - 62.6) / 4)), (0, 0, 2.2), 30)

if __name__ == '__main__':
    for n in range(F0, F1 + 1):
        t = n / FPS
        if not any(a <= t < b for a, b in SHOTS): continue
        p = os.path.join(OUT, f'{n:04d}.png')
        if os.path.exists(p): continue
        pose(t); bpy.context.view_layer.update(); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    print('done', F0, F1)
