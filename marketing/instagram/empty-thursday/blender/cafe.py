# Empty Thursday reel: a stylised Italian café, same look as the Milan reel (Eevee, glow, soft shadows).
# Outside at X=0 (shopfront "CAFFÈ AURORA"), inside at X=30 (counter, espresso machine, wall clock, small tables).
# Shots (seconds, matched to voice-it.mp3):
#   A 0-3      inside, Thursday 15:30, empty: the barista leans on the counter
#   B 25.2-28.2 outside: a regular and a colleague walk in
#   C 28.2-37.2 inside, full: customers pop in, the barista works
#   D 37.2-41.4 outside at dusk, the café glowing, camera pulls back
#   xvfb-run -a blender -b --factory-startup -P blender/cafe.py -- first last [scale%]
import bpy, os, sys, math, random
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'inna', 'blender'))
from inna import part, empty, mat, hexc, MATS
FPS = 30; D = math.radians
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
F0, F1 = (int(argv[0]), int(argv[1])) if len(argv) >= 2 else (0, 0)
PCT = int(argv[2]) if len(argv) >= 3 else 50
OUT = os.environ.get('HQ_OUT') or os.path.join(HERE, '..', 'frames'); os.makedirs(OUT, exist_ok=True)
ONLY = [int(v) for v in os.environ.get('HQ_FRAMES', '').split(',') if v]
SHOTS = [(0, 3.0), (25.2, 28.2), (28.2, 37.2), (37.2, 41.4)]

bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = FPS
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, PCT
W = bpy.data.worlds.new('w'); sc.world = W
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam

def box(n, a, b, col, sub=0):
    a, b = Vector(a), Vector(b); return part(n, 'cube', None, (a + b) / 2, (b - a) / 2, col, sub=sub, smooth=bool(sub))
def text(n, s, at, size, col, rot=(D(90), 0, 0), font='InterDisplay-Black.otf'):
    cu = bpy.data.curves.new(n, 'FONT'); cu.body = s; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .015
    cu.font = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/' + font)
    o = bpy.data.objects.new(n, cu); sc.collection.objects.link(o); o.location = at; o.rotation_euler = rot; cu.materials.append(mat(col)); return o

# ---------------- outside: the café ----------------
WALL, FRONT, GOLD, BLUE, WIN, NAVYAW = '#f3e6c4', '#16224f', '#e0b84a', '#2B32FF', '#ffd58a', '#2B32FF'
box('street', (-12, -14, -.02), (12, -2.1, 0), '#6d6863')
box('walk', (-12, -2.1, 0), (12, 0, .12), '#c9c1b3')
box('curb', (-12, -2.2, 0), (12, -2.05, .14), '#a39b8e')
box('facade', (-3, 0, 0), (3, .4, 5.2), WALL)
box('cornice', (-3.05, -.08, 5.0), (3.05, .4, 5.2), '#e4d2a6')
box('front', (-1.9, -.1, .12), (1.9, 0, 2.8), FRONT)
for s in (-1, 1):
    box(f'win{s}', (.6 if s > 0 else -1.65, -.12, .55), (1.65 if s > 0 else -.6, -.09, 2.4), WIN)
    box(f'sill{s}', (.55 if s > 0 else -1.7, -.2, .5), (1.7 if s > 0 else -.55, -.08, .56), '#e9dcc0')
    part(f'pot{s}', 'cyl', None, (s * 2.35, -.3, .32), (.18, .18, .2), '#b5603f')
    part(f'bush{s}', 'sphere', None, (s * 2.35, -.3, .7), (.28, .28, .32), '#4c8a44')
box('door', (-.42, -.13, .12), (.42, -.1, 2.45), '#0f1838')
box('doorwin', (-.32, -.15, .9), (.32, -.12, 2.3), WIN)
box('handle', (.24, -.19, 1.2), (.27, -.15, 1.5), GOLD)
for k in range(10):  # blue and white striped awning
    x0 = -2.0 + k * .4
    o = box(f'aw{k}', (x0, -.6, -.01), (x0 + .4, .6, .01), '#ffffff' if k % 2 else NAVYAW)
    o.location = (0, -.45, 3.15); o.rotation_euler = (D(-26), 0, 0)
    box(f'val{k}', (x0, -1.0, 2.78), (x0 + .4, -.97, 2.98), '#ffffff' if k % 2 else NAVYAW)
text('sign', 'CAFFÈ AURORA', (0, -.03, 3.85), .42, GOLD, font='InterDisplay-ExtraBold.otf')
# a sun over the sign, like the card's stamp
part('sun', 'cyl', None, (0, -.05, 4.45), (.16, .16, .03), GOLD, rot=(D(90), 0, 0))
for k in range(8):
    a = k / 8 * 2 * math.pi; part(f'ray{k}', 'cube', None, (.27 * math.cos(a), -.03, 4.45 + .27 * math.sin(a)), (.05, .015, .015), GOLD, rot=(0, -a, 0))
for x in (-2, 0, 2):  # upper floor
    if x: box(f'uw{x}', (x - .35, -.03, 4.0), (x + .35, 0, 4.85), '#7a9aa6')
for x in (-2, 2):
    for s in (-1, 1): box(f'sh{x}{s}', (x + s * .38 - .16, -.05, 3.98), (x + s * .38 + .16, -.02, 4.87), '#2c5a6b')
box('nbL', (-7, .2, 0), (-3, .6, 4.6), '#d98c6a'); box('nbR', (3, .2, 0), (7, .6, 5.6), '#b9c7a8')
for x in (-6, -4.4, 4, 5.6):
    for z in (1.2, 3.0):
        box(f'nw{x}{z}', (x - .35, .15, z), (x + .35, .2, z + .9), '#5d7782')
part('lampP', 'cyl', None, (2.7, -1.75, 1.6), (.04, .04, 1.6), '#2a2a2a')
part('lampH', 'sphere', None, (2.7, -1.75, 3.25), (.16, .16, .2), '#ffe2a0')
OUTSIDE = []
for k, x in enumerate((-2.55, 2.05)):  # two bistro tables on the pavement
    part(f'ot{k}', 'cyl', None, (x, -1.05, .86), (.3, .3, .02), '#eef0f3'); part(f'otl{k}', 'cyl', None, (x, -1.05, .5), (.03, .03, .36), '#2a2a2a')
    part(f'cup{k}', 'cyl', None, (x + .08, -1.05, .92), (.045, .045, .04), '#ffffff')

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
    if apron: part(f'{n}ap', 'cube', b, (0, -.13, 1.05), (.18, .03, .3), '#1c1c20', sub=1)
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

# ---------------- inside ----------------
X = 30
box('floor', (X - 7, -7, -.02), (X + 7, 4, 0), '#e9e4da')
for i in range(-7, 7):
    for j in range(-7, 4):
        if (i + j) % 2: box(f'tile{i}_{j}', (X + i, j, 0), (X + i + 1, j + 1, .004), '#2f3a4a')
box('backwall', (X - 7, 3, 0), (X + 7, 3.3, 4), '#f6efe0')
box('tilesw', (X - 7, 2.97, 0), (X + 7, 3, 1.3), '#2B4BA8')
box('wallL', (X - 7, -7, 0), (X - 6.8, 3.3, 4), '#efe5cf')
box('wallR', (X + 6.8, -7, 0), (X + 7, 3.3, 4), '#efe5cf')
# counter
box('counter', (X - 3.2, 1.5, 0), (X + 2.2, 2.05, 1.05), '#16224f')
box('countertop', (X - 3.3, 1.42, 1.05), (X + 2.3, 2.12, 1.12), '#eef0f3')
box('kick', (X - 3.2, 1.46, 0), (X + 2.2, 1.5, .12), GOLD)
for k in range(7): box(f'panel{k}', (X - 3.05 + k * .77, 1.47, .25), (X - 2.45 + k * .77, 1.5, .9), '#1f2e66')
# espresso machine
box('em', (X - 1.9, 1.65, 1.12), (X - .7, 2.05, 1.62), '#c9ced6')
box('emtop', (X - 1.95, 1.62, 1.62), (X - .65, 2.08, 1.68), '#9aa1ab')
box('emface', (X - 1.85, 1.62, 1.25), (X - .75, 1.65, 1.55), BLUE)
for k in range(2):
    part(f'grp{k}', 'cyl', None, (X - 1.55 + k * .5, 1.55, 1.28), (.07, .07, .05), '#5a5f68')
    part(f'gcup{k}', 'cyl', None, (X - 1.55 + k * .5, 1.55, 1.15), (.045, .045, .035), '#ffffff')
for k in range(6): part(f'tcup{k}', 'cyl', None, (X - 1.85 + k * .22, 1.85, 1.72), (.05, .05, .04), '#ffffff')
part('grinder', 'cyl', None, (X - .35, 1.85, 1.3), (.1, .1, .18), '#2a2a2a'); part('hopper', 'cone', None, (X - .35, 1.85, 1.6), (.12, .12, .14), '#6b4a2e', rot=(D(180), 0, 0))
# pastry case
box('case', (X + .3, 1.5, 1.12), (X + 1.9, 1.9, 1.45), '#dfe9f2')
for k in range(5): part(f'cornetto{k}', 'sphere', None, (X + .5 + k * .3, 1.7, 1.2), (.1, .06, .05), '#d9963f')
# back wall: shelves, bottles, menu, clock
for z in (1.75, 2.25):
    box(f'shelf{z}', (X - 3, 2.75, z), (X + 2, 3, z + .04), '#7a4e2e')
    for k in range(13):
        part(f'bt{z}{k}', 'cyl', None, (X - 2.8 + k * .38, 2.87, z + .17), (.05, .05, .15), ['#2f5d3a', '#7a1f2b', '#c9a227', '#3a5fa0'][k % 4])
box('menu', (X + 2.6, 2.93, 1.6), (X + 4.4, 2.97, 2.9), '#1d2422')
box('menuF', (X + 2.55, 2.95, 1.55), (X + 4.45, 2.98, 2.95), '#7a4e2e')
for k in range(5): box(f'mline{k}', (X + 2.8, 2.92, 2.6 - k * .2), (X + 2.8 + (.9 if k % 2 else 1.3), 2.925, 2.63 - k * .2), '#e9e4da')
CLK = Vector((X - 4.4, 2.93, 2.55))
box('ceiling', (X - 7, -7, 4), (X + 7, 3.3, 4.1), '#f3ece0')
part('clkR', 'cyl', None, CLK, (.55, .55, .03), '#1c1c20', rot=(D(90), 0, 0))
part('clkF', 'cyl', None, CLK + Vector((0, -.02, 0)), (.49, .49, .03), '#ffffff', rot=(D(90), 0, 0))
for k in range(12):
    a = k / 12 * 2 * math.pi; part(f'tick{k}', 'cube', None, CLK + Vector((.41 * math.sin(a), -.06, .41 * math.cos(a))), (.016, .01, .045 if k % 3 else .07), '#1c1c20', rot=(0, a, 0))
HOUR = empty('hour', CLK + Vector((0, -.06, 0))); part('hourH', 'cube', HOUR, CLK + Vector((0, -.07, .12)), (.022, .01, .15), '#1c1c20')
MINU = empty('minu', CLK + Vector((0, -.07, 0))); part('minuH', 'cube', MINU, CLK + Vector((0, -.08, .17)), (.014, .01, .22), '#1c1c20')
for k, xx in enumerate((-2.5, -.5, 1.5)):
    part(f'cord{k}', 'cyl', None, (X + xx, -.6, 3.5), (.01, .01, .5), '#2a2a2a')
    part(f'lamp{k}', 'cone', None, (X + xx, -.6, 2.95), (.26, .26, .15), GOLD)
    part(f'bulb{k}', 'sphere', None, (X + xx, -.6, 2.82), (.07, .07, .07), '#fff1c4')
# window light from the left
box('swin', (X - 6.78, -5.5, .8), (X - 6.75, -1.5, 2.8), '#dff0ff')

def chair(n, x, y, rz):
    part(f'{n}seat', 'cyl', None, (x, y, .46), (.2, .2, .025), '#2a2a2a'); part(f'{n}leg', 'cyl', None, (x, y, .23), (.02, .02, .23), '#2a2a2a')
    dx, dy = -math.sin(D(rz)) * .19, math.cos(D(rz)) * .19
    part(f'{n}back', 'cube', None, (x + dx, y + dy, .72), (.18 if abs(dy) > .1 else .02, .02 if abs(dy) > .1 else .18, .2), '#2a2a2a')
TABLES = [(X - 3.0, -1.0), (X - .9, -1.4), (X + 1.4, -1.1), (X - 2.2, -3.4), (X + .3, -3.6), (X + 2.6, -3.3)]
CUST = []
random.seed(11)
COATS = ['#e07a5f', '#3d405b', '#81b29a', '#f2cc8f', '#6d597a', '#457b9d', '#e9c46a', '#264653', '#b56576', '#2a9d8f', '#f4a261', '#8d99ae']
HAIRS = ['#2b1d14', '#5a3a22', '#c9a227', '#17171c', '#8a4b2a']
CUPS = []
for i, (x, y) in enumerate(TABLES):
    part(f'T{i}top', 'cyl', None, (x, y, .74), (.36, .36, .025), '#f4f4f2'); part(f'T{i}leg', 'cyl', None, (x, y, .37), (.035, .035, .37), '#2a2a2a')
    part(f'T{i}base', 'cyl', None, (x, y, .02), (.22, .22, .02), '#2a2a2a')
    for j, (dx, rz) in enumerate(((-.55, -90), (.55, 90))):
        chair(f'T{i}c{j}', x + dx, y, rz)
        k = len(CUST); p = person(f'c{k}_', COATS[k % len(COATS)], random.choice(SKINS), random.choice(HAIRS), long_hair=k % 3 == 0)
        place(p, (x + dx * 1.02, y, 0), rz, seated=True); CUST.append(p)
        c = part(f'T{i}cup{j}', 'cyl', None, (x + dx * .35, y, .8), (.045, .045, .035), '#ffffff'); CUPS.append(c)
STOOLS = [X - 2.6, X - 1.6, X + 1.0]   # people standing at the counter
for k, x in enumerate(STOOLS):
    p = person(f's{k}_', COATS[(k * 5 + 3) % len(COATS)], SKINS[(k + 2) % 5], HAIRS[k % 5], long_hair=k == 1, scarf='#c9a227' if k == 2 else None)
    place(p, (x, 1.05, 0), 180); CUST.append(p)
BAR = person('bar', '#ffffff', '#e0a882', '#17171c', legs='#1c1c20', apron=True)
place(BAR, (X - .2, 2.45, 0), 180)
# outside walkers
REG = person('reg', '#22305e', '#f2c4a0', '#4a3022', scarf='#e07a5f')
COL = person('col', '#7a8b5c', '#c98b62', '#17171c', long_hair=True)
OUTSITTERS = []
for k, x in enumerate((-2.55, 2.05)):
    p = person(f'o{k}_', COATS[(k * 3 + 1) % len(COATS)], SKINS[k + 1], HAIRS[k + 1], long_hair=k == 0)
    place(p, (x - .5 if k == 0 else x + .5, -1.05, .12), -90 if k == 0 else 90, seated=True); OUTSITTERS.append(p)
    chair(f'oc{k}', x - .5 if k == 0 else x + .5, -1.05, -90 if k == 0 else 90)
for o in bpy.data.objects:
    if o.name.startswith('oc') and o.type == 'MESH': o.location.z += .12

# ---------------- look: materials, lights, render ----------------
sc.render.engine = 'BLENDER_EEVEE'; e = sc.eevee
e.taa_render_samples = int(os.environ.get('HQ_SAMPLES', 16)); e.use_bloom = True; e.bloom_threshold = .9; e.bloom_intensity = .12; e.bloom_radius = 5
e.use_gtao = True; e.gtao_distance = .6; e.use_soft_shadows = True; e.shadow_cube_size = '1024'; e.shadow_cascade_size = '2048'
e.use_ssr = True; e.use_motion_blur = False
sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 5.6
def principled(m):
    m.use_nodes = True; nt = m.node_tree; b = nt.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = m.diffuse_color; b.inputs['Roughness'].default_value = .55
    return nt, b
EMIT = {WIN: 3.0, '#ffe2a0': 8, '#fff1c4': 12, BLUE: 1.5, '#dff0ff': 4}
for name, m in list(MATS.items()):
    nt, b = principled(m)
    if name in EMIT: b.inputs['Emission Color'].default_value = m.diffuse_color; b.inputs['Emission Strength'].default_value = EMIT[name]
    if name in ('#c9ced6', '#9aa1ab'): b.inputs['Metallic'].default_value = .85; b.inputs['Roughness'].default_value = .25
    if name in ('#eef0f3', '#f4f4f2'): b.inputs['Roughness'].default_value = .2
    if name == GOLD: b.inputs['Metallic'].default_value = .9; b.inputs['Roughness'].default_value = .3
    if name == '#dfe9f2': b.inputs['Transmission Weight'].default_value = .6; b.inputs['Roughness'].default_value = .05
def tex(name, build): m = mat(name); nt, b = principled(m); build(nt, b)
def brick(nt, b, c1, c2, mortar, scale):
    t = nt.nodes.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value = hexc(c1); t.inputs['Color2'].default_value = hexc(c2)
    t.inputs['Mortar'].default_value = hexc(mortar); t.inputs['Scale'].default_value = scale; t.inputs['Mortar Size'].default_value = .03
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], t.inputs['Vector']); nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .4; nt.links.new(t.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
def noise_col(nt, b, c1, c2, scale, bump=.15):
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = hexc(c1); r.color_ramp.elements[1].color = hexc(c2)
    nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = bump; nt.links.new(n.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
def wood(nt, b):
    w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = .6
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], w.inputs['Vector']); w.inputs['Distortion'].default_value = 6; w.inputs['Detail'].default_value = 4
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = hexc('#6b4128'); r.color_ramp.elements[1].color = hexc('#9a6a43')
    nt.links.new(w.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .35
tex('#6d6863', lambda nt, b: brick(nt, b, '#77716b', '#5f5a55', '#3d3a37', 5))
tex('#c9c1b3', lambda nt, b: brick(nt, b, '#cfc7b9', '#bdb4a5', '#9a9282', 1.5))
tex(WALL, lambda nt, b: noise_col(nt, b, '#eadbb5', '#f6ebcf', 6, .25))
tex('#d98c6a', lambda nt, b: brick(nt, b, '#cf7f5e', '#e0997a', '#9a5a40', 4))
tex('#2B4BA8', lambda nt, b: brick(nt, b, '#2B4BA8', '#3557b8', '#e8e8ef', 9))   # blue tiles behind the counter
tex('#7a4e2e', wood)

bg = W.node_tree.nodes['Background'] if W.use_nodes else None
W.use_nodes = True; bg = W.node_tree.nodes['Background']
SUN = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(SUN)
SUN.rotation_euler = (D(50), D(10), D(-35)); SUN.data.angle = D(4)
def light(n, kind, at, energy, col, size=.5):
    L = bpy.data.lights.new(n, kind); L.energy = energy; L.color = col
    if kind == 'AREA': L.size = size
    else: L.shadow_soft_size = size
    o = bpy.data.objects.new(n, L); sc.collection.objects.link(o); o.location = at; return o
WARM = (1, .74, .45)
for x in (-1, 0, 1): light(f'shop{x}', 'POINT', (x * 1.1, .6, 1.6), 350, WARM, .6)
light('street', 'POINT', (2.7, -1.75, 3.0), 120, (1, .8, .55), .3)
PEND = [light(f'pend{k}', 'POINT', (X + xx, -.6, 2.7), 220, WARM, .25) for k, xx in enumerate((-2.5, -.5, 1.5))]
WINL = light('winL', 'AREA', (X - 6.4, -3.5, 1.9), 900, (.78, .88, 1), 3.5); WINL.rotation_euler = (0, D(-90), 0)
FILL = light('fill', 'AREA', (X, -4.5, 3.6), 500, (1, .88, .74), 7); FILL.rotation_euler = (D(35), 0, 0)
BACKL = light('backbar', 'AREA', (X - .5, 2.6, 2.9), 220, WARM, 4); BACKL.rotation_euler = (D(180), 0, 0)

def mood(kind):
    # 'empty': cool, quiet afternoon. 'full': warm, busy. 'day': outside afternoon. 'dusk': outside, evening.
    if kind in ('empty', 'full'):
        bg.inputs['Color'].default_value = (.08, .06, .05, 1); bg.inputs['Strength'].default_value = .4; SUN.data.energy = 0
        warm = kind == 'full'
        for p in PEND: p.data.energy = 260 if warm else 45
        WINL.data.energy = 650 if warm else 1100; WINL.data.color = (1, .9, .78) if warm else (.7, .8, 1)
        FILL.data.energy = 520 if warm else 300; FILL.data.color = (1, .86, .7) if warm else (.82, .88, 1)
        BACKL.data.energy = 260 if warm else 60
        mat('#fff1c4').node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 12 if warm else 2
    else:
        night = kind == 'dusk'
        bg.inputs['Color'].default_value = hexc('#26306e' if night else '#bfe0f5'); bg.inputs['Strength'].default_value = .35 if night else .6
        SUN.data.energy = .3 if night else 3.2; SUN.data.color = (.6, .7, 1) if night else (1, .93, .84)
        mat(WIN).node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 7 if night else 2.5
        mat(WALL).node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = hexc('#a99c80' if night else WALL)

# ---------------- motion ----------------
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return Vector(a).lerp(Vector(b), k)
def pop(x):
    if x <= 0: return 0.
    x = min(1., x); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
TGT = [Vector()]
def look(pos, tgt, lens):
    TGT[0] = Vector(tgt); cam.location = pos; cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
def walk(P, t, speed=1.0, amp=24):
    ph = t * 2 * math.pi * speed
    for s in (-1, 1):
        P[f'hip{s}'].rotation_euler = (D(amp * s * math.sin(ph)), 0, 0); P[f'arm{s}'].rotation_euler = (D(-amp * .8 * s * math.sin(ph)), 0, 0)
    return abs(math.sin(ph)) * .03
def still(P):
    for s in (-1, 1): P[f'hip{s}'].rotation_euler = (0, 0, 0); P[f'arm{s}'].rotation_euler = (0, 0, 0)
    P['body'].rotation_euler = (0, 0, 0); P['head'].rotation_euler = (0, 0, 0)
def chat(P, t, k):
    P['head'].rotation_euler = (D(4 * math.sin(t * 1.7 + k)), 0, D(16 * math.sin(t * .9 + k * 2)))
    P['body'].rotation_euler = (D(3 * math.sin(t * 2.3 + k)), 0, 0)
    for s in (-1, 1):
        talk = 12 * max(0, math.sin(t * 1.1 + k * 3 + s)) ** 4
        P[f'arm{s}'].rotation_euler = (D(-42 - talk), 0, D(s * 6))
def clock(hh, mm):
    HOUR.rotation_euler = (0, D((hh % 12 + mm / 60) * 30), 0); MINU.rotation_euler = (0, D(mm * 6), 0)

ORDER = list(range(len(CUST))); random.seed(5); random.shuffle(ORDER)
def pose(t):
    inside = t < 3.0 or 28.2 <= t < 37.2
    for p in (REG, COL): show(p, 25.2 <= t < 28.2)
    for p in OUTSITTERS: show(p, 25.2 <= t < 28.2 or t >= 37.2); chat(p, t, 3.3)
    # customers: none in the empty shot, they pop in at 28.3
    for i, p in enumerate(CUST):
        v = 0. if t < 3.0 else pop((t - 28.3 - ORDER.index(i) * .09) / .3)
        show(p, v > 0); p['root'].scale = (max(v, .001),) * 3
        if p['seated']: chat(p, t, i)
        else:
            p['head'].rotation_euler = (0, 0, D(10 * math.sin(t * .8 + i))); p['arm1'].rotation_euler = (D(-70 - 8 * math.sin(t * 1.3 + i)), 0, 0); p['arm-1'].rotation_euler = (D(-20), 0, 0)
    for k, c in enumerate(CUPS): c.hide_render = t < 3.0
    # the barista: leaning on the counter, bored (A); busy, moving along the machine (C)
    if t < 3.0:
        place(BAR, (X - 2.6, 2.38, 0), 180)
        BAR['body'].rotation_euler = (D(-14), 0, D(4)); BAR['head'].rotation_euler = (D(10), D(-10), D(-12 + 4 * math.sin(t * .7)))
        for s in (-1, 1): BAR[f'arm{s}'].rotation_euler = (D(-75), 0, D(s * 8))
        clock(15, 30 + t * .3)
    else:
        x = X - 2.7 + .35 * math.sin((t - 28.2) * .9)
        place(BAR, (x, 2.4, 0), 180); BAR['body'].rotation_euler = (0, 0, 0)
        BAR['head'].rotation_euler = (D(-6), 0, D(18 * math.sin(t * 1.4)))
        BAR['arm1'].rotation_euler = (D(-80 - 15 * math.sin(t * 4)), 0, 0); BAR['arm-1'].rotation_euler = (D(-60 + 12 * math.sin(t * 3 + 1)), 0, 0)
        clock(16, 10 + (t - 28.2) * .4)
    # the regular and the colleague walk in (B)
    if 25.2 <= t < 28.2:
        for P, dx, ph in ((REG, 0, 0), (COL, -.55, .35)):
            k = (t - 25.2) / 3.0
            if t < 27.0:
                x = -4.2 + dx + 4.0 * ease((t - 25.2) / 1.8); place(P, (x, -1.3, .12), 90); P['root'].location.z += walk(P, t + ph, 1.15)
            else:
                k2 = ease((t - 27.0) / 1.0); place(P, (-.2 + dx * (1 - k2) * .8, -1.3 + 1.1 * k2, .12), 90 + 90 * min(1, k2 * 2))
                P['root'].location.z += walk(P, t + ph, 1.15)
            P['head'].rotation_euler = (0, 0, D(25 if P is REG else -20))
    # camera and mood
    if t < 3.0:
        mood('empty'); look(lerp((X + 2.0, -5.4, 1.8), (X + .6, -3.6, 1.65), ease(t / 3.0)), lerp((X - 1.4, 1.6, 1.4), (X - 2.2, 1.9, 1.45), ease(t / 3.0)), 24)
    elif t < 28.2:
        mood('day'); look(lerp((2.4, -7.6, 1.6), (1.6, -6.6, 1.65), ease((t - 25.2) / 3)), lerp((-.9, -.4, 1.6), (-.3, -.2, 1.7), ease((t - 25.2) / 3)), 30)
    elif t < 37.2:
        mood('full'); k = ease((t - 28.2) / 9.0)
        look(lerp((X - 3.2, -7.2, 2.5), (X + 2.4, -6.8, 2.2), k), lerp((X - .8, .4, 1.0), (X - .2, .6, 1.05), k), 24)
    else:
        mood('dusk'); look(lerp((0, -5.0, 1.7), (0, -11.5, 2.7), ease((t - 37.2) / 4.2)), (0, 0, 2.3), 30)
    cam.data.dof.focus_distance = max(1.0, (cam.location - TGT[0]).length)
    cam.location.x += .02 * math.sin(t * 1.3); cam.location.z += .015 * math.sin(t * 1.7 + 1)

if __name__ == '__main__':
    for n in (ONLY or range(F0, F1 + 1)):
        t = n / FPS
        if not any(a <= t < b for a, b in SHOTS): continue
        p = os.path.join(OUT, f'{n:04d}.png')
        if os.path.exists(p): continue
        sc.frame_set(n); pose(t); bpy.context.view_layer.update(); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    print('done', F0, F1)
