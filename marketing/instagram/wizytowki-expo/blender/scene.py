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

# ---------------- the hall ----------------
INK, BLUE, TBLUE, CARPET, FLOOR = '#1B1B19', '#2B32FF', '#1F4FE0', '#3a4a8c', '#b9b4ab'
box('floor', (-30, -30, -.02), (30, 30, 0), FLOOR)
box('aisle', (-30, -4.2, 0), (30, -.8, .006), CARPET)
box('backwall', (-30, 18, 0), (30, 18.4, 9), '#d8d4cc')
for x in range(-28, 30, 6):   # roof trusses and hanging lamps
    box(f'truss{x}', (x - .08, -30, 7.6), (x + .08, 30, 7.8), '#4a4a4f')
    for y in (-10, -2, 6):
        part(f'hl{x}{y}', 'cyl', None, (x, y, 7.3), (.5, .5, .06), '#fff1c4')
# stands along the aisle: (x, side, colour, sign) ; no real brands
STANDS = [(-14, 1, '#e07a5f', 'DESIGN'), (-7, 1, '#81b29a', 'PRINT'), (7, 1, '#f2cc8f', 'FOOD'), (14, 1, '#6d597a', 'WINE'),
          (-14, -1, '#457b9d', 'HOME'), (-7, -1, '#e9c46a', 'TECH'), (7, -1, '#b56576', 'LIGHT'), (14, -1, '#264653', 'ART')]
def stand(n, x, side, col, sign):
    y0 = -.8 if side > 0 else -4.2; d = 3.4 * side
    yb = y0 + d                      # back wall line
    box(f'{n}bw', (x - 2.8, yb - .1 * side if side > 0 else yb, 0), (x + 2.8, yb if side > 0 else yb + .1, 2.8), col)
    for s in (-1, 1): box(f'{n}sw{s}', (x + s * 2.8 - .05, min(y0, yb), 0), (x + s * 2.8 + .05, max(y0, yb), 2.8), '#ece8e1')
    box(f'{n}fl', (x - 2.8, min(y0, yb), 0), (x + 2.8, max(y0, yb), .08), '#e9e5dd')
    box(f'{n}desk', (x - .8, y0 + d * .35 - .3, 0), (x + .8, y0 + d * .35 + .3, 1.05), '#f4f1ea')
    t = text(f'{n}sg', sign, (x, yb - .12 * side, 2.2), .45, '#ffffff', rot=(D(90), 0, 0 if side > 0 else D(180)), font='InterDisplay-ExtraBold.otf')
for i, s in enumerate(STANDS): stand(f'S{i}', *s)
# hanging banner over the aisle
box('banner', (-4, -2.55, 5.6), (4, -2.45, 6.7), BLUE)
text('bannertxt', 'BUSINESS EXPO', (0, -2.62, 6.15), .62, '#ffffff', font='InterDisplay-Black.otf')
for s in (-1, 1): part(f'bcord{s}', 'cyl', None, (s * 3.6, -2.5, 7.15), (.01, .01, .45), '#2a2a2a')

# ---------------- Bartek's stand (abit. / Timbro), x = 0, on the far side ----------------
box('Bbw', (-2.8, 2.5, 0), (2.8, 2.6, 2.8), INK)
for s in (-1, 1): box(f'Bsw{s}', (s * 2.8 - .05, -.8, 0), (s * 2.8 + .05, 2.6, 2.8), '#2b2b28')
box('Bfl', (-2.8, -.8, 0), (2.8, 2.6, .08), '#3a3a36')
text('Babit', 'abit.', (-1.1, 2.48, 1.9), .7, '#ffffff', font='InterDisplay-Black.otf')
box('Btb', (.35, 2.47, 1.55), (2.35, 2.5, 2.25), TBLUE)
text('Btimbro', 'Timbro', (1.35, 2.45, 1.9), .38, '#ffffff', font='InterDisplay-Bold.otf')
part('Bring', 'cyl', None, (.6, 2.44, 1.9), (.13, .13, .01), '#ffffff', rot=(D(90), 0, 0))
part('Bringin', 'cyl', None, (.6, 2.43, 1.9), (.08, .08, .01), TBLUE, rot=(D(90), 0, 0))
box('Bdesk', (-1, .2, 0), (1, .8, 1.05), '#f4f1ea')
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
def person(n, coat, skin='#f2c4a0', hair='#3b2a20', legs='#2a2a2e', long_hair=False, scarf=None, lanyard=True):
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
    part(f'{n}hh', 'sphere', hd, (0, 0, 1.73), (.15, .145, .165), skin)
    part(f'{n}hr', 'sphere', hd, (0, .025, 1.79), (.158, .15, .13), hair)
    if long_hair: part(f'{n}lh', 'sphere', hd, (0, .07, 1.62), (.16, .1, .2), hair)
    for s in (-1, 1):
        part(f'{n}e{s}', 'sphere', hd, (s * .055, -.135, 1.74), (.018, .01, .024), '#17171c')
        part(f'{n}ch{s}', 'sphere', hd, (s * .085, -.12, 1.68), (.025, .008, .015), '#f08a7a')
    part(f'{n}no', 'sphere', hd, (0, -.15, 1.7), (.02, .02, .025), skin)
    part(f'{n}m', 'sphere', hd, (0, -.138, 1.64), (.035, .008, .012), '#8a3a3a')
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
VIS = person('vs', '#e07a5f', '#e0a882', '#5a3a22', long_hair=True)
VPHONE = part('vsphone', 'cube', VIS['arm-1'], (-.27, -.05, .86), (.04, .008, .075), '#5a7cff')
CROWD = []
COATS = ['#3d405b', '#81b29a', '#f2cc8f', '#6d597a', '#457b9d', '#e9c46a', '#264653', '#b56576', '#2a9d8f', '#f4a261', '#8d99ae', '#e07a5f']
HAIRS = ['#2b1d14', '#5a3a22', '#c9a227', '#17171c', '#8a4b2a']
random.seed(3)
for k in range(12):
    p = person(f'c{k}_', COATS[k % len(COATS)], random.choice(SKINS), random.choice(HAIRS), long_hair=k % 2 == 0)
    p['lane'] = -1.4 - (k % 3) * .9; p['x0'] = -20 + k * 3.7; p['dir'] = 1 if k % 2 else -1; p['sp'] = .9 + random.random() * .5; CROWD.append(p)
TEAM = [person(f'tm{k}_', c, SKINS[k], HAIRS[k], long_hair=k in (1, 3), lanyard=False) for k, c in enumerate(['#1B1B19', '#1F4FE0', '#1B1B19', '#1F4FE0', '#1B1B19'])]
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
        place(p, (x, p['lane'], 0), -90 if p['dir'] > 0 else 90); p['root'].location.z += walk(p, t + i * .3, p['sp'] * .9)
        # nobody walks between the camera and the stand in the close shots (outside the frame they still walk)
        show(p, not ((3.0 <= t < S[3] or S[9] - .2 <= t < S[11]) and abs(x) < 3.2))
        p['head'].rotation_euler = (0, 0, D(25 * math.sin(t * .7 + i)))
    team = S[9] - .1 <= t < S[11]
    for P in TEAM: show(P, team)
    for o in TPH: o.hide_render = not team
    show(BARTEK, not team); show(VIS, S[2] - .1 <= t < S[3])
    VPHONE.hide_render = not (S[2] - .1 <= t < S[3])
    # Bartek behind the desk
    place(BARTEK, (0, 1.25, .08), 180); still(BARTEK)
    BARTEK['head'].rotation_euler = (0, 0, D(10 * math.sin(t * .8)))
    BPHONE.hide_render = t < S[1] + .2
    if t >= S[1] + .2: phone_up(BARTEK, ease((t - S[1] - .2) / .5))
    # opening: he sweeps the paper cards off; they fall away
    for k, o in enumerate(CARDS):
        f = ease((t - S[1] + .2 - k * .03) / .6) if t > S[1] - .2 else 0
        o.location = (f * .5, -f * .2, -f * (1.4 + k * .05)); o.hide_render = f >= 1
    # the visitor scans
    if S[2] - .1 <= t < S[3]:
        k = ease((t - S[2] - .1) / 1.6)
        place(VIS, (lerp((-2.5, -1.8, .08), (-.1, -.25, .08), k)), lerp((-90, 0, 0), (0, 0, 0), ease((t - S[2] - .9) / .6)).x)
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
        look(lerp((-8.5, -2.9, 2.7), (0, -5.0, 1.75), k), lerp((-1, 1, 2.2), (0, 1, 1.5), k), lerp((22, 0, 0), (32, 0, 0), k).x)
    elif t < S[3]:
        k = ease((t - S[2]) / 2.5); look(lerp((-2.6, -3.2, 1.6), (-2.1, -2.6, 1.55), k), (-.05, .5, 1.45), 30)
    elif t < S[6] or S[14] - .1 <= t < S[15]:
        t0 = S[5] if t < S[6] else S[14]; k = ease((t - t0) / 3)
        look(lerp((2.9, -1.3, 1.3), (2.5, -.9, 1.2), k), (1.6, .2, .75), 32)
    else:
        k = ease((t - S[9]) / (S[11] - S[9])); look(lerp((0, -6.5, 1.6), (0, -5.0, 1.6), k), (0, .6, 1.4), 26)

# ---------------- look: Eevee, glow, soft shadows, depth of field ----------------
sc.render.engine = 'BLENDER_EEVEE'; e = sc.eevee; sc.render.resolution_percentage = PCT
e.taa_render_samples = int(os.environ.get('HQ_SAMPLES', 16)); e.use_bloom = True; e.bloom_threshold = .9; e.bloom_intensity = .1; e.bloom_radius = 5
e.use_gtao = True; e.gtao_distance = .6; e.use_soft_shadows = True; e.shadow_cube_size = '1024'; e.shadow_cascade_size = '2048'
sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 4.5
EMIT = {'#fff1c4': 10, '#5a7cff': 5}
for name, m in list(MATS.items()):
    m.use_nodes = True; b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = m.diffuse_color; b.inputs['Roughness'].default_value = .55
    if name in EMIT: b.inputs['Emission Color'].default_value = m.diffuse_color; b.inputs['Emission Strength'].default_value = EMIT[name]
def noise(name, c1, c2, scale):
    m = mat(name); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = hexc(c1); r.color_ramp.elements[1].color = hexc(c2)
    nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
noise(CARPET, '#33437f', '#41529a', 40); noise(FLOOR, '#b1aba1', '#c3beb5', 3)
W.use_nodes = True; bg = W.node_tree.nodes['Background']; bg.inputs['Color'].default_value = hexc('#cfd6e0'); bg.inputs['Strength'].default_value = .6
SUN = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(SUN)
SUN.rotation_euler = (D(35), D(10), D(-25)); SUN.data.energy = 2.6; SUN.data.color = (1, .96, .9); SUN.data.angle = D(8)
def light(n, kind, at, energy, col, size=.5):
    L = bpy.data.lights.new(n, kind); L.energy = energy; L.color = col
    if kind == 'AREA': L.size = size
    else: L.shadow_soft_size = size
    o = bpy.data.objects.new(n, L); sc.collection.objects.link(o); o.location = at; return o
light('booth', 'AREA', (0, -1.5, 3.4), 400, (1, .9, .8), 4).rotation_euler = (D(25), 0, 0)
light('logo', 'POINT', (0, 1.4, 2.7), 120, (1, .95, .9), .4)
light('fill', 'AREA', (0, -8, 5), 600, (.9, .93, 1), 10).rotation_euler = (D(55), 0, 0)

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
