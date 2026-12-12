# Shared look and building blocks for The Invisible Regular (Blender 4.0, Eevee).
import bpy, bmesh, math
from mathutils import Vector, Euler

def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)

# ---------- palette (style lock) ----------
FURN, DEEP, PALE, HEAD = '#2E5BFF', '#13277A', '#DCE8FF', '#0E1838'
COAT, CREAM, NEON, AMBER, GOLD, POP = '#1631B8', '#F3E6C8', '#7FA8FF', '#FFB45E', '#FFC24D', '#2B32FF'

# ---------- materials ----------
def clay(name, hexc, rough=0.5, spec=0.35, metal=0.0, emit=None, emit_s=0.0, alpha=False):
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
    if alpha:
        m.blend_method = 'BLEND'; m.shadow_method = 'HASHED'
    return m

def glow_mat(hexc, strength):
    m = bpy.data.materials.new('glow')
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = lin(hexc); em.inputs['Strength'].default_value = strength
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2
    mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(tc.outputs['Object'], gr.inputs['Vector'])
    nt.links.new(gr.outputs['Fac'], pw.inputs[0])
    nt.links.new(pw.outputs[0], mx.inputs['Fac'])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    m.blend_method = 'BLEND'; m.shadow_method = 'NONE'
    return m

def image_mat(name, path, strength=1.0, alpha=False):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = bpy.data.images.load(path)
    tex.interpolation = 'Cubic'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = strength
    nt.links.new(tex.outputs['Color'], em.inputs['Color'])
    if alpha:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(tex.outputs['Alpha'], mx.inputs['Fac'])
        nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs['Surface'])
        m.blend_method = 'BLEND'; m.shadow_method = 'NONE'
    else:
        nt.links.new(em.outputs[0], out.inputs['Surface'])
    return m

class Mats:
    def __init__(self):
        self.furn = clay('furn', FURN, 0.45)
        self.deep = clay('deep', DEEP, 0.5)
        self.pale = clay('pale', PALE, 0.5)
        self.head = clay('head', HEAD, 0.4)
        self.coat = clay('coat', COAT, 0.42)
        self.cream = clay('cream', CREAM, 0.55)
        self.chrome = clay('chrome', '#9FB4FF', 0.18, 0.5, metal=1.0)
        self.cup = clay('cup', '#FFFFFF', 0.3)
        self.neon = clay('neon', NEON, 0.3, emit=NEON, emit_s=6.0)
        self.amber = clay('amber', AMBER, 0.4, emit=AMBER, emit_s=4.0)
        self.wall = clay('wall', '#0F2463', 0.6)
        self.slab = clay('slab', '#0E2158', 0.3, 0.3)
        self.gold = clay('gold', '#D98A00', 0.3, 0.5, metal=0.9, emit='#A86A00', emit_s=0.1)
        self.pop = clay('pop', POP, 0.35, emit=POP, emit_s=1.2)
        self.lit = clay('lit', '#1E3FE0', 0.35, emit='#2440FF', emit_s=0.7)
        self.tile = clay('tile', '#10235E', 0.5)
        self.dark = clay('dark', '#0A1636', 0.45)
        self.white = clay('white', '#FFFFFF', 0.4, emit='#FFFFFF', emit_s=1.6)
        self.label = bpy.data.materials.new('label'); self.label.use_nodes = True
        nt = self.label.node_tree; nt.nodes.clear()
        em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = lin('#FFFFFF'); em.inputs['Strength'].default_value = 1.4
        nt.links.new(em.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs['Surface'])
        self.red = clay('red', '#FF3B4E', 0.4, emit='#FF3B4E', emit_s=2.0)
        self.rain = clay('rain', '#9FC0FF', 0.2, emit='#9FC0FF', emit_s=1.5)
        self.glow = glow_mat('#3D6BFF', 0.9)
        self.glow_amber = glow_mat(AMBER, 0.5)
        self.glow_gold = glow_mat(GOLD, 1.4)

# ---------- mesh helpers ----------
def finish(o, mat, bevel=0.0, seg=4, smooth=True):
    if mat is not None:
        o.data.materials.append(mat)
    if bevel:
        md = o.modifiers.new('bevel', 'BEVEL')
        md.width = bevel; md.segments = seg; md.limit_method = 'ANGLE'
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

def cyl(name, r, h, loc, mat, bevel=0.03, verts=48, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=verts, rotation=rot)
    o = bpy.context.object; o.name = name
    return finish(o, mat, bevel)

def sphere(name, r, loc, mat, seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.name = name
    return finish(o, mat)

def torus(name, R, r, loc, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot,
                                     major_segments=48, minor_segments=12)
    o = bpy.context.object; o.name = name
    return finish(o, mat)

_caps = {}
def capsule(name, r, length, base, mat, seg=40):
    """Capsule standing on z=base: total height = length + 2r. Meshes are shared between copies."""
    key = (round(r, 3), round(length, 3), seg, mat.name)
    if key in _caps:
        o = bpy.data.objects.new(name, _caps[key]); bpy.context.collection.objects.link(o)
    else:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg // 2)
        o = bpy.context.object; o.name = name
        bm = bmesh.new(); bm.from_mesh(o.data)
        for v in bm.verts:
            if v.co.z > 1e-5:
                v.co.z += length
        bm.to_mesh(o.data); bm.free()
        finish(o, mat)
        _caps[key] = o.data
    o.location = (base[0], base[1], base[2] + r)
    return o

_spheres = {}
def ball(name, r, loc, mat, seg=40):
    key = (round(r, 3), seg, mat.name)
    if key in _spheres:
        o = bpy.data.objects.new(name, _spheres[key]); bpy.context.collection.objects.link(o)
        o.location = loc
        return o
    o = sphere(name, r, loc, mat, seg); _spheres[key] = o.data
    return o

def glow(m, x, y, r, mat=None, z=0.006):
    bpy.ops.mesh.primitive_plane_add(size=2, location=(x, y, z))
    o = bpy.context.object; o.scale = (r, r, 1); o.name = 'glow'
    o.data.materials.append(mat or m.glow)
    return o

def group(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e)
    e.location = loc
    return e

def adopt(parent, *objs):
    bpy.context.view_layer.update()
    for o in objs:
        mw = o.matrix_world.copy()
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()
        o.matrix_world = mw
    return parent

def text(name, body, loc, size, mat, font, rot=(0, 0, 0), extrude=0.02, align='CENTER'):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body
    cu.font = font; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'
    cu.extrude = extrude; cu.bevel_depth = extrude * 0.4; cu.bevel_resolution = 2
    o = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    o.data.materials.append(mat)
    return o

# ---------- characters ----------
def seated(m, name, x, y, face, body=None, head=None, seg=40):
    d = Vector((math.cos(face), math.sin(face), 0))
    p = Vector((x, y, 0)) - d * 0.03
    g = group(name, (p.x, p.y, 0))
    b = capsule(name + '_body', 0.22, 0.2, (p.x, p.y, 0.5), body or m.pale, seg)
    h = ball(name + '_head', 0.17, (p.x + d.x * 0.02, p.y + d.y * 0.02, 1.24), head or m.head, seg)
    return adopt(g, b, h)

def standing(m, name, x, y, body=None, head=None, scale=1.0, seg=40):
    g = group(name, (x, y, 0))
    b = capsule(name + '_body', 0.22, 0.7, (x, y, 0), body or m.pale, seg)
    h = ball(name + '_head', 0.17, (x, y, 1.33), head or m.head, seg)
    adopt(g, b, h); g.scale = (scale,) * 3
    return g

def giulia(m, name, x, y, mats=None):
    """Deep blue coat, cream scarf ring, cup, closed umbrella. mats: own copies for fading."""
    coat, cream, head = mats or (m.coat, m.cream, m.head)
    g = group(name, (x, y, 0))
    parts = [
        capsule(name + '_coat', 0.26, 0.76, (x, y, 0.0), coat),
        torus(name + '_scarf', 0.22, 0.075, (x, y, 1.16), cream),
        sphere(name + '_head', 0.18, (x, y, 1.42), head),
        capsule(name + '_arm', 0.075, 0.12, (x + 0.27, y - 0.12, 0.66), coat),
        cyl(name + '_cup', 0.065, 0.12, (x + 0.3, y - 0.2, 0.97), m.cup, 0.02),
        cyl(name + '_lid', 0.07, 0.025, (x + 0.3, y - 0.2, 1.04), cream, 0.01),
    ]
    bpy.ops.mesh.primitive_cone_add(radius1=0.02, radius2=0.075, depth=0.7, vertices=24, location=(x - 0.32, y + 0.02, 0.45))
    parts.append(finish(bpy.context.object, m.deep))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.022, location=(x - 0.25, y + 0.02, 0.86), rotation=(math.pi / 2, 0, 0))
    parts.append(finish(bpy.context.object, cream))
    return adopt(g, *parts)

def chair(m, x, y, face):
    d = Vector((math.cos(face), math.sin(face), 0))
    back = Vector((x, y, 0)) - d * 0.2
    return [cyl('chair_base', 0.2, 0.04, (x, y, 0.02), m.chrome, 0.015),
            cyl('chair_stem', 0.035, 0.42, (x, y, 0.23), m.chrome, 0.0, 16),
            box('chair_seat', (0.46, 0.46, 0.09), (x, y, 0.46), m.furn, 0.04, face),
            box('chair_back', (0.1, 0.46, 0.42), (back.x, back.y, 0.68), m.furn, 0.045, face)]

def table(m, tx, ty):
    return [cyl('table_base', 0.3, 0.05, (tx, ty, 0.025), m.chrome, 0.02),
            cyl('table_stem', 0.05, 0.7, (tx, ty, 0.38), m.chrome, 0.0, 16),
            cyl('table_top', 0.52, 0.07, (tx, ty, 0.76), m.furn, 0.03, 64),
            glow(m, tx, ty, 1.0)]

def cafe(m, ox, oy, room=3.1, tables=None, counter=True, windows=True, yaw=0.0):
    """Dollhouse cafe on a raised slab. Returns the seats as (x, y, face) in world space."""
    rot = Euler((0, 0, yaw)).to_matrix()
    W = lambda x, y: (Vector((ox, oy, 0)) + rot @ Vector((x, y, 0)))
    box('slab', (room * 2 + 0.6, room * 2 + 0.6, 0.3), (*W(0, 0).xy, -0.15), m.slab, 0.07, yaw)
    box('slab_edge', (room * 2 + 0.7, room * 2 + 0.7, 0.04), (*W(0, 0).xy, -0.27), m.neon, 0.015, yaw)
    box('wall_back', (room * 2 + 0.3, 0.3, 0.9), (*W(0, room + 0.15).xy, 0.45), m.wall, 0.1, yaw)
    box('wall_left', (0.3, room * 2, 0.9), (*W(-room - 0.15, 0).xy, 0.45), m.wall, 0.1, yaw)
    if windows:
        for wy in (-room * 0.52, 0.0, room * 0.52):
            p = W(-room + 0.02, wy); box('window', (0.06, 1.0, 0.42), (p.x, p.y, 0.5), m.amber, 0.02, yaw)
            q = W(-room + 0.45, wy); glow(m, q.x, q.y, 0.8, m.glow_amber)
    if counter:
        cx, cy = room * 0.22, room - 0.75; L = room * 1.03
        for nm, size, c, mat, bv in (('counter', (L, 0.8, 1.0), (cx, cy, 0.5), m.deep, 0.09),
                                     ('counter_top', (L + 0.15, 0.95, 0.08), (cx, cy, 1.04), m.furn, 0.035),
                                     ('counter_neon', (L + 0.1, 0.04, 0.05), (cx, cy - 0.47, 0.96), m.neon, 0.015),
                                     ('machine', (0.9, 0.5, 0.55), (cx + L * 0.25, cy + 0.08, 1.36), m.pale, 0.08),
                                     ('machine_top', (0.95, 0.55, 0.06), (cx + L * 0.25, cy + 0.08, 1.66), m.furn, 0.025),
                                     ('register', (0.45, 0.35, 0.28), (cx - L * 0.16, cy - 0.05, 1.22), m.furn, 0.06)):
            p = W(c[0], c[1]); box(nm, size, (p.x, p.y, c[2]), mat, bv, yaw)
        p = W(cx, cy - 0.9); glow(m, p.x, p.y, 1.6)
    seats = []
    for (tx, ty) in (tables or []):
        p = W(tx, ty); table(m, p.x, p.y)
        for ang in (math.pi / 2 + yaw, -math.pi / 2 + yaw):
            cx, cy = p.x - math.cos(ang) * 0.82, p.y - math.sin(ang) * 0.82
            chair(m, cx, cy, ang); seats.append((cx, cy, ang))
    return seats

# ---------- cameras ----------
def iso_cam(name, aim, ortho, pitch_down=55, yaw=45, shift_y=0.03):
    cd = bpy.data.cameras.new(name); cd.type = 'ORTHO'; cd.ortho_scale = ortho; cd.shift_y = shift_y
    cd.clip_end = 200
    c = bpy.data.objects.new(name, cd); bpy.context.scene.collection.objects.link(c)
    c.rotation_euler = (math.radians(90 - pitch_down), 0, math.radians(yaw))
    cam_at(c, aim)
    return c

def cam_at(c, aim, frame=None, ortho=None):
    fwd = c.rotation_euler.to_matrix() @ Vector((0, 0, -1))
    c.location = Vector(aim) - fwd * 40
    if frame is not None:
        c.keyframe_insert('location', frame=frame)
        if ortho is not None:
            c.data.ortho_scale = ortho; c.data.keyframe_insert('ortho_scale', frame=frame)

# ---------- animation ----------
TINY = 0.0001

def pop(o, f, dur=9, s=1.0, over=1.18):
    """Scale pop with one overshoot; invisible before f."""
    for fr, v in ((f, TINY), (f + int(dur * 0.6), s * over), (f + dur, s)):
        o.scale = (v, v, v); o.keyframe_insert('scale', frame=fr)

def unpop(o, f, dur=6, s=1.0):
    for fr, v in ((f, s), (f + dur, TINY)):
        o.scale = (v, v, v); o.keyframe_insert('scale', frame=fr)

def _tree(o):
    yield o
    for c in o.children:
        yield from _tree(c)

def hidden_until(o, f):
    for x in _tree(o):
        x.hide_render = True; x.keyframe_insert('hide_render', frame=0)
        x.hide_render = False; x.keyframe_insert('hide_render', frame=f)

def visible_until(o, f):
    for x in _tree(o):
        x.hide_render = False; x.keyframe_insert('hide_render', frame=0)
        x.hide_render = True; x.keyframe_insert('hide_render', frame=f)

def glide(o, path, bob=0.05, step=6):
    """path: [(frame, (x, y)), ...]; walking bob between the keys."""
    for i, (f, xy) in enumerate(path):
        o.location = (xy[0], xy[1], 0); o.keyframe_insert('location', frame=f)
    for i in range(len(path) - 1):
        (f0, a), (f1, b) = path[i], path[i + 1]
        if math.dist(a, b) < 0.05:
            continue
        for fr in range(f0 + step // 2, f1, step):
            t = (fr - f0) / (f1 - f0)
            o.location = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, bob if (fr // step) % 2 == 0 else 0)
            o.keyframe_insert('location', frame=fr)

def key_value(socket, f, v):
    socket.default_value = v; socket.keyframe_insert('default_value', frame=f)

def constant(o):
    ad = o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = 'CONSTANT'
