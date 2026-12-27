# The Timbro crew (marketing/instagram/STYLE.md): blue cap with the logo (nowhere else), white polo with a blue collar, blue apron, navy trousers.
# The same five people in every new reel and on every cover.   from crew import worker
from stage import *
LOGO, NAVY, WHITE = '#2B2FFF', '#1D2466', '#FFFFFF'
CREW = [(0, '#3A2416', 'crop', True), (2, '#15100E', 'bun', False), (1, '#1C1512', 'crop', False), (3, '#B5562B', 'long', False), (2, '#15100E', 'crop', True)]
def coin(r, loc, rot, face=WHITE, ring=LOGO):
    """the logo: a disc with a ring"""
    return group([cyl(r, .1, (0, 0, 0), mat(face, .4, coat=.3), .03, (pi / 2, 0, 0)), torus(r * .56, r * .13, (0, -.06, 0), mat(ring, .4), (pi / 2, 0, 0))], loc, rot)
def cap():
    """a baseball cap for the toy head: crown, button, curved peak, logo in front"""
    c = mat(LOGO, .6, sheen=.3); o = [lathe([(1.27, -.02), (1.29, .3), (1.2, .75), (.88, 1.16), (.4, 1.38), (0, 1.42)], (0, .1, .5), c, sub=1), ball(.13, (0, .1, 1.94), mat(WHITE, .5))]
    n, m = 14, 5; vs = []                                                         # the peak: a half moon in front, a little bent down at the sides
    for z in (0, -.11):
        for i in range(n + 1):
            a = R(200 + 140 * i / n)
            for j in range(m + 1): k = j / m; r0, x, y = 1.2, math.cos(a), math.sin(a); s = math.sin(pi * i / n) ** .6; r = r0 + .78 * k * s; vs.append((x * r, .1 + y * r, .66 + z - .1 * x * x + .06 * k * s))
    q = lambda t, i, j: t * (n + 1) * (m + 1) + i * (m + 1) + j; fs = [(q(0, i, j), q(0, i + 1, j), q(0, i + 1, j + 1), q(0, i, j + 1)) for i in range(n) for j in range(m)] + [(q(1, i, j), q(1, i, j + 1), q(1, i + 1, j + 1), q(1, i + 1, j)) for i in range(n) for j in range(m)] + [(q(0, i, m), q(0, i + 1, m), q(1, i + 1, m), q(1, i, m)) for i in range(n)]
    me = bpy.data.meshes.new('peak'); me.from_pydata(vs, [], fs); p = bpy.data.objects.new('peak', me); bpy.context.collection.objects.link(p); add(p, c); o.append(p)
    return o + [coin(.5, (0, -1.12, 1.24), (R(-24), 0, 0))]
def worker(i, x, y, z=0, face=0, s=.8):
    t, h, k, ta = CREW[i % 5]; p = Person(WHITE, t, h, k, apron=LOGO, trousers=NAVY, tache=ta, scale=s)
    for o in cap(): o.parent = p.hd
    for b in p.brows: b.location.z = .38
    torus(.62, .16, (0, 0, 6.5), mat(LOGO, .6), (0, 0, 0)).parent = p.body      # the logo is on the cap only, never on the tummy
    p.at(x, y, z, face); return p
