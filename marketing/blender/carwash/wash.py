# The car wash: toy cars, the arch with turning brushes, foam, bubbles, sun through the window. An invented place, WASHBERRY.
from counter import *
from studio import big, Confetti
AQUA, SUN, CORAL, PINK_, WB, CR, NV = '#7FD0E6', '#FFC93C', '#FF4F2E', '#FF8DA8', '#2B3FF5', '#FFF6E2', '#141B3C'
_slots = ui.slots
def slots(n, w, y0):
    if n != 10: return _slots(n, w, y0)
    gx = w / 5.25; r = gx * .41; return [(w / 2 + (k % 5 - 2) * gx, y0 + 40 + (k // 5) * gx * 1.12) for k in range(n)], r
_icon = ui.icon
def icon(d, kind, x, y, r, c, bg):
    if kind != 'car': return _icon(d, kind, x, y, r, c, bg)
    q = lambda *p: [(x + a * r, y + b * r) for a, b in p]
    d.rounded_rectangle((x - r * .74, y - r * .12, x + r * .74, y + r * .34), int(r * .17), fill=c); d.polygon(q((-.5, -.08), (-.3, -.52), (.27, -.52), (.5, -.08)), fill=c); d.polygon(q((-.33, -.1), (-.21, -.4), (-.04, -.4), (-.04, -.1)), fill=bg); d.polygon(q((.05, -.1), (.05, -.4), (.19, -.4), (.33, -.1)), fill=bg)
    for s in (-.42, .42): d.ellipse((x + (s - .22) * r, y + .14 * r, x + (s + .22) * r, y + .58 * r), fill=bg); d.ellipse((x + (s - .15) * r, y + .21 * r, x + (s + .15) * r, y + .51 * r), fill=c)
ui.slots = S.slots = slots; ui.icon = S.icon = icon
ui.SHOPS['wash'] = dict(name='WASHBERRY', bg=WB, ink=CR, stamp=CR, slots=10, reward='Free wash', who='NINA', icon='car', sky=('#141B3C', '#3F5BFF')); ui.SHOPS['wash2'] = dict(ui.SHOPS['wash'], who='LEO')
if not os.path.exists(f'{TEX_}/wash-note.png'): ui.lock('wash', ['Hi Nina! Just 2 stamps to go', 'for a free wash. Come and', 'see us at Washberry.'], 'Saturday 22 May', '18:12')
GREY = [0.]                                                                    # 0 = full colour, .9 = the tired, colourless world of an empty day
def K(h):
    if not GREY[0]: return h
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5)); l = (.3 * r + .59 * g + .11 * b) / 255; k = GREY[0]; t = [l * 236 + 8, l * 222 + 8, l * 200 + 10]
    return '#%02X%02X%02X' % tuple(int(max(0, min(255, a * (1 - k) + c * k))) for a, c in zip((r, g, b), t))
M = lambda h, *a, **k: mat(K(h), *a, **k)
def place(grey=0., wall=AQUA, floor=SUN, power=5.0, amb=.55, az=-38, el=40, wet=.28, sky='#FFF3DD', tiles=True):
    """floor, wall with a band of tiles, hard window light"""
    GREY[0] = grey; box((160, 120, 1), (0, -30, -.5), M(floor, wet, coat=.35), 0); box((160, 1, 60), (0, 16.5, 30), M(wall, .8), 0)
    if tiles:
        for c, k in ((CR, 0), (WB, 1)):
            vs, fs = [], []
            for j in range(2):
                for i in range(-16, 17):
                    if (i + j) % 2 == k: merge(vs, fs, None, 0) if False else _tile(vs, fs, i * 1.9, j * 1.9 + .95)
            me = bpy.data.meshes.new('t'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); add(o, M(c, .25, coat=.5), .09)
    aim = sun(az, el, power, '#FFE7BE'); area((-16, -24, 26), (0, 0, 5), 16, 520, '#FFF1DC'); area((17, -20, 12), (0, 0, 4), 12, 180, '#DCE8FF'); world(sky, amb); camera(0, 0, 60, fstop=9, keys=[(0, (0, -50, 13), (0, 0, 5), (0, -1, 3))]); return aim
def _tile(vs, fs, x, z, s=.9, d=.22):
    n = len(vs); vs += [(x + a * s, 15.95 - (d if c else 0), z + b * s) for c in (0, 1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; fs += [[n + q for q in f] for f in ((4, 5, 6, 7), (0, 4, 7, 3), (1, 2, 6, 5), (3, 7, 6, 2), (0, 1, 5, 4))]
def sq(a, b, c, e1, e2, loc, m, taper=0., nu=56, nv=28):
    """a superellipsoid: a soft, rounded block"""
    p = lambda v, e: math.copysign(abs(v) ** e, v); vs, fs = [], []
    for j in range(nv + 1):
        f = -pi / 2 + pi * j / nv; z = p(math.sin(f), e1); r = p(max(0, math.cos(f)), e1); k = 1 - taper * (z + 1) / 2
        for i in range(nu): q = 2 * pi * i / nu; vs.append((a * r * p(math.cos(q), e2) * k, b * r * p(math.sin(q), e2) * k, c * z))
    for j in range(nv):
        for i in range(nu): fs.append((j * nu + i, j * nu + (i + 1) % nu, (j + 1) * nu + (i + 1) % nu, (j + 1) * nu + i))
    me = bpy.data.meshes.new('sq'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('sq', me); bpy.context.collection.objects.link(o); o.location = loc; add(o, m, smooth=False)
    for g in o.data.polygons: g.use_smooth = True
    return o
def dusty(c, k=.62):
    """paint under three weeks of dust"""
    m = bpy.data.materials.new('dust'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc, n, r, x = (nt.nodes.new('ShaderNode' + q) for q in ('TexCoord', 'TexNoise', 'MapRange', 'MixRGB')); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 7
    nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], r.inputs[0]); r.inputs['From Min'].default_value = .35; r.inputs['From Max'].default_value = .62; r.inputs['To Min'].default_value = k; r.inputs['To Max'].default_value = 1.
    nt.links.new(r.outputs[0], x.inputs[0]); x.inputs[1].default_value = lin(c); x.inputs[2].default_value = lin('#A88F6B'); nt.links.new(x.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .95; return m
class Car:
    """a chunky toy car, 9.6 long, looks to +x; wheels turn with the distance it drives"""
    def __init__(s, c=CORAL, dust=False, scale=1., dull=False):
        P = dusty(c) if dust else M(c, .55 if dull else .16, coat=0. if dull else 1.); G = dusty('#1B2A55', .5) if dust else M('#16224A', .08, coat=1.); CH = M('#E9EDF2', .16, .9); T = M('#191A22', .7); H = M(CR, .35, coat=.5); k = M(INK, .5)
        o = [sq(4.75, 2.45, 1.32, .5, .42, (0, 0, 2.2), P), sq(4.3, 2.2, .7, .5, .4, (0, 0, 1.25), k), sq(2.85, 2.1, 1.75, .55, .5, (-.45, 0, 3.75), G, .2), sq(2.28, 1.72, .36, .6, .5, (-.45, 0, 5.42), P)]
        o += [tube([(x0, y * 2.0, 3.3), (x1, y * 1.78, 4.6), (x2, y * 1.5, 5.45)], .17, P) for y in (-1, 1) for x0, x1, x2 in ((2.05, 1.62, 1.1), (-2.95, -2.5, -2.0), (-.5, -.5, -.5))]
        o += [torus(1.14, .2, (x, y * 2.28, 1.2), P, (pi / 2, 0, 0)) for x in (-2.85, 2.85) for y in (-1, 1)]
        s.wh = [group([cyl(1.04, .85, (0, 0, 0), T, .22, (pi / 2, 0, 0)), cyl(.62, .95, (0, 0, 0), H, .1, (pi / 2, 0, 0))] + [cyl(.1, .99, (.34 * math.cos(a), 0, .34 * math.sin(a)), k, .01, (pi / 2, 0, 0)) for a in (0, 2.1, 4.2)], (x, y * 2.08, 1.04)) for x in (-2.85, 2.85) for y in (-1, 1)]
        s.lm = mat('#FFF3C8', .2, coat=1., emit=.35).copy(); s.L = s.lm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for y in (-1, 1): b = ball(.6, (4.36, y * 1.45, 2.62), s.lm, (.5, 1, 1)); o += [b, torus(.62, .11, (4.4, y * 1.45, 2.62), CH, (0, pi / 2, 0)), ball(.3, (-4.55, y * 1.6, 2.5), M('#D9263C', .2, coat=1.), (.5, 1, 1)), ball(.34, (1.95, y * 2.5, 3.55), P, (.6, .8, .8))]
        o += [tube([(4.3, -2.2, 1.45), (4.95, -1.4, 1.42), (5.12, 0, 1.42), (4.95, 1.4, 1.42), (4.3, 2.2, 1.45)], .2, CH), tube([(-4.3, -2.2, 1.45), (-4.95, -1.4, 1.42), (-5.05, 0, 1.42), (-4.95, 1.4, 1.42), (-4.3, 2.2, 1.45)], .2, CH), tube([(4.7, -.75, 2.3), (4.86, 0, 2.08), (4.7, .75, 2.3)], .09, k)]
        s.b = group(o); s.g = group([s.b, *s.wh], (0, 0, 0), (0, 0, 0), scale); s.s = scale
    def at(s, x, y, z=0., a=0., d=0., sq=1., lean=0., light=None):
        """a: 0 looks right, -90 to the camera; d: distance driven (turns the wheels); lean: nose up"""
        s.g.location = (x, y, z); s.g.rotation_euler = (0, 0, R(a)); s.b.scale = (1 / math.sqrt(sq),) * 2 + (sq,); s.b.rotation_euler = (0, R(-lean), 0)
        for w in s.wh: w.rotation_euler = (0, d / 1.04 / s.s, 0)
        if light is not None: s.L.default_value = light; STATE[id(s) % 9999] = round(light, 3)
def brush(h, r, a=PINK_, b=CR, n=17, tw=2.2):
    """a turning brush: two twisted stars of bristles"""
    def star(r0, r1, ph, m):
        vs, fs = [], []; N = n * 4; Z = 20
        for j in range(Z + 1):
            e = 1 - .12 * (1 - math.sin(pi * j / Z)) ** 3
            for i in range(N): q = 2 * pi * i / N + ph + tw * j / Z; f = (r0 + (r1 - r0) * (.5 + .5 * math.cos(q * n - (ph + tw * j / Z) * n)) ** .8) * e; vs.append((f * math.cos(q), f * math.sin(q), h * j / Z))
        for j in range(Z):
            for i in range(N): fs.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i))
        fs += [tuple(range(N))[::-1], tuple(range(Z * N, Z * N + N))]; me = bpy.data.meshes.new('br'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('br', me); bpy.context.collection.objects.link(o); return add(o, m)
    return group([star(r * .5, r, 0, M(a, .85, sheen=.4)), star(r * .5, r * .97, pi / n, M(b, .85, sheen=.4)), cyl(r * .2, h + .9, (0, 0, h / 2), M('#E9EDF2', .2, .9), .05)])
class Arch:
    """the gate: two posts, a roof with the sign, two brushes and a curtain of cloths; opening towards the camera"""
    def __init__(s, loc=(0, 4, 0), turn=0, scale=1., c=WB, sign='CAR WASH', b=(PINK_, CR)):
        m, w = M(c, .28, coat=.8), M(CR, .35, coat=.5); o = [box((1.7, 3.4, 8.2), (x, 0, 4.1), m, .32) for x in (-5.5, 5.5)] + [box((1.74, 3.44, .5), (x, 0, z), w, .1) for x in (-5.5, 5.5) for z in (1.2, 2.2, 3.2)] + [box((13.4, 4.0, 2.5), (0, 0, 9.0), m, .55)]
        q = big(sign, 1.62, K(CR), (0, -2.02, 8.98), .16); o.append(q); nb = 15
        s.bulb = mat('#FFE9A8', .3, emit=1.6).copy(); s.B = s.bulb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; o += [ball(.15, (x, -2.02, z), s.bulb, seg=16) for z in (7.98, 10.0) for x in [(-6.1 + 12.2 * i / (nb - 1)) for i in range(nb)]]
        s.br = [brush(7.0, 1.5, *b), brush(7.0, 1.5, *b)]
        for k, x in zip(s.br, (-3.55, 3.55)): k.location = (x, .2, .35); o.append(k)
        s.cl = []; cs = [WB, CR, PINK_, SUN]
        for i in range(11): e = empty((-2.1 + .42 * i, 1.3, 7.8)); k = box((.38, .1, 3.5), (0, 0, -1.75), M(cs[i % 4], .85, sheen=.3), .04); k.parent = e; s.cl.append(e); o.append(e)
        s.g = group(o, loc, (0, 0, R(turn)), scale)
    def at(s, t, v=1., push=0.):
        for k, d in zip(s.br, (1, -1)): k.rotation_euler = (0, 0, d * t * 7.5 * v)
        for i, e in enumerate(s.cl): e.rotation_euler = (R(-push * 62) + .1 * v * math.sin(t * 7 + i * 1.3), .05 * v * math.sin(t * 5 + i), 0)
def foam(parts, s=1., seed=3, parent=None):
    """[(x, y, z, r)] -> a heap of soap"""
    rn = random.Random(seed); m = M('#FFFFFF', .55, sss=.15); vs = []
    o = [ball(r * rn.uniform(.55, 1), (x + rn.uniform(-.6, .6) * r, y + rn.uniform(-.6, .6) * r, z + rn.uniform(-.1, .5) * r), m, seg=20) for x, y, z, r in parts for _ in range(5)]; g = group(o, (0, 0, 0), (0, 0, 0), s)
    if parent: g.parent = parent
    return g
_bm = {}
def bubmat():
    m = bpy.data.materials.new('bub'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out_, mx, tr, gl, lw, cr = (nt.nodes.new('ShaderNode' + k) for k in ('OutputMaterial', 'MixShader', 'BsdfTransparent', 'BsdfGlossy', 'LayerWeight', 'ValToRGB')); lw.inputs[0].default_value = .32; gl.inputs['Roughness'].default_value = .04
    e = cr.color_ramp.elements; e[0].color = lin('#FFFFFF'); e[1].color = lin('#FFB7E4'); x = e.new(.55); x.color = lin('#A9F0FF'); nt.links.new(lw.outputs['Facing'], cr.inputs[0]); nt.links.new(cr.outputs[0], gl.inputs[0]); nt.links.new(lw.outputs['Facing'], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(gl.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out_.inputs[0]); return m
class Bubbles:
    def __init__(s, n=22, seed=1, burst=None, x=(-7, 7), y=(-9, 5), r=(.12, .5)):
        q = random.Random(seed); m = bubmat(); s.b = burst; s.p = [(ball(1, (0, 0, -40), m, seg=24), q.uniform(*x), q.uniform(*y), q.uniform(-1, 14), q.uniform(*r) * (q.random() * .6 + .5), q.uniform(.8, 2.1), q.uniform(0, 6)) for _ in range(n)]
    def at(s, t):
        for o, x, y, z, r, v, a in s.p:
            if s.b is None: h = (z + v * t + 1) % 15 - 1; k = 1.; X, Y = x, y
            else:
                u = t - s.b
                if u < 0: o.location = (0, 0, -40); continue
                w = eo(u / .7); X, Y, h, k = x * w, y * .6 * w, 3 + (z * .7) * w + v * u * .6, min(1, u * 9)
            o.location = (X + .35 * math.sin(t * 1.7 + a), Y, h); o.scale = (r * k * (1 + .05 * math.sin(t * 9 + a)), r * k, r * k * (1 - .05 * math.sin(t * 9 + a)))
def token(r=1.5, name='tok', bg=CR, ink=WB):
    im = Image.new('RGB', (600, 600), bg); d = ImageDraw.Draw(im); d.ellipse((34, 34, 566, 566), outline=ink, width=22); icon(d, 'car', 300, 296, 250, ink, bg); im.save(f'{TEX_}/{name}.png')
    return group([cyl(r, .26 * r, (0, 0, 0), mat(bg, .35, coat=.6), .07 * r, (pi / 2, 0, 0)), rquad(1.92 * r, 1.92 * r, .959 * r, (0, -.132 * r, 0), pic(name, paper=True, rough=.35))])
def device(fn, loc, s=6.2, tilt=-5, turn=0, emit=1., c=SUN):
    w = M(c, .35, coat=.6); return group([group(phone(fn, emit), (0, 0, .83), (R(tilt), 0, 0)), box((.98, .52, .15), (0, .02, .07), w, .05), box((.84, .11, .18), (0, -.17, .18), w, .03)], loc, (0, 0, R(turn)), s)
def table(r=8.6, h=1.0):
    """the roundabout: a turning plate that takes the cars through the wash again and again"""
    o = [cyl(r, h, (0, 0, h / 2), M(WB, .3, coat=.7), .25, v=128), cyl(r * .97, .12, (0, 0, h + .02), M('#F7EBD2', .35, coat=.5), .05, v=128), cyl(r * .36, .2, (0, 0, h + .08), M(PINK_, .4, coat=.5), .08, v=96)]; n = 40
    o += [box((.55, .16, .06), ((r * .82) * math.cos(2 * pi * i / n), (r * .82) * math.sin(2 * pi * i / n), h + .1), M(WB, .4), .02, (0, 0, 2 * pi * i / n + pi / 2)) for i in range(n)]; return group(o)
def page(loc, s, fn, turn=0):
    """a desk calendar; fn(t) -> picture"""
    w = M(CORAL, .35, coat=.5); return group([box((5.4, .8, 6.2), (0, .5, 3.5), M(CR, .6), .14), quad(5.1, 5.9, (0, .07, 3.5), pic(fn, paper=True, rough=.7)), box((6.0, 2.0, .55), (0, .5, .28), w, .14)] + [torus(.28, .07, (x, .1, 6.6), M('#E9EDF2', .2, .9), (0, pi / 2, 0)) for x in (-1.5, 1.5)], loc, (0, 0, R(turn)), s)
def sheet(top, mid, c=CORAL, size=330):
    im = Image.new('RGB', (900, 1040), K(CR)); q = ImageDraw.Draw(im); q.rectangle((0, 0, 900, 250), fill=K(c)); q.text((450, 130), top, font=ui.F('k', 130), fill=K(CR), anchor='mm'); q.text((450, 640), mid, font=ui.F('k', size), fill=K(NV), anchor='mm'); return im
def cam(a, b, n, q0=(0, 0, 4.6), q1=None, foc=(0, -1, 3)): return lambda t: dolly(t, n, a, b, q0, q1 or q0, foc=foc)
