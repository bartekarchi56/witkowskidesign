# Look and building blocks for the three shop films (Blender 5.3 as the Python module bpy, Cycles + OpenImageDenoise). 1 unit = 10 cm, z up, camera looks along +y.
import bpy, bmesh, math, os, random
from mathutils import Vector, noise
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = os.path.join(HERE, 'tex')
V = Vector; R = math.radians; pi = math.pi

def lin(h, a=1.0):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (a,)

# ---------- materials ----------
_m = {}
def mat(hexc, rough=.5, metal=0., spec=.5, sss=0., emit=0., coat=0., sheen=0., trans=0., bump=0., bscale=8., alpha=1., vary=0.):
    key = (hexc, rough, metal, spec, sss, emit, coat, sheen, trans, bump, bscale, alpha, vary)
    if key in _m: return _m[key]
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = lin(hexc); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal
    I['Specular IOR Level'].default_value = spec; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .12
    I['Sheen Weight'].default_value = sheen; I['Transmission Weight'].default_value = trans; I['Alpha'].default_value = alpha
    if sss:
        I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.35, .12, .06); I['Subsurface Scale'].default_value = .35
    if emit: I['Emission Color'].default_value = lin(hexc); I['Emission Strength'].default_value = emit
    if alpha < 1: m.blend_method = 'BLEND'
    if bump or vary:
        tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 5
        nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
        if bump:
            bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05
            nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs[0], I['Normal'])
        if vary:
            hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value = lin(hexc); mr = nt.nodes.new('ShaderNodeMapRange')
            mr.inputs['To Min'].default_value = 1 - vary; mr.inputs['To Max'].default_value = 1 + vary
            nt.links.new(n.outputs['Fac'], mr.inputs[0]); nt.links.new(mr.outputs[0], hs.inputs['Value']); nt.links.new(hs.outputs[0], I['Base Color'])
    _m[key] = m; return m

def wood(a, b, rough=.42, scale=.55, coat=.25, axis='X'):
    m = bpy.data.materials.new('wood'); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); s = {'X': (.12, 1.6, 1.6), 'Y': (1.6, .12, 1.6), 'Z': (1.6, 1.6, .12)}[axis]
    mp.inputs['Scale'].default_value = [x * scale for x in s]; n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 4; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .6
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .33; cr.color_ramp.elements[1].position = .68
    cr.color_ramp.elements[0].color = lin(a); cr.color_ramp.elements[1].color = lin(b)
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], cr.inputs[0])
    nt.links.new(cr.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = rough; bs.inputs['Coat Weight'].default_value = coat; bs.inputs['Coat Roughness'].default_value = .2
    return m

LIVE = []   # [(texture node, fn(seconds) -> PIL image)]: screens redrawn for every frame
def pic(name, emit=1., rough=.4, paper=False):
    """image as a lit screen, or as printed paper"""
    m = bpy.data.materials.new('pic'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage')
    if callable(name): LIVE.append((t, name))
    else: t.image = bpy.data.images.load(os.path.join(TEX, name + '.png'), check_existing=True)
    t.extension = 'EXTEND'; t.interpolation = 'Cubic'
    nt.links.new(t.outputs['Alpha'], b.inputs['Alpha']); b.inputs['Roughness'].default_value = rough
    if paper: nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = .12; b.inputs['Specular IOR Level'].default_value = .06
        nt.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m

# ---------- meshes ----------
def add(o, m=None, bevel=0., sub=0, smooth=True, seg=3):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = R(35)
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    if smooth and o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
        if not sub: o.data.set_sharp_from_angle(angle=R(40))
    return o
def box(size, loc, m, bevel=.05, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return add(o, m, bevel)
def cyl(r, h, loc, m, bevel=.03, rot=(0, 0, 0), r2=None, v=64):
    bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r if r2 is None else r2, depth=h, location=loc, rotation=rot, vertices=v); return add(bpy.context.object, m, bevel)
def ball(r, loc, m, scale=(1, 1, 1), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2); o = bpy.context.object; o.scale = scale; return add(o, m)
def torus(Rr, r, loc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=Rr, minor_radius=r, location=loc, rotation=rot, major_segments=72, minor_segments=16); return add(bpy.context.object, m)
def lathe(profile, loc, m, n=72, fold=None, sub=0):
    """profile [(r,z)]; fold(angle, t) -> radius factor"""
    vs = []; fs = []; k = len(profile)
    for i, (r, z) in enumerate(profile):
        for j in range(n):
            a = 2 * pi * j / n; f = fold(a, i / (k - 1)) if fold else 1; vs.append((math.cos(a) * r * f, math.sin(a) * r * f, z))
    for i in range(k - 1):
        for j in range(n): fs.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    me = bpy.data.meshes.new('lathe'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('lathe', me); bpy.context.collection.objects.link(o); o.location = loc
    return add(o, m, sub=sub)
def tube(pts, r, m, cyc=False, res=8):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = res; cu.use_fill_caps = True; cu.resolution_u = 10
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1); s.use_cyclic_u = cyc
    for i, (b, p) in enumerate(zip(s.bezier_points, pts)): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'; b.radius = r[i] if isinstance(r, (list, tuple)) else r
    o = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(o); cu.materials.append(m); return o
def blob(parts, m, voxel=.05, smooth=10, name='blob'):
    """Organic form: ellipsoids ('e', centre, radii[, rot]) and capsules ('c', a, b, ra, rb) melted together."""
    bm = bmesh.new()
    for p in parts:
        if p[0] == 'e':
            t = bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=1)['verts']; from mathutils import Matrix, Euler
            M = Matrix.Translation(p[1]) @ (Euler(p[3]).to_matrix().to_4x4() if len(p) > 3 else Matrix()) @ Matrix.Diagonal((*p[2], 1)); bmesh.ops.transform(bm, matrix=M, verts=t)
        else:
            a, b, ra, rb = V(p[1]), V(p[2]), p[3], p[4]; n = max(3, int((b - a).length / (min(ra, rb) * .35)))
            for i in range(n + 1):
                f = i / n; t = bmesh.ops.create_icosphere(bm, subdivisions=3, radius=ra + (rb - ra) * f)['verts']; bmesh.ops.translate(bm, verts=t, vec=a.lerp(b, f))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True
    s = o.modifiers.new('s', 'SMOOTH'); s.iterations = smooth; s.factor = .5
    dg = bpy.context.evaluated_depsgraph_get(); me2 = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me2
    return add(o, m)
def quad(w, h, loc, m, rot=(0, 0, 0)):
    """image plane facing -y"""
    me = bpy.data.meshes.new('q'); me.from_pydata([(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    o = bpy.data.objects.new('q', me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; me.materials.append(m); return o
def rquad(w, h, r, loc, m, rot=(0, 0, 0)):
    """same, rounded corners"""
    pts = []
    for cx, cz, a0 in ((w/2 - r, h/2 - r, 0), (-w/2 + r, h/2 - r, 90), (-w/2 + r, -h/2 + r, 180), (w/2 - r, -h/2 + r, 270)):
        for k in range(9): a = R(a0 + k * 11.25); pts.append((cx + r * math.cos(a), 0, cz + r * math.sin(a)))
    me = bpy.data.meshes.new('rq'); me.from_pydata(pts, [], [tuple(range(len(pts)))[::-1]]); uv = me.uv_layers.new()
    for l in me.loops: p = pts[l.vertex_index]; uv.data[l.index].uv = (p[0] / w + .5, p[2] / h + .5)
    o = bpy.data.objects.new('rq', me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; me.materials.append(m); return o
def empty(loc=(0, 0, 0), rot=(0, 0, 0)):
    e = bpy.data.objects.new('e', None); bpy.context.collection.objects.link(e); e.location = loc; e.rotation_euler = rot; return e
def group(objs, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.):
    """objects built around the origin become one movable thing"""
    e = empty(loc, rot); e.scale = (scale,) * 3
    for o in objs:
        if o.parent is None: o.parent = e
    return e

def phone(screen, emit=1.1, body='#1B1C20'):
    """standing phone, screen towards -y, centred on the origin, 0.76 x 1.58"""
    m = mat(body, .25, .8); a = box((.76, .085, 1.58), (0, 0, 0), m, 0)
    bm = bmesh.new(); bm.from_mesh(a.data); es = [e for e in bm.edges if abs(e.verts[0].co.y - e.verts[1].co.y) > .05]
    bmesh.ops.bevel(bm, geom=es, offset=.125, segments=10, affect='EDGES', profile=.5); bm.to_mesh(a.data); bm.free(); add(a, m, .016)
    return [a, rquad(.735, 1.555, .115, (0, -.0432, 0), mat('#050506', .15, spec=.15)), rquad(.7, 1.52, .1, (0, -.0445, 0), pic(screen, emit))]

# ---------- people ----------
SKIN = dict(light='#E3A888', tan='#C98A63', deep='#7C4A31')
def skin(c='light'): return mat(SKIN[c], .46, sss=.12, spec=.4, bump=.05, bscale=26)
def head(m, neck=True):
    """head centred on the origin facing +y; chin at -1.15, neck joins the shoulders at -2"""
    P = [('e', (0, -.12, .28), (.8, .95, .88)), ('e', (0, .22, -.25), (.66, .72, .78)), ('e', (0, .42, -.82), (.36, .36, .28)), ('e', (0, .15, -.6), (.6, .6, .42)),
         ('e', (0, .98, -.18), (.13, .2, .16)), ('e', (0, .9, .0), (.1, .16, .28))]
    if neck: P += [('c', (0, -.2, -.55), (0, -.22, -2.1), .53, .56)]
    out = [blob(P, m, .045, 12, 'head')]
    for s in (-1, 1): out.append(blob([('e', (s * .83, -.05, -.05), (.09, .2, .3), (0, s * .15, s * -.35)), ('e', (s * .86, -.13, .1), (.08, .2, .2)), ('e', (s * .8, .03, -.28), (.08, .11, .13)), ('e', (s * .78, .08, -.05), (.08, .1, .16))], m, .028, 4, 'ear'))
    return out
def face(brow='#2A1B14', lip='#A85748'):
    out = []
    for s in (-1, 1):
        out += [ball(.075, (s * .27, .845, .0), mat('#17110F', .12, coat=1), (1, .6, 1.25)), ball(.017, (s * .27 + .025, .895, .035), mat('#FFFFFF', .3, emit=.5))]
        out.append(tube([(s * .42, .78, .2), (s * .29, .88, .27), (s * .15, .915, .265)], [.018, .036, .025], mat(brow, .7)))
    out.append(tube([(-.2, .83, -.5), (0, .93, -.55), (.2, .83, -.5)], [.012, .036, .012], mat(lip, .4))); return out
def fuzz(o, c, n, length, fn, rough=.05, radius=.012, seed=3, comb=(0, 0, 0), taper=False):
    """strands on a mesh; fn(co) -> 0..1 gives density and length (a fade)"""
    d = o.vertex_groups.new(name='d%d' % seed)
    for v in o.data.vertices:
        w = max(0., min(1., fn(v.co)));
        if w > 0: d.add([v.index], w, 'REPLACE')
    ps = o.modifiers.new('hair', 'PARTICLE_SYSTEM').particle_system; s = ps.settings; s.type = 'HAIR'; s.count = n; s.hair_length = length; ps.seed = seed
    ps.vertex_group_density = d.name; ps.vertex_group_length = d.name if taper else ''; s.use_advanced_hair = True; s.hair_step = 3; s.display_step = 3; s.render_step = 3
    s.object_align_factor = comb; s.factor_random = rough; s.root_radius = radius * 100; s.tip_radius = radius * 45; s.radius_scale = .01; s.brownian_factor = rough * .2
    o.data.materials.append(c); s.material = len(o.data.materials); return s
def hand(m, pose='hold', side=1):
    """right hand; palm in the xz plane facing -y, fingers up. side=-1 mirrors it"""
    s = side; P = [('e', (0, 0, 0), (.4, .17, .46)), ('c', (0, .02, -.35), (0, .1, -1.3), .27, .33)]
    for i, (x, l) in enumerate(((-.3, .62), (-.1, .72), (.1, .69), (.29, .55))):
        x *= s; a = V((x, 0, .34)); r = .098 - i * .005
        curl = {'hold': ((0, -.16, .5), (0, -.42, .16), (0, -.24, -.16)), 'flat': ((0, -.03, .48), (0, -.02, .42), (0, -.02, .3)), 'fist': ((0, -.26, .3), (0, -.36, -.16), (0, .05, -.3)), 'point': ((0, -.02, .5), (0, -.05, .42), (0, -.06, .3)) if i == 0 else ((0, -.3, .3), (0, -.34, -.2), (0, .1, -.3))}[pose]
        for j, c in enumerate(curl): b = a + V(c) * (l / .7); P.append(('c', a, b, r - j * .006, r - (j + 1) * .006)); a = b
    t = {'hold': ((-.36, -.02, -.1), (-.56, -.18, .2), (-.42, -.36, .46)), 'flat': ((-.36, 0, -.1), (-.62, -.05, .2), (-.72, -.06, .5)), 'fist': ((-.32, -.05, -.05), (-.38, -.36, .12), (-.12, -.5, .16)), 'point': ((-.32, -.05, -.05), (-.38, -.36, .12), (-.12, -.45, .1))}[pose]
    t = [V((p[0] * s, p[1], p[2])) for p in t]; P += [('c', t[0], t[1], .15, .115), ('c', t[1], t[2], .115, .09)]
    return blob(P, m, .035, 7, 'hand')

# ---------- camera, light, render ----------
def camera(loc, aim, lens=85, focus=None, fstop=2.8, keys=None):
    """keys: [(frame, loc, aim, focus point)] with ease-in-out between them"""
    cd = bpy.data.cameras.new('cam'); c = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(c); bpy.context.scene.camera = c
    cd.lens = lens; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop / 10; cd.dof.aperture_blades = 0; cd.clip_end = 500
    for f, l, a, fo in (keys or [(0, loc, aim, focus or aim)]):
        l, a, fo = V(l), V(a), V(fo); q = (a - l).to_track_quat('-Z', 'Y'); c.location = l; c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = q; cd.dof.focus_distance = (fo - l).dot((a - l).normalized())
        c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_quaternion', frame=f); cd.dof.keyframe_insert('focus_distance', frame=f)
    return c
def area(loc, aim, size, power, c='#FFFFFF', size_y=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = power * 10; l.color = lin(c)[:3]; l.size = size
    if size_y: l.shape = 'RECTANGLE'; l.size_y = size_y
    o = bpy.data.objects.new('a', l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (V(aim) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def point(loc, power, c, r=.3):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = power * 10; l.color = lin(c)[:3]; l.shadow_soft_size = r; o = bpy.data.objects.new('p', l); bpy.context.collection.objects.link(o); o.location = loc; return o
def spot(loc, aim, power, c, angle=40, blend=.6, r=.3):
    l = bpy.data.lights.new('s', 'SPOT'); l.energy = power * 10; l.color = lin(c)[:3]; l.spot_size = R(angle); l.spot_blend = blend; l.shadow_soft_size = r
    o = bpy.data.objects.new('s', l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (V(aim) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def world(c, s=.3):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = lin(c); b.inputs[1].default_value = s
def haze(density=.004, c='#FFFFFF', size=60, loc=(0, 0, 10)):
    m = bpy.data.materials.new('haze'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); v = nt.nodes.new('ShaderNodeVolumeScatter')
    v.inputs['Color'].default_value = lin(c); v.inputs['Density'].default_value = density; v.inputs['Anisotropy'].default_value = .35; nt.links.new(v.outputs[0], o.inputs['Volume'])
    b = box((size,) * 3, loc, m, 0); return b
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); LIVE.clear(); random.seed(7)
def setup(engine='EEVEE', pct=100, samples=32, look='AgX - Medium High Contrast', exposure=0.):
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = 1080, 1920; s.render.resolution_percentage = pct; s.render.fps = 30
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = look; s.view_settings.exposure = exposure; s.render.image_settings.file_format = 'PNG'; s.render.hair_type = 'STRIP'; s.render.use_persistent_data = True
    if engine == 'CYCLES':
        s.render.engine = 'CYCLES'; c = s.cycles; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.seed = 7; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3
        c.transparent_max_bounces = 8; c.transmission_bounces = 4; c.volume_bounces = 0; c.use_fast_gi = True; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 20
        c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'
    else:
        s.render.engine = 'BLENDER_EEVEE'; return
        e = s.eevee; e.taa_render_samples = samples; e.use_gtao = True; e.gtao_distance = 2; e.use_bloom = True; e.bloom_threshold = 1.; e.bloom_intensity = .05; e.bloom_radius = 6
        e.use_ssr = True; e.use_ssr_refraction = False; e.use_soft_shadows = True; e.shadow_cube_size = '1024'; e.shadow_cascade_size = '2048'; e.bokeh_max_size = 100; e.use_volumetric_lights = True; e.volumetric_tile_size = '8'; e.volumetric_samples = 48; e.volumetric_start = 1; e.volumetric_end = 80
        e.sss_samples = 7; e.use_bokeh_jittered = False

# ---------- hair as real curves, bodies ----------
import numpy as np
def strands(curves, radius, m, loc=(0, 0, 0)):
    """curves: array (n strands, k points, 3)"""
    curves = np.asarray(curves, dtype=np.float32); n, k, _ = curves.shape
    h = bpy.data.hair_curves.new('hair'); h.add_curves([k] * n); h.position_data.foreach_set('vector', curves.ravel())
    r = h.attributes.new('radius', 'FLOAT', 'POINT'); r.data.foreach_set('value', np.tile(radius * np.linspace(1, .45, k), n).astype(np.float32))
    h.materials.append(m); o = bpy.data.objects.new('hair', h); bpy.context.collection.objects.link(o); o.location = loc; return o
def hair_mat(c, rough=.32):
    m = bpy.data.materials.new('hair'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); h = nt.nodes.new('ShaderNodeBsdfHairPrincipled')
    h.parametrization = 'COLOR'; h.inputs['Color'].default_value = lin(c); h.inputs['Roughness'].default_value = rough; h.inputs['Radial Roughness'].default_value = .45; h.inputs['Random Roughness'].default_value = .2
    nt.links.new(h.outputs[0], o.inputs['Surface']); return m
def long_hair(m, length=2.7, n=32000, wave=.05, sway=0., loc=(0, 0, 0), seed=2, part=.12):
    """shoulder-length hair on head(): roots on the scalp, falls over the skull, clumps in soft waves"""
    g = np.random.default_rng(seed); k = 22; u = g.uniform(0, 2 * pi, n); el = np.arcsin(g.uniform(.02, 1, n))
    d = np.stack([np.cos(el) * np.cos(u), np.cos(el) * np.sin(u), np.sin(el)], 1); c = np.array([0, -.12, .28]); rad = np.array([.83, .98, .92])
    face = (d[:, 1] > .38) & (d[:, 2] < .56); d = d[~face]; n = len(d); root = c + d * rad
    out = np.zeros((n, k, 3)); el = np.arcsin(np.clip(d[:, 2], -1, 1)); az = np.arctan2(d[:, 1], d[:, 0]); side = np.where(d[:, 0] > part, 1., -1.)
    frontal = np.clip((d[:, 1] + .25) / .6, 0, 1); ang = np.arctan2(d[:, 1] * (1 - frontal) - .12 * frontal, d[:, 0] + side * .45 * frontal)
    dz = (ang - az + pi) % (2 * pi) - pi; L = length * (1.04 - .3 * g.uniform(0, 1, n) ** 2.2); depth = g.uniform(0, 1, n) ** .6; clump = np.round(ang * 8 + g.normal(0, .12, n)) / 8; ph = np.sin(clump * 37) * 3; arc = np.maximum(.05, el * .95)
    for j in range(k):
        s = j / (k - 1) * (L + arc); e = np.clip(s / arc, 0, 1); phi = el * (1 - e); a1 = az + dz * e * e * (3 - 2 * e); f = np.clip(s - arc, 0, None); w = np.clip(f / 1.3, 0, 1); w = w * w * (3 - 2 * w)
        a2 = a1 + (clump - a1) * .1 * w; rr = 1 + .02 + .09 * depth * np.clip(e + .3, 0, 1) - .13 * w + wave * w * np.sin(f * 3.4 + ph)
        p = np.stack([c[0] + rad[0] * rr * np.cos(phi) * np.cos(a2), c[1] + rad[1] * rr * np.cos(phi) * np.sin(a2), c[2] + rad[2] * (1 + .05 * depth) * np.sin(phi) - f], 1)
        p[:, 0] += sway * w * .6; out[:, j] = p + g.normal(0, .005, p.shape) * j / k
    return strands(out, .0068, m, loc)
def bun(m, loc=(0, 0, 0), n=9000, seed=4):
    g = np.random.default_rng(seed); u = g.uniform(0, 2 * pi, n); el = np.arcsin(g.uniform(-.35, 1, n)); d = np.stack([np.cos(el) * np.cos(u), np.cos(el) * np.sin(u), np.sin(el)], 1)
    d = d[~((d[:, 1] > .3) & (d[:, 2] < .72))]; tgt = np.array([0, -1.0, .75]); c = np.array([0, -.12, .28]); rad = np.array([.82, .97, .91]); out = []
    td = (tgt - c) / rad; td /= np.linalg.norm(td)
    for j in range(12): t = j / 11; q = d * (1 - t) + td * t; q /= np.linalg.norm(q, axis=1)[:, None]; out.append(c + q * rad * (1 + .015 * math.sin(pi * t)))
    A = strands(np.stack(out, 1), .009, m, loc); q = g.normal(size=(5000, 3)); q /= np.linalg.norm(q, axis=1)[:, None]; ax = np.cross(q, np.array([.3, .5, .8])); ax /= np.linalg.norm(ax, axis=1)[:, None]
    out = [(q * math.cos(t) + ax * math.sin(t)) * .42 * (1 + .1 * np.sin(q[:, :1] * 9)) + np.array([0, -1.25, 1.0]) for t in np.linspace(0, 1.5, 10)]; return [A, strands(np.stack(out, 1), .009, m, loc)]
def torso(m, arm_l=None, arm_r=None, woman=False, legs=None, sleeve=None):
    """shoulders to hips around x=y=0, neck base at z=0; arms = [shoulder, elbow, wrist]"""
    w = 1.55 if woman else 1.95; P = [('c', (-w + .5, -.1, -.62), (w - .5, -.1, -.62), .5, .5), ('e', (0, -.05, -1.6), (w * .8, .85, 1.7)), ('e', (0, -.05, -2.5), (w * (.68 if woman else .8), .8, 2.0)), ('e', (0, -.05, -3.5), (w * (.66 if woman else .79), .78, 2.0)), ('e', (0, -.05, -4.5), (w * .8, .86, 1.5)), ('c', (0, -.08, .02), (0, -.05, -1.0), .6, .74), *[('c', (0, -.05, -.42), (q * (w - .42), -.08, -.66), .56, .47) for q in (-1, 1)]]
    out = [blob(P, m, .09, 14, 'torso')]
    if legs:
        out.append(blob([('e', (0, -.05, -4.7), (w * .84, .95, 1.1)), ('c', (-.62, 0, -5), (-.7, 0, -12), .72, .42), ('c', (.62, 0, -5), (.75, .1, -12), .72, .42)], legs, .1, 10))
    for s, arm in ((-1, arm_l), (1, arm_r)):
        if arm: a = [V(p) for p in arm]; out.append(blob([('c', a[0], a[1], .5 if not woman else .4, .38 if not woman else .3), ('c', a[1], a[2], .37 if not woman else .29, .27 if not woman else .22)], sleeve or m, .07, 8, 'arm'))
    return out
def grip(m, sleeve=None, wrist=(.75, .8, -2.1)):
    """right hand holding phone() from behind, thumb on the right edge"""
    P = [('e', (.1, .3, -.52), (.42, .17, .5)), ('c', (.22, .36, -.85), wrist, .28, .33)]; out = []
    for i, z in enumerate((-.06, -.245, -.425, -.59)):
        p = [(.0, .27, z - .05), (-.35, .24, z + .01), (-.45, .06, z + .02), (-.39, -.1, z + .03)]; r = .09 - i * .005
        out.append(blob([('c', a, b, r, r - .006) for a, b in zip(p, p[1:])], m, .022, 5, 'finger'))
    p = [(.34, .28, -.75), (.53, .1, -.42), (.485, -.06, -.1), (.37, -.115, .1)]
    for a, b, r in zip(p, p[1:], (.15, .12, .1)): P.append(('c', a, b, r, r - .02))
    out.append(blob(P, m, .028, 9, 'grip')); nail = mat('#EFC3AE', .22, coat=.6)
    out.append(ball(.07, (.365, -.205, .1), nail, (.85, .2, 1.15), 20)); out[-1].rotation_euler = (R(-8), R(-12), 0)
    if sleeve: out.append(tube([(.62, .68, -1.75), (.95, .95, -2.7), (1.7, 1.6, -4.6)], [.42, .5, .62], sleeve))
    return out
def cup(c='#FBF7EF', drink='#C08A5A', art=True, saucer=True, s=1.):
    m = mat(c, .16, coat=.8); o = [lathe([(.0, .03), (.2, .03), (.24, .0), (.27, .05), (.42, .3), (.5, .6), (.485, .62), (.46, .58), (.38, .3), (.2, .1), (0, .1)], (0, 0, .06), m, sub=1), tube([(.44, 0, .56), (.66, 0, .56), (.68, 0, .36), (.42, 0, .27)], .045, m)]
    o.append(cyl(.455, .01, (0, 0, .59), mat(drink, .25, coat=.4), 0))
    if art:
        w = mat('#FFF3DF', .3)
        for k, (y, r) in enumerate(((-.16, .2), (.0, .17), (.14, .125), (.25, .07))): o.append(ball(r, (0, y, .597), w, (1.15, .55, .02), 24)); o.append(ball(r * .72, (0, y + .035, .599), mat(drink, .25), (1.1, .4, .02), 24)) if k < 3 else None
    if saucer: o.append(lathe([(0, .0), (.35, .0), (.72, .1), (.74, .12), (.7, .13), (.35, .05), (0, .05)], (0, 0, 0), m, sub=1))
    return [x for x in o if x]

# ---------- timing ----------
def T(sec): return sec * 30   # keyframes are written at 30 a second, whatever the film's frame rate
def move(o, keys, ease=None):
    """keys: [(seconds, location, rotation in degrees or None[, scale])]"""
    for t, l, r, *sc in keys:
        if l is not None: o.location = l; o.keyframe_insert('location', frame=T(t))
        if r is not None: o.rotation_euler = [R(x) for x in r]; o.keyframe_insert('rotation_euler', frame=T(t))
        if sc: o.scale = (sc[0],) * 3; o.keyframe_insert('scale', frame=T(t))
    return o
def show(o, a=None, b=None):
    """visible from a to b seconds, children included"""
    for x in [o, *o.children_recursive]:
        x.hide_render = a is not None; x.keyframe_insert('hide_render', frame=-1)
        if a is not None: x.hide_render = False; x.keyframe_insert('hide_render', frame=T(a))
        if b is not None: x.hide_render = True; x.keyframe_insert('hide_render', frame=T(b))
def handheld(c, sec, amp=.05, seed=1):
    g = random.Random(seed)
    for k in range(int(sec * 5) + 3): c.delta_location = [g.uniform(-amp, amp) for _ in 'xyz']; c.keyframe_insert('delta_location', frame=k * 6)
def shift(seen, d):
    for o in set(bpy.data.objects) - seen:
        if o.parent is None: o.location = o.location + V(d)
