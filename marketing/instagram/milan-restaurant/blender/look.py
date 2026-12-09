# Upgraded look for the Milan reel: Eevee with glow (bloom), soft shadows, ambient occlusion, depth of field,
# motion blur, real lights and procedural textures. Reuses the set, people and motion from scene.py.
#   xvfb-run -a blender -b --factory-startup -P blender/look.py -- first last [scale%]
import bpy, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scene as S
from mathutils import Vector
D = math.radians; sc = S.sc
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
F0, F1 = (int(argv[0]), int(argv[1])) if len(argv) >= 2 else (0, 0)
PCT = int(argv[2]) if len(argv) >= 3 else 50
OUT = os.environ.get('HQ_OUT') or os.path.join(HERE, '..', 'frames-hq'); os.makedirs(OUT, exist_ok=True)
ONLY = [int(v) for v in os.environ.get('HQ_FRAMES', '').split(',') if v]

# ---------- render settings ----------
sc.render.engine = 'BLENDER_EEVEE'; e = sc.eevee
sc.render.resolution_percentage = PCT
e.taa_render_samples = int(os.environ.get('HQ_SAMPLES', 16)); e.use_bloom = True; e.bloom_threshold = .9; e.bloom_intensity = .12; e.bloom_radius = 5
e.use_gtao = True; e.gtao_distance = .6; e.use_soft_shadows = True; e.shadow_cube_size = '1024'; e.shadow_cascade_size = '2048'
e.use_ssr = True; e.use_motion_blur = False   # blur between script-set poses smeared ghost objects into frames
sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'
sc.render.film_transparent = False
S.cam.data.dof.use_dof = True; S.cam.data.dof.aperture_fstop = 5.6

# ---------- materials: node based, a few textured ----------
def principled(m):
    m.use_nodes = True; nt = m.node_tree; b = nt.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = m.diffuse_color; b.inputs['Roughness'].default_value = .55
    return nt, b
EMIT = {S.WIN: 3.0, '#ffe2a0': 8, '#fff1c4': 12, '#ffd23f': 14, S.BLUE: 6, '#7f86ff': 5, '#5a7cff': 4, '#1fae5b': 2.5}
for name, m in list(S.MATS_ALL().items()):
    nt, b = principled(m)
    if name in EMIT:
        b.inputs['Emission Color'].default_value = m.diffuse_color; b.inputs['Emission Strength'].default_value = EMIT[name]
    if name in ('#2f5d3a', '#7a1f2b', '#c9a227'): b.inputs['Roughness'].default_value = .12; b.inputs['Transmission Weight'].default_value = .3
    if name == S.GOLD: b.inputs['Metallic'].default_value = .9; b.inputs['Roughness'].default_value = .3

def tex(name, build):
    m = S.mat(name); nt, b = principled(m); build(nt, b)
def brick(nt, b, c1, c2, mortar, scale):
    t = nt.nodes.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value = S.hexc(c1); t.inputs['Color2'].default_value = S.hexc(c2)
    t.inputs['Mortar'].default_value = S.hexc(mortar); t.inputs['Scale'].default_value = scale; t.inputs['Mortar Size'].default_value = .03
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], t.inputs['Vector'])
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .4; nt.links.new(t.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
def noise_col(nt, b, c1, c2, scale, bump=.15):
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = S.hexc(c1); r.color_ramp.elements[1].color = S.hexc(c2)
    nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = bump; nt.links.new(n.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
def wood(nt, b):
    w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = .6
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], w.inputs['Vector']); w.inputs['Distortion'].default_value = 6; w.inputs['Detail'].default_value = 4
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = S.hexc('#7a4e2e'); r.color_ramp.elements[1].color = S.hexc('#a8754a')
    nt.links.new(w.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .35
def checker(nt, b):
    c = nt.nodes.new('ShaderNodeTexChecker'); tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], c.inputs['Vector']); c.inputs['Color1'].default_value = S.hexc('#c0392b'); c.inputs['Color2'].default_value = S.hexc('#f3ede2'); c.inputs['Scale'].default_value = 6
    nt.links.new(c.outputs['Color'], b.inputs['Base Color'])
tex('#6d6863', lambda nt, b: brick(nt, b, '#77716b', '#5f5a55', '#3d3a37', 5))        # cobbled street
tex('#c9c1b3', lambda nt, b: brick(nt, b, '#cfc7b9', '#bdb4a5', '#9a9282', 1.5))        # pavement slabs
tex(S.CREAM, lambda nt, b: noise_col(nt, b, '#e9dcc0', '#f4ead6', 6, .25))            # plaster
tex('#c46a4a', lambda nt, b: brick(nt, b, '#b8603f', '#c9734f', '#8a4a33', 4))         # brick neighbour
tex('#d9a35b', lambda nt, b: noise_col(nt, b, '#d39a52', '#e0ae68', 5, .2))
tex('#9a6a43', wood)
tex('#c0392b', checker)

# ---------- world and lights ----------
W = S.W; W.use_nodes = True; bg = W.node_tree.nodes['Background']
SUN = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(SUN)
SUN.rotation_euler = (D(50), D(10), D(-35)); SUN.data.angle = D(4)
def light(n, kind, at, energy, col, size=.5):
    L = bpy.data.lights.new(n, kind); L.energy = energy; L.color = col
    if kind == 'AREA': L.size = size
    else: L.shadow_soft_size = size
    o = bpy.data.objects.new(n, L); sc.collection.objects.link(o); o.location = at; return o
WARM = (1, .72, .42)
for x in (-1, 0, 1): light(f'shop{x}', 'POINT', (x * 1.1, .6, 1.6), 350, WARM, .6)     # glow behind the windows
light('street', 'POINT', (2.7, -1.75, 3.0), 120, (1, .8, .55), .3)
for xx in (-3, 0, 3):
    light(f'pend{xx}', 'POINT', (S.X + xx, .6, 2.45), 260, WARM, .25); light(f'bpend{xx}', 'POINT', (S.L + xx, .6, 2.45), 260, WARM, .25)
light('fillR', 'AREA', (S.X, -3, 3.6), 500, (1, .85, .7), 6).rotation_euler = (D(30), 0, 0)
light('fillB', 'AREA', (S.L, -3, 3.6), 500, (1, .85, .7), 6).rotation_euler = (D(30), 0, 0)
CANDLE = light('candle', 'POINT', (0, 0, 0), 25, (1, .7, .3), .05)

def mood(sky, night=False, dusk=False):
    c = S.hexc(sky)
    bg.inputs['Color'].default_value = c; bg.inputs['Strength'].default_value = .35 if night else .55
    SUN.data.energy = .15 if night else (2.2 if dusk else 3.5)
    SUN.data.color = (.6, .7, 1) if night else ((1, .7, .45) if dusk else (1, .95, .88))
    S.mat(S.WIN).node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6 if night else 3
S.mood = lambda sky, night=False: mood(sky, night, dusk=(sky == '#f2a978'))

_pose = S.pose
def pose(t):
    _pose(t)
    CANDLE.location = S.CAKE.matrix_world.translation + Vector((0, 0, .32)); CANDLE.hide_render = t < 53
    # interior shots: keep the warm world dim
    if 2.4 <= t < 4.9 or 24 <= t < 62.6 and not (t < 37.5 and t >= 28):
        bg.inputs['Color'].default_value = (.08, .05, .03, 1); bg.inputs['Strength'].default_value = .4; SUN.data.energy = 0
    # focus on what the camera looks at
    S.cam.data.dof.focus_distance = max(1.0, FOCUS(t) or (S.cam.location - S.TGT[0]).length)
    # quiet nights: only the lamp over the one busy table stays on
    for xx in (-3, 3): bpy.data.objects[f'pend{xx}'].data.energy = 60 if 24 <= t < 28 else 260
    # a little handheld drift
    S.cam.location.x += .02 * math.sin(t * 1.3); S.cam.location.z += .015 * math.sin(t * 1.7 + 1)
def FOCUS(t):
    if t < 2.4: return 8.5
    if 62.6 <= t: return 7.0
    return None   # the point the camera looks at

if __name__ == '__main__':
    for n in (ONLY or range(F0, F1 + 1)):
        t = n / S.FPS
        if not any(a <= t < b for a, b in S.SHOTS): continue
        p = os.path.join(OUT, f'{n:04d}.png')
        if os.path.exists(p): continue
        sc.frame_set(n); pose(t); bpy.context.view_layer.update(); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
    print('done', F0, F1)
