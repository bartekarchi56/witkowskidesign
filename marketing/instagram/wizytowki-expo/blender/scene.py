# Business card reel at a trade fair, in the style of the Milan restaurant reel: a stylised exhibition hall
# (aisle, stands, hanging banners), Bartek's abit. / Timbro stand, visitors, a bin of paper business cards
# and a team at the stand. Posed per frame in Python; rendered with Eevee (glow, soft shadows, depth of field).
#   xvfb-run -a blender -b --factory-startup -P blender/scene.py -- first last [scale%]
# Frames go to ../frames (540 x 960 at 50 %); compose.py adds the text, the phone screens and the sound.
import bpy, os, sys, math, json, random
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'inna', 'blender'))
from inna import part, empty, mat, hexc, setup_render, MATS
OUT = os.environ.get('HQ_OUT') or os.path.join(HERE, '..', 'frames'); os.makedirs(OUT, exist_ok=True)
FPS = 30; D = math.radians
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
F0, F1 = (int(argv[0]), int(argv[1])) if len(argv) >= 2 else (0, 0)
PCT = int(argv[2]) if len(argv) >= 3 else 50
ONLY = [int(v) for v in os.environ.get('HQ_FRAMES', '').split(',') if v]
# the voice: when each line starts (marketing/animation/wizytowki.json)
VO = json.load(open(os.path.join(HERE, '..', '..', '..', 'animation', 'wizytowki.json')))['starts']

bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = FPS
setup_render(sc, 1080, 1920)
W = bpy.data.worlds.new('w'); sc.world = W
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam

def box(n, a, b, col, sub=0):
    a, b = Vector(a), Vector(b); return part(n, 'cube', None, (a + b) / 2, (b - a) / 2, col, sub=sub, smooth=bool(sub))
def text(n, s, at, size, col, rot=(D(90), 0, 0), font='InterDisplay-Black.otf', align='CENTER'):
    cu = bpy.data.curves.new(n, 'FONT'); cu.body = s; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'; cu.extrude = .01
    cu.font = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/' + font)
    o = bpy.data.objects.new(n, cu); sc.collection.objects.link(o); o.location = at; o.rotation_euler = rot; cu.materials.append(mat(col)); return o

# ---------------- the hall: dark ceiling, every stand lit by its own spots and LED strips ----------------
INK, BLUE, TBLUE, CARPET, FLOOR = '#1B1B19', '#2B32FF', '#1F4FE0', '#1c2340', '#2c2c31'
LAMP, LEDW, GLOW, SIGN = '#fff1c4', '#fff6e0', '#4a6bff', '#fffffe'   # emissive colours (see EMIT)
SPOTS = []                                                                  # (at, target, energy, colour, size)
box('floor', (-30, -30, -.02), (30, 30, 0), FLOOR)
box('aisle', (-30, -4.2, 0), (30, -.8, .006), CARPET)
for y in (-4.15, -.85): box(f'aedge{y}', (-30, y - .03, 0), (30, y + .03, .008), '#3a4a8c')
box('backwall', (-30, 18, 0), (30, 18.4, 9), '#15161b')
box('ceiling', (-30, -30, 8.6), (30, 30, 8.7), '#0c0d11')
for x in range(-28, 30, 6):   # roof trusses and hanging lamps
    box(f'truss{x}', (x - .08, -30, 7.6), (x + .08, 30, 7.8), '#24252b')
    for y in (-10, -2.5, 6):
        part(f'hl{x}{y}', 'cyl', None, (x, y, 7.3), (.35, .35, .05), LAMP)
        part(f'hc{x}{y}', 'cyl', None, (x, y, 7.6), (.008, .008, .3), '#24252b')
# stands along the aisle: (x, side, colour, sign) ; no real brands
STANDS = [(-14, 1, '#e07a5f', 'DESIGN'), (-7, 1, '#81b29a', 'PRINT'), (7, 1, '#f2cc8f', 'FOOD'), (14, 1, '#6d597a', 'WINE'),
          (-14, -1, '#457b9d', 'HOME'), (-7, -1, '#e9c46a', 'TECH'), (7, -1, '#b56576', 'LIGHT'), (14, -1, '#264653', 'ART')]
def plant(n, at, h=1.0):
    part(f'{n}pot', 'frustum', None, (at[0], at[1], .18), (.17, .17, .18), '#2b2b30')
    for k, (dx, dy, dz, r) in enumerate([(0, 0, .55, .22), (.09, .05, .78, .17), (-.08, -.04, .9 * h, .15), (.03, -.07, .66, .16)]):
        part(f'{n}lf{k}', 'sphere', None, (at[0] + dx, at[1] + dy, dz * h + .2), (r, r, r * 1.15), ('#2f5d3a', '#3f7a4a', '#2a4f33', '#4b8a55')[k])
def stool(n, at):
    part(f'{n}st', 'cyl', None, (at[0], at[1], .72), (.17, .17, .03), '#e8e2d6'); part(f'{n}sl', 'cyl', None, (at[0], at[1], .36), (.025, .025, .36), '#9a9aa2')
    part(f'{n}sb', 'cyl', None, (at[0], at[1], .01), (.15, .15, .01), '#9a9aa2')
def stand(n, x, side, col, sign):
    y0 = -.8 if side > 0 else -4.2; d = 3.4 * side
    yb = y0 + d; lo, hi = min(y0, yb), max(y0, yb)
    box(f'{n}bw', (x - 2.8, yb - .1 * side if side > 0 else yb, 0), (x + 2.8, yb if side > 0 else yb + .1, 2.8), col)
    for s in (-1, 1):
        box(f'{n}sw{s}', (x + s * 2.8 - .05, lo, 0), (x + s * 2.8 + .05, hi, 2.8), col)
        box(f'{n}led{s}', (x + s * 2.8 - .06, lo, 2.78), (x + s * 2.8 + .06, hi, 2.82), LEDW)          # LED strip on top
    box(f'{n}fl', (x - 2.8, lo, 0), (x + 2.8, hi, .08), '#3a3a40')
    box(f'{n}fas', (x - 2.8, yb - .5 * side if side > 0 else yb, 2.8), (x + 2.8, yb if side > 0 else yb + .5, 3.4), '#1d1d22')   # fascia
    text(f'{n}sg', sign, (x, yb - .52 * side, 3.1), .36, SIGN, rot=(D(90), 0, 0 if side > 0 else D(180)), font='InterDisplay-ExtraBold.otf')
    yd = y0 + d * .35
    box(f'{n}desk', (x - .8, yd - .3, 0), (x + .8, yd + .3, 1.05), '#f4f1ea')
    box(f'{n}dstrip', (x - .8, yd - .31 * side, .1), (x + .8, yd - .3 * side, .16), col)
    part(f'{n}cup', 'cyl', None, (x + .45, yd, 1.11), (.04, .04, .055), '#ffffff')
    box(f'{n}tv', (x + 1.1, yb - .14 * side, 1.3), (x + 2.3, yb - .1 * side, 2.0), '#101014')                  # a screen on the wall
    box(f'{n}tvg', (x + 1.15, yb - .145 * side, 1.35), (x + 2.25, yb - .14 * side, 1.95), GLOW if side > 0 else '#5a7cff')
    box(f'{n}roll', (x - 2.5, y0 + d * .1, .02), (x - 1.9, y0 + d * .1 + .03 * side, 2.0), col)                # roll-up banner
    box(f'{n}rollw', (x - 2.45, y0 + d * .1 - .002 * side, 1.2), (x - 1.95, y0 + d * .1 - .001 * side, 1.9), '#f4f1ea')
    plant(f'{n}pl', (x + 2.4, y0 + d * .15), .9 + .2 * (hash(n) % 3) / 2)
    stool(f'{n}s1', (x - .3, yd - .55 * side)); stool(f'{n}s2', (x + .6, yd - .55 * side))
    for k in range(3):   # brochures on the desk
        box(f'{n}br{k}', (x - .5 + k * .14, yd - .05, 1.05), (x - .4 + k * .14, yd + .1, 1.07 + .01 * k), ('#ffffff', col, '#d8d2c6')[k])
    SPOTS.append(((x, y0 - .6 * side, 4.2), (x, yb, 1.4), 220, (1, .86, .7), .3))
for i, s in enumerate(STANDS): stand(f'S{i}', *s)
# hanging banner over the aisle
box('banner', (-4, -2.55, 5.6), (4, -2.45, 6.7), BLUE)
text('bannertxt', 'BUSINESS EXPO', (0, -2.62, 6.15), .62, SIGN, font='InterDisplay-Black.otf')
text('bannertxt2', 'BUSINESS EXPO', (0, -2.38, 6.15), .62, SIGN, rot=(D(90), 0, D(180)), font='InterDisplay-Black.otf')
for s in (-1, 1): part(f'bcord{s}', 'cyl', None, (s * 3.6, -2.5, 7.15), (.01, .01, .45), '#2a2a2a')
# hanging stand signs further down the hall
for i, (x, c) in enumerate([(-14, '#e07a5f'), (14, '#6d597a'), (-21, '#2a9d8f'), (21, '#f4a261')]):
    part(f'hang{i}', 'cyl', None, (x, -2.5, 6.0), (.9, .9, .35), c)
    part(f'hangl{i}', 'cyl', None, (x, -2.5, 5.62), (.92, .92, .03), LEDW)

# ---------------- Bartek's stand (abit. / Timbro), x = 0, on the far side ----------------
box('Bbw', (-2.8, 2.5, 0), (2.8, 2.6, 2.8), INK)
for s in (-1, 1): box(f'Bsw{s}', (s * 2.8 - .05, -.8, 0), (s * 2.8 + .05, 2.6, 2.8), '#2b2b28')
box('Bfl', (-2.8, -.8, 0), (2.8, 2.6, .08), '#3a3a36')
text('Babit', 'abit.', (-1.1, 2.48, 1.9), .7, SIGN, font='InterDisplay-Black.otf')
box('Btb', (.35, 2.47, 1.55), (2.35, 2.5, 2.25), TBLUE)
text('Btimbro', 'Timbro', (1.35, 2.45, 1.9), .38, SIGN, font='InterDisplay-Bold.otf')
part('Bring', 'cyl', None, (.6, 2.44, 1.9), (.13, .13, .01), '#ffffff', rot=(D(90), 0, 0))
part('Bringin', 'cyl', None, (.6, 2.43, 1.9), (.08, .08, .01), TBLUE, rot=(D(90), 0, 0))
box('Bdesk', (-1, .2, 0), (1, .8, 1.05), '#f4f1ea')
box('Bdstrip', (-1, .19, .1), (1, .2, .16), GLOW)
for s in (-1, 1):
    box(f'Bled{s}', (s * 2.8 - .06, -.8, 2.78), (s * 2.8 + .06, 2.6, 2.82), GLOW)
    box(f'Bledv{s}', (s * 2.8 - .06, -.82, 0), (s * 2.8 + .06, -.78, 2.8), GLOW)
box('Bfas', (-2.8, 2.1, 2.8), (2.8, 2.6, 3.4), '#111114')
text('Bfast', 'abit.  ·  Timbro', (0, 2.08, 3.1), .3, SIGN, font='InterDisplay-ExtraBold.otf')
box('Btv', (-2.45, 2.36, .95), (-1.3, 2.46, 1.6), '#101014')
box('Btvg', (-2.4, 2.355, 1.0), (-1.35, 2.36, 1.55), GLOW)
plant('Bpl', (2.35, 2.1), 1.1); plant('Bpl2', (-2.4, -.4), .8)
stool('Bs1', (-.45, -.25)); stool('Bs2', (.55, -.3))
part('Bcup', 'cyl', None, (.75, .5, 1.155), (.04, .04, .05), '#ffffff')
box('Bdesktop', (-1.05, .15, 1.05), (1.05, .85, 1.1), '#d9d4c9')
# a stack of paper business cards on the desk, and a bin full of them beside it
CARDS = []
for k in range(10):
    o = box(f'pc{k}', (-.62, .38, 1.1 + k * .012), (-.38, .52, 1.11 + k * .012), '#ffffff'); CARDS.append(o)
part('bin', 'frustum', None, (1.6, .2, .4), (.32, .32, .4), '#5d5d62')
PILE = []
random.seed(7)
for k in range(40):
    a = random.random() * 6.28; r = random.random() * .22
    o = box(f'pile{k}', (-.07, -.04, -.002), (.07, .04, .002), '#ffffff')
    o.location = (1.6 + r * math.cos(a), .2 + r * math.sin(a), .74 + random.random() * .12)
    o.rotation_euler = (random.uniform(-.5, .5), random.uniform(-.5, .5), random.random() * 6.28); PILE.append(o)
FALL = [box(f'fall{k}', (-.07, -.04, -.002), (.07, .04, .002), '#ffffff') for k in range(6)]

# ---------------- people ----------------
SKINS = ['#f2c4a0', '#e0a882', '#c98b62', '#f5d0b0', '#a86f4c']
def person(n, coat, skin='#f2c4a0', hair='#3b2a20', legs='#2a2a2e', long_hair=False, scarf=None, lanyard=True, style=None, bag=None):
    style = style or ('long' if long_hair else 'short')
    P = {}; r = empty(n, (0, 0, 0)); P['root'] = r
    for s in (-1, 1):
        h = empty(f'{n}h{s}', (s * .1, 0, .86), r); P[f'hip{s}'] = h
        part(f'{n}l{s}', 'cyl', h, (s * .1, 0, .47), (.075, .075, .4), legs)
        part(f'{n}f{s}', 'sphere', h, (s * .1, -.05, .05), (.08, .14, .055), '#1c1c20')
    b = empty(f'{n}b', (0, 0, .86), r); P['body'] = b
    part(f'{n}t', 'sphere', b, (0, 0, 1.2), (.23, .15, .38), coat)
    if lanyard: part(f'{n}bd', 'cube', b, (0, -.155, 1.17), (.05, .008, .07), '#ffffff')   # fair badge
    if scarf: part(f'{n}sc', 'cyl', b, (0, 0, 1.5), (.12, .11, .05), scarf)
    for s in (-1, 1):
        a = empty(f'{n}a{s}', (s * .23, 0, 1.43), b); P[f'arm{s}'] = a
        part(f'{n}u{s}', 'cyl', a, (s * .26, 0, 1.2), (.06, .06, .24), coat)
        part(f'{n}k{s}', 'sphere', a, (s * .27, 0, .93), (.055, .055, .06), skin)
    hd = empty(f'{n}hd', (0, 0, 1.52), b); P['head'] = hd
    part(f'{n}n', 'cyl', hd, (0, 0, 1.56), (.06, .06, .05), skin)
    part(f'{n}hh', 'sphere', hd, (0, 0, 1.74), (.155, .15, .17), skin)
    if style == 'bald': pass
    else: part(f'{n}hr', 'sphere', hd, (0, .03, 1.8), (.162, .152, .135), hair)
    if style == 'long': part(f'{n}lh', 'sphere', hd, (0, .07, 1.63), (.165, .1, .21), hair)
    if style == 'bun': part(f'{n}bun', 'sphere', hd, (0, .1, 1.9), (.07, .07, .065), hair)
    if style == 'beard': part(f'{n}bd', 'sphere', hd, (0, -.07, 1.64), (.12, .09, .07), hair)
    for s in (-1, 1):
        part(f'{n}ew{s}', 'sphere', hd, (s * .056, -.128, 1.755), (.03, .016, .033), '#ffffff')
        part(f'{n}e{s}', 'sphere', hd, (s * .056, -.142, 1.752), (.016, .006, .018), '#17171c')
        part(f'{n}es{s}', 'sphere', hd, (s * .056 + .006, -.147, 1.76), (.004, .002, .004), '#ffffff')
        part(f'{n}br{s}', 'cube', hd, (s * .058, -.14, 1.8), (.028, .006, .006), hair, rot=(0, s * .18, 0), smooth=False)
        part(f'{n}ear{s}', 'sphere', hd, (s * .152, 0, 1.73), (.018, .03, .04), skin)
        part(f'{n}ch{s}', 'sphere', hd, (s * .09, -.12, 1.69), (.026, .008, .016), '#f08a7a')
    part(f'{n}no', 'sphere', hd, (0, -.155, 1.71), (.022, .022, .028), skin)
    part(f'{n}m', 'sphere', hd, (0, -.14, 1.655), (.04, .01, .012), '#8a3a3a')
    part(f'{n}mt', 'sphere', hd, (0, -.143, 1.66), (.035, .006, .005), '#ffffff')
    if bag: part(f'{n}bag', 'cube', P['arm1'], (.29, 0, .78), (.03, .14, .12), bag)
    P['objs'] = [o for o in bpy.data.objects if o.name.startswith(n) and o.type == 'MESH']
    return P
def place(P, at, rz=0):
    P['root'].location = Vector(at); P['root'].rotation_euler = (0, 0, D(rz))
def show(P, v):
    for o in P['objs']: o.hide_render = not v
def walk(P, t, speed=1.0, amp=24):
    ph = t * 2 * math.pi * speed
    for s in (-1, 1):
        P[f'hip{s}'].rotation_euler = (D(amp * s * math.sin(ph)), 0, 0)
        P[f'arm{s}'].rotation_euler = (D(-amp * .8 * s * math.sin(ph)), 0, 0)
    return abs(math.sin(ph)) * .03
def still(P):
    for s in (-1, 1): P[f'hip{s}'].rotation_euler = (0, 0, 0); P[f'arm{s}'].rotation_euler = (0, 0, 0)
def phone_up(P, k, s=1):   # raise the phone in front of the chest
    P[f'arm{s}'].rotation_euler = (D(-105 * k), 0, D(-s * 35 * k))

BARTEK = person('bk', '#1B1B19', '#f2c4a0', '#3b2a20', legs='#2b2b30', lanyard=False)
BPHONE = part('bkphone', 'cube', BARTEK['arm1'], (.27, -.05, .86), (.04, .008, .075), '#5a7cff')
VIS = person('vs', '#e07a5f', '#e0a882', '#5a3a22', style='long', bag='#c9a227')
VPHONE = part('vsphone', 'cube', VIS['arm-1'], (-.27, -.05, .86), (.04, .008, .075), '#5a7cff')
CROWD = []
COATS = ['#3d405b', '#81b29a', '#f2cc8f', '#6d597a', '#457b9d', '#e9c46a', '#264653', '#b56576', '#2a9d8f', '#f4a261', '#8d99ae', '#e07a5f']
HAIRS = ['#2b1d14', '#5a3a22', '#c9a227', '#17171c', '#8a4b2a']
random.seed(3)
for k in range(12):
    st = ['long', 'short', 'bun', 'beard', 'long', 'bald', 'short', 'bun', 'beard', 'long', 'short', 'bun'][k]
    p = person(f'c{k}_', COATS[k % len(COATS)], random.choice(SKINS), random.choice(HAIRS), style=st,
               bag=['#c9a227', None, '#e8e2d6', None, '#2b2b30', None][k % 6])
    # three in four walk towards the opening camera (towards -x), so we see faces
    p['lane'] = -1.4 - (k % 3) * .9; p['x0'] = -20 + k * 3.7; p['dir'] = 1 if k % 4 == 0 else -1; p['sp'] = .9 + random.random() * .5; CROWD.append(p)
TEAM = [person(f'tm{k}_', c, SKINS[k], HAIRS[k], style=['short', 'long', 'beard', 'bun', 'short'][k], lanyard=False) for k, c in enumerate(['#1B1B19', '#1F4FE0', '#1B1B19', '#1F4FE0', '#1B1B19'])]
TPH = [part(f'tmph{k}', 'cube', P['arm1'], (.27, -.05, .86), (.04, .008, .075), '#5a7cff') for k, P in enumerate(TEAM)]

# ---------------- motion ----------------
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return Vector(a).lerp(Vector(b), k)
TGT = [Vector()]
def look(pos, tgt, lens):
    TGT[0] = Vector(tgt)
    cam.location = pos; cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens

# 3D shots (start, end) in seconds; between them compose.py draws phone screens over a blurred still
S = VO
SHOTS = [(0, S[1] + 2.0), (S[2] - .1, S[3]), (S[5] - .1, S[6]), (S[9] - .1, S[11]), (S[14] - .1, S[15])]

def pose(t):
    # the crowd walks the aisle all the time
    for i, p in enumerate(CROWD):
        x = p['x0'] + p['dir'] * p['sp'] * t * 1.1
        x = (x + 22) % 44 - 22
        place(p, (x, p['lane'], 0), 90 if p['dir'] > 0 else -90); p['root'].location.z += walk(p, t + i * .3, p['sp'] * .9)
        # nobody walks between the camera and the stand in the close shots (outside the frame they still walk)
        show(p, not (S[9] - .2 <= t < S[11] and abs(x) < 3.2))
        p['head'].rotation_euler = (0, 0, D(25 * math.sin(t * .7 + i)))
    team = S[9] - .1 <= t < S[11]
    for P in TEAM: show(P, team)
    for o in TPH: o.hide_render = not team
    show(BARTEK, not team); show(VIS, S[2] - .1 <= t < S[3])
    VPHONE.hide_render = not (S[2] - .1 <= t < S[3])
    # Bartek behind the desk
    place(BARTEK, (0, 1.25, .08), 0); still(BARTEK)
    BARTEK['head'].rotation_euler = (0, 0, D(10 * math.sin(t * .8)))
    BPHONE.hide_render = t < S[1] + .2
    if t >= S[1] + .2: phone_up(BARTEK, .5 * ease((t - S[1] - .2) / .5))
    # opening: he sweeps the paper cards off; they fall away
    for k, o in enumerate(CARDS):
        f = ease((t - S[1] + .2 - k * .03) / .6) if t > S[1] - .2 else 0
        o.location = (f * .5, -f * .2, -f * (1.4 + k * .05)); o.hide_render = f >= 1
    # the visitor scans
    if S[2] - .1 <= t < S[3]:
        k = ease((t - S[2] - .1) / 1.6)
        # walks in from the aisle facing where she goes, then turns to Bartek
        place(VIS, (lerp((-2.3, -2.1, .08), (-.35, -.3, .08), k)), 133 + 34 * ease((t - S[2] - 1.2) / .6))
        if k < 1: VIS['root'].location.z += walk(VIS, t, 1.1)
        else: still(VIS)
        phone_up(VIS, ease((t - S[2] - 1.5) / .5), -1)
        phone_up(BARTEK, 1)
    # the bin: cards fall in, one after the other
    bin_on = S[5] - .1 <= t < S[6] or S[14] - .1 <= t < S[15]
    t0 = S[5] if t < S[9] else S[14]
    for k, o in enumerate(FALL):
        f = (t - t0 - .2 - k * .32) / .7
        o.hide_render = not bin_on or f < 0 or f > 1
        if 0 <= f <= 1: o.location = (1.6 + .05 * math.sin(k), .2, 1.9 - 1.15 * f * f); o.rotation_euler = (f * 5 + k, f * 3, k)
    # the team at the stand
    if team:
        for k, P in enumerate(TEAM):
            pk = ease((t - S[9] - k * .15) / .5)
            place(P, (-2 + k, -.25 + .25 * math.sin(k * 1.3), .08 + .0 * pk), 0); still(P)
            P['root'].scale = (max(.001, pk),) * 3
            phone_up(P, ease((t - S[10] - .2 - k * .12) / .5))
            P['head'].rotation_euler = (D(10), 0, D(8 * math.sin(t + k)))
    # camera
    if t < S[1] + 2.0:
        k = ease(t / (S[1] + 2.0))
        look(lerp((-15.5, -2.75, 1.75), (0, -5.0, 1.75), k), lerp((-7, -.4, 1.5), (0, 1, 1.5), k), lerp((24, 0, 0), (32, 0, 0), k).x)
    elif t < S[3]:
        # over Bartek's shoulder: we see the visitor's face, the aisle behind her
        k = ease((t - S[2]) / 2.5); look(lerp((1.8, 2.3, 1.85), (1.55, 2.15, 1.8), k), lerp((-1.2, -1.2, 1.45), (-.35, -.3, 1.5), ease((t - S[2]) / 1.6)), 30)
    elif t < S[6] or S[14] - .1 <= t < S[15]:
        t0 = S[5] if t < S[6] else S[14]; k = ease((t - t0) / 3)
        look(lerp((2.9, -1.3, 1.3), (2.5, -.9, 1.2), k), (1.6, .2, .75), 32)
    else:
        k = ease((t - S[9]) / (S[11] - S[9])); look(lerp((0, -6.5, 1.6), (0, -5.0, 1.6), k), (0, .6, 1.4), 26)
    # nobody walks through the lens
    for p in CROWD:
        if (p['root'].location.xy - cam.location.xy).length < 1.6: show(p, False)

# ---------------- look: Eevee, glow, soft shadows, depth of field ----------------
sc.render.engine = 'BLENDER_EEVEE'; e = sc.eevee; sc.render.resolution_percentage = PCT
e.taa_render_samples = int(os.environ.get('HQ_SAMPLES', 16)); e.use_bloom = True; e.bloom_threshold = .9; e.bloom_intensity = .1; e.bloom_radius = 5
e.use_gtao = True; e.gtao_distance = .6; e.use_soft_shadows = True; e.shadow_cube_size = '1024'; e.shadow_cascade_size = '2048'
sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 4.5
EMIT = {LAMP: 6, '#5a7cff': 5, LEDW: 7, GLOW: 6, SIGN: 2.2}
for name, m in list(MATS.items()):
    m.use_nodes = True; b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = m.diffuse_color; b.inputs['Roughness'].default_value = .55
    if name in EMIT: b.inputs['Emission Color'].default_value = m.diffuse_color; b.inputs['Emission Strength'].default_value = EMIT[name]
def noise(name, c1, c2, scale, rough=.55):
    m = mat(name); nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = hexc(c1); r.color_ramp.elements[1].color = hexc(c2)
    nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
noise(CARPET, '#161c36', '#222b4e', 40, .9); noise(FLOOR, '#232328', '#33333a', 3, .22)   # polished dark floor
mat('#3a3a40').node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .3
e.use_ssr = True; e.use_ssr_refraction = False; e.ssr_quality = .5; e.ssr_thickness = .3
e.bloom_threshold = .8; e.bloom_intensity = .06; e.bloom_radius = 6
sc.view_settings.look = 'High Contrast'
W.use_nodes = True; bg = W.node_tree.nodes['Background']; bg.inputs['Color'].default_value = hexc('#141a26'); bg.inputs['Strength'].default_value = .6
def light(n, kind, at, energy, col, size=.5, shadow=True):
    L = bpy.data.lights.new(n, kind); L.energy = energy; L.color = col; L.use_shadow = shadow
    if kind == 'AREA': L.size = size
    else: L.shadow_soft_size = size
    o = bpy.data.objects.new(n, L); sc.collection.objects.link(o); o.location = at; return o
def spot(n, at, tgt, energy, col, size=.3, angle=55, shadow=False):
    o = light(n, 'SPOT', at, energy, col, size, shadow); o.data.spot_size = D(angle); o.data.spot_blend = .6
    o.rotation_euler = (Vector(tgt) - Vector(at)).to_track_quat('-Z', 'Y').to_euler(); return o
for i, (at, tg, en, col, sz) in enumerate(SPOTS): spot(f'sp{i}', at, tg, en * 7, col, sz, 70)
# Bartek's stand: warm key on the desk and on him, a cool rim from behind, the logo wall washed from above
spot('Bkey', (-1.6, -2.2, 3.6), (0, .9, 1.3), 900, (1, .88, .74), .5, 45, True)
spot('Bfill', (2.4, -1.8, 2.6), (0, .6, 1.2), 260, (.85, .9, 1), .8, 60)
spot('Bwall', (0, .4, 3.3), (0, 2.5, 1.6), 380, (1, .93, .85), .3, 80)
light('Brim', 'POINT', (0, 2.2, 2.6), 90, (.55, .65, 1), .3)
spot('Bbin', (2.6, -.8, 3.0), (1.6, .2, .6), 220, (1, .88, .74), .3, 40)
# pools of light along the aisle so the visitors read, and a soft cool bounce so the dark is not black
for x in (-15, -5, 5, 15): light(f'pool{x}', 'AREA', (x, -2.5, 5.5), 900, (1, .9, .78), 2.5)
light('aisle', 'AREA', (0, -2.5, 6.5), 1400, (.75, .82, 1), 14).rotation_euler = (0, 0, 0)
if __name__ == '__main__':
    for n in (ONLY or range(F0, F1 + 1)):
        t = n / FPS
        if not ONLY and not any(a <= t < b for a, b in SHOTS): continue
        p = os.path.join(OUT, f'{n:04d}.png')
        if os.path.exists(p): continue
        pose(t); bpy.context.view_layer.update()
        cam.data.dof.focus_distance = max(1.0, (cam.location - TGT[0]).length)
        cam.location.x += .02 * math.sin(t * 1.3); cam.location.z += .015 * math.sin(t * 1.7 + 1)
        sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    print('done', F0, F1)
