# The matcha café: pale oak, sage limewash, glazed green tiles, a round paper window, lanterns. Same scale as toykit/counter.py (a worker is 4 high).
from counter import *
OAK, OAK2, SAGE, LEAF, DEEP, FOAM, BLUSH, CLAY, MILK = '#C9A272', '#E3C79C', '#DBDFC6', '#7F9F58', '#47693A', '#A9C564', '#F2B5B5', '#D98A66', '#FBF6E6'
if IT: ui.T.update(stamps='TIMBRI', free='GRATIS', free_k=.36, reward='PREMIO', name='NOME', now='ora', scan='INQUADRA IL CODICE', noapp='Niente app da scaricare', ready='PREMIO PRONTO')
ui.SHOPS['matcha'] = dict(name='VERDINA', bg='#4A7038', ink='#F8F3DF', stamp='#F8F3DF', slots=8, reward='Matcha gratis' if IT else 'Free matcha', who='GIULIA', icon='bowl', sky=('#16302A', '#7E9E5C')); ui.SHOPS['matcha2'] = dict(ui.SHOPS['matcha'], who='EMMA'); ui.stand('matcha')
ui.lock('matcha', ['Ciao Giulia! Ancora 2 timbri', 'per un matcha gratis. Passa', 'a trovarci da Verdina.'], 'martedì 18 maggio', '20:47') if IT else ui.lock('matcha', ['Just 2 stamps to go for a', 'free matcha! Come and', 'see us at Verdina.'], 'Tuesday 18 May', '20:47')
def P_(pts, m):
    me = bpy.data.meshes.new('p'); me.from_pydata(pts, [], [tuple(range(len(pts)))]); o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o); return add(o, m, smooth=False)
def leafpts(l, w, n=9): return [(l * k / n, w * math.sin(pi * (k / n) ** .8), 0) for k in range(n + 1)] + [(l * k / n, -w * math.sin(pi * (k / n) ** .8), 0) for k in range(n - 1, 0, -1)]
def window(mode):
    """what glows behind the round paper window: sky and bamboo leaves"""
    a, b, k = dict(day=('#FFF8DE', '#DCE7B4', '#A3B884'), gold=('#FFEBC0', '#FFCB92', '#A5834E'), night=('#0E2440', '#3A5C74', '#0A1B2C'), dusk=('#3B3560', '#E59AA0', '#2A2446'))[mode]; im = ui.grad(900, 900, a.upper(), b); d = ImageDraw.Draw(im); r = random.Random(12)
    if mode == 'night': d.ellipse((520, 170, 690, 340), fill='#FFF6D8')
    for i in range(46):
        x, y, g, l = r.uniform(-60, 900), r.uniform(-40, 900), r.uniform(.5, 1.5) + (pi if i % 2 else 0) * .6, r.uniform(120, 260); q = [(x + p * math.cos(g) - s * math.sin(g), y + p * math.sin(g) + s * math.cos(g)) for p, s, _ in leafpts(l, l * .085)]
        if x > 480 or y > 560: d.polygon(q, fill=k)
    im = im.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(5)); im.save(f'{TEX_}/moon-{mode}.png'); return f'moon-{mode}'
def foam():
    """the top of a whisked bowl: light bubbles in a slow spiral"""
    p = f'{TEX_}/foam.png'
    if not os.path.exists(p):
        N = 1000; im = Image.new('RGB', (N, N), '#8FB044'); d = ImageDraw.Draw(im); r = random.Random(3)
        for a in range(5):
            for k in range(260): u = k / 260; g = a * 1.256 + u * 5.2; R_ = 40 + 440 * u; w = 10 + 26 * math.sin(pi * u); x, y = 500 + R_ * math.cos(g), 500 + R_ * math.sin(g); d.ellipse((x - w, y - w, x + w, y + w), fill=('#B9D274', '#A6C35A')[a % 2])
        im = im.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(9)); d = ImageDraw.Draw(im)
        for _ in range(5200): x, y = r.uniform(0, N), r.uniform(0, N); w = r.choice((2, 2, 3, 3, 4, 6, 8)); d.ellipse((x - w, y - w, x + w, y + w), outline=r.choice(('#D3E39A', '#C5DA85', '#7FA038')), width=1 if w < 4 else 2)
        im.save(p)
    return pic('foam', paper=True, rough=.35)
def disc(r, loc, m, n=72): pts = [(r * math.cos(2 * pi * k / n), r * math.sin(2 * pi * k / n), 0) for k in range(n)]; o = P_(pts, m); uv = o.data.uv_layers.new(); [setattr(uv.data[l.index], 'uv', (pts[l.vertex_index][0] / r / 2 + .5, pts[l.vertex_index][1] / r / 2 + .5)) for l in o.data.loops]; o.location = loc; return o
def chawan(c='#F1EBDA', c2=None, s=1., full=True):
    """tea bowl, radius 1 at the rim, 0.78 high; the second child turns (the foam)"""
    w = lambda a, t: 1 + .012 * math.sin(3 * a + 5 * t) + .006 * math.sin(7 * a); o = [lathe([(0, .05), (.36, .05), (.38, 0), (.44, 0), (.45, .09), (.74, .2), (.93, .45), (.99, .74), (.98, .78), (.94, .77), (.88, .47), (.68, .26), (0, .2)], (0, 0, 0), mat(c, .3, coat=.6, vary=.07, bump=.12, bscale=5), 96, w, 1)]
    if c2: o.append(lathe([(.945, .47), (1.0, .6), (1.004, .74), (.99, .79), (.95, .785), (.92, .7)], (0, 0, 0), mat(c2, .22, coat=.9, vary=.1), 96, lambda a, t: w(a, t) * (1 - .02 * (t < .15)), 1))
    f = disc(.93, (0, 0, .64), foam()) if full else None; g = group(o + ([f] if f else []), (0, 0, 0), (0, 0, 0), s); g['foam'] = 1; return g, f
def chasen():
    """bamboo whisk, tip on the origin, 3 high, fine tines"""
    b, k = wood('#C99B58', '#E8C688', axis='Z', scale=2.), mat('#6B4A2A', .7); t0 = mat('#EBD19A', .5); o = [cyl(.32, 1.25, (0, 0, 2.35), b, .05), torus(.33, .035, (0, 0, 1.74), k), torus(.33, .035, (0, 0, 1.82), k), torus(.33, .02, (0, 0, 2.9), k)]
    a = tube([(.27, 0, 1.75), (.46, 0, 1.1), (.56, 0, .5), (.5, 0, .08), (.4, 0, 0)], [.024, .02, .016, .013, .012], t0, res=2); q = tube([(.16, 0, 1.75), (.2, 0, 1.0), (.17, 0, .3), (.1, 0, .06)], [.022, .018, .014, .012], t0, res=2); a.location = q.location = (0, 0, -99)
    return group(o + [inst(a, (0, 0, 0), (0, 0, 2 * pi * i / 54)) for i in range(54)] + [inst(q, (0, 0, 0), (0, 0, 2 * pi * i / 26)) for i in range(26)])
def ramp(stops, amp=.1, scale=2.2, rough=.25, coat=.5):
    """colour by height with a soft marbled edge: matcha running into milk. stops: (height, colour)"""
    m = bpy.data.materials.new('ramp'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 4; n.inputs['Distortion'].default_value = 1.2; ma = N('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = amp * 2; mb = N('ShaderNodeMath'); mb.operation = 'ADD'; mb.inputs[1].default_value = -amp; cr = N('ShaderNodeValToRGB')
    L(tc.outputs['Object'], sp.inputs[0]); L(tc.outputs['Object'], n.inputs['Vector']); L(n.outputs['Fac'], ma.inputs[0]); L(sp.outputs['Z'], ma.inputs[2]); L(ma.outputs[0], mb.inputs[0]); L(mb.outputs[0], cr.inputs[0]); L(cr.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat; e = cr.color_ramp
    while len(e.elements) < len(stops): e.elements.new(.5)
    for q, (z, c) in zip(e.elements, stops): q.position = z; q.color = lin(c)
    return m
def clear(a=.16):
    k = 'glass%s' % a
    if k in kit._m: return kit._m[k]
    g = bpy.data.materials.new(k); g.use_nodes = True; b = g.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = (.93, 1, .96, 1); b['Roughness'].default_value = .04; b['Alpha'].default_value = a; b['Coat Weight'].default_value = 1; kit._m[k] = g; return g
def latte(split=.46, straw=True, body=True):
    """iced matcha latte: glass 1 high x .37, milk below, matcha above"""
    o = [lathe([(0, .02), (.27, .02), (.29, .05), (.37, 1.0), (.375, 1.03), (.355, 1.03), (.35, 1.0)], (0, 0, 0), clear(), 64, sub=1)]
    if body: o.append(lathe([(0, .06), (.262, .06), (.27, .1), (.27 + .06 * .82, .88), (0, .885)], (0, 0, 0), ramp([(0, MILK), (split - .06, '#F6F2DA'), (split + .02, '#C9D98F'), (split + .1, '#8DB044'), (.95, '#6F9A33')], .11, 5.), 64))
    ic = mat('#F4FBEF', .08, coat=1., alpha=.55); r = random.Random(2)
    for k in range(5): a = k * 1.3; o.append(box((.15, .15, .13), (.17 * math.cos(a), .17 * math.sin(a), .87 + .04 * (k % 3)), ic, .025, (r.uniform(-.5, .5), r.uniform(-.5, .5), a)))
    if straw: o.append(tube([(.05, .05, .5), (.2, .03, 1.36)], .035, wood('#C99B58', '#E8C688', axis='Z', scale=2.)))
    return group(o)
def seal(r=1.):
    """the café's stamp mark: a cream disc with the green bowl, facing the camera"""
    im = Image.new('RGB', (600, 600), '#F8F3DF'); d = ImageDraw.Draw(im); d.ellipse((34, 34, 566, 566), outline='#44702F', width=20); ui.icon(d, 'bowl', 300, 300, 230, '#44702F', '#F8F3DF'); im.save(f'{TEX_}/seal.png'); return group([cyl(r, .26 * r, (0, 0, 0), mat('#F8F3DF', .4, coat=.4), .07 * r, (pi / 2, 0, 0)), rquad(1.92 * r, 1.92 * r, .959 * r, (0, -.132 * r, 0), pic('seal', paper=True)), torus(1.0 * r, .06 * r, (0, 0, 0), mat(LEAF, .4, coat=.4), (pi / 2, 0, 0))])
def branch(loc, s=1., seed=4, c='#F6BFC4', n=34):
    """a flowering branch in a clay vase"""
    r = random.Random(seed); w = mat('#6B4A34', .8); f = mat(c, .6, sss=.05); f2 = mat('#FFE3E2', .6); o = [lathe([(0, 0), (.6, 0), (1.05, .5), (1.1, 1.1), (.6, 1.9), (.36, 2.3), (.46, 2.55), (.36, 2.5), (.28, 2.2), (0, 2.1)], (0, 0, 0), mat('#EFE6D2', .7, bump=.3, bscale=3), sub=1)]; b = [ball(.3, (0, 0, -99), m, (1, 1, .7), 12) for m in (f, f2)]
    for a, h in ((-.5, 5.4), (.35, 6.4), (.9, 4.6)):
        q = [(0, 0, 2.0), (a * 1.2, .1, 3.4), (a * 2.6, -.2, 2 + h * .7), (a * 4.0, 0, 2 + h)]; o.append(tube(q, [.12, .09, .06, .03], w))
        for k in range(n // 3): u = r.uniform(.25, 1); i = min(2, int(u * 3)); v = u * 3 - i; p = V(q[i]).lerp(V(q[i + 1]), v); o.append(inst(r.choice(b), (p.x + r.uniform(-.45, .45), p.y + r.uniform(-.4, .4), p.z + r.uniform(-.4, .4)), (r.random() * 3, r.random() * 3, 0), r.uniform(.6, 1.25)))
    return group(o, loc, (0, 0, 0), s)
def bamboo(x, y, z=-1, n=3, seed=1, h=60):
    r = random.Random(seed); g = mat('#7C9C4A', .35, coat=.5, vary=.1); g2 = mat('#5F8138', .5); lf = mat('#5E8A3A', .5, coat=.2); L = P_(leafpts(3.4, .34), lf); L.location = (0, 0, -99)
    for i in range(n):
        a, b = x + 1.7 * i + r.uniform(-.3, .3), y + r.uniform(-1.5, 1.5); cyl(.42, h, (a, b, z + h / 2), g, 0, v=20)
        for k in range(8): torus(.43, .06, (a, b, z + 4 + 5.2 * k + i * 1.7), g2); [inst(L, (a, b, z + 4 + 5.2 * k + i * 1.7 + .2 * j), (r.uniform(-.4, .4), r.uniform(.1, .9), r.uniform(0, 6.3)), r.uniform(.7, 1.2)) for j in range(4)]
def tin(loc, c=DEEP, s=1.): return group([lathe([(0, 0), (1.3, 0), (1.42, .15), (1.45, 1.9), (1.42, 2.0), (1.45, 2.1), (1.38, 2.75), (1.1, 3.0), (0, 3.05)], (0, 0, 0), mat(c, .16, coat=1.), sub=1)], loc, (0, 0, 0), s)
def powder(loc, r=1.6, h=.9): return lathe([(0, h), (r * .3, h * .74), (r * .7, h * .26), (r, .02), (r * 1.1, 0)], loc, mat('#86AE3C', .95, bump=.7, bscale=4), 64, lambda a, t: 1 + .08 * math.sin(3 * a) * t + .05 * math.sin(7 * a + 2) * t, 1)
def mochi(loc, s=1.):
    pl = lathe([(0, .1), (1.9, .1), (2.3, .3), (2.35, .36), (2.2, .3), (1.8, .18), (0, .18)], (0, 0, 0), mat('#E9E2CF', .4, coat=.5, vary=.06), sub=1); return group([pl] + [ball(.78, (x, y, .72 + z), mat(c, .7, sss=.15, bump=.08), (1, 1, .74), 32) for x, y, z, c in ((-.8, -.2, 0, BLUSH), (.8, -.35, 0, '#B7CB86'), (0, .75, 0, '#FAF4E6'))], loc, (0, 0, 0), s)
def cat(loc, turn=0, s=1.):
    """asleep in the sun; returns the body (breathes) and the tail"""
    w, k, p = mat('#F6EBDA', .9, sheen=.5, bump=.2, bscale=14), mat('#2A201C', .5), mat('#E79A8E', .6); o_ = mat('#D9924E', .9, sheen=.4, bump=.2, bscale=14); b = ball(1.9, (.4, .1, 1.15), w, (1.25, .95, .66)); sp = ball(1.2, (1.1, .2, 1.75), o_, (1.1, .8, .55)); h = [ball(1.0, (-1.75, -.7, 1.0), w, (1.08, .95, .86)), ball(.6, (-1.35, -.6, 1.45), o_, (1.1, .9, .62))]
    for x in (-.55, .5): e = lathe([(.36, 0), (.2, .4), (0, .68)], (-1.75 + x, -.55, 1.62), o_ if x > 0 else w, 24); e.rotation_euler = (0, x * .4, 0); h.append(e)
    h += [tube([(-1.75 + x - .16, -1.6, 1.08), (-1.75 + x, -1.66, 1.0), (-1.75 + x + .16, -1.6, 1.08)], .035, k) for x in (-.36, .36)] + [ball(.09, (-1.75, -1.67, .9), p, (1.2, .6, .8), 14)]; t = tube([(2.4, -.2, .5), (2.2, -1.3, .42), (.8, -1.85, .4), (-.4, -1.75, .4)], [.36, .34, .3, .2], o_); pw = ball(.36, (-1.0, -1.6, .3), w, (1.4, 1, .7), 20)
    return group([b, sp, *h, t, pw], loc, (0, 0, R(turn)), s)
def lantern(r, loc, name):
    m = glow(name, '#FFE6B4', 1.6); n = 13; pr = [(.001, r * .8)] + [q for k in range(n) for q in ((r * math.cos(R(-62 + 124 * k / n)) * .985, r * .9 * math.sin(R(-62 + 124 * k / n))), (r * math.cos(R(-62 + 124 * (k + .5) / n)) * 1.02, r * .9 * math.sin(R(-62 + 124 * (k + .5) / n))))]; pr = pr[1:]; o = [lathe(pr, (0, 0, 0), m, 64), cyl(r * .5, .5, (0, 0, r * .8), mat('#3A2A1E', .5)), cyl(r * .5, .5, (0, 0, -r * .8), mat('#3A2A1E', .5)), tube([(0, 0, r * .8), (0, 0, 40)], .08, mat('#3A2A1E', .5))]; return group(o, loc)
class Petals:
    """blossom that keeps falling; burst=t0 throws it up first"""
    def __init__(c, n=40, box_=((-13, 13), (-10, 16)), top=30., burst=None, seed=5, leaves=.25):
        r = random.Random(seed); f = [P_(leafpts(.8, .27), mat(k, .6, sss=.05)) for k in ('#F7BFC6', '#FFDDDC', '#8FB04E')]; [setattr(o, 'location', (0, 0, -99)) for o in f]; c.b, c.top = burst, top
        c.p = [(inst(f[2] if r.random() < leaves else f[r.randrange(2)], (0, 0, -99), s=r.uniform(.8, 1.35)), r.uniform(*box_[0]), r.uniform(*box_[1]), r.uniform(0, 1), r.uniform(3.4, 5.4), r.uniform(0, 6.3), r.uniform(1.5, 3.5)) for _ in range(n)]
    def at(c, t):
        for o, x, y, u, v, a, w in c.p:
            if c.b is None: z = (u * c.top - v * t) % c.top; k = 1.
            else:
                s = t - c.b
                if s < 0: o.location = (0, 0, -99); continue
                k = .25 + .75 * eo(s / .6, 2); z = (10 + u * 18) * eo(s / .5, 2) - v * .8 * max(0, s - .4)
            fl = z > .08; o.location = (x * k + 1.1 * math.sin(t * w * .6 + a) * fl, y, max(.05, z)); o.rotation_euler = (t * w + a, .8 * math.sin(t * w + a), a + t) if fl else (0, 0, a)
def tea(mode='day', warm=1., shelves=True, lanterns=True, wall=None, win=(3.6, 18.6, 8.6)):
    """the set. rig(base, sun, lamps, led, win): each 0 = off, 1 = normal"""
    rnd = random.Random(3); night = mode in ('night', 'dusk'); wd = [wood(a, b, .45, .16, .25) for a, b in (('#CDB08A', '#E2CCAA'), ('#C6A77F', '#DCC4A0'), ('#D3B892', '#E8D4B5'))]
    for i in range(11): box((90, 4.95, 1.6), (rnd.uniform(-4, 4), -41 + 5 * i + 2.5, -.8), wd[i % 3], .08)
    wl = mat(wall or SAGE, .95, bump=.25, bscale=.35, vary=.1); box((160, 1, 110), (0, 46, 30), wl, 0); oak = wood('#C4A277', '#DEC6A0', scale=.15); box((160, 13, 1.2), (0, 37.8, -1.2), oak, .2); box((160, 12, 16), (0, 38, -9.8), mat('#EDE6D0', .7, bump=.1), .3)
    for c, k in (('#8FA872', 0), ('#A0B686', 1), ('#7E9A62', 2)):                    # thin glazed tiles, standing
        t = box((.78, .5, 8.2), (0, 0, -99), mat(c, .14, coat=.9, vary=.12, bscale=.5), .16)
        for i in range(k, 78, 3): inst(t, (-33 + .86 * i, 45.3, 3.6 + .05 * math.sin(i * 5)))
    box((160, .9, .5), (0, 45.1, 7.95), oak, .1); wx, wz, wr = win; w = pic(window(mode), dict(day=1.25, gold=1.3, night=.9, dusk=.9)[mode]); W = w.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; W0 = W.default_value; rquad(2 * wr, 2 * wr, wr * .999, (wx, 45.3, wz), w); torus(wr + .1, .5, (wx, 45.2, wz), oak, (pi / 2, 0, 0)); br = wood('#A87C4C', '#C9A272', scale=.2)
    for q in (-.5, 0, .5): h = 2 * wr * math.sqrt(1 - q * q); box((.22, .3, h), (wx + q * wr, 45.05, wz), br, .04); box((h, .3, .22), (wx, 45.05, wz + q * wr), br, .04)
    if shelves:
        cs = [('#F1EBDA', None), (BLUSH, None), ('#E9DFC8', LEAF), ('#B7CB86', None), (CLAY, '#F1EBDA'), ('#F1EBDA', DEEP)]; mg = [chawan(a, b, full=False)[0] for a, b in cs]
        for g in mg: g.location = (0, 0, -99)
        for z in (13.4, 20.4, 27.4):
            box((17, 5, .7), (-14.4, 42.6, z), oak, .12)
            for i in range(4):
                x = -20.4 + 3.9 * i + rnd.uniform(-.3, .3)
                if rnd.random() < .7: g = rnd.choice(mg); [copy(g, (x, 42.0, z + .35 + 1.05 * k), (0, 0, rnd.uniform(0, 6)), 1.55 - .12 * k) for k in range(rnd.choice((1, 2, 3)))]
                else: tin((x, 42.0, z + .35), rnd.choice((DEEP, '#2F2A22', CLAY)), rnd.uniform(1., 1.3))
    bamboo(13.2, 41, seed=2); branch((-6.6, 38.6, -.6), 2.1)
    lp = []
    if lanterns:
        for k, (r, x, y, z) in enumerate(((3.1, -8.6, 27, 24.5), (2.4, 10.6, 30, 29))): lantern(r, (x, y, z), 'lan%d' % k); lp += [point((x, y - 1, z - r - 1.2), 340 * warm, '#FFDDB0', 1.6), point((x, y - r - 1.5, z), 90 * warm, '#FFE6C2', 1.5)]
    sn = []
    if not night:
        gd = mode == 'gold'; base = [area((-26, -28, 34), (0, 2, 5), 15, 2300 if not gd else 1300, '#FFF7EA' if not gd else '#FFE0BE'), area((26, -26, 18), (0, 0, 8), 18, 800, '#EEF2EA' if not gd else '#F2DCD4'), area((18, 26, 28), (0, 4, 8), 10, 1100, '#FFFFFF' if not gd else '#FFD2A0')]; Q = .27 if not gd else .2; world('#FBF9F0' if not gd else '#FFEBD2', Q); src, to = (V((-20, -30, 50)), V((30, 46, 14))) if not gd else (V((-46, -30, 30)), V((22, 46, 10)))
        l = bpy.data.lights.new('sun', 'SUN'); l.energy = 3.4 if not gd else 5.2; l.color = lin('#FFF0D4' if not gd else '#FFC588')[:3]; l.angle = R(1.6); o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o); dv = (to - src).normalized(); o.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler(); sn = [o]
        bk = mat('#222222', 1); lf = P_(leafpts(15, 1.5), bk); lf.location = (0, 0, -400); pv = empty(V((0, 10, 8)) - dv * 110); sx = dv.cross(V((0, 0, 1))).normalized(); up = sx.cross(dv)       # bamboo leaves in front of the sun: their shadow moves on the wall and the counter
        for i in range(34):
            q = inst(lf, tuple(sx * rnd.uniform(-46, 46) + up * rnd.uniform(-34, 34))); q.rotation_euler = (sx * math.cos(a_) + up * math.sin(a_) if (a_ := rnd.uniform(-1.5, -.5)) else sx).to_track_quat('X', 'Z').to_euler(); q.parent = pv; q.visible_camera = q.visible_glossy = q.visible_diffuse = False
        lf.visible_camera = False
        def sway(t): pv.rotation_euler = (dv.x * .05 * math.sin(t * 1.3), dv.y * .05 * math.sin(t * 1.3), 0); pv.location = V((0, 10, 8)) - dv * 110 + sx * 1.6 * math.sin(t * .9)
        UPD.append(sway)
    else: base = [area((30, 20, 34), (0, 0, 4), 14, 1500, '#7FA6C8' if mode == 'night' else '#B58CC8'), area((-20, -34, 20), (0, 0, 6), 22, 900, '#8FB3B8' if mode == 'night' else '#E8A9B0'), area((0, 20, 24), (0, 46, 14), 16, 330, '#8DB8B0' if mode == 'night' else '#D79AB8')]; Q = .17; world('#4F7F84' if mode == 'night' else '#8A5F88', Q)
    lamps = [spot((-7, -6, 36), (0, -1, 0), (4600 if night else 1500) * warm, '#FFDDB4', 62, .9, 2.2)] + ([area((16, -22, 20), (0, 0, 5), 8, 1100 * warm, '#FFC48A')] if night else []) + lp
    led = [area((-14.4, 41.4, z - .7), (-14.4, 46, z - 8), 16, 170, '#FFDDAE', .8) for z in ((13.4, 20.4, 27.4) if shelves else ())] + [area((0, 40, 9.5), (0, 46, 1), 60, 200, '#FFE4BC', .8)]; wn = [area((wx, 44, wz), (wx * .6, -10, 2), 12, 420 if not night else 260, dict(day='#F8F8E6', gold='#FFD09A', night='#7FB0D8', dusk='#F0A0A8')[mode])]
    GR = dict(base=base, sun=sn, lamps=lamps, led=led, win=wn); P0 = {k: [o.data.energy for o in v] for k, v in GR.items()}; bg = bpy.context.scene.world.node_tree.nodes['Background'].inputs[1]
    def rig(**k):
        for n, v in {**dict(base=1., sun=1., lamps=1., led=1., win=1.), **k}.items():
            v = max(0., v); STATE[n] = round(v, 3)
            for o, p in zip(GR[n], P0[n]): o.data.energy = p * v
            if n == 'base': bg.default_value = Q * (.25 + .75 * v)
            if n == 'win': W.default_value = W0 * v
            if n == 'lamps' and lanterns:
                for m in ('lan0', 'lan1'): GLOW[m][1].default_value = GLOW[m][2] * (.04 + .96 * v) * (1.5 if night else 1.)
    rig(); camera(0, 0, 60, fstop=1.6, keys=[(0, (0, -46, 9), (0, 0, 9), (0, 0, 5))]); return rig
