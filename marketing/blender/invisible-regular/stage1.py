# Timbro, "The Invisible Regular": Stage 1 style test.
# Top-down isometric dollhouse cafe in monochrome blue clay.
# Run: blender -b -P stage1.py -- out.png
import bpy, bmesh, math, sys
from mathutils import Vector

OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else '//stage1.png'

# ---------- reset ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)

# ---------- palette (style lock) ----------
NAVY_A, NAVY_B = '#07122E', '#0B1B45'
FURN = '#2E5BFF'
DEEP = '#13277A'
PALE = '#DCE8FF'
HEAD = '#0E1838'
COAT = '#1631B8'
CREAM = '#F3E6C8'
NEON = '#7FA8FF'
AMBER = '#FFB45E'

# ---------- materials ----------
def clay(name, hexc, rough=0.55, spec=0.35, metal=0.0, emit=None, emit_s=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(hexc)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = spec
    b.inputs['Coat Weight'].default_value = 0.15
    b.inputs['Coat Roughness'].default_value = 0.25
    if emit:
        b.inputs['Emission Color'].default_value = lin(emit)
        b.inputs['Emission Strength'].default_value = emit_s
    return m

M = {
    'furn': clay('furn', FURN, 0.45),
    'deep': clay('deep', DEEP, 0.5),
    'pale': clay('pale', PALE, 0.5),
    'head': clay('head', HEAD, 0.4),
    'coat': clay('coat', COAT, 0.42),
    'cream': clay('cream', CREAM, 0.55),
    'chrome': clay('chrome', '#9FB4FF', 0.18, 0.5, metal=1.0),
    'cup': clay('cup', '#FFFFFF', 0.3),
    'neon': clay('neon', NEON, 0.3, emit=NEON, emit_s=6.0),
    'amber': clay('amber', AMBER, 0.4, emit=AMBER, emit_s=4.0),
    'wall': clay('wall', '#0F2463', 0.6),
}

def floor_mat():
    """Plain dark navy ground that fades into the world: no checker."""
    m = bpy.data.materials.new('floor')
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord')
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'
    rmp = nt.nodes.new('ShaderNodeMapRange')
    rmp.inputs['From Min'].default_value = 3.0
    rmp.inputs['From Max'].default_value = 11.0
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    mix.inputs['A'].default_value = lin(NAVY_B)
    mix.inputs['B'].default_value = lin('#040A1C')
    nt.links.new(tc.outputs['Object'], ln.inputs[0])
    nt.links.new(ln.outputs['Value'], rmp.inputs['Value'])
    nt.links.new(rmp.outputs['Result'], mix.inputs['Factor'])
    nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.45
    b.inputs['Specular IOR Level'].default_value = 0.2
    return m

def slab_mat():
    """Cafe floor: smooth satin navy, slightly lighter than the ground."""
    return clay('slab', '#0E2158', 0.3, 0.3)

def glow_mat(hexc, strength):
    m = bpy.data.materials.new('glow')
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = lin(hexc)
    em.inputs['Strength'].default_value = strength
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2
    mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(tc.outputs['Object'], gr.inputs['Vector'])
    nt.links.new(gr.outputs['Fac'], pw.inputs[0])
    nt.links.new(pw.outputs[0], mx.inputs['Fac'])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    m.blend_method = 'BLEND'
    m.shadow_method = 'NONE'
    return m

GLOW = glow_mat('#3D6BFF', 0.9)
GLOW_AMBER = glow_mat(AMBER, 0.5)

# ---------- mesh helpers ----------
def finish(o, mat, bevel=0.0, seg=4, smooth=True):
    o.data.materials.append(mat)
    if bevel:
        md = o.modifiers.new('bevel', 'BEVEL')
        md.width = bevel; md.segments = seg; md.limit_method = 'ANGLE'
        md.harden_normals = False
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
        o.data.use_auto_smooth = True
        o.data.auto_smooth_angle = math.radians(40)
    return o

def box(name, size, loc, mat, bevel=0.04, rot=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=(0, 0, rot))
    o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    return finish(o, mat, bevel)

def cyl(name, r, h, loc, mat, bevel=0.03, verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=verts)
    o = bpy.context.object; o.name = name
    return finish(o, mat, bevel)

def sphere(name, r, loc, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24)
    o = bpy.context.object; o.name = name
    return finish(o, mat)

def capsule(name, r, length, base, mat):
    """Capsule standing on z=base: total height = length + 2r."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=48, ring_count=24)
    o = bpy.context.object; o.name = name
    bm = bmesh.new(); bm.from_mesh(o.data)
    for v in bm.verts:
        if v.co.z > 1e-5:
            v.co.z += length
    bm.to_mesh(o.data); bm.free()
    o.location = (base[0], base[1], base[2] + r)
    return finish(o, mat)

def torus(name, R, r, loc, mat):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc,
                                     major_segments=48, minor_segments=16)
    o = bpy.context.object; o.name = name
    return finish(o, mat)

def glow(x, y, r, mat=GLOW):
    bpy.ops.mesh.primitive_plane_add(size=2, location=(x, y, 0.006))
    o = bpy.context.object; o.scale = (r, r, 1)
    o.data.materials.append(mat)
    return o

# ---------- set ----------
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -0.3))
finish(bpy.context.object, floor_mat(), smooth=False)

ROOM = 3.1  # half size of the cafe

# the cafe stands on a raised rounded slab with a thin neon edge
box('slab', (ROOM * 2 + 0.6, ROOM * 2 + 0.6, 0.3), (0, 0, -0.15), slab_mat(), 0.07)
box('slab_edge', (ROOM * 2 + 0.7, ROOM * 2 + 0.7, 0.04), (0, 0, -0.27), M['neon'], 0.015)
# dollhouse cut-away: two low back walls, open at the front
box('wall_back', (ROOM * 2 + 0.3, 0.3, 0.9), (0, ROOM + 0.15, 0.45), M['wall'], 0.1)
box('wall_left', (0.3, ROOM * 2, 0.9), (-ROOM - 0.15, 0, 0.45), M['wall'], 0.1)
# warm cafe windows in the left wall
for wy in (-1.6, 0.0, 1.6):
    box('window', (0.06, 1.1, 0.42), (-ROOM + 0.02, wy, 0.5), M['amber'], 0.02)
    glow(-ROOM + 0.45, wy, 0.8, GLOW_AMBER)

# counter along the back wall
CX, CY = 0.7, ROOM - 0.75
box('counter', (3.2, 0.8, 1.0), (CX, CY, 0.5), M['deep'], 0.09)
box('counter_top', (3.35, 0.95, 0.08), (CX, CY, 1.04), M['furn'], 0.035)
box('counter_neon', (3.3, 0.04, 0.05), (CX, CY - 0.47, 0.96), M['neon'], 0.015)
box('machine', (0.9, 0.5, 0.55), (CX + 0.8, CY + 0.08, 1.36), M['pale'], 0.08)
box('machine_top', (0.95, 0.55, 0.06), (CX + 0.8, CY + 0.08, 1.66), M['furn'], 0.025)
for i in range(3):
    cyl('cup_shelf', 0.07, 0.09, (CX - 1.1 + i * 0.22, CY + 0.15, 1.13), M['cup'], 0.015)
box('register', (0.45, 0.35, 0.28), (CX - 0.5, CY - 0.05, 1.22), M['furn'], 0.06)
glow(CX, CY - 0.9, 1.6)

# tables: 3 x 2 grid in the front of the room
TABLES = [(-1.85, -0.35), (0.2, -0.35), (2.2, -0.35), (-1.85, -2.35), (0.2, -2.35), (2.2, -2.35)]

def chair(x, y, face):
    """Chair at x,y; face = angle (rad) the sitter looks toward."""
    d = Vector((math.cos(face), math.sin(face), 0))
    back = Vector((x, y, 0)) - d * 0.2
    cyl('chair_base', 0.2, 0.04, (x, y, 0.02), M['chrome'], 0.015)
    cyl('chair_stem', 0.035, 0.42, (x, y, 0.23), M['chrome'], 0.0, 24)
    box('chair_seat', (0.46, 0.46, 0.09), (x, y, 0.46), M['furn'], 0.04, face)
    box('chair_back', (0.1, 0.46, 0.42), (back.x, back.y, 0.68), M['furn'], 0.045, face)

SEATS = []
for (tx, ty) in TABLES:
    cyl('table_base', 0.3, 0.05, (tx, ty, 0.025), M['chrome'], 0.02)
    cyl('table_stem', 0.05, 0.7, (tx, ty, 0.38), M['chrome'], 0.0, 24)
    cyl('table_top', 0.52, 0.07, (tx, ty, 0.76), M['furn'], 0.03, 64)
    glow(tx, ty, 1.0)
    for side in (0, 1):
        ang = math.pi / 2 if side == 0 else -math.pi / 2
        cx = tx - math.cos(ang) * 0.82
        cy = ty - math.sin(ang) * 0.82
        chair(cx, cy, ang)
        SEATS.append((cx, cy, ang))

# four seated customers (pale, dark head, no face)
def seated(x, y, face):
    d = Vector((math.cos(face), math.sin(face), 0))
    p = Vector((x, y, 0)) - d * 0.03
    capsule('cust_body', 0.22, 0.2, (p.x, p.y, 0.5), M['pale'])
    sphere('cust_head', 0.17, (p.x + d.x * 0.02, p.y + d.y * 0.02, 1.24), M['head'])

for i in (0, 3, 5, 10):
    seated(*SEATS[i])
# cups on occupied tables
for (tx, ty) in (TABLES[0], TABLES[1], TABLES[2], TABLES[5]):
    cyl('cup', 0.06, 0.08, (tx + 0.12, ty + 0.1, 0.84), M['cup'], 0.015)

# Giulia: standing, deep blue coat, cream scarf ring, cup and closed umbrella
GX, GY = -1.15, 1.45
capsule('giulia_coat', 0.26, 0.76, (GX, GY, 0.0), M['coat'])
torus('giulia_scarf', 0.22, 0.075, (GX, GY, 1.16), M['cream'])
sphere('giulia_head', 0.18, (GX, GY, 1.42), M['head'])
capsule('giulia_arm', 0.075, 0.12, (GX + 0.27, GY - 0.12, 0.66), M['coat'])
cyl('giulia_cup', 0.065, 0.12, (GX + 0.3, GY - 0.2, 0.97), M['cup'], 0.02)
cyl('giulia_cup_lid', 0.07, 0.025, (GX + 0.3, GY - 0.2, 1.04), M['cream'], 0.01)
bpy.ops.mesh.primitive_cone_add(radius1=0.02, radius2=0.075, depth=0.7, vertices=24, location=(GX - 0.32, GY + 0.02, 0.45))
finish(bpy.context.object, M['deep'])
cyl('umbrella_tip', 0.012, 0.12, (GX - 0.32, GY + 0.02, 0.05), M['chrome'], 0.0, 12)
bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.022, location=(GX - 0.32 + 0.07, GY + 0.02, 0.86), rotation=(math.pi / 2, 0, 0))
finish(bpy.context.object, M['cream'])
glow(GX, GY, 1.0)

# ---------- world, light ----------
world = bpy.data.worlds.new('world'); scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = lin('#050B1F')
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.0

bpy.ops.object.light_add(type='AREA', location=(1.5, -2.0, 9.0))
key = bpy.context.object.data
key.shape = 'DISK'; key.size = 9.0; key.energy = 1900
key.color = lin('#C9D8FF')[:3]
bpy.ops.object.light_add(type='SUN', location=(0, 0, 10), rotation=(math.radians(38), 0, math.radians(-35)))
sun = bpy.context.object.data
sun.energy = 1.4; sun.angle = math.radians(18); sun.color = lin('#AFC6FF')[:3]
# cool rim from behind
bpy.ops.object.light_add(type='AREA', location=(-3, 6, 3), rotation=(math.radians(-60), 0, math.radians(200)))
rim = bpy.context.object.data
rim.size = 6; rim.energy = 500; rim.color = lin('#5C86FF')[:3]

# ---------- camera: orthographic, 55 degrees down, 45 degree iso turn ----------
PITCH_DOWN = 55
cam_data = bpy.data.cameras.new('cam'); cam_data.type = 'ORTHO'; cam_data.ortho_scale = 15.2
cam = bpy.data.objects.new('cam', cam_data); scene.collection.objects.link(cam)
cam.rotation_euler = (math.radians(90 - PITCH_DOWN), 0, math.radians(45))
aim = Vector((0.1, -0.1, 0.5))
fwd = cam.rotation_euler.to_matrix() @ Vector((0, 0, -1))
cam.location = aim - fwd * 30
# shift the frame up so the cafe sits below the headline band
cam_data.shift_y = 0.03
scene.camera = cam

# ---------- render ----------
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
scene.render.resolution_percentage = 100
scene.render.fps = 30
ee = scene.eevee
ee.taa_render_samples = 64
ee.use_bloom = True; ee.bloom_intensity = 0.06; ee.bloom_threshold = 0.9; ee.bloom_radius = 6.0
ee.use_gtao = True; ee.gtao_distance = 0.6; ee.gtao_factor = 1.2
ee.use_ssr = True; ee.use_ssr_refraction = False; ee.ssr_quality = 0.5
ee.use_soft_shadows = True
ee.shadow_cube_size = '1024'; ee.shadow_cascade_size = '2048'
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Punchy'
scene.view_settings.exposure = 0.0
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = OUT

bpy.ops.wm.save_as_mainfile(filepath=OUT.rsplit('.', 1)[0] + '.blend')
bpy.ops.render.render(write_still=True)
