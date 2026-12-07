# Inna, "the perfectionist client": built from simple shapes for a flat-colour, outlined look (Workbench).
# Front is -Y, feet at z = 0, height about 1.75. build_inna(origin) returns the pivots to animate.
import bpy, math
from mathutils import Vector, Matrix, Euler

MATS = {}
def hexc(h):
    h = h.lstrip('#'); h = ''.join(c * 2 for c in h) if len(h) == 3 else h; return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1,)
def mat(h):
    if h not in MATS:
        m = bpy.data.materials.new(h); m.diffuse_color = hexc(h); m.roughness = .6; MATS[h] = m
    return MATS[h]

def part(name, kind, pivot, at, scale, col, rot=(0, 0, 0), sub=0, smooth=True):
    """A shape whose geometry sits at world position `at`, moving with `pivot` (an empty)."""
    if kind == 'sphere': bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1)
    elif kind == 'cyl': bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=1, depth=2)
    elif kind == 'frustum': bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=1, radius2=.8, depth=2)
    elif kind == 'cone': bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=1, radius2=0, depth=2)
    else: bpy.ops.mesh.primitive_cube_add(size=2)
    o = bpy.context.object; o.name = name; o.location = (0, 0, 0)
    pv = pivot.matrix_world.translation if pivot else Vector()
    o.data.transform(Matrix.LocRotScale(Vector(at) - pv, Euler(rot), Vector(scale)))
    if smooth: bpy.ops.object.shade_smooth()
    if sub: m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = sub
    o.data.materials.append(mat(col))
    if pivot: o.parent = pivot
    return o

def meta(name, pivot, col, elems):
    """Soft clay-like shape: ('E', centre, semi-axes) ellipsoids and ('C', a, b, radius) capsules, in world positions."""
    mb = bpy.data.metaballs.new(name); mb.resolution = .012; mb.render_resolution = .005; mb.threshold = .6
    o = bpy.data.objects.new(name, mb); bpy.context.scene.collection.objects.link(o)
    pv = pivot.matrix_world.translation if pivot else Vector()
    for e in elems:
        el = mb.elements.new()
        if e[0] == 'E':
            el.type = 'ELLIPSOID'; el.co = Vector(e[1]) - pv; el.radius = 1.75; el.size_x, el.size_y, el.size_z = e[2]
        else:
            a, b, r = Vector(e[1]), Vector(e[2]), e[3]; d = b - a
            el.type = 'CAPSULE'; el.co = (a + b) / 2 - pv; el.radius = r * 1.62; el.size_x = max(d.length / 2, 1e-4)
            el.rotation = d.to_track_quat('X', 'Z') if d.length > 1e-6 else (1, 0, 0, 0)
    mb.materials.append(mat(col))
    if pivot: o.parent = pivot
    return o

def empty(name, at, parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e)
    if parent: e.parent = parent; e.location = Vector(at) - parent.matrix_world.translation
    else: e.location = at
    bpy.context.view_layer.update(); return e

SKIN, GREEN, BEIGE, BEIGE_D, BLACK, BROWN = '#f5c6a5', '#00995e', '#d8bc8c', '#a98a5a', '#17171c', '#5a3a22'

def build_inna(O=(0, 0, 0), name='inna'):
    O = Vector(O); V = lambda x, y, z: O + Vector((x, y, z))
    P = {}
    root = empty(name, O); P['root'] = root
    for s in (-1, 1):  # legs: wide black cropped trousers (soft clay shapes), ankles, pointed shoes
        hip = empty(f'{name}_hip{s}', V(s * .09, 0, .95), root); P[f'hip{s}'] = hip
        meta(f'{name}Trouser{s}', hip, BLACK, [('C', V(s * .085, 0, .8), V(s * .1, 0, .25), .088)])
        part(f'{name}_ankle{s}', 'cyl', hip, V(s * .1, 0, .13), (.028, .028, .08), SKIN)
        part(f'{name}_shoe{s}', 'sphere', hip, V(s * .1, -.045, .035), (.042, .125, .03), BLACK)
        part(f'{name}_heel{s}', 'cube', hip, V(s * .1, .055, .035), (.012, .012, .035), BLACK)
    body = empty(f'{name}_body', V(0, 0, .95), root); P['body'] = body
    # long fitted blazer: chest, waist, flared hem to mid-thigh, shoulders
    meta(f'{name}Blazer', body, BEIGE, [('E', V(0, 0, 1.32), (.165, .1, .14)), ('E', V(0, 0, 1.12), (.13, .088, .12)),
         ('E', V(0, .005, .98), (.16, .1, .1)), ('C', V(-.17, 0, 1.42), V(.17, 0, 1.42), .055), ('E', V(0, .01, 1.42), (.12, .08, .06))])
    part(f'{name}_skirt', 'frustum', body, V(0, .005, .88), (.2, .125, .13), BEIGE)
    part(f'{name}_shirt', 'cube', body, V(0, -.085, 1.36), (.05, .03, .1), GREEN, sub=1)
    for s in (-1, 1):
        part(f'{name}_lapel{s}', 'cube', body, V(s * .065, -.098, 1.31), (.032, .008, .11), BEIGE_D, rot=(0, s * -.35, 0), sub=1)
        part(f'{name}_pocket{s}', 'cube', body, V(s * .1, -.112, .92), (.045, .008, .005), BEIGE_D)
    part(f'{name}_btn', 'sphere', body, V(0, -.1, 1.12), (.011, .006, .011), BROWN)
    part(f'{name}_brooch', 'sphere', body, V(.11, -.1, 1.35), (.011, .006, .011), '#d4a72c')
    meta(f'{name}Neck', body, GREEN, [('C', V(0, 0, 1.44), V(0, 0, 1.58), .045)])
    for s in (-1, 1):  # arms: sleeve, green cuff, hand with fingers
        sh = empty(f'{name}_sh{s}', V(s * .19, 0, 1.42), body); P[f'arm{s}'] = sh
        meta(f'{name}Sleeve{s}', sh, BEIGE, [('C', V(s * .19, 0, 1.42), V(s * .22, 0, 1.17), .052)])
        el = empty(f'{name}_el{s}', V(s * .22, 0, 1.17), sh); P[f'elbow{s}'] = el; sh = el
        meta(f'{name}Fore{s}', sh, BEIGE, [('C', V(s * .22, 0, 1.17), V(s * .225, -.02, .95), .046)])
        part(f'{name}_cuff{s}', 'cyl', sh, V(s * .225, -.02, .93), (.037, .037, .014), GREEN)
        hd = [('E', V(s * .225, -.02, .87), (.026, .014, .034))]
        for k, dx in enumerate((-.015, -.005, .005, .015)):
            ln = (.05, .058, .055, .045)[k]; hd.append(('C', V(s * .225 + dx, -.022, .85), V(s * .225 + dx * 1.1, -.026, .85 - ln), .0075))
        hd.append(('C', V(s * .225 - s * .02, -.028, .87), V(s * .225 - s * .026, -.045, .835), .008))
        meta(f'{name}Hand{s}', sh, SKIN, hd)
    head = empty(f'{name}_head', V(0, 0, 1.56), body); P['head'] = head
    # face: cranium, cheeks, soft jaw and chin
    meta(f'{name}Face', head, SKIN, [('E', V(0, .005, 1.69), (.095, .1, .105)), ('E', V(0, -.01, 1.615), (.075, .08, .06)),
         ('E', V(0, -.04, 1.575), (.035, .04, .03)), ('E', V(-.045, -.04, 1.63), (.04, .045, .035)), ('E', V(.045, -.04, 1.63), (.04, .045, .035))])
    meta(f'{name}Hair', head, BLACK, [('E', V(0, .03, 1.725), (.1, .095, .095)), ('E', V(0, .05, 1.66), (.092, .07, .08))])
    part(f'{name}_bun', 'sphere', head, V(0, .03, 1.84), (.06, .06, .055), BLACK)
    part(f'{name}_pencil', 'cyl', head, V(0, .0, 1.845), (.006, .006, .13), '#e9b931', rot=(0, math.pi / 2, 0))
    part(f'{name}_tip', 'cone', head, V(.15, .0, 1.845), (.006, .006, .02), '#f2c7a8', rot=(0, -math.pi / 2, 0))
    for s in (-1, 1):
        part(f'{name}_strand{s}', 'cube', head, V(s * .093, -.04, 1.63), (.004, .006, .03), BLACK)
        part(f'{name}_ear{s}', 'sphere', head, V(s * .1, .01, 1.66), (.012, .02, .025), SKIN)
        # eye: white, brown iris, pupil, light dot
        part(f'{name}_eye{s}', 'sphere', head, V(s * .05, -.085, 1.67), (.03, .022, .032), '#ffffff')
        part(f'{name}_iris{s}', 'sphere', head, V(s * .05, -.103, 1.668), (.017, .008, .018), '#6b4423')
        part(f'{name}_pupil{s}', 'sphere', head, V(s * .05, -.109, 1.668), (.009, .005, .009), BLACK)
        part(f'{name}_shine{s}', 'sphere', head, V(s * .05 + .007, -.113, 1.676), (.004, .002, .004), '#ffffff')
        brow = empty(f'{name}_brow{s}', V(s * .05, -.11, 1.742), head); P[f'brow{s}'] = brow
        part(f'{name}_browm{s}', 'cube', brow, V(s * .05, -.11, 1.742), (.026, .005, .004), BLACK, rot=(0, s * -.15, 0), smooth=False)
        # big square black glasses
        gx = s * .052
        for nm, at, sc in (('t', (gx, -.125, 1.712), (.045, .008, .009)), ('b', (gx, -.125, 1.628), (.045, .008, .009)),
                           ('o', (gx + s * .037, -.125, 1.67), (.009, .008, .05)), ('i', (gx - s * .037, -.125, 1.67), (.009, .008, .05))):
            part(f'{name}_g{nm}{s}', 'cube', head, V(*at), sc, BLACK, smooth=False)
        part(f'{name}_temple{s}', 'cube', head, V(s * .1, -.05, 1.705), (.006, .075, .006), BLACK)
    part(f'{name}_bridge', 'cube', head, V(0, -.127, 1.68), (.012, .006, .005), BLACK)
    part(f'{name}_nose', 'sphere', head, V(0, -.115, 1.635), (.012, .014, .018), '#e8b493')
    mouth = empty(f'{name}_mouthp', V(0, -.1, 1.595), head); P['mouth'] = mouth
    part(f'{name}_mouth', 'sphere', mouth, V(0, -.1, 1.595), (.015, .007, .005), '#a8344a')
    head.scale = (1.3, 1.3, 1.3)
    return P

def setup_render(sc, w=1080, h=1920):
    sc.render.engine = 'BLENDER_WORKBENCH'; sc.render.resolution_x, sc.render.resolution_y = w, h
    s = sc.display.shading; s.light = 'STUDIO'; s.studio_light = 'paint.sl' if 'paint.sl' in [l.name for l in bpy.context.preferences.studio_lights] else s.studio_light; s.color_type = 'MATERIAL'
    s.show_object_outline = True; s.object_outline_color = (.05, .04, .06); s.show_shadows = False
    s.show_cavity = True; s.cavity_type = 'WORLD'; s.curvature_ridge_factor = .6
    sc.display.shadow_focus = .1; sc.display.render_aa = '8'
    sc.view_settings.view_transform = 'Standard'
