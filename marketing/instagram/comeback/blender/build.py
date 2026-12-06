# Renders the 3D backgrounds of the comeback reel with Blender (Eevee) into ../frames/<common|en|it>/NNNN.png.
# comeback.html?bg=1 lays its captions over these frames, and make.js (BG=1) turns them into the MP4.
#   xvfb-run -a blender -b --factory-startup -P blender/build.py -- [from_frame to_frame] [common|en|it|all] [samples]
# Textures come from blender/export.js. 30 fps; frame = t * 30.
import bpy, bmesh, math, sys, os
from mathutils import Vector, Quaternion

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, 'tex')
OUT = os.path.join(HERE, '..', 'frames')
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
F0 = int(argv[0]) if len(argv) > 0 else 0
F1 = int(argv[1]) if len(argv) > 1 else 882
ONLY = argv[2] if len(argv) > 2 else 'all'
SAMPLES = int(argv[3]) if len(argv) > 3 else 24
FPS = 30

# ---------------- helpers ----------------
clamp = lambda x, a=0.0, b=1.0: min(b, max(a, x))
P = lambda t, a, b: clamp((t - a) / (b - a))
out = lambda x: 1 - (1 - x) ** 4
inout = lambda x: 8 * x ** 4 if x < .5 else 1 - (-2 * x + 2) ** 4 / 2
lerp = lambda a, b, x: a + (b - a) * x
V = lambda x, y, z: Vector((x, -z, y))          # three.js (y up) -> Blender (z up)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'BLENDER_EEVEE'
S.render.resolution_x, S.render.resolution_y = 720, 1280
S.render.fps = FPS
S.eevee.taa_render_samples = SAMPLES
S.eevee.use_bloom = True; S.eevee.bloom_intensity = .04; S.eevee.bloom_threshold = 1.2
S.eevee.use_ssr = True; S.eevee.use_gtao = True; S.eevee.gtao_distance = .3
S.eevee.use_soft_shadows = True; S.eevee.shadow_cube_size = '1024'; S.eevee.shadow_cascade_size = '2048'
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
S.render.image_settings.file_format = 'PNG'
world = bpy.data.worlds.new('W'); S.world = world; world.use_nodes = True
wbg = world.node_tree.nodes['Background']

def col(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]

def mat(name, color='#ffffff', rough=.5, metal=0, coat=0, img=None, emit=0, emit_col=None, sss=0, alpha_img=False):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n = m.node_tree.nodes; b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = col(color); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .08
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.9, .35, .2); b.inputs['Subsurface Scale'].default_value = .02
    if img:
        tx = n.new('ShaderNodeTexImage'); tx.image = img if isinstance(img, bpy.types.Image) else bpy.data.images.load(os.path.join(TEX, img))
        m.node_tree.links.new(tx.outputs['Color'], b.inputs['Base Color'])
        if emit: m.node_tree.links.new(tx.outputs['Color'], b.inputs['Emission Color'])
        m['tex'] = tx.name
    elif emit_col: b.inputs['Emission Color'].default_value = col(emit_col)
    b.inputs['Emission Strength'].default_value = emit
    return m

def obj(mesh_or_data, name, m=None, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, mesh_or_data); S.collection.objects.link(o); o.location = loc
    if m is not None:
        if hasattr(o.data, 'materials'): o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def prim(kind, name, m, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), smooth=True, bevel=0, parent=None, **kw):
    getattr(bpy.ops.mesh, 'primitive_' + kind + '_add')(location=(0, 0, 0), **kw)
    o = bpy.context.active_object; o.name = name; o.scale = scale; o.rotation_euler = rot; o.location = loc
    if smooth: bpy.ops.object.shade_smooth()
    if bevel: bpy.ops.object.transform_apply(location=False, rotation=True, scale=True); md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 4; md.limit_method = 'ANGLE'
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e); e.location = loc
    if parent: e.parent = parent
    return e

def light(kind, name, color, energy, loc, target=None, size=1, parent=None, shadow=True, spot=.8):
    d = bpy.data.lights.new(name, kind); d.color = col(color)[:3]; d.energy = energy; d.use_shadow = shadow
    d.use_custom_distance = True; d.cutoff_distance = 30
    if kind == 'AREA': d.size = size
    if kind == 'SPOT': d.spot_size = spot; d.spot_blend = .6; d.shadow_soft_size = size
    if kind in ('POINT', 'SUN'): d.shadow_soft_size = size if kind == 'POINT' else d.shadow_soft_size
    o = obj(d, name, loc=loc, parent=parent)
    if target is not None: point(o, Vector(loc), Vector(target))
    return o

def point(o, pos, target):
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y')

cam_d = bpy.data.cameras.new('cam'); cam_d.sensor_fit = 'VERTICAL'; cam_d.angle = math.radians(35); cam_d.clip_start = .03; cam_d.clip_end = 400
cam = obj(cam_d, 'cam'); S.camera = cam
cam_d.dof.use_dof = False

SETS = {}
def group(name, x):
    g = empty('set_' + name, (x, 0, 0)); SETS[name] = g; return g

def kids(o):
    r = [o]
    for c in o.children: r += kids(c)
    return r

def only(name):
    for k, g in SETS.items():
        for o in kids(g): o.hide_render = (k != name)
    return SETS[name].location.x

OX = 0
def look(p3, t3):      # positions in three.js space of the active set
    p = V(*p3) + Vector((OX, 0, 0)); t = V(*t3) + Vector((OX, 0, 0))
    cam.location = p; point(cam, p, t)

def sky(h, strength=1):
    wbg.inputs['Color'].default_value = col(h); wbg.inputs['Strength'].default_value = strength

# ---------------- metaball person (Giulia) ----------------
def person(parent, scale=1.0):
    root = empty('giulia', parent=parent); root.scale = (scale,) * 3
    mb = bpy.data.metaballs.new('gbody'); mb.resolution = .03; mb.render_resolution = .015; mb.threshold = .6
    body = obj(mb, 'gbody', mat('coat', '#8e2a52', .75, sss=0), parent=root)
    legs_mb = bpy.data.metaballs.new('glegs'); legs_mb.render_resolution = .015; legs_mb.threshold = .6
    legs = obj(legs_mb, 'glegs', mat('tights', '#1c1c2a', .6), parent=root)
    skin = mat('gskin', '#c98a63', .5, sss=.15)
    head = prim('uv_sphere', 'ghead', skin, loc=(0, 0, 1.78), scale=(.165, .17, .18), parent=root, segments=48, ring_count=32)
    hair_m = mat('hair', '#24140d', .45, coat=.3)
    hb = bpy.data.metaballs.new('ghair'); hb.render_resolution = .012; hb.threshold = .6
    hair = obj(hb, 'ghair', hair_m, parent=root)
    for co, r, sz in [((0, .02, 1.84), .2, (1, 1, 1)), ((0, .07, 1.62), .17, (1, .7, 1.6)), ((-.13, .02, 1.66), .1, (1, 1, 1.8)), ((.13, .02, 1.66), .1, (1, 1, 1.8))]:
        e = hb.elements.new(type='ELLIPSOID'); e.co = co; e.radius = 1.75; e.size_x, e.size_y, e.size_z = [r * s for s in sz]
    for s in (-1, 1):
        prim('uv_sphere', 'eye', mat('eye', '#140c0a', .2), loc=(s * .058, -.155, 1.8), scale=(.02, .012, .024), parent=root)
    prim('uv_sphere', 'lips', mat('lips', '#b8264c', .35, coat=.5), loc=(0, -.163, 1.7), scale=(.04, .015, .016), parent=root)
    scarf = prim('torus', 'scarf', mat('scarf', '#f2e6dc', .95), loc=(0, 0, 1.53), scale=(1, .85, 1), parent=root, major_radius=.13, minor_radius=.065)
    def pose(ph, wave=0):
        k = math.sin(ph); bob = abs(math.cos(ph)) * .025
        while len(mb.elements): mb.elements.remove(mb.elements[0])
        while len(legs_mb.elements): legs_mb.elements.remove(legs_mb.elements[0])
        def cap(m_, a, b, r):
            a, b = Vector(a), Vector(b); e = m_.elements.new(type='CAPSULE'); e.co = (a + b) / 2; e.radius = r * 1.75
            e.size_x = (b - a).length / 2; e.rotation = Vector((1, 0, 0)).rotation_difference((b - a).normalized())
        e = mb.elements.new(type='ELLIPSOID'); e.co = (0, 0, 1.2 + bob); e.radius = 1.75; e.size_x, e.size_y, e.size_z = .26, .19, .42
        e = mb.elements.new(type='ELLIPSOID'); e.co = (0, 0, .95 + bob); e.radius = 1.75; e.size_x, e.size_y, e.size_z = .27, .2, .3
        for s, sw in ((-1, -k), (1, k)):
            hip = Vector((s * .11, 0, .9)); foot = hip + Vector((0, -math.sin(sw * .5) * .82, -math.cos(sw * .5) * .82))
            cap(legs_mb, hip, foot, .085); cap(legs_mb, foot + Vector((0, -.03, .02)), foot + Vector((0, -.14, .0)), .06)
            sh = Vector((s * .29, 0, 1.44 + bob)); a = -sw * .4
            if s == 1 and wave: hand = sh + Vector((.15 + .25 * wave, -.1, -.55 + 1.05 * wave))
            else: hand = sh + Vector((s * .05, -math.sin(a) * .58, -math.cos(a) * .58))
            cap(mb, sh, hand, .075)
        head.location.z = 1.78 + bob; hair.location.z = bob; scarf.location.z = 1.53 + bob
    pose(0)
    root['pose'] = 0
    return root, pose

# ---------------- set 1: the manicure ----------------
g = group('hand', 0)
table = prim('plane', 'table', mat('table', '#2a4bd8', .32, coat=.4), loc=(0, 0, 0), scale=(30, 30, 1), parent=g)
prim('cube', 'towel', mat('towel', '#9fb2f0', .95), loc=(0, -.1, .02), scale=(1.1, .8, .02), bevel=.015, parent=g)
skin = mat('skin', '#9a5a3a', .42, sss=.25)
skin.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .3
hm = bpy.data.metaballs.new('hand'); hm.resolution = .02; hm.render_resolution = .006; hm.threshold = .6
hand = obj(hm, 'hand', skin, loc=(0, -.25, .075), parent=g)
def ell(co, size, r=.25):
    e = hm.elements.new(type='ELLIPSOID'); e.co = co; e.radius = 1.75; e.size_x, e.size_y, e.size_z = size; e.stiffness = 2   # surface at ~size
def capm(a, b, r, st=2.4):
    a, b = Vector(a), Vector(b); e = hm.elements.new(type='CAPSULE'); e.co = (a + b) / 2; e.radius = r * 1.62; e.stiffness = st
    e.size_x = (b - a).length / 2; e.rotation = Vector((1, 0, 0)).rotation_difference((b - a).normalized())
ell((0, .06, 0), (.26, .25, .06))        # palm
ell((0, -.14, -.005), (.23, .17, .065))   # heel of the hand
ell((-.17, -.07, 0), (.09, .15, .07))      # thumb mound
for y, w in ((-.36, .17), (-.58, .15), (-.82, .15)): ell((0, y, -.01), (w, .16, .085))   # wrist and forearm
FING = [  # knuckle (x, y), length, radius, direction angle (deg, 0 = straight ahead), down-curl
    ((-.22, -.02), .4, .058, 42, .08),
    ((-.2, .27), .6, .05, 7, .05), ((-.065, .31), .66, .052, 1, .04), ((.075, .3), .62, .05, -4, .05), ((.205, .25), .5, .045, -11, .06)]
NAILS = []
nail_mats = [mat('n0', '#c3122f', .12, coat=1), mat('n1', '#ffffff', .12, coat=1, img='stripes.png'), mat('n2', '#ffffff', .12, coat=1, img='snow.png'),
             mat('n3', '#d9a531', .28, metal=.9, coat=1), mat('n4', '#c3122f', .12, coat=1)]
nude = mat('nude', '#e6b49c', .3, coat=.5)
for i, ((x, y), ln, r, ang, curl) in enumerate(FING):
    d = Vector((math.sin(math.radians(-ang)) * -1 * -1, math.cos(math.radians(ang)), 0)); d.x = -math.sin(math.radians(ang))
    base = Vector((x, y, .015 if i else -.005)); j1 = base + d * ln * .5; d2 = (d + Vector((0, 0, -curl))).normalized(); tip = j1 + d2 * ln * .48
    capm(base, j1, r * 1.08); capm(j1, tip, r * .93)
    ell(tuple(base + Vector((0, 0, -.004))), (r * 1.05, r * 1.0, r * .95))
    nz = j1 + d2 * ln * .28
    pivot = empty('nailpivot%d' % i, loc=nz + Vector((0, 0, r * .9)), parent=hand)
    pivot.rotation_mode = 'QUATERNION'; pivot.rotation_quaternion = Vector((0, 1, 0)).rotation_difference(d2)
    w, l = r * 1.6, ln * .3
    nb = prim('uv_sphere', 'nude%d' % i, nude, scale=(w / 2, l / 2, .012), parent=pivot, segments=32, ring_count=16)
    pl = prim('uv_sphere', 'pol%d' % i, nail_mats[i], loc=(0, 0, .0025), scale=(w / 2 + .0015, l / 2 + .0015, .0125), parent=pivot, segments=32, ring_count=16)
    NAILS.append((pl, l))
bottle = empty('bottle', (.8, .45, 0), g)
prim('cylinder', 'bb', mat('glass', '#b0102a', .05, coat=1), loc=(0, 0, .1), scale=(.09, .09, .1), parent=bottle, vertices=48)
prim('cylinder', 'cap', mat('cap', '#111111', .25), loc=(0, 0, .3), scale=(.045, .045, .1), parent=bottle, vertices=32)
brush = empty('brush', parent=g)
prim('cylinder', 'stick', mat('stick', '#111111', .25, coat=.6), loc=(0, 0, .21), scale=(.04, .04, .21), parent=brush, vertices=32)
prim('cone', 'tip', mat('tipm', '#b0102a', .2), loc=(0, 0, -.03), scale=(.02, .02, .035), rot=(math.pi, 0, 0), parent=brush, vertices=24)
GL = []
for i in range(14):
    o = prim('ico_sphere', 'glint', mat('glint%d' % i, '#ffffff', 1, emit=0, emit_col='#ffe7c2'), scale=(.008,) * 3, parent=g, subdivisions=2); GL.append(o)
light('AREA', 'key', '#ffffff', 220, (1.2, -1.4, 3.2), (0, 0, .1), size=1.5, parent=g)
light('AREA', 'rim', '#6f8cff', 260, (-2.5, 1.8, 1.2), (0, 0, .2), size=2, parent=g, shadow=False)
light('AREA', 'fill', '#c9d6ff', 60, (0, -3, 1.2), (0, 0, .2), size=3, parent=g, shadow=False)

def manicure(t, a, b):
    per = (b - a) / 5
    for i, (pl, l) in enumerate(NAILS):
        q = out(P(t, a + i * per, a + (i + .8) * per)); pl.scale.y = max(.001, q) * (l / 2 + .0015); pl.location.y = -(1 - q) * l / 2
    i = int(clamp(math.floor((t - a) / per), 0, 4)); q = P(t, a + i * per, a + (i + .8) * per)
    wp = NAILS[i][0].parent.matrix_world.translation - g.matrix_world.translation if False else None
    bpy.context.view_layer.update()
    wp = NAILS[i][0].parent.matrix_world.translation - SETS['hand'].location
    hid = not (a - .3 < t < b + .1)
    for o in kids(brush): o.hide_render = hid
    brush.location = wp + Vector((.02, -.06 + q * .1, .06 + math.sin(q * math.pi) * .01 + max(0, a - t) * 1.2))
    brush.rotation_euler = (.45, -.25, 0)

# ---------------- set 2: the long shadow ----------------
g2 = group('floor', 100)
fl = prim('plane', 'tiles', mat('tilesm', '#ffffff', .35, img='tiles.png'), scale=(12, 12, 1), parent=g2)
fl.data.uv_layers.active.data.foreach_set('uv', [c * 6 for v in fl.data.uv_layers.active.data for c in v.uv])
light('SUN', 'sun', '#ffffff', 4.5, (-3, 4, 2.2), (0, -1, 0), parent=g2).data.angle = math.radians(3)
g2_person, g2_pose = person(g2)

# ---------------- sets 3-4: storefronts ----------------
def shop(name, x, bright, sign, win):
    gs = group(name, x)
    prim('cube', 'fac', mat('fac' + name, '#20307a' if bright else '#14215e', .65), loc=(0, .3, 2.5), scale=(3.5, .3, 2.5), bevel=.04, parent=gs)
    prim('plane', 'ground', mat('gr' + name, '#0b1235', .35, metal=.2), loc=(0, -8, 0), scale=(20, 10, 1), parent=gs)
    prim('cube', 'curb', mat('curb' + name, '#1a2560', .5), loc=(0, -3.2, .06), scale=(20, .2, .06), parent=gs)
    prim('plane', 'sign', mat('sign' + name, img=sign, emit=1.8 if bright else .7), loc=(0, -.02, 4.1), scale=(2.7, .4, 1), rot=(math.pi / 2, 0, 0), smooth=False, parent=gs)
    wm = mat('win' + name, img=win, emit=1.6 if bright else .9)
    for s in (-1, 1):
        prim('plane', 'win', wm, loc=(s * 2.05, -.02, 1.75), scale=(1.05, 1.15, 1), rot=(math.pi / 2, 0, 0), smooth=False, parent=gs)
        prim('cube', 'aw', mat('aw%s%d' % (name, s), '#ffffff' if bright else '#1F4FE0', .4, emit=.3 if bright else 0, emit_col='#ffffff'), loc=(s * 2.05, -.35, 3.05), scale=(1.15, .35, .07), rot=(-.3, 0, 0), bevel=.03, parent=gs)
        prim('cylinder', 'pot', mat('pot%s%d' % (name, s), '#1b2b6b', .4), loc=(s * 3.25, -.45, .22), scale=(.22, .22, .22), parent=gs, vertices=32)
        prim('uv_sphere', 'bush', mat('bush%s%d' % (name, s), '#2f8f5a', .85), loc=(s * 3.25, -.45, .8), scale=(.37, .37, .37), parent=gs)
    prim('plane', 'door', mat('door' + name, img=win, emit=2.2 if bright else .5), loc=(0, -.02, 1.25), scale=(.55, 1.25, 1), rot=(math.pi / 2, 0, 0), smooth=False, parent=gs)
    prim('cube', 'df', mat('df' + name, '#0a1235', .4), loc=(0, .02, 1.35), scale=(.65, .06, 1.35), parent=gs)
    if not bright: prim('torus', 'wreath', mat('wreath', '#1f7a4d', .7), loc=(0, -.1, 1.9), rot=(math.pi / 2, 0, 0), parent=gs, major_radius=.2, minor_radius=.06)
    light('POINT', 'glow' + name, '#ffe2b0' if bright else '#9fb6ff', 400 if bright else 150, (0, -1.4, 1.6), parent=gs, size=.8)
    light('SPOT', 'top' + name, '#c6d4ff', 2500 if bright else 1200, (0, -5, 6), (0, 0, 1.5), parent=gs, size=.5, spot=1.2)
    # snow: one mesh of small flakes, moved down and wrapped
    bm = bmesh.new(); import random; random.seed(7 + x)
    for i in range(500):
        m_ = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.018)
        bmesh.ops.translate(bm, verts=m_['verts'], vec=(random.uniform(-6, 6), random.uniform(-7, 1), random.uniform(0, 7)))
    me = bpy.data.meshes.new('snow' + name); bm.to_mesh(me); bm.free()
    flakes = []
    for k in range(2):
        o = obj(me, 'snow%s%d' % (name, k), mat('snowm' + name, '#ffffff', 1, emit=2, emit_col='#dfe7ff'), parent=gs); flakes.append(o)
    gs['snow'] = [f.name for f in flakes]
    return gs
s1 = shop('shop', 200, False, 'sign.png', 'win.png')
s2 = shop('nuovo', 300, True, 'sign2.png', 'win2.png')
BAL = []
for i in range(34):
    a = i / 33 * math.pi; c = ['#2a56ff', '#ffffff', '#8fb0ff', '#1F4FE0'][i % 4]
    b = prim('uv_sphere', 'bal', mat('bal%d' % i, c, .12, coat=1), loc=(-math.cos(a) * .95, -.35 - (i % 2) * .12, .1 + math.sin(a) * 2.75), scale=(.17, .17, .19), parent=s2, segments=32, ring_count=16)
    BAL.append((b, b.scale.copy()))
prim('cylinder', 'badge', mat('badge', img='nb.png', emit=.8), loc=(2.6, -.12, 4.45), scale=(.5, .5, .01), rot=(math.pi / 2, .25, 0), parent=s2, vertices=64)
s2_person, s2_pose = person(s2)

def snow(gs, t):
    for k, n in enumerate(gs['snow']):
        bpy.data.objects[n].location.z = -((t * .5) % 7) + k * 7

# ---------------- set 5: the paper card ----------------
g5 = group('paper', 400)
prim('plane', 'leather', mat('leatherm', '#ffffff', .75, img='leather.png'), scale=(3, 4, 1), parent=g5)
card = empty('pcard', parent=g5)
prim('plane', 'pcardtop', mat('pcardm', '#ffffff', .65, img='card.png'), loc=(0, 0, .004), scale=(.7, .4, 1), smooth=False, parent=card)
prim('cube', 'pcardbody', mat('paperm', '#fbf6ee', .7), scale=(.7, .4, .003), parent=card)
# map the card image onto the top face only (other faces get a corner of it, which is plain paper)
REC = []
import random; random.seed(3)
for i in range(11):
    r = prim('plane', 'rec', mat('recm%d' % i, '#ffffff', .85, img='rec.png'), scale=(.275, .55, 1), smooth=False, parent=g5)
    REC.append((r, random.uniform(-.9, .9), random.uniform(-.7, .7), random.uniform(-1, 1), i * .11))
light('AREA', 'pkey', '#ffffff', 260, (.8, -1.5, 4.5), (0, 0, 0), size=1.2, parent=g5)
light('AREA', 'prim', '#4f72ff', 300, (-3, 2, 2), (0, 0, 0), size=2, parent=g5, shadow=False)

# ---------------- set 6: the phone ----------------
g6 = group('phone', 500)
phone = empty('phone', parent=g6)
fr = prim('cube', 'frame', mat('framem', '#0f1430', .3, metal=.85, coat=1), scale=(.5, .05, 1.04), bevel=.024, smooth=False, parent=phone); fr.modifiers['b'].segments = 3; fr.modifiers['b'].use_clamp_overlap = True
bz = prim('plane', 'bezel', mat('bezelm', '#020203', .9), loc=(0, -.0507, 0), scale=(.476, 1.016, 1), rot=(math.pi / 2, 0, 0), smooth=False, parent=phone); bz.active_material.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .05
scr_img = bpy.data.images.new('screen', 720, 1520)
scr = prim('plane', 'screen', mat('scrm', '#000000', 1, img=scr_img, emit=1), loc=(0, -.0515, 0), scale=(.43, .95, 1), rot=(math.pi / 2, 0, 0), smooth=False, parent=phone)
scr_b = scr.active_material.node_tree.nodes['Principled BSDF']; scr_b.inputs['Specular IOR Level'].default_value = 0
for l in list(scr.active_material.node_tree.links):
    if l.to_socket == scr_b.inputs['Base Color']: scr.active_material.node_tree.links.remove(l)
scr_b.inputs['Base Color'].default_value = (0, 0, 0, 1)
prim('cube', 'island', mat('isl', '#000000', .2), loc=(0, -.056, .9), scale=(.13, .004, .035), bevel=.003, parent=phone)
prim('plane', 'back', mat('backm', '#050a22', 1), loc=(0, 3, 0), scale=(15, 15, 1), rot=(math.pi / 2, 0, 0), parent=g6)
light('AREA', 'blue1', '#3D6BFF', 300, (-2, -1, 2), (0, 0, 0), size=1.5, parent=g6, shadow=False)
light('AREA', 'blue2', '#9fb6ff', 200, (2.4, -1.2, -1), (0, 0, 0), size=1.5, parent=g6, shadow=False)
light('POINT', 'halo', '#3D6BFF', 600, (0, 1.6, 0), parent=g6, size=2, shadow=False)

def set_screen(lang, f):
    p = os.path.join(TEX, 'screen-' + lang, '%04d.png' % f)
    if os.path.exists(p): scr_img.filepath = p; scr_img.source = 'FILE'; scr_img.reload()

# ---------------- the timeline ----------------
def frame(t, lang):
    global OX
    if t < 4.4:
        OX = only('hand'); sky('#0a1440', .6); k = P(t, 0, 4.4)
        a = lerp(.3, -.1, inout(k)); r = lerp(1.9, 1.45, out(k)); look((math.sin(a) * r, lerp(1.7, 1.35, out(k)), math.cos(a) * r + .1), (0, .02, -.3))
        manicure(t, .5, 3.9)
        for o in GL: o.hide_render = True
    elif t < 7:
        OX = only('floor'); sky('#d7e1ff', 1.2); k = P(t, 4.4, 7); wk = P(t, 5.3, 7)
        g2_person.location = V(0, 0, lerp(0, 3.4, wk)); g2_person.rotation_euler = (0, 0, math.pi)
        g2_pose(wk * 14, out(P(t, 4.5, 5)) * (1 - P(t, 5.1, 5.3)) if t < 5.3 else 0)
        look((lerp(.4, 0, k), lerp(7.5, 8.5, k), lerp(-1.2, -.4, k)), (0, 0, lerp(1.4, 2.6, k)))
    elif t < 11.4:
        OX = only('shop'); sky('#020512', .4); k = P(t, 7, 11.4)
        look((lerp(-.8, .5, k), lerp(3, 2.6, k), lerp(23, 18.5, inout(k))), (0, 3.3, 0))
        dim = lerp(.9, .3, P(t, 9.4, 11)); bpy.data.materials['winshop'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = dim
        snow(s1, t)
    elif t < 14:
        OX = only('nuovo'); sky('#081032', .5); k = P(t, 11.4, 14)
        look((lerp(.8, 0, k), lerp(2.8, 2.4, k), lerp(20, 16.5, out(k))), (0, 3.2, 0))
        for i, (b, sc) in enumerate(BAL):
            q = out(P(t, 11.5 + i * .02, 12 + i * .02)); b.scale = sc * (q * .9 + .1); b.hide_render = q <= 0
        wk = P(t, 12, 13.9)
        s2_person.location = V(lerp(-2.6, 0, P(wk, 0, .45)), 0, lerp(2.4, -.3, P(wk, .45, 1)))
        s2_person.rotation_euler = (0, 0, -math.pi / 2 if wk < .45 else 0)
        s2_pose(wk * 16); s2_person.hide_render = wk >= .98
        for o in kids(s2_person): o.hide_render = wk >= .98
        snow(s2, t)
    elif t < 17.6:
        OX = only('paper'); sky('#05081a', .4); k = P(t, 14, 17.6)
        look((lerp(.3, 0, k), lerp(4.4, 3.8, out(k)), lerp(1.9, 1.4, k)), (0, 0, 0))
        f = out(P(t, 14.1, 14.9)); card.location = V(0, lerp(2.2, .01, f), lerp(-.6, 0, f)); card.rotation_euler = (lerp(1.2, 0, f), lerp(.6, 0, f), lerp(-.8, .15, f))
        for i, (r, x, z, rz, d) in enumerate(REC):
            q = out(P(t, 15.8 + d, 16.5 + d)); r.hide_render = q <= 0
            r.location = V(x * q, lerp(2.4, .012 + i * .002, q), z * .6); r.rotation_euler = ((1 - q) * .8, 0, rz + (1 - q) * 1.5)
    elif t < 26.4:
        OX = only('phone'); sky('#03051a', .3)
        set_screen(lang, int(round(t * FPS)))
        if t < 22.6:
            k = P(t, 17.6, 22.6); e = out(P(t, 17.6, 18.6))
            phone.location = V(0, lerp(-2.4, -.08, e) + math.sin(t * 1.4) * .02, 0)
            phone.rotation_euler = (lerp(-.5, .06, e), lerp(.2, 0, e), lerp(.6, -math.sin(t * .8) * .14, e))
            look((0, 0, lerp(5.4, 4.5, inout(k))), (0, -.05, 0))
        else:
            k = P(t, 22.6, 26.4); phone.location = V(0, -.08 + math.sin(t * 1.4) * .02, 0)
            phone.rotation_euler = (.05, 0, -lerp(-.3, .18, inout(k))); look((0, -.1, lerp(4.9, 4.4, k)), (0, -.2, 0))
    else:
        OX = only('hand'); sky('#0a1440', .6); k = P(t, 26.4, 29.4)
        a = lerp(-.4, .2, inout(k)); look((math.sin(a) * 1.5, lerp(1.35, 1.55, k), math.cos(a) * 1.4 + .1), (0, .02, -.3))
        manicure(99, 0, 1)
        bpy.context.view_layer.update()
        for i, o in enumerate(GL):
            q = (t * .4 + i / 14) % 1; pv = NAILS[i % 5][0].parent.matrix_world.translation - SETS['hand'].location
            o.location = pv + Vector((math.sin(i * 7) * .05, 0, .03 + q * .1)); o.hide_render = False
            o.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 30 * math.sin(q * math.pi) * P(t, 27, 27.6)

for f in range(F0, F1):
    t = f / FPS
    d = ('en', 'it') if 17.6 <= t < 26.4 else ('common',)
    for lang in d:
        if ONLY not in ('all', lang): continue
        path = os.path.join(OUT, lang, '%04d.png' % f)
        if os.path.exists(path): continue
        frame(t, lang if lang != 'common' else 'en')
        S.render.filepath = path
        bpy.ops.render.render(write_still=True)
print('DONE', F0, F1, ONLY)
