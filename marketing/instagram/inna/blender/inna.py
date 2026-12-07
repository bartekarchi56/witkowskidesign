# Inna, "the perfectionist client": built from simple shapes for a flat-colour, outlined look (Workbench).
# Front is -Y, feet at z = 0, height about 1.75. build_inna(origin) returns the pivots to animate.
import bpy, math
from mathutils import Vector, Matrix, Euler

MATS = {}
def hexc(h):
    h = h.lstrip('#'); return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (0, 2, 4)) + (1,)
def mat(h):
    if h not in MATS:
        m = bpy.data.materials.new(h); m.diffuse_color = hexc(h); m.roughness = .6; MATS[h] = m
    return MATS[h]

def part(name, kind, pivot, at, scale, col, rot=(0, 0, 0), sub=0, smooth=True):
    """A shape whose geometry sits at world position `at`, moving with `pivot` (an empty)."""
    if kind == 'sphere': bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1)
    elif kind == 'cyl': bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=1, depth=2)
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
    for s in (-1, 1):  # legs: wide black cropped trousers, ankles, pointed shoes
        hip = empty(f'{name}_hip{s}', V(s * .09, 0, .95), root); P[f'hip{s}'] = hip
        part(f'{name}_trouser{s}', 'cyl', hip, V(s * .095, 0, .57), (.095, .1, .39), BLACK)
        part(f'{name}_hem{s}', 'cyl', hip, V(s * .095, 0, .19), (.1, .105, .015), BLACK)
        part(f'{name}_ankle{s}', 'cyl', hip, V(s * .095, 0, .11), (.032, .032, .07), SKIN)
        part(f'{name}_shoe{s}', 'sphere', hip, V(s * .095, -.04, .035), (.045, .12, .03), BLACK)
        part(f'{name}_heel{s}', 'cube', hip, V(s * .095, .05, .03), (.012, .012, .03), BLACK)
    body = empty(f'{name}_body', V(0, 0, .95), root); P['body'] = body
    part(f'{name}_hips', 'cube', body, V(0, 0, .97), (.19, .11, .08), BLACK, sub=2)
    part(f'{name}_blazer', 'cube', body, V(0, 0, 1.13), (.235, .13, .4), BEIGE, sub=2)
    part(f'{name}_shirt', 'cube', body, V(0, -.11, 1.33), (.06, .03, .16), GREEN, sub=1)
    for s in (-1, 1):
        part(f'{name}_lapel{s}', 'cube', body, V(s * .075, -.122, 1.33), (.028, .015, .13), BEIGE_D, rot=(0, s * -.35, 0), sub=1)
        part(f'{name}_pocket{s}', 'cube', body, V(s * .12, -.128, .96), (.05, .01, .006), BEIGE_D)
    part(f'{name}_btn', 'sphere', body, V(0, -.132, 1.1), (.012, .006, .012), BROWN)
    part(f'{name}_brooch', 'sphere', body, V(.13, -.128, 1.36), (.012, .006, .012), '#d4a72c')
    part(f'{name}_neck', 'cyl', body, V(0, 0, 1.53), (.048, .048, .05), GREEN)
    for s in (-1, 1):  # arms hang from the shoulders
        sh = empty(f'{name}_sh{s}', V(s * .22, 0, 1.45), body); P[f'arm{s}'] = sh
        part(f'{name}_cap{s}', 'sphere', sh, V(s * .195, 0, 1.415), (.05, .06, .045), BEIGE)
        part(f'{name}_sleeve{s}', 'cyl', sh, V(s * .215, 0, 1.17), (.045, .047, .26), BEIGE)
        part(f'{name}_cuff{s}', 'cyl', sh, V(s * .215, 0, .91), (.04, .042, .015), GREEN)
        part(f'{name}_hand{s}', 'sphere', sh, V(s * .215, 0, .85), (.026, .02, .05), SKIN)
    head = empty(f'{name}_head', V(0, 0, 1.56), body); P['head'] = head
    part(f'{name}_face', 'sphere', head, V(0, 0, 1.67), (.1, .105, .125), SKIN)
    part(f'{name}_hair', 'sphere', head, V(0, .025, 1.705), (.108, .1, .108), BLACK)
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
    s = sc.display.shading; s.light = 'FLAT'; s.color_type = 'MATERIAL'
    s.show_object_outline = True; s.object_outline_color = (.05, .04, .06); s.show_shadows = False
    s.show_cavity = True; s.cavity_type = 'WORLD'; s.curvature_ridge_factor = .6
    sc.display.shadow_focus = .1; sc.display.render_aa = '8'
    sc.view_settings.view_transform = 'Standard'
