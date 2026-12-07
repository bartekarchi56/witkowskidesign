# Barber reel, pixel art. Builds the voxel sets and renders 270x480 frames at 12 fps (no anti-aliasing).
#   xvfb-run -a blender -b --factory-startup -P blender/build.py -- [first last]
# Frames go to frames/NNNN.png (frame n = time n/12 s). Existing frames are skipped.
import bpy, sys, os, math, json
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'frames'); os.makedirs(OUT, exist_ok=True)
FPS = 12; DUR = 34
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
F0, F1 = (int(argv[0]), int(argv[1])) if len(argv) >= 2 else (0, FPS * DUR - 1)
f = lambda t: round(t * FPS)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = FPS
sc.render.engine = 'BLENDER_EEVEE'; sc.render.resolution_x, sc.render.resolution_y = 270, 480; sc.render.resolution_percentage = 100
sc.render.filter_size = 0.0; sc.eevee.taa_render_samples = 1; sc.eevee.use_shadows = True if hasattr(sc.eevee, 'use_shadows') else None
sc.eevee.shadow_cube_size = '1024'; sc.eevee.shadow_cascade_size = '2048'; sc.eevee.use_soft_shadows = False
sc.eevee.use_gtao = True; sc.eevee.gtao_distance = .6
sc.render.use_freestyle = True; sc.render.line_thickness_mode = 'ABSOLUTE'; sc.render.line_thickness = 1.0
sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'
world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (.35, .38, .5, 1); world.node_tree.nodes['Background'].inputs[1].default_value = .6

MATS = {}
def hexc(h): h = h.lstrip('#'); h = ''.join(c * 2 for c in h) if len(h) == 3 else h; return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1,)
def mat(h, emit=0):
    k = (h, emit)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(h); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(h); b.inputs['Roughness'].default_value = .85
    if emit: b.inputs['Emission Color'].default_value = hexc(h); b.inputs['Emission Strength'].default_value = emit
    MATS[k] = m; return m
def imgmat(path, emit=1.0):
    m = bpy.data.materials.new(os.path.basename(path)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path); t.interpolation = 'Closest'
    nt.links.new(t.outputs[0], b.inputs['Base Color']); nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    b.inputs['Roughness'].default_value = 1; return m

def box(name, size, loc, col, parent=None, emit=0, rot=(0, 0, 0)):
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bm.loops.layers.uv.new('UVMap'); bmesh.ops.create_cube(bm, size=1, calc_uvs=True); bm.to_mesh(me); bm.free()
    me.transform(Matrix.Diagonal(Vector(size).to_4d()))
    uv = me.uv_layers[0].data
    for p in me.polygons:  # each face shows the whole image, upright
        n = p.normal; ax = max(range(3), key=lambda i: abs(n[i])); u, v = {0: (1, 2), 1: (0, 2), 2: (0, 1)}[ax]
        flip = (ax == 0 and n[0] < 0) or (ax == 1 and n[1] > 0)
        for li in p.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            uu = co[u] / size[u] + .5; uv[li].uv = ((1 - uu) if flip else uu, co[v] / size[v] + .5)
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.rotation_euler = rot
    me.materials.append(col if isinstance(col, bpy.types.Material) else mat(col, emit))
    if parent: o.parent = parent
    o.location = loc
    return o
def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.location = loc
    if parent: o.parent = parent
    return o
def key(o, attr, t, v, interp='BEZIER'):
    setattr(o, attr, v); o.keyframe_insert(attr, frame=f(t))
    for fc in (o.animation_data.action.fcurves if o.animation_data and o.animation_data.action else []):
        for kp in fc.keyframe_points:
            if kp.co[0] == f(t): kp.interpolation = interp

# --- a blocky person: front is -Y. Returns dict of parts. ---
def person(name, at, skin='#e0a27a', shirt='#3a6fd8', pants='#2b2b3a', hair='#2a1a12', seated=False, apron=None, beard=False):
    root = empty(name, at); P = {'root': root}
    hip = 0.55 if seated else 0.9
    for s in (-1, 1):
        if seated:
            box(f'{name}_thigh{s}', (.2, .48, .2), (s * .12, -.2, hip + .08), pants, root)
            box(f'{name}_shin{s}', (.18, .2, .55), (s * .12, -.4, hip - .2), pants, root)
            box(f'{name}_shoe{s}', (.2, .3, .1), (s * .12, -.46, .05), '#151515', root)
        else:
            leg = empty(f'{name}_hip{s}', (s * .12, 0, hip), root); P[f'hip{s}'] = leg
            box(f'{name}_leg{s}', (.19, .2, .82), (0, 0, -.43), pants, leg)
            box(f'{name}_shoe{s}', (.21, .3, .1), (0, -.05, -.86), '#151515', leg)
    body = empty(f'{name}_body', (0, 0, hip), root); P['body'] = body
    box(f'{name}_torso', (.52, .3, .66), (0, 0, .36), shirt, body)
    if apron: box(f'{name}_apron', (.46, .02, .6), (0, -.16, .3), apron, body)
    for s in (-1, 1):
        sh = empty(f'{name}_sh{s}', (s * .34, 0, .64), body); P[f'arm{s}'] = sh
        box(f'{name}_arm{s}', (.16, .18, .52), (0, 0, -.24), shirt, sh)
        box(f'{name}_hand{s}', (.15, .16, .14), (0, 0, -.56), skin, sh)
    head = empty(f'{name}_head', (0, 0, .7), body); P['head'] = head
    box(f'{name}_neck', (.18, .18, .1), (0, 0, .03), skin, head)
    box(f'{name}_face', (.38, .36, .38), (0, 0, .26), skin, head)
    for s in (-1, 1):
        box(f'{name}_eye{s}', (.06, .02, .07), (s * .09, -.185, .28), '#141414', head)
        box(f'{name}_ear{s}', (.05, .1, .12), (s * .2, 0, .26), skin, head)
    box(f'{name}_mouth', (.12, .02, .03), (0, -.185, .15), '#8a3b2e', head)
    if beard: box(f'{name}_beard', (.4, .1, .16), (0, -.15, .12), hair, head); box(f'{name}_mus', (.2, .03, .04), (0, -.19, .19), hair, head)
    # hair: sides (the fade) + a top block whose height is animated through its parent
    box(f'{name}_hairback', (.4, .1, .3), (0, .15, .3), hair, head)
    for s in (-1, 1): box(f'{name}_side{s}', (.03, .3, .16), (s * .2, .02, .38), hair, head)
    top = empty(f'{name}_top', (0, .02, .45), head); P['top'] = top
    box(f'{name}_hairtop', (.42, .4, 1), (0, 0, .5), hair, top)  # scaled in z by top.scale.z
    return P

def hairlen(P, t, h, interp='BEZIER'): key(P['top'], 'scale', t, (1, 1, h), interp)

def sun(loc_rot, energy=3, col=(1, .95, .85)):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.color = col; l.angle = .02
    o = bpy.data.objects.new('sun', l); sc.collection.objects.link(o); o.rotation_euler = loc_rot; return o
def point(loc, energy, col, size=.1):
    l = bpy.data.lights.new('pt', 'POINT'); l.energy = energy; l.color = col; l.shadow_soft_size = size
    o = bpy.data.objects.new('pt', l); sc.collection.objects.link(o); o.location = loc; return o

TEX = os.path.join(HERE, 'tex')
ls = sc.view_layers[0].freestyle_settings.linesets[0] if sc.view_layers[0].freestyle_settings.linesets else sc.view_layers[0].freestyle_settings.linesets.new('l')
ls.select_by_visibility = True; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True
ls.linestyle = ls.linestyle or bpy.data.linestyles.new('ls'); ls.linestyle.color = (.05, .04, .08); ls.linestyle.thickness = 1.0
sun((math.radians(55), 0, math.radians(30)), 2.4)

# ============ SET A: barbershop (x = 0) ============
A = Vector((0, 0, 0))
box('floorA', (8, 6, .1), A + Vector((0, 1, -.05)), imgmat(os.path.join(TEX, 'checker.png'), .05))
box('wallA', (8, .2, 5), A + Vector((0, 1.6, 2.5)), '#2f8f86')
box('wainA', (8, .22, 1), A + Vector((0, 1.58, .5)), '#1d5e58')
box('mirrorFrame', (1.6, .1, 1.5), A + Vector((0, 1.48, 2.1)), '#c9a24a')
box('mirror', (1.4, .1, 1.3), A + Vector((0, 1.45, 2.1)), '#9fd3e6', emit=.6)
for x in (-1.7, 1.7):
    box('lampA', (.3, .3, .3), A + Vector((x, 1.4, 3.0)), '#fff2c0', emit=6)
    point(A + Vector((x, 1.0, 3.0)), 120, (1, .85, .6))
# barber pole
pole = empty('pole', A + Vector((-1.25, 1.35, 1.6)))
for i in range(8): box(f'pole{i}', (.2, .2, .14), (0, 0, -.5 + i * .14), '#e8e8e8' if i % 2 else '#d6263b', pole, emit=.4)
box('poleCap', (.26, .26, .1), (0, 0, .55), '#c9a24a', pole); box('poleBase', (.26, .26, .1), (0, 0, -.62), '#c9a24a', pole)
box('shelf', (1, .3, .08), A + Vector((1.4, 1.4, 1.4)), '#7a4a2a')
for i, c in enumerate(('#3fbf6f', '#e0c341', '#4a7be0')): box(f'bottle{i}', (.12, .12, .26), A + Vector((1.1 + i * .3, 1.4, 1.58)), c, emit=.2)
# chair
box('chairSeat', (.8, .8, .2), A + Vector((0, 0, .45)), '#c22a2a'); box('chairBack', (.8, .2, .9), A + Vector((0, .38, .95)), '#c22a2a')
box('chairBase', (.25, .25, .35), A + Vector((0, 0, .17)), '#9aa0a6'); box('chairFoot', (.7, .6, .06), A + Vector((0, -.1, .03)), '#9aa0a6')
for s in (-1, 1): box(f'chairArm{s}', (.12, .7, .1), A + Vector((s * .46, 0, .78)), '#7a1b1b')
marco = person('marco', A + Vector((0, 0, 0)), shirt='#2f9e5b', seated=True)
box('cape', (.66, .4, .5), (0, -.02, .3), '#f0f0f0', marco['body'])
barber = person('barber', A + Vector((.75, .25, 0)), skin='#c98a64', shirt='#222222', hair='#111111', apron='#7a4a2a', beard=True)
barber['top'].scale = (1, 1, .07); barber['root'].rotation_euler = (0, 0, math.radians(35))
clip = box('clipper', (.08, .08, .22), (0, -.05, -.62), '#333333', barber['arm-1'])
# barber: right arm (s=-1, toward the client) works around the head; loops over both chair scenes
def barber_work(t0, t1):
    t = t0; i = 0
    while t < t1:
        key(barber['arm-1'], 'rotation_euler', t, (math.radians(-95 if i % 2 else -120), 0, math.radians(-25 if i % 2 else -10)))
        key(barber['head'], 'rotation_euler', t, (math.radians(-12), 0, math.radians(-8 if i % 2 else 4)))
        t += .5; i += 1
    key(barber['arm1'], 'rotation_euler', t0, (math.radians(-40), 0, math.radians(15)))
barber_work(0, 4.5); barber_work(26.3, 29.5)
# hair: long at the start, trimmed; back long after the weeks, trimmed again
hairlen(marco, 0, .3, 'CONSTANT'); hairlen(marco, .6, .3); hairlen(marco, 3.8, .06); hairlen(marco, 26.3, .06, 'CONSTANT'); hairlen(marco, 26.4, .32); hairlen(marco, 27.0, .32); hairlen(marco, 29.0, .06)
key(marco['head'], 'rotation_euler', 0, (0, 0, 0)); key(marco['head'], 'rotation_euler', 3.9, (0, 0, 0)); key(marco['head'], 'rotation_euler', 4.3, (0, 0, math.radians(-15)))
key(marco['head'], 'rotation_euler', 28.7, (0, 0, 0)); key(marco['head'], 'rotation_euler', 29.2, (math.radians(8), 0, math.radians(-12)))
# falling hair bits
for i in range(10):
    for (t0, x0) in ((.8, 0), (26.8, 0)):
        tt = t0 + i * .3; b = box(f'bit{i}_{t0}', (.05, .05, .05), A + Vector((x0 - .2 + (i * .13) % .4, -.15, 1.9)), '#2a1a12')
        key(b, 'location', tt - .01, b.location + Vector((0, 0, 8)), 'CONSTANT'); key(b, 'location', tt, b.location.copy(), 'LINEAR')
        key(b, 'location', tt + .9, b.location + Vector((((i % 3) - 1) * .2, -.3, -1.9)), 'LINEAR')

# ============ SET B: the door (x = 20) ============
B = Vector((20, 0, 0))
box('floorB', (8, 6, .1), B + Vector((0, 1, -.05)), imgmat(os.path.join(TEX, 'checker.png'), .05))
box('wallB', (8, .2, 5), B + Vector((0, 1.6, 2.5)), '#2f8f86'); box('wainB', (8, .22, 1), B + Vector((0, 1.58, .5)), '#1d5e58')
box('doorFrame', (1.3, .15, 2.5), B + Vector((1.3, 1.5, 1.25)), '#5a3a22'); box('doorGlass', (1.0, .16, 2.2), B + Vector((1.3, 1.49, 1.15)), '#ffd98a', emit=.9)
box('openSign', (.5, .05, .2), B + Vector((1.3, 1.4, 1.9)), '#e8364f', emit=4)
point(B + Vector((-1.5, -1.5, 3.2)), 90, (1, .85, .65))
m2 = person('marco2', B + Vector((-.4, 0, 0)), shirt='#2f9e5b')
hairlen(m2, 0, .06)
# waves at 5.2-6.6, then walks to the door
key(m2['root'], 'rotation_euler', 4.4, (0, 0, 0)); key(m2['root'], 'rotation_euler', 6.4, (0, 0, 0)); key(m2['root'], 'rotation_euler', 6.7, (0, 0, math.radians(-70)))
for i, t in enumerate((4.8, 5.1, 5.4, 5.7, 6.0, 6.3)):
    key(m2['arm1'], 'rotation_euler', t, (0, math.radians(-150 if i % 2 else -125) if i else 0, 0))
key(m2['arm1'], 'rotation_euler', 6.5, (0, 0, 0))
key(m2['root'], 'location', 6.5, B + Vector((-.4, 0, 0))); key(m2['root'], 'location', 7.0, B + Vector((.5, .4, 0)), 'LINEAR')
for i, t in enumerate((6.5, 6.67, 6.83, 7.0)):
    for s in (-1, 1): key(m2[f'hip{s}'], 'rotation_euler', t, (math.radians(25 * s * (1 if i % 2 else -1)), 0, 0))
key(m2['head'], 'rotation_euler', 4.4, (0, 0, 0)); key(m2['head'], 'rotation_euler', 5.0, (math.radians(-5), 0, math.radians(8)))

# ============ SET C: the weeks (x = 40): bust, hair grows ============
C = Vector((40, 0, 0))
box('wallC', (8, .2, 6), C + Vector((0, 1.2, 2.5)), '#3b3f6b'); box('floorC', (8, 6, .1), C + Vector((0, 1, -.05)), '#2a2c4a')
box('window', (1.2, .1, 1.4), C + Vector((.9, 1.08, 2.3)), '#162044', emit=1)
moon = box('moon', (.25, .05, .25), C + Vector((1.15, 1.0, 2.6)), '#fff4c4', emit=4)
point(C + Vector((-1, -1.5, 2.8)), 160, (.75, .8, 1))
m3 = person('marco3', C + Vector((-.15, 0, 0)), shirt='#2f9e5b')
hairlen(m3, 7, .06); hairlen(m3, 7.6, .06); hairlen(m3, 8.5, .14); hairlen(m3, 9.3, .22); hairlen(m3, 11.0, .34)
for s in (-1, 1):
    side = bpy.data.objects[f'marco3_side{s}']; key(side, 'scale', 7.6, (1, 1, 1)); key(side, 'scale', 11, (2.4, 1.05, 1.6))
key(m3['head'], 'rotation_euler', 7, (0, 0, math.radians(10))); key(m3['head'], 'rotation_euler', 9, (math.radians(-6), 0, math.radians(-10))); key(m3['head'], 'rotation_euler', 11.2, (0, 0, math.radians(5)))
key(moon, 'location', 7, moon.location.copy()); key(moon, 'location', 11.3, moon.location + Vector((-.5, 0, -.5)), 'LINEAR')

# ============ SET D: the street (x = 60) ============
D = Vector((60, 0, 0))
world_night = True
box('street', (12, 8, .1), D + Vector((0, 0, -.05)), '#30323f'); box('curb', (12, .3, .15), D + Vector((0, .9, .07)), '#5a5c6a'); box('walk', (12, 2, .12), D + Vector((0, 2, .06)), '#4a4c5a')
for i in range(6): box(f'lane{i}', (.5, .1, .01), D + Vector((-3 + i * 1.2, -.6, .01)), '#d8d27a')
# old shop (left, ours, dark) and the new one (right, neon)
box('shopL', (2.4, .3, 3.2), D + Vector((-1.5, 3.1, 1.6)), '#2b5b57'); box('shopLwin', (1.6, .32, 1.2), D + Vector((-1.5, 3.05, 1.1)), '#1a2533', emit=.2)
box('signL', (2.0, .1, .5), D + Vector((-1.5, 2.9, 2.6)), imgmat(os.path.join(TEX, 'sign-old.png'), .6))
box('shopR', (2.4, .3, 3.2), D + Vector((1.5, 3.1, 1.6)), '#3a2a4a'); box('shopRwin', (1.6, .32, 1.2), D + Vector((1.5, 3.05, 1.1)), '#ffcf8a', emit=1)
neon = box('signR', (2.0, .1, .5), D + Vector((1.5, 2.9, 2.6)), imgmat(os.path.join(TEX, 'sign-new.png'), 1.5))
nb = neon.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
for i, t in enumerate((11.4, 11.6, 11.7, 11.9, 12.0, 14)): nb.default_value = (1.6, .2, 1.6, .3, 2, 2)[i]; nb.keyframe_insert('default_value', frame=f(t))
point(D + Vector((1.5, 2.2, 2.4)), 150, (1, .3, .7)); point(D + Vector((1.5, 2.3, 1.0)), 80, (1, .7, .4))
for x in (-4.5, 4.5): box(f'lamppost{x}', (.1, .1, 3), D + Vector((x, 1.2, 1.5)), '#222'); box(f'lamp{x}', (.3, .3, .15), D + Vector((x, 1.2, 3)), '#fff1b0', emit=5); point(D + Vector((x, 1.0, 2.8)), 100, (1, .85, .5))
box('skyD', (16, .2, 8), D + Vector((0, 4, 3)), '#141a3a', emit=1)
for i in range(20): random_x = (i * 7.3) % 14 - 7; box(f'star{i}', (.06, .05, .06), D + Vector((random_x, 3.85, 3.6 + (i * 3.1) % 3)), '#fff6d0', emit=6)
m4 = person('marco4', D + Vector((-3, 1.7, 0)), shirt='#2f9e5b'); hairlen(m4, 0, .34)
m4['root'].rotation_euler = (0, 0, math.radians(90))
key(m4['root'], 'location', 11.4, D + Vector((-3.2, 1.7, 0))); key(m4['root'], 'location', 13.2, D + Vector((1.5, 1.7, 0)), 'LINEAR')
key(m4['root'], 'rotation_euler', 13.2, (0, 0, math.radians(90))); key(m4['root'], 'rotation_euler', 13.5, (0, 0, math.radians(180)))
key(m4['root'], 'location', 14.0, D + Vector((1.5, 2.9, 0)), 'LINEAR')
t = 11.4; i = 0
while t < 14.0:
    for s in (-1, 1): key(m4[f'hip{s}'], 'rotation_euler', t, (math.radians(28 * s * (1 if i % 2 else -1)), 0, 0)); key(m4[f'arm{s}'], 'rotation_euler', t, (math.radians(-22 * s * (1 if i % 2 else -1)), 0, 0))
    t += 1 / 6; i += 1

# ============ SET E: the paper card under receipts (x = 80), seen from above ============
E = Vector((80, 0, 0))
box('wallet', (3.2, 2.2, .1), E + Vector((0, 0, -.05)), '#5a3420'); box('walletIn', (2.9, 1.9, .02), E + Vector((0, 0, .01)), '#3e2416')
card = box('paperCard', (1.7, 1.0, .02), E + Vector((0, 0, .03)), imgmat(os.path.join(TEX, 'paper-card.png'), .3))
point(E + Vector((-1, -1, 3)), 220, (1, .92, .8))
import random; random.seed(3)
for i in range(9):
    r = box(f'receipt{i}', (.6 + random.random() * .3, 1.4 + random.random() * .5, .01), E + Vector((random.uniform(-1, 1), random.uniform(-.4, .4), .06 + i * .012)), imgmat(os.path.join(TEX, 'receipt.png'), .25), rot=(0, 0, random.uniform(-.9, .9)))
    tt = 15.8 + i * .17
    key(r, 'location', tt - .02, r.location + Vector((0, 0, 6)), 'CONSTANT'); key(r, 'location', tt, r.location + Vector((0, 0, 3)), 'LINEAR'); key(r, 'location', tt + .25, r.location.copy(), 'LINEAR')
key(card, 'rotation_euler', 14, (0, 0, math.radians(-4))); key(card, 'rotation_euler', 17.6, (0, 0, math.radians(3)))

# ============ SET F: the phone (x = 100) ============
F = Vector((100, 0, 0))
box('bgF', (12, .2, 12), F + Vector((0, 3, 2)), '#0d1a5c', emit=.6)
phone = empty('phone', F + Vector((0, 0, 2)))
box('phoneBody', (1.3, .14, 2.6), (0, 0, 0), '#151a24', phone)
box('phoneScreen', (1.16, .02, 2.42), (0, -.075, 0), '#000000', phone)  # the UI is drawn on top in compose.py
box('phoneBtn', (.03, .06, .3), (.665, 0, .5), '#0c0f15', phone)
for i in range(14):
    random.seed(i); s = box(f'spark{i}', (.06, .06, .06), F + Vector((random.uniform(-2.2, 2.2), 1.5, random.uniform(-.4, 4.4))), '#8fb0ff', emit=5)
    for k, tt in enumerate((17.6, 22.6, 26.4)): key(s, 'location', tt, s.location + Vector((0, 0, .5 * k)), 'LINEAR')
point(F + Vector((-1.5, -2, 3.5)), 260, (.8, .85, 1))

# ============ cameras ============
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 40; cam.data.sensor_width = 36
def look(t, loc, target, interp='BEZIER'):
    d = Vector(target) - Vector(loc); cam.location = loc; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.keyframe_insert('location', frame=f(t)); cam.keyframe_insert('rotation_euler', frame=f(t))
    for fc in cam.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if kp.co[0] == f(t): kp.interpolation = interp
SHOTS = [  # (start, end, cam start, target start, cam end, target end)
 (0, 4.4, (1.6, -4.6, 2.2), (0, 0, 1.4), (.9, -3.4, 2.0), (0, 0, 1.5)),
 (4.4, 7.0, (-.6, -4.8, 1.8), (20.2, .5, 1.3), (20.4, -4.6, 1.8), (20.5, .6, 1.3)),
 (7.0, 11.4, (39.3, -4.2, 2.1), (39.95, 0, 1.8), (39.45, -3.8, 2.1), (39.9, 0, 1.85)),
 (11.4, 14.0, (60, -8.2, 2.3), (60, 2, 1.7), (60.3, -7.6, 2.2), (60.3, 2, 1.7)),
 (14.0, 17.6, (80, -.05, 4.6), (80, 0, 0), (80, -.04, 4.0), (80, 0, 0)),
 (17.6, 26.4, (100, -3.6, 2.0), (100, 0, 2.0), (100, -3.55, 2.0), (100, 0, 2.0)),
 (26.4, 29.4, (-1.8, -3.6, 2.0), (0, 0, 1.4), (-1.3, -3.0, 2.0), (0, 0, 1.5)),
]
SHOTS[1] = (4.4, 7.0, (19.4, -4.8, 1.8), (20.2, .5, 1.3), (20.4, -4.6, 1.8), (20.5, .6, 1.3))
for (t0, t1, c0, g0, c1, g1) in SHOTS:
    look(t0, c0, g0, 'LINEAR'); look(t1 - 1 / FPS, c1, g1, 'CONSTANT')
look(29.4, (100, -9, 2), (100, 0, 2), 'CONSTANT')  # end screen is drawn in compose.py

# where the phone screen lands on the frame (for compose.py)
sc.frame_set(f(20)); bpy.context.view_layer.update()
scr = bpy.data.objects['phoneScreen']; pts = [world_to_camera_view(sc, cam, scr.matrix_world @ Vector((x * .5, -.5, z * .5))) for x in (-1, 1) for z in (-1, 1)]
json.dump({'x0': min(p.x for p in pts) * 270, 'x1': max(p.x for p in pts) * 270, 'y0': (1 - max(p.y for p in pts)) * 480, 'y1': (1 - min(p.y for p in pts)) * 480}, open(os.path.join(HERE, 'screen.json'), 'w'))

for n in range(F0, F1 + 1):
    p = os.path.join(OUT, f'{n:04d}.png')
    if os.path.exists(p) or n >= f(29.4): continue
    sc.frame_set(n); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
print('done', F0, F1)
