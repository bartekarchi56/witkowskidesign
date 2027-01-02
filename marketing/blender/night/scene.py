# "If I opened a car wash", the night film: a real-looking car, wet ground, neon. No people, no toys. Rain and camera finish are added by grade.py.
#   /opt/bpy5/bin/python scene.py SHOT ... [--at .5,1 OUTDIR] [--pct 50] [--samples 20] [--from N --to N]      (OPEN=drove|paper for the other openings)
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..', 'toykit'), os.path.join(H, '..', 'carwash')]
from wash import *; from mathutils import Matrix; import cut, stage
ICE, BLU, AMB, RED_, GOLD = '#BFD4FF', '#3B52FF', '#FFB066', '#FF1E1E', '#FFB84A'
lin01 = lambda t, a, b: max(0., min(1., (t - a) / (b - a))); pulse = lambda t, t0, k=7.: math.exp(-k * (t - t0)) if t >= t0 else 0.
def flick(t, t0):
    """a neon tube that catches: two short blinks, then on"""
    u = t - t0; return 0. if u < 0 else (.8 if u < .05 else .05 if u < .11 else .9 if u < .15 else .15 if u < .21 else 1.)
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; return m, nt, nt.nodes['Principled BSDF'], lambda k: nt.nodes.new('ShaderNode' + k), nt.links.new
def glow(c, e): m = mat('#000000', .5, emit=0.).copy(); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = lin(c); b.inputs['Emission Strength'].default_value = e; return m
def setglow(m, e, c=None):
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Strength'].default_value = e; STATE[m.name] = round(e, 3)
    if c: b.inputs['Emission Color'].default_value = lin(c)
def asphalt():
    """wet asphalt: grain, and puddles that mirror"""
    m, nt, b, N, L = nodes('asphalt'); tc, big_n, fine, r, bump_, mr, bc = N('TexCoord'), N('TexNoise'), N('TexNoise'), N('MapRange'), N('Bump'), N('MapRange'), N('MapRange')
    big_n.inputs['Scale'].default_value = .42; big_n.inputs['Detail'].default_value = 5; fine.inputs['Scale'].default_value = 55; fine.inputs['Detail'].default_value = 4
    for q in (big_n, fine): L(tc.outputs['Object'], q.inputs['Vector'])
    L(big_n.outputs['Fac'], r.inputs[0]); r.inputs['From Min'].default_value = .46; r.inputs['From Max'].default_value = .6; r.inputs['To Min'].default_value = .035; r.inputs['To Max'].default_value = .3; L(r.outputs[0], b.inputs['Roughness'])
    L(big_n.outputs['Fac'], mr.inputs[0]); mr.inputs['From Min'].default_value = .48; mr.inputs['From Max'].default_value = .62; mr.inputs['To Min'].default_value = .015; mr.inputs['To Max'].default_value = .4; L(mr.outputs[0], bump_.inputs['Strength']); bump_.inputs['Distance'].default_value = .012; L(fine.outputs['Fac'], bump_.inputs['Height']); L(bump_.outputs[0], b.inputs['Normal'])
    rp, b2 = N('TexNoise'), N('Bump'); rp.noise_dimensions = '4D'; rp.inputs['Scale'].default_value = 7; rp.inputs['Detail'].default_value = 1; L(tc.outputs['Object'], rp.inputs['Vector']); b2.inputs['Strength'].default_value = .05; b2.inputs['Distance'].default_value = .03; L(rp.outputs['Fac'], b2.inputs['Height']); L(bump_.outputs[0], b2.inputs['Normal']); L(b2.outputs[0], b.inputs['Normal'])
    def f(t): rp.inputs['W'].default_value = t * 1.6; STATE['w'] = round(t, 3)
    UPD.append(f)
    b.inputs['Base Color'].default_value = lin('#16181D'); b.inputs['Specular IOR Level'].default_value = .7; return m
class Car_:
    """turn 0 looks at the camera (-y). CarConcept (Khronos glTF sample, CC BY 4.0, from a public domain model by Unity Fan), logos taken off"""
    def __init__(p, paint='#101C9E', metal=.55):
        old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(H, 'models', 'CarConcept.glb')); new = [o for o in bpy.data.objects if o not in old]; p.e = empty((0, 0, 0)); p.wh = []; p.hl, p.bl = [], []; done = set()
        for o in new:
            if o.name.startswith(('License', 'InteriorSteeringEmblem')): o.hide_render = True
            if o.parent is None: o.parent = p.e
            if o.type == 'EMPTY' and o.name.startswith('Wheel'): o.rotation_mode = 'XYZ'; p.wh.append((o, 'Front' in o.name))
            for s in getattr(o, 'material_slots', ()):
                n = s.material.name; q = s.material.node_tree.nodes.get('Principled BSDF')
                if q is None or n in done: continue
                done.add(n); I = q.inputs; lk = s.material.node_tree.links
                def cutl(*ks):
                    for k in ks:
                        for l in list(I[k].links): lk.remove(l)
                if n.startswith('Paint 1'): cutl('Base Color', 'Normal', 'Metallic', 'Roughness'); I['Base Color'].default_value = lin(paint); I['Metallic'].default_value = metal; I['Roughness'].default_value = .28; I['Coat Weight'].default_value = 1.; I['Coat Roughness'].default_value = .03
                if n.startswith('Paint 2'): cutl('Base Color', 'Normal'); I['Base Color'].default_value = lin('#0A0B10'); I['Metallic'].default_value = .3; I['Roughness'].default_value = .3; I['Coat Weight'].default_value = 1.
                if n.startswith(('Headlight', 'Brakelight', 'Signallight')):
                    cutl('Emission Color', 'Emission Strength'); I['Emission Color'].default_value = lin('#EAF1FF' if n[0] == 'H' else RED_ if n[0] == 'B' else '#FF6A1E'); I['Emission Strength'].default_value = 1.; (p.hl if n[0] == 'H' else p.bl if n[0] == 'B' else []).append(s.material)
                if n.startswith(('Rim', 'Disc')): cutl('Base Color'); I['Base Color'].default_value = lin('#3A3D45')
        p.sp = [spot((x, -2.42, .62), (x * 1.3, -14, -.1), 150, '#E6EEFF', 52, .7, .12) for x in (-.62, .62)]; p.br = area((0, 2.05, .95), (0, 6, .2), 1.1, 60, RED_, .25)
        for l in p.sp + [p.br]: l.parent = p.e
        p.light(1, 0); p.at(0, 0)
    def light(p, h, b):
        for m in p.hl: setglow(m, 19 * h)
        for m in p.bl: setglow(m, 2.5 * min(1, h) + 26 * b)
        for l in p.sp: l.data.energy = 1500 * h
        p.br.data.energy = 600 * b
    def at(p, x, y, turn=0, roll=0., steer=0, z=0., nod=0.):
        """roll: metres driven"""
        p.e.location = (x, y, .003 + z); p.e.rotation_euler = (R(nod), 0, R(turn))
        for o, f in p.wh: o.rotation_euler = (roll / .385, 0, R(steer) if f else 0)
class Wash:
    """a dark box with a lit tunnel, arches of light inside and a neon sign"""
    def __init__(p, x=0, y=3.5, name='WASHBERRY', c=BLU, warm=ICE, depth=11., arches=4, sign='#E6ECFF'):
        p.x, p.y = x, y; wall = mat('#14161D', .55, bump=.1, bscale=6); metal = mat('#2A2D36', .3, .8); W, Z = 2.5, 3.1
        for a, b in ((-5.2, -W), (W, 5.2)): box((b - a, depth, 4.6), (x + (a + b) / 2, y + depth / 2, 2.3), wall, .03)
        box((10.4, depth, 1.6), (x, y + depth / 2, 3.9), wall, .03); box((10.7, .35, .28), (x, y - .1, 4.72), metal, .04); tile = mat('#C9D2E2', .18, coat=.4)
        for s in (-1, 1): box((.06, depth, Z), (x + s * (W - .02), y + depth / 2, Z / 2), tile, 0); [box((.1, .025, Z), (x + s * (W - .05), y + .6 + 1.1 * i, Z / 2), mat('#5B6478', .5), 0) for i in range(int(depth / 1.1))]
        box((5, .1, Z), (x, y + depth, Z / 2), mat('#0A0B12', .6), 0); p.arch = []; old = set(bpy.data.objects)
        for i in range(arches):
            Y = y + .25 + i * 2.5; k = i % 2 == 0; m = glow(c if k else warm, 1)
            for s in (-1, 1): box((.07, .07, Z - .25), (x + s * (W - .16), Y, (Z - .25) / 2), m, .02)
            box((2 * W - .25, .07, .07), (x, Y, Z - .22), m, .02); p.arch.append((m, 9. if k else 3.6, area((x, Y, Z - .35), (x, Y, 0), 3.4, 20, c if k else warm, .3)))
        k = bpy.data.curves.new('sign', 'FONT'); k.body = name; k.font = bpy.data.fonts.load(os.path.join(H, '..', 'toykit', 'fonts', 'archivo-800-wide.ttf'), check_existing=True); k.size = .5; k.extrude = .012; k.align_x = k.align_y = 'CENTER'; k.space_character = 1.06
        p.sm = glow(sign, 3.2); k.materials.append(p.sm); t = bpy.data.objects.new('sign', k); bpy.context.collection.objects.link(t); t.location = (x, y - .09, 3.88); t.rotation_euler = (pi / 2, 0, 0); box((4.9, .06, .92), (x, y - .03, 3.88), mat('#0B0C12', .35, coat=.5), .02); p.sl = area((x, y - .6, 3.86), (x, y - 6, 1.0), 5, 12, sign, .5)
        for o in bpy.data.objects:
            if o not in old and o.type == 'LIGHT': o.visible_glossy = False
        p.on(1)
    def on(p, sign=1., *arch):
        """how bright: the sign, then each arch from the door inwards (the last value counts for the rest)"""
        setglow(p.sm, 3.2 * sign + .02); p.sl.data.energy = 120 * sign; arch = arch or (sign,)
        for i, (m, e, l) in enumerate(p.arch): k = arch[min(i, len(arch) - 1)]; setglow(m, e * k + .01); l.data.energy = 200 * k
    def tint(p, c, warm):
        for i, (m, e, l) in enumerate(p.arch): q = c if i % 2 == 0 else warm; setglow(m, e, q); l.data.color = lin(q)[:3]
def strips(e=None, loc=(0, 0, 0), turn=0, k=1.):
    """long soft strips above and beside the car: they draw its outline on the paint"""
    M_ = Matrix.Translation(V(loc)) @ Matrix.Rotation(R(turn), 4, 'Z'); o = []
    for p, q, s, w_, c, sy in (((-3.4, -3.2, 2.6), (0, -.8, .6), 3.6, 40, '#DCE6FF', .25), ((3.2, -1., 2.9), (0, 0, .7), 3.4, 30, '#FFC48A', .2), ((0, -1.0, 4.2), (0, -.6, .7), 2.6, 25, '#E8EEFF', .16)): o.append(area(M_ @ V(p), M_ @ V(q), s, w_ * k, c, sy))
    for l in o if e else (): l.parent = e
    if e:                                                                      # only the car sees them: no white shapes in the puddles
        q = bpy.data.collections.new('only'); [q.objects.link(m) for m in e.children_recursive if m.type == 'MESH']
        for l in o: l.light_linking.receiver_collection = q
    return o
class Brushes:
    def __init__(p, x, *ys):
        p.b = []
        for y in ys:
            for s in (-1, 1): b = brush(2.7, .55, '#1B2BE0', '#AEBBFF', n=34, tw=.8); b.location = (x + s * 1.72, y, .1); p.b.append((b, s))
    def at(p, a):
        for b, s in p.b: b.rotation_euler = (0, 0, a * s)
def night(fill=1., town=True, seed=7, ty=32):
    box((90, 90, .2), (0, 10, -.1), asphalt(), 0); world('#0A1030', .22 * fill); rn = random.Random(seed)
    for i in range(16 if town else 0):                                         # the town far behind: dark blocks, a few windows
        x = -34 + 4.6 * i; h = rn.uniform(7, 17); box((4.4, 4, h), (x, ty + rn.uniform(-2, 3), h / 2), mat('#0B0D16', .9), 0)
        for k in range(int(h * 1.2)):
            if rn.random() < .3: box((.5, .05, .7), (x + rn.choice((-1.3, 0, 1.3)), ty - 2.7, 1.5 + k * .8), glow(rn.choice((AMB, AMB, '#9FB6FF')), rn.uniform(.5, 2.2)), 0)
def cam(n, a, b, aim, aim2=None, foc=None, lens=46, f=4., shake=0.):
    camera(a, aim, lens, fstop=f)
    def g(t): dolly(t, n, a, b, aim, aim2, foc() if callable(foc) else foc)
    UPD.append(g)
# --- the card on the phone
def px(x, y): return ((x / 1080 - .5) * .7, (.5 - y / 2250) * 1.52)
def wallet(im_): im = S._base().copy(); im.paste(im_, (60, 370), im_); return im
class Phone_:
    """a phone standing in the air in front of the wash; the camera frames card pixels: at(px point, height seen in metres)"""
    def __init__(p, fn, loc=(0, -5, 1.4), turn=-7, tilt=-4, emit=.85): p.o = group(phone(fn, emit), loc, (R(tilt), 0, R(turn))); p.loc = V(loc)
    def view(p, n, a, ha, b, hb, lens=46, f=2.8, side=(-.12, -.05), y0=.56):
        """a, b: screen pixels that sit at y0 of the picture's height at the start and the end"""
        def key(q, h): x, z = px(*q); d = h * lens / 36; t = p.loc + V((x, 0, z + (y0 - .5) * h)); return t + V((side[0] * d, -d, side[1] * d)), t
        (A, ta), (B, tb) = key(a, ha), key(b, hb); cam(n, tuple(A), tuple(B), tuple(ta), tuple(tb), lambda: tuple(p.loc + V((0, -.05, 0))), lens, f)
def back(power=1.):
    """what is soft behind the phone: the wash, the car, its lights"""
    night(); k = Wash(); k.on(power); b = Brushes(0, 6.4); c = Car_(); c.at(-1.0, .6, 28); strips(c.e); UPD.append(lambda t: b.at(t * 3)); return k, c

# --- three openings
@shot
def story():
    """dark. the sign catches, the arches run inwards, the car rolls out to us"""
    n = dur('story'); night(); k = Wash(); b = Brushes(0, 6.4); c = Car_(); strips(c.e, k=.9); o = .3
    def f(t):
        k.on(.55 + .45 * flick(t, .1), *[max(.1 * (i == 0), flick(t, .12 + .17 * i)) for i in range(4)]); b.at(t * 4); u = eo((t - .55) / 2.5, 2.4); y = 10.5 - 11.4 * u; tr = 30 * io((t - 1.35) / 1.5); c.at(-.1 - .25 * io((t - 1.2) / 1.6), y, tr, -11.4 * u, -14 * math.sin(pi * lin01(t, 1.2, 2.9))); c.light(.15 + .85 * flick(t, .6) + 1.1 * pulse(t, 2.9, 5), 0)
    UPD.append(f); cam(n, (-1.9, -13.2, .8), (-1.25, -14.3, .95), (.02, 0, 1.5), (.02, 0, 1.45), (-.1, -2, .8), 45, 5.6)
@shot
def drove():
    """our customer, seen from our own door: away from us, across the road, into the other place"""
    n = dur('drove'); night(seed=4, ty=36); o = Wash(1.2, 17, 'CAR WASH', '#FF6A2B', '#FFD9A8', sign='#FFE3C4'); c = Car_('#14161C', .4); s = strips(c.e, k=.9); our = area((-4.5, -12, 3.4), (-1, -3, 0), 4, 90, BLU, 1.); area((4, -13, 3.2), (1, -4, .5), 3, 40, ICE, .6)
    def f(t): o.on(1); u = lin01(t, -.35, n + .6); v = u * u * (2.2 - 1.2 * u); y = -5.4 + 19 * v; c.at(-.5 + 1.7 * io(u), y, 180 - 9 * math.sin(pi * io(u)), -19 * v, 5 * math.cos(pi * u), nod=.8 * (1 - u)); c.light(1, pulse(max(t, 0), 0, 5) + .7 * io((t - 1.9) / .25))
    UPD.append(f); cam(n, (-1.0, -12.6, .8), (-.75, -11.4, 1.0), (.1, 0, 1.5), (.75, 4, 1.95), lambda: tuple(c.e.location + V((0, -1.5, .8))), 45, 5.6)
def papercard(wet):
    """a paper stamp card, 1050 x 640; wet: the ink runs"""
    im = Image.new('RGB', (1050, 640), '#EFE6D2'); d = ImageDraw.Draw(im); F = lambda z: ImageFont.truetype(os.path.join(H, '..', 'toykit', 'fonts/archivo-800-wide.ttf'), z); d.rectangle((26, 26, 1023, 613), outline='#2A2F55', width=6); d.text((70, 62), 'CAR WASH', font=F(74), fill='#2A2F55'); d.text((70, 150), '10th wash free', font=F(38), fill='#2A2F55')
    for i in range(10):
        x, y = 145 + 190 * (i % 5), 310 + 185 * (i // 5); d.ellipse((x - 74, y - 74, x + 74, y + 74), outline='#2A2F55', width=5)
        if i < 7: q = Image.new('RGBA', (150, 150), (0, 0, 0, 0)); e = ImageDraw.Draw(q); e.ellipse((8, 8, 142, 142), fill=(46, 64, 190, 235)); ui.icon(e, 'car', 75, 75, 62, '#EFE6D2', '#2E40BE'); q = q.rotate((i * 37) % 50 - 25, Image.BICUBIC); im.paste(q, (x - 75, y - 75), q)
    if wet:
        from PIL import ImageFilter, ImageChops; g = im.filter(ImageFilter.GaussianBlur(15)); m = Image.new('RGB', im.size, '#B9AE9A')
        for k in range(9): g = Image.blend(g, ImageChops.offset(g, 3 * k, 7 * k), .3)
        im = ImageChops.multiply(Image.blend(im.filter(ImageFilter.GaussianBlur(4)), g, .72), m)
    im.save(f'{TEX_}/paper{int(wet)}.png'); return f'paper{int(wet)}'
def sheet(tex, w, h, amp, seed, rough):
    """a thin, creased sheet"""
    me = bpy.data.meshes.new('sheet'); nx, ny = 60, 38; rn = random.Random(seed); cr = [(rn.uniform(0, pi), rn.uniform(-.6, .6), rn.uniform(.4, 1)) for _ in range(9)]; vs, fs = [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = (i / nx - .5) * w, (j / ny - .5) * h; z = sum(a * abs(math.sin((x * math.cos(q) + y * math.sin(q)) / w * 5 + o * 6)) for q, o, a in cr) * amp / 9 + .006; vs.append((x, y, z))
    for j in range(ny):
        for i in range(nx): a = j * (nx + 1) + i; fs.append((a, a + 1, a + nx + 2, a + nx + 1))
    me.from_pydata(vs, [], fs); uv = me.uv_layers.new(); 
    for l in me.loops: i = l.vertex_index; uv.data[l.index].uv = ((i % (nx + 1)) / nx, (i // (nx + 1)) / ny)
    for p in me.polygons: p.use_smooth = True
    m = pic(tex, paper=True, rough=rough); me.materials.append(m); o = bpy.data.objects.new('sheet', me); bpy.context.collection.objects.link(o); return o
@shot
def paper():
    """a paper card on the wet ground. a wheel. no card"""
    n = dur('paper'); night(); k = Wash(y=6.5); c = Car_(); strips(c.e, k=1.1); P = [sheet(papercard(0), .46, .28, .03, 3, .6), sheet(papercard(1), .46, .28, .11, 8, .16)]; hit = at('survive') + .02; X = -.06; cl = area((-.9, -3.9, 1.3), (X, -3.0, 0), .5, .9, ICE, .3)
    for o in P: o.location = (X, -3.0, .004); o.rotation_euler = (0, 0, R(-9))
    D = []; rn = random.Random(3); wm = mat('#CFE0FF', .03, coat=1.).copy(); wm.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = .9
    for i in range(150): D.append((ball(rn.uniform(.004, .013), (0, 0, -9), wm, (1, 1, 1), 8), rn.uniform(-1.6, 2.6), rn.uniform(-1.9, .5), rn.uniform(.8, 2.9), rn.uniform(0, .1)))
    def f(t):
        v = 4.6; x = X + v * (t - hit); c.at(x - 1.49, -2.02, 90, -v * t); c.light(1, .06); cl.data.energy = 9 + 22 * io((t - hit - .6) / .2); hide(P[0], t > hit); hide(P[1], t <= hit); q = 1 - math.exp(-5 * max(0, t - hit)); P[1].location = (X + .03 * q, -3.0 - .05 * q, .004); P[1].rotation_euler = (0, 0, R(-9 + 23 * q))
        for o, a, b, z, d in D: s = t - hit - d + .03; Z = .03 + z * s - 4.9 * s * s; o.location = (X + a * s, -3.0 + b * s, Z) if s > 0 and Z > 0 else (0, 0, -9)
    UPD.append(f); cam(n, (-.10, -4.25, .62), (-.02, -3.95, .52), (X, -2.9, .13), (X, -2.9, .12), (X, -3.0, .03), 54, 5.6)
# --- the story
@shot
def do():
    """power on: the arches light up towards us"""
    n = dur('do'); night(town=False); k = Wash(); b = Brushes(0, 5.1, 9.6)
    def f(t): k.on(1, *[flick(t, -.06 + .15 * (3 - i)) for i in range(4)]); b.at(9 * t * t)
    UPD.append(f); cam(n, (-.55, -1.6, .55), (-.3, .2, .7), (.0, 6, 1.05), (0, 7, 1.1), (0, 5, 1), 34, 5.6)
@shot
def bay():
    """through the brushes"""
    n = dur('bay'); night(town=False); k = Wash(); b = Brushes(0, 5.1, 9.6); c = Car_(); strips(c.e, k=.9)
    def f(t): k.on(1); b.at(7 * t); y = 9.0 - 3.3 * t; c.at(0, y, 0, 3.3 * t); c.light(.8, 0)
    UPD.append(f); cam(n, (-.95, -1.1, .62), (-.7, -.7, .6), (.05, 6, .95), None, lambda: tuple(c.e.location + V((0, -2.3, .7))), 34, 4)
@shot
def stamp():
    """the eighth wash, the eighth stamp"""
    n = dur('stamp'); back(); h = t_('stamp', 8) - .1; p = Phone_(S.stamps('wash', 7, [h])); p.view(n, (560, 880), 1.02, (590, 890), .78); l = area((0, -6.6, 1.7), (0, -5, 1.4), .8, 1, ICE)
    UPD.append(lambda t: setattr(l.data, 'energy', 2 + 60 * pulse(t, h + .17)))
@shot
def phone_():
    """the card slides into the Wallet and takes its colour"""
    n = dur('phone'); back(); p = Phone_(S.slide_in('wash', .02, t_('phone', 11) - .05)); p.view(n, (540, 980), 2.5, (540, 980), 2.15)
    UPD.append(lambda t: setattr(p.o, 'rotation_euler', (R(-4), 0, R(-16 + 12 * eo(t / 1.8)))))
SHOTS['phone'] = SHOTS.pop('phone_')
@shot
def free():
    """the tenth"""
    n = dur('free'); k, c = back(); h = t_('free', 18) - .05; w_ = t_('free', 19); p = Phone_(S.stamps('wash', 9, [h], w_ - .03)); p.view(n, (760, 900), .85, (540, 980), 2.3); l = area((0, -6.8, 1.9), (0, -5, 1.4), 1., 1, GOLD)
    def f(t): a = pulse(t, w_, 2.2); l.data.energy = 2 + 70 * pulse(t, h + .17) + 90 * a; k.on(1 + 1.2 * a); c.light(1 + 1.5 * a, 0)
    UPD.append(f)
@shot
def tue():
    """Tuesday: nobody"""
    n = dur('tue'); night(.7); k = Wash(); b = Brushes(0, 6.4); k.on(.5, .16); UPD.append(lambda t: k.on(.34 if .5 < t < .56 or .66 < t < .7 else .55, .15)); cam(n, (1.3, -13.4, .7), (.8, -13.6, .75), (.05, 0, 1.5), None, (0, 2, 1), 45, 5.6)
@shot
def double():
    """two big tubes: times two"""
    n = dur('double'); night(); k = Wash(); b = Brushes(0, 6.4); h = t_('double', 22) - .02; h2 = t_('double', 23) - .02; f_ = bpy.data.fonts.load(os.path.join(H, '..', 'toykit', 'fonts', 'archivo-800-wide.ttf'), check_existing=True); M_ = glow(GOLD, 1); L = area((0, .6, 1.6), (0, -8, .4), 2.6, 1, GOLD, 1.4); L.visible_glossy = False
    q = bpy.data.curves.new('x2', 'FONT'); q.body = '2x'; q.font = f_; q.size = 2.3; q.align_x = q.align_y = 'CENTER'; q.fill_mode = 'NONE'; q.bevel_depth = .045; q.bevel_resolution = 3; q.materials.append(M_); o = bpy.data.objects.new('x2', q); bpy.context.collection.objects.link(o); o.location = (0, 1.4, 1.35); o.rotation_euler = (pi / 2, 0, 0)
    def f(t): g = flick(t, h) * .55 + .6 * (t > h2) + 1.2 * pulse(t, h2, 6); setglow(M_, 7 * g + .02); L.data.energy = 900 * g; k.on(.7, .5 + .5 * (t > h2)); b.at(3 * t)
    UPD.append(f); cam(n, (-1.5, -11.6, .6), (-1.1, -10.6, .7), (.0, 0, 1.35), None, (0, 1.4, 1.3), 45, 5.6)
@shot
def weeks():
    """a car that has not moved for weeks, one street lamp"""
    n = dur('weeks'); night(.8, seed=11, ty=20); c = Car_('#14161C', .4); c.at(.1, 0, -32); c.light(0, 0); l = spot((1.6, -1.2, 7), (.2, -.4, 0), 2600, '#FFB870', 50, .8, .3); area((-5, 4, 4), (0, 0, .8), 4, 90, '#7F9BFF', .5); area((-2, -4, 3.5), (0, -1, .7), 3.5, 26, '#FFD9A8', .2); cyl(.07, 7, (3.1, .8, 3.5), mat('#1A1C22', .4, .7), .01)
    UPD.append(lambda t: setattr(l.data, 'energy', 26000 * (.2 if .62 < t < .68 or .76 < t < .8 else 1))); cam(n, (-3.2, -11.2, .7), (-2.2, -11.6, .8), (.1, 0, 1.35), None, (.1, -1.5, .7), 45, 4)
@shot
def writes():
    """a dark phone, then the card speaks"""
    n = dur('writes'); night(.5, seed=11, ty=14); h = t_('writes', 29) + .02; p = Phone_(S.notify('wash', h, h - .12), (0, -5, 1.4)); p.view(n, (540, 800), 2.25, (540, 800), 1.95); l = area((-.2, -6.6, 1.9), (0, -5, 1.4), 1., 1, '#8FA8FF'); area((1.6, -4.0, 2.2), (0, -5, 1.4), .7, 14, '#FFB870', .15)
    def f(t): a = pulse(t, h, 3); l.data.energy = 1 + 30 * a; s = math.exp(-5 * max(0, t - h)) * math.sin(70 * (t - h)) * (t > h); p.o.location = (.012 * s, -5, 1.4); p.o.rotation_euler = (R(-4), R(.9 * s), R(-9 + 3 * t))
    UPD.append(f)
@shot
def friend():
    """one pair of headlights. then another"""
    n = dur('friend'); night(.9); a, b = Car_(), Car_('#8A0F1C'); strips(a.e, k=.6); strips(b.e, k=.6); h, g = t_('friend', 33) - .02, t_('friend', 36) - .04; k = Wash(0, 5.5); k.on(.8, .6)
    def f(t): u = eo((t - .1) / 1.1, 2.6); a.at(-1.4, 0, 10); b.at(1.4 + 2.6 * (1 - u), 3.6 * (1 - u) + .1, -10 - 30 * (1 - u), -4.4 * u, 12 * (1 - u)); a.light(flick(t, h) + .8 * pulse(t, h + .2, 6), 0); b.light(.6 + .5 * flick(t, g) + 1. * pulse(t, g + .2, 6), 0)
    UPD.append(f); cam(n, (-.35, -11.3, .62), (.1, -11.9, .7), (0, 0, 1.35), None, (0, -2, .7), 42, 5.6)
@shot
def both():
    """two phones, two stamps"""
    n = dur('both'); k, c = back(); h, g = t_('both', 38) - .08, t_('both', 40) - .08; A = Phone_(S.stamps('wash', 8, [h]), (-.47, -5, 1.4), 9); B = Phone_(S.stamps('wash2', 2, [g]), (.47, -5, 1.4), -9); l = area((0, -6.9, 1.8), (0, -5, 1.4), 1.2, 1, ICE)
    A.loc = V((0, -5, 1.4)); A.view(n, (540, 980), 3.5, (540, 980), 3.25, side=(0, -.05)); UPD.append(lambda t: setattr(l.data, 'energy', 3 + 60 * (pulse(t, h + .17) + pulse(t, g + .17))))
@shot
def bday():
    """birthday: the whole wash turns gold"""
    n = dur('bday'); night(); k = Wash(); b = Brushes(0, 6.4); c = Car_(); strips(c.e, k=.9); g = .12
    def f(t):
        k.tint(*((BLU, ICE) if t < g else ('#FF9A2E', '#FFE2B0'))); k.on(1, *[1 if t < g else flick(t, g + .09 * i) * 1.15 for i in range(4)]); b.at(3 * t); u = io(lin01(t, -.3, n + .3)); c.at(0, 4.6 - 4.2 * u, 0, 4.2 * u); c.light(1, 0)
    UPD.append(f); cam(n, (-1.5, -12.4, .7), (-1.1, -11.8, .8), (.0, 0, 1.45), None, lambda: tuple(c.e.location + V((0, -2.3, .7))), 45, 5.6)
@shot
def wax():
    """a strip of light runs over fresh wax"""
    n = dur('wax'); night(.8); k = Wash(0, 5.0); k.tint('#FF8A1E', '#FFC878'); c = Car_('#101C9E', .6); c.at(0, 0, 34); c.light(.5, 0); m = t_('wax', 49); L = [area((0, 0, 3), (0, 0, .7), 4.5, 60, '#FFF1D8', .16), area((0, 0, 3), (0, 0, .7), 4.5, 26, '#9DB4FF', .3)]
    def f(t):
        u = io(lin01(t, -.1, n)); k.on(.7, .55)
        for i, l in enumerate(L): x = -3.4 + 6.4 * u - 1.1 * i; l.location = (x, -2.2 + .5 * i, 2.5); l.rotation_euler = (V((x * .35, -.8, .6)) - l.location).to_track_quat('-Z', 'Y').to_euler(); l.data.energy = (600, 260)[i] * (1 + 1.6 * pulse(t, m, 5))
        c.light(.5 + .9 * flick(t, m) + pulse(t, m, 5), 0)
    UPD.append(f); cam(n, (-.4, -6.6, 1.75), (.35, -6.2, 1.35), (.45, -.9, .95), (.5, -.9, 1.0), (.75, -2.0, .75), 46, 4)
@shot
def once():
    """washed once, gone"""
    n = dur('once'); night(seed=4, ty=40); c = Car_('#14161C', .4); strips(c.e, k=.8); our = area((-4.5, -11, 3.4), (-.5, -4, 0), 4, 90, BLU, 1.); g = t_('once', 55)
    def f(t): u = lin01(t, -.4, n + .2); v = u * u * (1.6 - .6 * u); c.at(.3 + .9 * u, -4.6 + 14 * v, 184 - 6 * u, -14 * v); c.light(1, .9 * (1 - io(t / .5))); our.data.energy = 900 * (1 - .75 * io((t - g) / .2))
    UPD.append(f); cam(n, (-.9, -12.4, .75), (-.7, -12.0, .85), (.1, 0, 1.4), (.5, 4, 1.7), lambda: tuple(c.e.location + V((0, -1, .8))), 45, 5.6)
@shot
def week():
    """every week: it comes, and comes, and comes"""
    n = dur('week'); night(); k = Wash(); b = Brushes(0, 6.4); c = Car_(); strips(c.e, k=1.); T = [-.5, t_('week', 57) + .08, t_('week', 59) - .02, t_('week', 60) + .02]
    def f(t):
        i = max(j for j, a in enumerate(T) if t >= a); u = eo((t - T[i]) / .75, 2.6); k.on(1 + .9 * pulse(t, T[i], 8)); b.at(5 * t); x, tr = ((-.1, 30), (.15, -28), (-.1, 26), (0, 30))[i]; c.at(x, 3.4 - 3.6 * u, tr * io((t - T[i]) / .6 + .3), 3.6 * u, tr * -.5 * (1 - u)); c.light(1 + 1.3 * pulse(t, T[i], 6), 0)
    UPD.append(f); cam(n, (-1.2, -12.8, .75), (-1.0, -12.2, .8), (.02, 0, 1.4), None, (0, -1.5, .8), 45, 5.6)
@shot
def end():
    """our wash at night, the car in front, a lot of dark sky"""
    n = dur('end'); night(.9, ty=44); k = Wash(0, 5.5); b = Brushes(0, 8.4); c = Car_(); strips(c.e, k=.9); c.at(-.1, .6, 30); h = t_('end', 62)
    def f(t): k.on(.85 + .8 * pulse(t, h, 5)); b.at(3 * t); c.light(1 + .9 * pulse(t, h, 5), 0)
    UPD.append(f); cam(n, (-1.5, -19.5, .8), (-1.2, -18.4, .85), (.02, 0, 4.6), (.02, 0, 4.4), (-.1, -1.5, .8), 45, 5.6)
_setup = stage.setup
def setup_(*a, **k):
    """half the render time: no light tree, glowing things are found by their reflections only, fewer bounces, no car interior"""
    _setup(*a, **k); c = bpy.context.scene.cycles; c.use_light_tree = False; c.max_bounces = 4; c.glossy_bounces = 3; c.transparent_max_bounces = 5
    for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'
    for o in bpy.data.objects:
        if o.name.startswith(('Interior', 'Engine')): o.hide_render = True
stage.setup = setup_
if __name__ == '__main__': main()
