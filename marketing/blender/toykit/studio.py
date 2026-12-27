# The flat, one-colour studio of the covers, for whole films: ground, props and people of the "crew" reels (marketing/instagram/STYLE.md).
from crew import *; import random
BUTTER_, MINT_, LILAC_, PINK = '#FFCF4A', '#8FE0C4', '#C3A6FF', '#FF8FA0'
def studio(c, fstop=11):
    """floor and wall in one piece of one colour, soft light from the left. The picture is about 14 wide and 25 high; words live above z 14"""
    m = mat(c, .8); vs, fs = [], []; prof = [(-90, 0), (9, 0)] + [(9 + 7 * math.sin(R(q)), 7 - 7 * math.cos(R(q))) for q in range(9, 91, 9)] + [(16, 90)]
    for y, z in prof: vs += [(-90, y, z), (90, y, z)]
    for i in range(len(prof) - 1): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new('cyc'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('cyc', me); bpy.context.collection.objects.link(o); add(o, m)
    area((-15, -26, 28), (0, 0, 6), 13, 5200, '#FFF1DC'); area((18, -20, 14), (0, 0, 7), 12, 1300, '#E4E9FF'); area((0, 8, 30), (0, 2, 8), 10, 1500, '#FFFFFF'); world('#FFFFFF', .5)
    camera(0, 0, 60, fstop=fstop, keys=[(0, (0, -48.5, 13), (0, 0, 9.5), (0, -1, 6))])
def push(t, n, a=(0, -48.5, 13), b=(0, -45.5, 12.6), aim=(0, 0, 9.5), aim2=None): dolly(t, n, a, b, aim, aim2, foc=(0, -1, 6))
def pop(t, t0): return max(.001, spring((t - t0) * 1.5)) if t > t0 else .001
def rise(t, t0, T=.3):
    """0 to 1 with a hop past the end, for somebody jumping out of the floor"""
    u = max(0., min(1., (t - t0) / T)); return 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2
def big(s, size, c, loc, depth=.5):
    """a fat 3D letter"""
    k = bpy.data.curves.new('txt', 'FONT'); k.body = s; k.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts/archivo-800-wide.ttf'), check_existing=True); k.size = size; k.extrude = depth; k.bevel_depth = .09; k.bevel_resolution = 4; k.align_x = 'CENTER'; k.align_y = 'CENTER'; k.materials.append(mat(c, .35, coat=.5))
    o = bpy.data.objects.new('txt', k); bpy.context.collection.objects.link(o); o.rotation_euler = (pi / 2, 0, 0); return group([o], loc)
class Confetti:
    def __init__(c, t0, n=90, y=(-7, 4), seed=4):
        r = random.Random(seed); c.t0 = t0; ms = [mat(k, .5) for k in (ORANGE, LOGO, '#FFFFFF', PINK, MINT)]
        c.p = [(box((.42, .05, .26), (0, 0, -50), r.choice(ms), 0), r.uniform(-8, 8), r.uniform(*y), r.uniform(9, 24), r.uniform(4.5, 8), r.uniform(0, 6)) for _ in range(n)]
    def at(c, t):
        s = t - c.t0
        for o, x, y, z, v, a in c.p:
            if s < 0: o.location = (0, 0, -50); continue
            h = z * min(1, .35 + s / .3) - v * max(0, s - .12); o.location = (x + .5 * math.sin(s * 3 + a), y, max(.04, h)); o.rotation_euler = (s * 5 + a, s * 4, a) if h > .04 else (0, 0, a)
def tier(r, h, c, dots, m=20):
    return group([lathe([(0, 0), (r - .1, 0), (r, .3), (r, h - .3), (r - .3, h), (0, h)], (0, 0, 0), mat(c, .5), sub=1)] + [ball(.09 * r, ((r - .1) * math.cos(k * 2 * pi / m), (r - .1) * math.sin(k * 2 * pi / m), h - .05), mat(dots, .5)) for k in range(m)])
def candle(h=3.2, r=.42):
    """returns the candle and its flame"""
    f = group([lathe([(0, 0), (r, .3), (r * 1.2, .7), (r * .6, 1.3), (0, 1.8)], (0, 0, 0), mat('#FFB52E', .3, emit=2.2), sub=1)], (0, 0, h + .1)); return group([cyl(r, h, (0, 0, h / 2), mat(LOGO, .4, coat=.4), .06), f]), f
def cake():
    """whole cake, origin on the floor: two tiers, a candle (off = hide the flame)"""
    a, b = tier(5.3, 3.5, '#FFB3C1', CREAM), tier(3.5, 3.1, CREAM, PINK); b.location.z = 3.45; c, f = candle(); c.location.z = 6.5; return group([a, b, c]), a, b, c, f
def giulia(s=.84): return Person(PINK, 1, '#1C1512', 'bun', trousers='#2B3350', scale=s)
def marco(s=.84): return Person('#FF7A4D', 0, '#5B3420', 'crop', trousers='#3B2A4E', tache=True, scale=s)
LOOKS = [('#FFF4DF', 2, '#15100E', 'crop', '#7A3B4C'), ('#FF7A4D', 3, '#B5562B', 'long', '#3B2A4E'), ('#1F9E77', 0, '#8A4B2A', 'crop', '#2B3350'), ('#E8506A', 2, '#15100E', 'bun', '#3B2A4E'), ('#FFD9A8', 1, '#1C1512', 'bald', '#7A3B4C'), ('#C2497A', 0, '#3A2416', 'long', '#2B3350'), ('#F3E9DA', 1, '#2A1A12', 'crop', '#23474A'), ('#FF9E5E', 3, '#1C1512', 'bun', '#3B2A4E')]
def friend(i, s=.8, hat=None):
    c, t, h, k, tr = LOOKS[i % 8]; p = Person(c, t, h, k, trousers=tr, tache=i % 8 == 4, scale=s)
    if hat: o = group([lathe([(.72, 0), (0, 1.7)], (0, 0, 0), mat(hat, .5), sub=0), ball(.2, (0, 0, 1.75), mat('#FFFFFF', .6))], (0, .15, 1.22), (R(-6), 0, 0)); o.parent = p.hd
    return p
ui.SHOPS['marco'] = dict(ui.SHOPS['cafe'], who='MARCO')
_pts, _r = ui.slots(8, 900, 390)
class Card:
    """a loyalty card as big as a door; n(t) = stamps on it"""
    def __init__(c, w, n, shop='cafe'):
        c.w, c.h = w, w * 1220 / 960; seen = {}
        def f(t):
            k = n(t)
            if k not in seen: seen[k] = ui.card(shop, k)
            return seen[k]
        c.g = group([box((c.w + .5, .5, c.h + .5), (0, .3, 0), mat(CREAM, .4, coat=.3), .3), rquad(c.w, c.h, .057 * w, (0, 0, 0), pic(f, paper=True, rough=.35))])
    def slot(c, k): x, y = _pts[k]; return ((x + 30) / 960 - .5) * c.w, (.5 - y / 1220) * c.h
    @property
    def r(c): return _r / 960 * c.w
def stamper(r):
    """a rubber stamp pressing towards +y; origin at the rubber"""
    o = [cyl(r * 1.1, .3, (0, 0, 0), mat(CREAM, .5), .06, (pi / 2, 0, 0)), cyl(r * 1.4, .5, (0, -.4, 0), mat(ORANGE, .35, coat=.5), .12, (pi / 2, 0, 0)), lathe([(0, 0), (.5, 0), (.36, .7), (.32, 1.3), (.6, 1.9), (.7, 2.4), (.45, 2.8), (0, 2.9)], (0, 0, 0), mat('#B9793F', .4, coat=.5), sub=1)]
    o[2].rotation_euler = (pi / 2, 0, 0); o[2].location = (0, -.6, 0); return group(o)
def chair(c):
    m = mat(c, .45, coat=.4); return group([box((2.1, 2.0, .3), (0, 0, 1.75), m, .1), box((2.1, .28, 1.0), (0, .9, 3.2), m, .1)] + [tube([(x, .9, 1.8), (x, .95, 3.0)], .13, m) for x in (-.8, .8)] + [tube([(x * .8, y * .75, 1.7), (x, y * .95, 0)], .14, m) for x in (-1, 1) for y in (-1, 1)])
