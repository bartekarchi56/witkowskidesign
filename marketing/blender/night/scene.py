# The night look: a real-looking car, wet ground, neon and rain. Not toys.
#   /opt/bpy5/bin/python scene.py SHOT ... --at 1 OUTDIR [--pct 60] [--samples 64]
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..', 'toykit'), os.path.join(H, '..', 'carwash')]
from wash import *; from mathutils import Matrix
ICE, BLU, AMB, RED_ = '#BFD4FF', '#3B52FF', '#FFB066', '#FF1E1E'
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; return m, nt, nt.nodes['Principled BSDF'], lambda k: nt.nodes.new('ShaderNode' + k), nt.links.new
def glow(c, e): m = mat('#000000', .5, emit=0.).copy(); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = lin(c); b.inputs['Emission Strength'].default_value = e; return m
def asphalt():
    """wet asphalt: grain, and puddles that mirror"""
    m, nt, b, N, L = nodes('asphalt'); tc, big_n, fine, r, bump_, mr, bc = N('TexCoord'), N('TexNoise'), N('TexNoise'), N('MapRange'), N('Bump'), N('MapRange'), N('MapRange')
    big_n.inputs['Scale'].default_value = .42; big_n.inputs['Detail'].default_value = 5; fine.inputs['Scale'].default_value = 55; fine.inputs['Detail'].default_value = 4
    for q in (big_n, fine): L(tc.outputs['Object'], q.inputs['Vector'])
    L(big_n.outputs['Fac'], r.inputs[0]); r.inputs['From Min'].default_value = .46; r.inputs['From Max'].default_value = .6; r.inputs['To Min'].default_value = .035; r.inputs['To Max'].default_value = .3; L(r.outputs[0], b.inputs['Roughness'])
    L(big_n.outputs['Fac'], mr.inputs[0]); mr.inputs['From Min'].default_value = .48; mr.inputs['From Max'].default_value = .62; mr.inputs['To Min'].default_value = .015; mr.inputs['To Max'].default_value = .4; L(mr.outputs[0], bump_.inputs['Strength']); bump_.inputs['Distance'].default_value = .012; L(fine.outputs['Fac'], bump_.inputs['Height']); L(bump_.outputs[0], b.inputs['Normal'])
    b.inputs['Base Color'].default_value = lin('#16181D'); b.inputs['Specular IOR Level'].default_value = .7; return m
def car(loc=(0, 0, 0), turn=0, paint='#101C9E', lights=1., brake=0.):
    """turn 0 looks at the camera. CarConcept (Khronos glTF sample, CC BY 4.0, from a public domain model by Unity Fan); logos taken off"""
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(H, 'models', 'CarConcept.glb')); new = [o for o in bpy.data.objects if o not in old]; e = empty((0, 0, 0))
    for o in new:
        if o.name.startswith(('License', 'InteriorSteeringEmblem')): o.hide_render = True
        if o.parent is None: o.parent = e
        for s in getattr(o, 'material_slots', ()):
            n = s.material.name; p = s.material.node_tree.nodes.get('Principled BSDF')
            if p is None: continue
            def flat(c, **k):
                for i in ('Base Color',) + (() if 'keep' in k else ('Normal',)):
                    for l in list(p.inputs[i].links): s.material.node_tree.links.remove(l)
                p.inputs['Base Color'].default_value = lin(c)
            if n.startswith('Paint 1'): flat(paint); p.inputs['Metallic'].default_value = .55; p.inputs['Roughness'].default_value = .28; p.inputs['Coat Weight'].default_value = 1.; p.inputs['Coat Roughness'].default_value = .03
            if n.startswith('Paint 2'): flat('#0A0B10'); p.inputs['Metallic'].default_value = .3; p.inputs['Roughness'].default_value = .3; p.inputs['Coat Weight'].default_value = 1.
            if n.startswith(('Headlight', 'Brakelight', 'Signallight')):
                v, c = (30 * lights, '#EAF1FF') if n[0] == 'H' else (4 + 26 * brake, RED_) if n[0] == 'B' else (1.5, '#FF6A1E')
                for l in list(p.inputs['Emission Color'].links): s.material.node_tree.links.remove(l)
                p.inputs['Emission Color'].default_value = lin(c); p.inputs['Emission Strength'].default_value = v
            if n.startswith(('Rim', 'Disc')): 
                for l in list(p.inputs['Base Color'].links): s.material.node_tree.links.remove(l)
                p.inputs['Base Color'].default_value = lin('#3A3D45')
    bpy.context.view_layer.update(); low = min((o.matrix_world @ v.co).z for o in new if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.startswith('Tire') for v in o.data.vertices); e.location = V(loc) - V((0, 0, low + .008)); e.rotation_euler = (0, 0, R(turn)); M_ = Matrix.Translation(e.location) @ Matrix.Rotation(R(turn), 4, 'Z')
    if lights:
        for x in (-.62, .62): spot(M_ @ V((x, -2.42, .62)), M_ @ V((x * 1.3, -14, -.1)), 150 * lights, '#E6EEFF', 52, .7, .12)
    if brake: area(M_ @ V((0, 2.05, .95)), M_ @ V((0, 6, .2)), 1.1, 60 * brake, RED_, .25)
    return e
def noshine(k):
    """a light that lights, but is not mirrored as a white bar in the puddles"""
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'AREA' and o.get('ns') is None: o.visible_glossy = k; o['ns'] = 1
def building(x, on=1., name='WASHBERRY', c=BLU, warm=ICE, depth=11., y=3.5):
    """the wash: a dark box with a lit tunnel, light arches inside and a neon sign"""
    wall = mat('#14161D', .55, bump=.1, bscale=6); metal = mat('#2A2D36', .3, .8); W, Z = 2.5, 3.1
    for a, b in ((-5.2, -W), (W, 5.2)): box((b - a, depth, 4.6), (x + (a + b) / 2, y + depth / 2, 2.3), wall, .03)
    box((10.4, depth, 1.6), (x, y + depth / 2, 3.9), wall, .03); box((10.7, .35, .28), (x, y - .1, 4.72), metal, .04)
    tile = mat('#C9D2E2', .18, coat=.4)
    for s in (-1, 1): box((.06, depth, Z), (x + s * (W - .02), y + depth / 2, Z / 2), tile, 0); [box((.1, .025, Z), (x + s * (W - .05), y + .6 + 1.1 * i, Z / 2), mat('#5B6478', .5), 0) for i in range(int(depth / 1.1))]
    box((5, .1, Z), (x, y + depth, Z / 2), mat('#0A0B12', .6), 0)
    g, g2 = glow(warm, 3.6 * on), glow(c, 9 * on)
    for i in range(4):                                                         # arches of light, one behind the other
        Y = y + .25 + i * 2.5; m = g2 if i % 2 == 0 else g
        for s in (-1, 1): box((.07, .07, Z - .25), (x + s * (W - .16), Y, (Z - .25) / 2), m, .02)
        box((2 * W - .25, .07, .07), (x, Y, Z - .22), m, .02)
        if on: area((x, Y, Z - .35), (x, Y, 0), 3.4, 20 * on, c if i % 2 == 0 else warm, .3)
    k = bpy.data.curves.new('sign', 'FONT'); k.body = name; k.font = bpy.data.fonts.load(os.path.join(H, '..', 'toykit', 'fonts', 'archivo-800-wide.ttf'), check_existing=True); k.size = .5; k.extrude = .012; k.align_x = k.align_y = 'CENTER'; k.space_character = 1.06
    k.materials.append(glow('#E6ECFF', 3.2 * on) if on else mat('#3A3D48', .5)); t = bpy.data.objects.new('sign', k); bpy.context.collection.objects.link(t); t.location = (x, y - .09, 3.88); t.rotation_euler = (pi / 2, 0, 0); box((4.9, .06, .92), (x, y - .03, 3.88), mat('#0B0C12', .35, coat=.5), .02)
    if on: area((x, y - .6, 3.86), (x, y - 6, 1.0), 5, 12 * on, '#AFC0FF', .5)
    noshine(False); return g, g2
def rim(loc, turn=0, k=1.):
    """long soft strips above and beside the car: they draw its outline on the paint"""
    M_ = Matrix.Translation(V(loc)) @ Matrix.Rotation(R(turn), 4, 'Z')
    for p, q, s, e, c, sy in (((-3.4, -3.2, 2.6), (0, -.8, .6), 3.6, 95, '#DCE6FF', .25), ((3.2, -1., 2.9), (0, 0, .7), 3.4, 70, '#FFC48A', .2), ((0, -1.0, 4.2), (0, -.6, .7), 2.6, 60, '#E8EEFF', .16)): area(M_ @ V(p), M_ @ V(q), s, e * .42 * k, c, sy)
def brushes(x, y, c='#1B2BE0', a=0.):
    for s in (-1, 1): b = brush(2.7, .55, c, '#AEBBFF', n=34, tw=.8); b.location = (x + s * 1.72, y, .1); b.rotation_euler = (0, 0, a * s)
def night(haze=0, lamps=True, fill=1.):
    box((90, 90, .2), (0, 10, -.1), asphalt(), 0); world('#0A1030', .22 * fill); rn = random.Random(7)
    for i in range(16):                                                        # the town far behind: dark blocks, a few windows
        x = -34 + 4.6 * i; h = rn.uniform(7, 17); box((4.4, 4, h), (x, 32 + rn.uniform(-2, 3), h / 2), mat('#0B0D16', .9), 0)
        for k in range(int(h * 1.2)):
            if rn.random() < .3: box((.5, .05, .7), (x + rn.choice((-1.3, 0, 1.3)), 29.3, 1.5 + k * .8), glow(rn.choice((AMB, AMB, '#9FB6FF')), rn.uniform(.5, 2.2)), 0)
    if haze: 
        m = bpy.data.materials.new('haze'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o, v = nt.nodes.new('ShaderNodeOutputMaterial'), nt.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value = haze; v.inputs['Color'].default_value = lin('#C8D4FF'); nt.links.new(v.outputs[0], o.inputs['Volume']); box((60, 50, 12), (0, 8, 6), m, 0)
def rain(n=420, seed=2, x=(-6, 6), y=(-9, 4), z=(0, 7)):
    m = mat('#DDE8FF', .05, coat=1.).copy(); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value = .38; q = random.Random(seed); me = None
    for i in range(n): o = cyl(.0035, q.uniform(.16, .34), (q.uniform(*x), q.uniform(*y), q.uniform(*z)), m, 0, (R(3), R(4), 0), v=6)
def shoot(pos, aim, fov=34, foc=None, f=2.8): camera(0, 0, fov, fstop=f, keys=[(0, pos, aim, foc or aim)])
@shot
def wash():
    """the car stands in front of the lit tunnel, headlights on, the wash mirrored in the wet ground"""
    night(); building(0); brushes(0, 6.4, a=.3); car((-.1, -.2, 0), 30); rim((-.1, -.2, 0), 30); rain(y=(-9, 2)); shoot((-1.3, -14.2, .95), (.02, 0, 1.45), 45, (0, -1.6, .8), 5.6)
@shot
def leaves():
    """the best customer drives away, only the brake lights are left"""
    night(); building(-1.0, .8); brushes(-1., 6.4); car((.1, -3.4, 0), 203, '#14161C', 1., 1.); rim((.1, -3.4, 0), 23, 1.); rain(seed=5, y=(-9, 2)); shoot((-.9, -15.2, .9), (.05, 0, 1.5), 45, (.3, -5, .9), 5.6)
@shot
def bay():
    """inside the tunnel, brushes turning, water in the light"""
    night(); building(0); brushes(0, 5.1, a=.6); brushes(0, 9.6, a=.2); car((0, 7.4, 0), 0, '#101C9E'); rim((0, 7.4, 0), 0, .6); rain(700, 9, (-2.3, 2.3), (1, 9), (0, 3)); shoot((-.75, -3.4, .75), (.0, 4.2, 1.2), 50, (0, 5.0, .8), 4)
def SEVEN():
    im = S._base().copy(); c = S._card('wash', 7); im.paste(c, (60, 370), c); return im
@shot
def phone_():
    """the card in the phone, on the wet bonnet, the wash out of focus behind"""
    night(); building(0); brushes(0, 6.4); car((-.9, .6, 0), 28); rim((-.9, .6, 0), 28); rain(160, 4, (-2, 2), (-6, 0), (0, 3))
    p = group(phone(lambda t: SEVEN(), .8), (.1, -4.9, 1.34), (R(-7), 0, R(-9)), .9); shoot((-.12, -7.5, 1.3), (.08, -4.6, 1.36), 46, (.1, -4.95, 1.34), 2.)
SHOTS['phone'] = SHOTS.pop('phone_')
if __name__ == '__main__': main()
