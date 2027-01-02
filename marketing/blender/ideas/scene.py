# One bright picture for each idea, to choose from before a film is built.   /opt/bpy5/bin/python scene.py NAME --at 0 OUT --pct 60 --samples 32
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
from stage import *
WHITE, NAVY, PINK, YEL, MINT_, RED, SKY = '#FFFDF8', '#141B3C', '#FF8DA8', '#FFC93C', '#9FE3CF', '#FF4F2E', '#8FD3F0'
F = lambda z: ImageFont.truetype(os.path.join(H, '..', 'toykit', 'fonts/archivo-800-wide.ttf'), z)
rn = random.Random(4)
def day(wall, floor=None, az=-42, el=46, p=4.2, amb=.75, back=14):
    """daylight: a big curved backdrop, one warm sun, a lot of sky"""
    pr = [(-60, 0), (back - 5, 0)] + [(back - 5 + 5 * math.sin(a), 5 - 5 * math.cos(a)) for a in [pi / 2 * k / 14 for k in range(1, 15)]] + [(back, 70)]
    vs = [(s * 90, y, z) for y, z in pr for s in (-1, 1)]; fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pr) - 1)]; me = bpy.data.meshes.new('cyc'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('cyc', me); bpy.context.collection.objects.link(o); add(o, mat(wall, .7))
    if floor: box((180, 60, .1), (0, -16, .03), mat(floor, .3, coat=.3), 0)
    l = bpy.data.lights.new('s', 'SUN'); l.energy = p; l.color = lin('#FFEBCB')[:3]; l.angle = R(2.2); s = bpy.data.objects.new('s', l); bpy.context.collection.objects.link(s); s.rotation_euler = (R(90 - el), 0, R(az))
    area((-16, -24, 26), (0, 0, 5), 16, 700, '#FFF6EA'); area((18, -18, 12), (0, 0, 5), 12, 300, '#E6EEFF'); world('#F4F8FF', amb)
def glass(c='#FFFFFF', r=.02):
    m = mat(c, r, coat=0).copy(); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value = 1.; b.inputs['IOR'].default_value = 1.2; return m
def paper_(name, title, c, ink, n=0, w=1000, h=620, size=104, sub=''):
    im = Image.new('RGB', (w, h), c); d = ImageDraw.Draw(im); d.rounded_rectangle((24, 24, w - 25, h - 25), 26, outline=ink, width=7); d.text((66, 60), title, font=F(size), fill=ink); d.text((70, 190), sub, font=F(40), fill=ink)
    for i in range(10):
        x, y = 130 + 185 * (i % 5), 330 + 165 * (i // 5); d.ellipse((x - 66, y - 66, x + 66, y + 66), outline=ink, width=6)
        if i < n: d.ellipse((x - 54, y - 54, x + 54, y + 54), fill=ink); d.line((x - 24, y + 2, x - 6, y + 22, x + 27, y - 20), fill=c, width=13, joint='curve')
    im.save(f'{TEX_}/{name}.png'); return name
def pcard(tex, w, loc, rot=(0, 0, 0)):
    """a paper card that stands upright, face to -y"""
    k = .62; b = box((w, .045, w * k), (0, .03, 0), mat(WHITE, .8), .02); q = quad(w, w * k, (0, 0, 0), pic(tex, paper=True, rough=.65)); return group([b, q], loc, rot)
def crumple(c, loc, s, seed):
    """a wet piece of laundry"""
    o = ball(1, loc, mat(c, .9, sheen=.5), (1, 1, 1), 64); r = random.Random(seed); off = V((r.uniform(0, 50),) * 3)
    for v in o.data.vertices:
        p = v.co.copy(); q = noise.noise(p * 1.3 + off) * .55 + abs(noise.noise(p * 2.9 + off)) * .5 + abs(noise.noise(p * 6 + off)) * .18; v.co = p * (.85 + q)
    o.scale = s; o.rotation_euler = (r.uniform(0, 6), r.uniform(0, 6), 0); return o
@shot
def wash():
    day(MINT_, '#FFF6E6', az=-35, el=42); W = mat('#FDFDFD', .22, coat=.6); CH = mat('#DDE2E8', .14, .95); DK = mat('#23283A', .35)
    b = box((11, 8, 13), (0, 4, 6.6), W, .5); k = cyl(3.72, 9, (0, 2, 6.0), W, 0, (pi / 2, 0, 0)); md = b.modifiers.new('hole', 'BOOLEAN'); md.object = k; md.operation = 'DIFFERENCE'; k.hide_render = True
    dr = cyl(3.7, 6, (0, 3.2, 6.0), mat('#C9D0D9', .25, .9), 0, (pi / 2, 0, 0)); bm = bmesh.new(); bm.from_mesh(dr.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z > .9], context='FACES'); bm.to_mesh(dr.data); bm.free()
    torus(3.95, .42, (0, -.05, 6), CH, (pi / 2, 0, 0)); torus(3.5, .22, (0, -.1, 6), DK, (pi / 2, 0, 0)); box((.5, .5, 1.5), (4.25, -.45, 6), CH, .15)
    for c, l, s, q in ((PINK, (-1.7, 1.9, 4.4), (1.5, 1.2, 1.3), 1), (YEL, (1.5, 2.1, 4.1), (1.5, 1.3, 1.2), 2), ('#3B52FF', (.1, 2.6, 3.6), (1.7, 1.2, 1.1), 3), (RED, (2.4, 2.4, 6.3), (.9, 1.1, 1.3), 4), ('#FFFFFF', (-2.6, 2.5, 6.6), (.9, 1.1, 1.3), 5)): crumple(c, l, s, q)
    c = pcard(paper_('pc-wash', 'COFFEE', '#F3E6CC', '#7A2E1D', 8, sub='10th coffee free'), 3.9, (.15, .35, 6.45), (R(-8), R(-17), R(6)))
    bub = mat('#FFFFFF', .25, coat=1., emit=.28).copy(); bub.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = .0
    for i in range(420):
        a = rn.uniform(pi * 1.05, pi * 1.95); r = 3.35 * rn.uniform(.62, 1) ; x, z = r * math.cos(a), 6 + r * math.sin(a) * rn.uniform(.75, 1); ball(rn.uniform(.07, .3), (x, rn.uniform(.1, .7), z), bub, (1, 1, 1), 16)
    area((0, -2.2, 9.2), (0, 1, 5.5), 3, 60, '#FFFFFF').visible_camera = False
    for x in (2.2,): cyl(.75, .7, (x, -.2, 11.6), CH, .12, (pi / 2, 0, 0)); box((.1, .1, .5), (x, -.58, 11.95), DK, .02)
    box((3.4, .1, 1.1), (-3.4, -.02, 11.6), mat('#EEF1F5', .3), .1); box((1.5, .1, .8), (4.2, -.02, 11.6), mat('#0E1430', .1, coat=1), .08); label('t59', ['0:59'], 260, '#0E1430', '#9DF5D0', 900, 480); quad(1.3, .66, (4.2, -.1, 11.6), pic('t59', 1.6))
    for i in range(9): ball(rn.uniform(.25, .6), (rn.uniform(-6, 6), rn.uniform(-4, -1), rn.choice((rn.uniform(1, 3), rn.uniform(13.5, 18)))), glass(r=0.), (1, 1, 1), 32)
    camera((-3.2, -40, 10), (0, 0, 8.9), 62, fstop=2)
@shot
def wallet():
    day('#FFC21F', az=-48, el=44); L_ = mat('#8A4B2A', .5, bump=.25, bscale=9, coat=.15); L2 = mat('#6E3920', .55, bump=.25, bscale=9); TH = mat('#F2D3A8', .7)
    box((11, .5, 7.6), (0, 2.1, 3.9), L_, .22, (R(-7), 0, 0)); box((11, .5, 6.2), (0, -1.6, 3.15), L_, .22, (R(9), 0, 0)); box((10.9, 3.9, .5), (0, .2, .3), L2, .24)
    for i in range(33): box((.2, .05, .05), (-5.1 + .32 * i, -2.25, 5.75), TH, .02, (R(9), 0, 0))
    cyl(.42, .3, (0, -2.3, 4.6), mat('#E9C46A', .2, .9), .08, (pi / 2 + R(9), 0, 0))
    T = [('PIZZA', RED, WHITE), ('NAILS', PINK, NAVY), ('BOOKS', '#2F7D5B', WHITE), ('GELATO', MINT_, NAVY), ('BARBER', NAVY, WHITE), ('FLOWERS', '#C9A6F2', NAVY), ('BAKERY', '#FFF1D6', '#8A3B12'), ('SUSHI', WHITE, RED), ('GYM', '#22262F', YEL), ('BURGER', '#FF9A3D', NAVY), ('COFFEE', '#F3E6CC', '#7A2E1D'), ('CAR WASH', '#3B52FF', WHITE), ('TACOS', '#E9F56A', NAVY)]
    P = [(-3.1, 9.9, 9), (.4, 10.8, -4), (3.4, 9.7, -13), (-1.7, 8.9, -6), (2.0, 8.8, 7), (-3.5, 7.7, 14), (4.1, 7.5, -9), (.2, 7.6, 3), (-2.0, 6.5, -4), (2.5, 6.4, -6), (-.2, 5.5, 5), (-3.6, 5.6, 5), (3.7, 5.4, 4)]
    for i, ((t, c, ink), (x, z, a)) in enumerate(zip(T, P)): pcard(paper_(f'pc{i}', t, c, ink, (i * 3 + 2) % 9, size=118), 5.3, (x, 1.45 - .235 * i, z), (R(-5), R(a), 0))
    for x, y, a, i in ((-4.6, -5.2, 24, 3), (4.3, -6.2, -18, 9)): pcard(f'pc{i}', 4.2, (x, y, .12), (R(-90), 0, R(a)))
    camera((2.2, -38, 13), (0, 0, 8.3), 58, fstop=2)
def peg(c, loc, rot=(0, 0, 0), s=1., tone='#F2C49B', hair='#3A2418'):
    b = lathe([(0, 0), (.62, .02), (.66, .2), (.5, 1.15), (.3, 1.5), (0, 1.55)], (0, 0, 0), mat(c, .35, coat=.5)); h = ball(.5, (0, 0, 1.95), mat(tone, .45)); q = ball(.53, (0, .07, 2.06), mat(hair, .6), (1, 1, .88)); e = [ball(.055, (x, -.49, 1.92), mat(INK, .2), (1, .6, 1.2), 16) for x in (-.17, .17)]; return group([b, h, q, *e], loc, rot, s)
@shot
def claw():
    day('#FFC2D1', az=-40, el=40); P_ = mat('#FF5D8A', .25, coat=.8); W = mat(WHITE, .3, coat=.5); CH = mat('#E3E7EE', .12, .95); Bm = mat('#2B3FF5', .25, coat=.8)
    box((11, 9, 5), (0, 0, 2.5), P_, .5); box((11, 9, 2.6), (0, 0, 17.4), P_, .5); box((10.2, .2, 8.4), (0, 4.3, 10.6), mat('#FFF4D6', .6), 0)
    for x in (-5.2, 5.2):
        for y in (-4.2, 4.2): box((.55, .55, 11.6), (x, y, 10.6), W, .12)
    
    cols = [RED, YEL, '#3B52FF', MINT_, '#FF9A3D', '#C9A6F2', WHITE, '#2F7D5B', NAVY]; tn = ['#F2C49B', '#8C5A3C', '#D9A070', '#5E3A26', '#F6D3B3']; hr = ['#3A2418', '#1B1410', '#C98A3A', '#7A3B1E', '#E8E2D8']
    for l in range(3):
        for i in range(34 - 8 * l): peg(rn.choice(cols), (rn.uniform(-3.7, 3.7), rn.uniform(-3.1, 3.2), 4.9 + .85 * l), (R(rn.uniform(-55, 55)), R(rn.uniform(-50, 50)), rn.uniform(-1.2, 1.2)), .82, rn.choice(tn), rn.choice(hr))
    cyl(.14, 4.2, (.2, -1, 14.4), CH, 0); cyl(.75, 1.1, (.2, -1, 12.4), CH, .2); ball(.55, (.2, -1, 11.8), CH)
    for k in range(3):
        a = R(-90 + 120 * k + 25); u = lambda r, z: (.2 + r * math.cos(a), -1 + r * math.sin(a), z); tube([u(.4, 12.0), u(1.5, 11.5), u(1.75, 10.5), u(1.2, 9.5), u(.75, 9.25)], .15, CH)
    peg(RED, (1.05, -1.3, 8.35), (R(10), R(-34), R(8)), 1.05); 
    box((6.6, .3, 1.9), (0, -4.6, 17.4), W, .2); label('cl', ['NEW CUSTOMERS'], 74, WHITE, '#2B3FF5', 1000, 260); quad(6.2, 1.6, (0, -4.77, 17.4), pic('cl', paper=True))
    box((5.5, 2.2, .5), (0, -5.4, 4.4), W, .2, (R(14), 0, 0)); cyl(.1, 1.5, (-1.4, -5.5, 5.3), CH, 0); ball(.42, (-1.4, -5.5, 6.1), mat(RED, .2, coat=1)); cyl(.5, .4, (1.3, -5.6, 4.8), Bm, .1, (R(14), 0, 0)); box((3, .2, 2.4), (-2.6, -4.55, 1.9), mat('#3A1626', .4), .2)
    for i in range(22): a = i / 22; ball(.17, (-5 + 10 * a, -4.55, 18.5), mat('#FFF1B8', .3, emit=1.6), (1, 1, 1), 16)
    for l, p in (((0, -3.6, 15.9), 260), ((-4, -3.9, 12), 90), ((4, -3.9, 12), 90)): area(l, (0, .5, 6), 4, p, '#FFF6EA').visible_camera = False
    camera((-6, -52, 12.5), (0, 0, 12.6), 62, fstop=3)
@shot
def leak():
    day('#FFB48A', az=-44, el=44); g = glass(r=0.); C = mat('#6B3316', .1, coat=1.); R0, R1, Z0, Z1 = 2.6, 3.7, 2.21, 11.6
    rad = lambda z: R0 + (R1 - R0) * (z - Z0) / (Z1 - Z0)
    box((6.8, 6.8, 2.2), (0, 0, 1.1), mat(WHITE, .35, coat=.4), .4)
    lathe([(0, Z0), (R0, Z0), (R1, Z1), (R1 - .22, Z1), (R0 - .2, Z0 + .4), (0, Z0 + .4)], (0, 0, 0), g); top = 7.6
    torus(R1 - .1, .13, (0, 0, Z1), mat('#FFFFFF', .08, coat=1.)); torus(R0 - .05, .16, (0, 0, Z0 + .12), mat('#FFFFFF', .08, coat=1.))
    lathe([(0, Z0 + .03), (R0 - .23, Z0 + .42), (rad(top) - .24, top), (0, top)], (0, 0, 0), C); cr = mat('#C98B55', .5)
    lathe([(0, top + .01), (rad(top) - .26, top + .01), (rad(top) - .26, top + .22), (0, top + .22)], (0, 0, 0), cr)
    for a, z, v in ((-62, 6.5, 3.6), (-118, 5.5, 3.2), (-88, 4.3, 2.5), (-25, 4.9, 3.1), (-155, 6.9, 3.8), (-95, 6.9, 3.4)):
        c, s = math.cos(R(a)), math.sin(R(a)); r = rad(z); torus(.27, .07, (r * c, r * s, z), mat(WHITE, .2, coat=1), (pi / 2, 0, R(a + 90))); pts = []
        for k in range(14):
            u = k / 13 * math.sqrt(2 * (z - .1) / 9.8) ; pts.append(((r + v * u * .9) * c, (r + v * u * .9) * s, z - 4.9 * u * u))
        tube(pts, .17, C); e = pts[-1]; cyl(1., .1, (e[0], e[1], .06), C, .05)
        for k in range(7): ball(rn.uniform(.05, .13), (e[0] + rn.uniform(-.9, .9), e[1] + rn.uniform(-.9, .9), rn.uniform(.1, .9)), C, (1, 1, 1), 16)
    cyl(8.5, .06, (.3, -3.2, .03), C, .03).scale = (1, .52, 1)
    tube([(.5, .3, 26), (.45, .25, 18), (.42, .2, 12), (.4, .2, 7.7)], .34, C); [ball(rn.uniform(.06, .15), (.4 + rn.uniform(-1.3, 1.3), .2 + rn.uniform(-1, 1), top + rn.uniform(.3, 1.7)), C, (1, 1, 1), 16) for _ in range(16)]
    camera((-1.5, -46, 12.5), (0, 0, 8.3), 60, fstop=3)
@shot
def ten():
    day('#A9DDF7', az=-50, el=44); G = 4.3; w, h = 2 * G + 2.2, 5 * G + 5; k = 1100 / w; im = Image.new('RGB', (1100, round(h * k)), '#FFFDF8'); d = ImageDraw.Draw(im); d.text((550, 2.3 * k), 'COFFEE', font=F(168), fill='#2B3FF5', anchor='mm')
    P = [(((i % 2) + .5) * G + 1.1, 4 + (i // 2 + .5) * G) for i in range(10)]
    for x, y in P: d.ellipse(((x - 1.75) * k, (y - 1.75) * k, (x + 1.75) * k, (y + 1.75) * k), outline='#2B3FF5', width=9)
    im.save(f'{TEX_}/big10.png'); box((w, h, .5), (0, 0, .5), mat(WHITE, .6), .25); rquad(w, h, .9, (0, 0, .77), pic('big10', paper=True, rough=.5), (-pi / 2, 0, 0))
    for i, (x, y) in enumerate(P):
        x -= w / 2; y = h / 2 - y; last = i == 9; c, l = ('#FFC21A', '#FF4F2E') if last else ('#2B3FF5', WHITE); m = mat(c, .25, coat=.6); Z = .8
        lathe([(0, .02), (1.05, .02), (1.42, 3.6), (0, 3.6)], (x, y, Z), m); cyl(1.52, .34, (x, y, Z + 3.75), mat(l, .35, coat=.3), .1); cyl(1.3, .3, (x, y, Z + 4.0), mat(l, .35, coat=.3), .1); lathe([(1.2, 1.1), (1.26, 1.1), (1.38, 2.35), (1.31, 2.35)], (x, y, Z), mat(WHITE if not last else '#FFF1B8', .7))
        if last: [tube([(x, y, Z + 4.2), (x + s * .9, y - .1, Z + 5.3), (x + s * 1.5, y, Z + 4.7), (x, y, Z + 4.2)], .16, mat('#FF4F2E', .3, coat=.6)) for s in (-1, 1)]
    camera((-6, -34, 37), (.3, 3.2, 1.5), 50, fstop=4)
_s = stage_setup = None
if __name__ == '__main__': main()
