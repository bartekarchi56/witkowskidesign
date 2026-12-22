# The other shots of the three films. Times inside a shot are seconds from its first frame.
from sets import *
from sets import SHOTS, shot
P0 = dict(barber=(0, 0, 12), salon=(0, -9, 10.6), cafe=(0, -2.6, 11.5))
SLEEVE = dict(barber=('#5B6B7E', .85), salon=('#F9EFE8', .85), cafe=('#C9A24A', .9))
def place(k, props=True):
    """the shop behind a phone, and the light on it"""
    x, y, z = P0[k]
    if k == 'barber':
        world('#1A2540', .3); barber_room(24, 1.9, -4.6); barber_chair((2.6, 18, -1.5), 25); area((0, 14, 16), (1, 24, 12), 5, 260, '#FFC98C')
        area((-3.5, 3.5, 14.5), (0, 0, 12), 2, 26, '#FFB870'); area((3.5, 2, 13.5), (0, 0, 11.6), 2, 14, '#FFC98C'); area((-2, -5, 15), (0, 0, 12), 4, 10, '#E6ECFF'); return .3
    if k == 'salon': world('#FFE9E0', .35); salon_room(); window_light(); salon_chair((-2.2, 8, 0), 150); return -.35
    world('#EBD9BF', .4); cafe_room(22); box((70, 7, .7), (0, 4, 8.4), wood('#3E2719', '#6E4B34', .32, .5, .35), .15); machine((-3.6, 13, 9.4), 12); box((70, 5, 2), (0, 13, 8.4), wood('#4A2C1B', '#7E5336'), .1); morning(); area((3, 3, 14), (0, -2, 11), 1.5, 45, '#FFDDB0'); return -.1
def inhand(k, scr, rot=(-6, -4, 7), tone='light', emit=1.):
    c, ro = SLEEVE[k]; body = '#E9D9D2' if k == 'salon' else '#1B1C20'
    return group(phone(scr, emit, body) + grip(skin(tone), mat(c, ro, bump=.15)), P0[k], [R(a) for a in rot])
def cam(k, keys, fstop=2.):
    """camera relative to the phone: [(seconds, offset, aim offset, focus offset)]"""
    p = V(P0[k]); return camera(0, 0, keys=[(T(t), p + V(a), p + V(b), p + V(c)) for t, a, b, c in keys], fstop=fstop)

# ------------------------------------------------ shots every film has
def fold_in(k, paper, sec, hit):
    """match cut: the paper card turns, flies into the phone and becomes the card on it"""
    ex = place(k); inhand(k, S.arrive(k, hit)); x, y, z = P0[k]
    if k == 'barber': area((-2.5, -7, 14.5), (0, 0, 12), 3, 42, '#FFE8CC')
    c = paper_card(paper, (0, 0, 0), (0, 0, 0), .05)
    move(c, [(0, (x + .1, y - 1.5, z + .1), (-6, -8, 6), .66), (hit * .45, (x + .1, y - 1.45, z + .12), (-4, 4, -4), .66), (hit, (x + .02, y - .12, z + .12), (-6, -4, 7), .42)]); show(c, 0, hit + .02)
    cam(k, [(0, (.4, -7.2, .5), (0, 0, .12), (0, -1.45, .1)), (hit * .5, (.35, -7.1, .5), (0, 0, .12), (0, -1.45, .1)), (hit, (.3, -7.0, .5), (0, 0, .12), (0, -.1, 0)), (sec, (.15, -6.6, .45), (0, 0, .12), (0, -.1, 0))]); return dict(exposure=ex)
def qr_scan(k, sec, beep):
    """focus runs from the shop behind to the phone reading the QR stand"""
    ex = place(k); x, y, z = P0[k]; col = dict(barber='#3B2213', salon='#FBF1EA', cafe='#4A2C1B')[k]
    box((16, 5, .5), (x, y + 2.6, z - 1.35), mat(col, .35, coat=.4) if k == 'salon' else wood(col, '#7E5336', .32, .5, .35), .12)
    group([box((1.62, .1, 2.12), (0, 0, 0), mat(dict(barber=BRASS, salon='#C79A5B', cafe=ESP)[k], .3, .9 if k != 'cafe' else 0), .05), quad(1.5, 2.0, (0, -.056, 0), pic(k + '-stand', paper=True, rough=.35)), box((1.7, .7, .12), (0, .1, -1.06), mat(dict(barber=BRASS, salon='#C79A5B', cafe=ESP)[k], .3, .9 if k != 'cafe' else 0), .04)], (x + .7, y + 1.9, z + .1), (R(-7), 0, R(-9)))
    g = inhand(k, S.scan(k, beep)); move(g, [(0, (x - 1.3, y - .3, z - 2.6), (-6, -8, 12)), (.75, (x - .2, y - .1, z - .22), (-6, -4, 7)), (sec, (x - .18, y - .1, z - .2), (-6, -4, 6))])
    cam(k, [(0, (.35, -8.9, .8), (.05, 0, .1), (0, 14, 0)), (.35, (.33, -8.85, .8), (.05, 0, .1), (0, 14, 0)), (1.1, (.28, -8.6, .78), (.05, 0, .1), (0, .1, 0)), (sec, (.15, -8.2, .72), (.05, 0, .1), (0, .1, 0))], 2.4); return dict(exposure=ex)
def closing(k):
    """the card and the logo, still"""
    ex = place(k); x, y, z = P0[k]; w, h = 1.62, 2.06; edge = mat(dict(barber=NAVY, salon='#F3CFC8', cafe=COB)[k], .35, coat=.4)
    b = box((w, .05, h), (0, 0, 0), edge, 0); bm = bmesh.new(); bm.from_mesh(b.data); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if abs(e.verts[0].co.y - e.verts[1].co.y) > .03], offset=.091, segments=10, affect='EDGES', profile=.5); bm.to_mesh(b.data); bm.free(); add(b, edge, .008)
    g = group([b, quad(w, h, (0, -.027, 0), pic(k + '-card', .72 if k == 'barber' else .8, rough=.3))]); move(g, [(0, (x, y, z - .35), (-4, 0, 26)), (.7, (x, y, z), (-4, 0, 5)), (.95, (x, y, z), (-4, 0, 4))])
    box((3.4, 1.4, .12), (x, y + .1, z - 1.12), mat(dict(barber=BRASS, salon='#C79A5B', cafe=ESP)[k], .25, .9 if k != 'cafe' else 0., coat=.3), .05)
    if k == 'barber': area((-2, -4, 14.5), (0, 0, 12), 2, 9, '#FFE2BC')
    cam(k, [(0, (.25, -10.4, .75), (.0, 0, .38), (0, 0, 0))], 2.2); return dict(exposure=ex)
def bedroom(k, scr):
    """night: a phone on the bedside table"""
    c = dict(barber=('#1C2744', '#26324F', '#6C8FD6', '#7FA2FF', '#3B4A73', '#0A1430'), salon=('#3A2742', '#4A3450', '#9A86CF', '#A89BFF', '#6B4A6B', '#1A0F24'))[k]
    world(c[5], .22); w = mat(c[0], .85); box((60, .4, 40), (0, 20, 10), w, 0); box((9, 7, .5), (0, .8, 9.6), wood('#3A2317', '#6A4730'), .12); fr = mat(c[1], .6); box((8, .2, 13), (4.5, 19.7, 16), mat(c[2], .5, emit=1.1), 0)
    for x in (.5, 4.5, 8.5): box((.35, .4, 13), (x, 19.5, 16), fr)
    for z in (9.6, 16, 22.4): box((8.4, .4, .35), (4.5, 19.5, z), fr)
    for x, z, a, b in ((-5, 9.2, 7, 2.2), (-4, 11, 4, 1.4)): ball(1, (x, 13, z), mat(c[4], .95, bump=.3, bscale=2), (a, 4, b))
    group(phone(scr, 1.5, '#E9D9D2' if k == 'salon' else '#1B1C20'), (0, 0, 10.74), (R(-9), 0, R(6))); al = mat('#C9CCD2', .3, .8); box((1.05, .8, .16), (0, .12, 9.93), al, .06); box((.4, .2, .5), (0, .3, 10.2), al, .06)
    if k == 'barber':
        lathe([(0, .02), (.36, .02), (.4, .06), (.44, 1.2), (.415, 1.2), (.375, .1), (0, .08)], (.98, .95, 9.86), mat('#FFFFFF', .03, trans=1.), sub=1); cyl(.385, .75, (.98, .95, 10.35), mat('#DCE9FF', .02, trans=1.), .02)
        torus(.33, .075, (-.98, .25, 9.95), mat('#5B3A22', .5)); cyl(.24, .1, (-.98, -.09, 10.0), mat(BRASS, .22, 1.), .03, (R(70), 0, 0)); ball(.17, (-.98, -.15, 10.0), mat('#F4EBDD', .3, emit=.1), (1, .15, 1))
    else: vase((-1.0, .35, 9.85), .4, 3)
    a = area((7, 12, 20), (0, 0, 10), 4, 160, c[3]); area((-5, -2, 14), (0, 0, 10), 4, 7, '#5B78C8'); return a
def glow(t, p=.8):
    l = point((0, -1.3, 11), 0, '#C9D8FF', .4)
    for s, v in ((0, 0), (t, 0), (t + .2, p)): l.data.energy = v * 10; l.data.keyframe_insert('energy', frame=T(s))
def flat_phone(k, scr, top):
    g = group(phone(scr, 1.15), (0, 0, top + .05), (R(-90), 0, R(-8))); return g
def note(k, t0, sec, z=10.95):
    """extreme close-up of the message"""
    bedroom(k, S.notify(k, t0)); glow(-.3); camera(0, 0, keys=[(0, (.3, -3.7, 11.0), (.03, 0, z), (0, -.08, z)), (T(sec), (.12, -3.25, 11.0), (.03, 0, z), (0, -.08, z))], fstop=2.); return dict(exposure=.2)

# ------------------------------------------------ barber
@shot
def b_walk():
    """he walks off and checks himself in the shop window"""
    world('#C9D6EA', .55); box((60, 200, .3), (0, 40, -.15), mat('#8C8A88', .9, bump=.2), 0); w = mat('#23406B', .5, coat=.2); br = mat(BRASS, .25, 1.)
    for k in range(6):
        y = -14 + k * 15; box((1, 3, 30), (6.4, y, 15), w, .1); box((1, 12, 5), (6.4, y + 7.5, 2.5), w, .1); box((1, 12, 8), (6.4, y + 7.5, 25), mat('#F4E9D4', .6), .1); box((.1, 12, 16), (6.0, y + 7.5, 13), mat('#7C90AE', .03, 1.), 0); box((1.2, 12, .4), (6.3, y + 7.5, 21), br, .08); box((1.2, 12, .4), (6.3, y + 7.5, 5.1), br, .08)
        ball(.8, (4.6, y, 21), mat('#FFC37A', .3, emit=9))
    rnd = random.Random(4)
    for k in range(9): box((8, 10, rnd.uniform(24, 40)), (-15 - rnd.uniform(0, 3), 10 + k * 11, 14), mat(rnd.choice(('#D8B08C', '#C98A6A', '#E6D3B5')), .8), .1)
    for k in range(5): ball(2.6, (-8.5, 22 + k * 16, 17), mat('#5C7A4A', .9, bump=.5, bscale=3), (1, 1, 1.2)); cyl(.3, 15, (-8.5, 22 + k * 16, 7.5), mat('#5A4232', .8))
    g = person(.6, 0, 14, 0, 'light', 'crop', m=mat('#7A5230', .75, bump=.15, bscale=20), legs=mat('#28344E', .9), arm_l=[(-1.55, -.1, -.6), (-1.95, -.1, -2.7), (-1.7, .6, -4.6)], arm_r=[(1.55, -.1, -.6), (1.95, -.1, -2.7), (1.7, .4, -4.6)])
    collar = torus(.66, .17, (0, -.12, .12), mat('#7A5230', .75, bump=.15, bscale=20)); collar.parent = g
    hd = [o for o in g.children if o.location.z > 1.2]; e = empty(); e.parent = g
    for o in hd: o.parent = e
    for t, a in ((0, 0), (.9, 0), (1.35, -58), (2.4, -58), (2.96, -30)): e.rotation_euler = (0, 0, R(a)); e.keyframe_insert('rotation_euler', frame=T(t))
    for k in range(34): t = k * .1; g.location = (.6 + .07 * math.sin(t * 6), 3.4 * t, 14 + .11 * abs(math.sin(t * 6))); g.rotation_euler = (0, R(1.2 * math.sin(t * 6)), 0); g.keyframe_insert('location', frame=T(t)); g.keyframe_insert('rotation_euler', frame=T(t))
    area((-14, -10, 34), (0, 6, 12), 10, 1500, '#FFE2BC'); area((3, 40, 26), (0, 6, 14), 8, 1400, '#FFC98C')
    c = camera(0, 0, keys=[(T(t), (-4.6 + .2 * t, -23 + 3.4 * t, 14.8), (1.9, 3.4 * t, 13.9), (.6, 3.4 * t, 15)) for t in (0, 1.5, 3.2)], fstop=1.6); handheld(c, 3.2, .04); return dict(exposure=-.35)
@shot
def b_calendar():
    """three Mondays drop off the wall"""
    world('#1A2540', .5); box((60, .4, 40), (0, .4, 12), mat('#22365A', .75, bump=.08), 0); pg = [pic(f'cal-{n}', paper=True, rough=.75) for n in (3, 10, 17, 24)]
    box((3.5, .14, 4.5), (0, .13, 11.9), mat('#3B2213', .5), .05); quad(3.1, 3.56, (0, .04, 11.75), pg[3]); box((3.3, .22, .34), (0, -.03, 13.62), mat(BRASS, .25, 1.), .05)
    for k in (-1, 1): torus(.16, .035, (k * .9, -.12, 13.6), mat('#D8DCE4', .16, 1.), (0, pi/2, 0))
    for k, t in ((0, .42), (1, 1.72), (2, 2.42)):
        o = quad(3.1, 3.56, (0, 0, -1.78), pg[k]); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; h = group([o]); y = .012 - .009 * (2 - k); d = (-1, 1, -1)[k]
        move(h, [(0, (0, y, 13.53), (0, 0, 0)), (t - .12, (0, y, 13.53), (0, 0, 0)), (t, (0, y - .01, 13.56), (5, 0, 0)), (t + .16, (.1 * d, -.7, 13.2), (-22, 9 * d, 0)), (t + .36, (.45 * d, -1.5, 10.6), (-50, 24 * d, 6)), (t + .6, (.9 * d, -1.9, 4.5), (-70, 40 * d, 10))]); show(h, 0, t + .62)
    area((-7, -8, 18), (0, 0, 12), 3, 190, '#FFC98C'); area((6, -7, 13), (0, 0, 12), 3, 45, '#BFD0FF'); camera((-1.2, -15.5, 12.4), (.1, 0, 12.15), focus=(0, 0, 12), fstop=2.8); return dict(exposure=.1)
@shot
def b_fridge():
    """his paper card, under a pizza menu"""
    world('#C9D3E6', .35); box((60, .4, 40), (0, .4, 12), mat('#E9E4D8', .28, coat=.5, bump=.015, bscale=30), 0); box((.3, .9, 12), (2.9, -.35, 12), mat('#D8DCE4', .16, 1.), .1)
    c = paper_card('barber-paper-5', (-.1, .1, 11.8), (0, R(-5), 0), .04); c.scale = (1.35,) * 3; mg = lambda x, z, col: cyl(.2, .14, (x, .06, z), mat(col, .3, coat=.5), .04, (pi/2, 0, 0)); mg(-.15, 12.5, '#1E3B66'); mg(1.85, 14.6, '#D9A441'); mg(-2.0, 14.0, '#2E5B4C')
    for x, z, a, col in ((1.75, 13.9, 6, '#F2C98A'), (-2.0, 13.3, -7, '#9CC3BD')): quad(1.2, 1.2, (x, .18, z), mat(col, .8), (0, R(a), 0))
    p = quad(2.5, 3.5, (0, 0, 0), pic('pizza', paper=True, rough=.35)); p.modifiers.new('s', 'SOLIDIFY').thickness = .02; m = cyl(.24, .16, (0, -.09, 1.45), mat('#B5452F', .3, coat=.5), .04, (pi/2, 0, 0)); g = group([p, m])
    move(g, [(0, (4.2, -.7, 13.6), (6, 22, 0)), (.55, (4.2, -.7, 13.6), (6, 22, 0)), (1.25, (.35, -.12, 11.5), (2, 5, 0)), (1.4, (.3, -.07, 11.45), (0, 4, 0))]); area((-7, -7, 17), (0, 0, 12), 3, 150, '#FFE2BC'); area((6, -8, 12), (0, 0, 12), 4, 50, '#DCE6FF')
    camera(0, 0, keys=[(0, (-1.0, -12.2, 12.2), (0, 0, 12.1), (0, 0, 11.8)), (T(2.85), (-.7, -11.4, 12.1), (.05, 0, 12.0), (0, 0, 11.8))], fstop=2.4); return dict(exposure=-.1)
@shot
def b_match(): return fold_in('barber', 'barber-paper-5', 2.1, .75)
@shot
def b_scan(): return qr_scan('barber', 2.6, 1.25)
@shot
def b_slide():
    ex = place('barber'); inhand('barber', S.slide_in('barber', .25, 1.05)); cam('barber', [(0, (.5, -7.4, .5), (0, 0, .12), (0, -.1, 0)), (3.0, (.2, -6.5, .42), (0, 0, .1), (0, -.1, 0))]); return dict(exposure=ex)
@shot
def b_stamps():
    ex = place('barber'); inhand('barber', S.stamps('barber', 0, [.84, 1.96, 2.68, 3.32, 4.28])); cam('barber', [(0, (.2, -6.5, .42), (0, 0, .1), (0, -.1, 0))]); return dict(exposure=ex)
@shot
def b_wide():
    """three weeks of nothing: only the moonlight moves"""
    a = bedroom('barber', S.notify('barber', 99, 99)); s = spot((9, 14, 24), (-4, 8, 9), 900, '#8FB0FF', 26, .5)
    for t, x in ((0, -8), (2.1, 3)): s.rotation_euler = (V((x, 9, 9)) - s.location).to_track_quat('-Z', 'Y').to_euler(); s.keyframe_insert('rotation_euler', frame=T(t))
    camera((-1.2, -15, 13.2), (.2, 0, 11.7), focus=(0, 0, 10.8), fstop=2.6); return dict(exposure=.55)
@shot
def b_night2():
    bedroom('barber', S.notify('barber', .22, .2)); glow(.2); camera(0, 0, keys=[(0, (-.75, -7.6, 11.6), (0, 0, 11.0), (0, -.1, 10.9)), (T(1.5), (-.6, -6.6, 11.4), (0, 0, 10.98), (0, -.1, 10.9))], fstop=1.8); return dict(exposure=.2)
@shot
def b_note(): return note('barber', .05, 3.4)
@shot
def b_sixth():
    ex = place('barber'); inhand('barber', S.stamps('barber', 5, [.42], 1.15)); cam('barber', [(0, (.25, -4.6, .3), (.02, 0, .2), (0, -.1, .1)), (2.3, (.12, -4.2, .26), (.02, 0, .17), (0, -.1, .1))]); return dict(exposure=ex)
@shot
def b_end(): return closing('barber')

# ------------------------------------------------ salon
@shot
def s_slot():
    """her name fades out of Tuesday"""
    world('#FFE9E0', .35); salon_room(); window_light(); box((16, 9, .4), (0, -8, 8.2), wood('#C89B72', '#EBCBA6', .35, .4), .12); m = mat('#E9D9D2', .25, .8)
    group([box((3.0, .12, 3.72), (0, 0, 0), m, .05), rquad(2.86, 3.58, .1, (0, -.063, 0), mat('#050506', .15, spec=.15)), quad(2.72, 3.4, (0, -.066, 0), pic(S.booking(1.0), .8)), box((1.2, 1.4, .15), (0, .5, -1.8), m, .05)], (0, -9, 10.3), (R(-14), 0, R(5))); vase((2.4, -6.6, 8.4), .55, 5)
    for k in range(2): cyl(.09, 1.5, (-1.9 + k * .3, -10.4, 8.49), mat(('#5B2145', '#C79A5B')[k], .3, coat=.6), .04, (pi/2, 0, R(20 + 25 * k)))
    camera(0, 0, keys=[(0, (1.7, -30, 12.6), (.0, -9, 11.1), (0, -9.1, 10.6)), (T(3.3), (.9, -26, 12.2), (.0, -9, 11.0), (0, -9.1, 10.6))], fstop=1.8); return dict(exposure=-.35)
def home(c='#DCE3DA'):
    world('#FFF1E4', .45); box((70, .4, 40), (0, 12, 18), mat(c, .9), 0); box((60, 26, .4), (0, 3, 7.8), wood('#A97C55', '#D2A87E', .4, .4), .1); area((-10, -6, 20), (0, 0, 9), 6, 420, '#FFE8CC'); area((9, 5, 16), (0, 0, 9), 4, 170, '#FFD9BC'); area((2, -14, 15), (0, 0, 9), 8, 100, '#EAF0FF')
@shot
def s_bag():
    """school bag zipped shut"""
    home('#CFDCE4'); m = mat('#3F6FA8', .85, bump=.25, bscale=30); m2 = mat('#E8B04A', .8, bump=.2, bscale=30); z = mat('#E6E3DC', .25, .9)
    g = group([blob([('e', (0, 0, 1.9), (1.45, .8, 1.9)), ('e', (0, 0, .9), (1.5, .85, .95))], m, .06, 10), blob([('e', (0, -.62, 1.15), (1.15, .5, .9))], m2, .05, 8), tube([(-.35, .1, 3.7), (0, .1, 4.2), (.35, .1, 3.7)], .09, m), tube([(-1.4, -.28, 1.6), (-1.05, -.4, 3.0), (0, -.45, 3.55), (1.05, -.4, 3.0), (1.4, -.28, 1.6)], .05, z)], (0, 0, 8.0), (0, 0, R(-14)))
    s = box((.16, .12, .4), (0, 0, 0), mat('#F6C445', .3, .8), .04); s.parent = g; move(s, [(0, (-1.38, -.4, 1.75), (0, 0, 0)), (.25, (-1.38, -.4, 1.75), (0, 0, 0)), (.55, (-.8, -.55, 3.2), (0, 40, 0)), (.75, (.2, -.58, 3.5), (0, 90, 0)), (1.0, (1.1, -.5, 2.8), (0, 150, 0))])
    for x, c, h in ((2.4, '#D9583C', 1.5), (2.75, '#2E5B4C', 1.2), (3.1, '#E9D9A8', 1.6)): box((.28, 1.2, h), (x, .6, 8 + h/2), mat(c, .6), .04)
    c = camera(0, 0, keys=[(0, (1.2, -15, 11.6), (.2, 0, 10.6), (0, -.5, 10)), (T(1.2), (.8, -14.2, 11.5), (.2, 0, 10.6), (0, -.5, 10))], fstop=2.); handheld(c, 1.2, .07, 3); return dict(exposure=-.45)
@shot
def s_laptop():
    home('#E6DCE6'); al = mat('#C9CCD2', .3, .9); box((4.2, 2.9, .12), (0, 0, 8.08), al, .05); k = mat('#2A2C33', .6)
    for i in range(12):
        for j in range(4): box((.27, .3, .05), (-1.7 + i * .31, .1 + j * .36, 8.16), k, .03)
    group([box((4.2, .1, 2.8), (0, 0, 1.4), al, .05), quad(4.0, 2.5, (0, -.056, 1.42), pic('laptop', .75))], (0, 1.45, 8.12), (R(-14), 0, 0)); group(cup('#5B2145', '#5A3219', False), (2.9, -.4, 8.0), (0, 0, R(-30)), 1.1); h = mat('#C9A24A', .9)
    for sd in (-1, 1): q = hand(skin('light'), 'hold', sd); q.scale = (.9,) * 3; q.rotation_mode = 'ZXY'; move(q, [(t / 8, (-sd * .8, -.95 + .04 * (t % 2), 8.55 + .07 * ((t + (sd > 0)) % 2)), (-100, 0, 180 + sd * 8)) for t in range(11)]); tube([(-sd * .85, -1.75, 8.4), (-sd * 1.3, -3, 8.4), (-sd * 1.9, -5.5, 8.6)], [.3, .42, .55], h)
    c = camera(0, 0, keys=[(0, (-2.0, -14, 14.2), (.2, .4, 9.5), (0, 1.4, 9.5)), (T(1.2), (-1.4, -13.4, 14), (.2, .4, 9.5), (0, 1.4, 9.5))], fstop=2.2); handheld(c, 1.2, .07, 5); return dict(exposure=-.45)
@shot
def s_shopping():
    home('#EBD8CC')
    for k, (x, y, s, a, b, ph) in enumerate(((-1.0, 0, 1.0, '#D98C97', '#FBEFEA', 0), (1.0, .7, 1.2, '#5B2145', '#C79A5B', 1.4))):
        p = mat(a, .65); hh = 2.7 * s; o = [box((1.9 * s, 1.0 * s, hh), (0, 0, -hh/2 - 1.2), p, .03), box((1.95 * s, 1.05 * s, .4), (0, 0, -hh * .55 - 1.2), mat(b, .5), .02), blob([('e', (.1, 0, -1.2), (.7 * s, .35 * s, .4))], mat('#FFFFFF', .9, bump=.4), .05, 3)]
        for q in (-.3, .3): o.append(tube([(-.5 * s, q, -1.25), (-.42 * s, q * .5, -.4), (0, 0, 0), (.42 * s, q * .5, -.4), (.5 * s, q, -1.25)], .035, mat(b, .6)))
        g = group(o, (x, y, 13.0 + .3 * k)); h = hand(skin('light'), 'fist', 1); h.location = (0, .1, .08); h.rotation_euler = (R(180), 0, 0); h.parent = g; t = tube([(0, .1, 1.35), (.06, .13, 3), (.12, .16, 5)], [.56, .6, .66], mat('#F3E8DF', .85)); t.parent = g
        for i in range(8): t = i * .2; g.rotation_euler = (0, R(7 * math.sin(t * 5 + ph)), R(12)); g.location.z = 13.0 + .3 * k + .09 * abs(math.sin(t * 5 + ph)); g.keyframe_insert('rotation_euler', frame=T(t)); g.keyframe_insert('location', frame=T(t))
    c = camera(0, 0, keys=[(0, (1.2, -17, 11.6), (.1, 0, 11.3), (0, 0, 11)), (T(1.7), (.4, -16, 11.5), (.1, 0, 11.3), (0, 0, 11))], fstop=2.); handheld(c, 1.7, .09, 7); return dict(exposure=-.45)
@shot
def s_colour():
    ex = place('salon'); inhand('salon', S.dye('salon', .35, 1.5)); cam('salon', [(0, (.5, -7.4, .5), (0, 0, .12), (0, -.1, 0)), (2.7, (.2, -6.4, .42), (0, 0, .1), (0, -.1, 0))]); return dict(exposure=ex)
@shot
def s_scan(): return qr_scan('salon', 3.2, 1.55)
@shot
def s_stamps():
    """a new hairstyle in the mirror with every stamp"""
    ex = place('salon'); H = [2.08, 2.92, 3.64, 4.40]; inhand('salon', S.stamps('salon', 0, H)); st = [('#8A4322', 2.6), ('#2A1912', 1.5), ('#D98E4A', 3.0), ('#5B2145', 1.1), ('#B4502A', 2.2)]
    for k, (c, l) in enumerate(st):
        g = person(-1.55, 7.6, 11.2, -12, 'light', 'long', c, m=mat('#F9EFE8', .85, bump=.1), woman=True, length=l); show(g, 0 if k == 0 else H[k - 1] + .04, H[k] + .04 if k < 4 else None)
    p = V(P0['salon']); camera(0, 0, keys=[(0, p + V((.75, -7.6, .75)), p + V((-.12, 0, .22)), p + V((0, -.05, 0)))], fstop=3.4); return dict(exposure=ex)
@shot
def s_dusk():
    """day runs into dusk over the empty chair"""
    s_empty(); sc = bpy.context.scene; c = sc.camera; c.animation_data_clear(); c.data.animation_data_clear(); c.location = (-1.2, -31, 10.6); c.rotation_quaternion = (V((.3, 4, 8.6)) - c.location).to_track_quat('-Z', 'Y')
    for o in list(bpy.data.objects):
        if o.animation_data and o.type == 'EMPTY': o.animation_data_clear(); o.rotation_euler[2] = R(152)
        if o.type == 'LIGHT':
            l = o.data; e, cl = l.energy, l.color.copy(); sun = l.type == 'SUN'
            for t, f, k in ((0, 1, cl), (.5, .85, lin('#FFB077')[:3]), (1.4, .03 if sun else .13, lin('#7F86C9')[:3])): l.energy = e * f; l.color = k; l.keyframe_insert('energy', frame=T(t)); l.keyframe_insert('color', frame=T(t))
            if sun: r0 = o.rotation_euler.copy(); o.keyframe_insert('rotation_euler', frame=0); o.rotation_euler = V((-.8, .3, -.22)).to_track_quat('-Z', 'Y').to_euler(); o.keyframe_insert('rotation_euler', frame=T(1.4))
    b = sc.world.node_tree.nodes['Background'].inputs[1]
    for t, v in ((0, .35), (1.4, .09)): b.default_value = v; b.keyframe_insert('default_value', frame=T(t))
    return dict(exposure=-.35)
@shot
def s_night():
    bedroom('salon', S.notify('salon', 1.1, 1.0)); glow(1.0, 1.1); camera(0, 0, keys=[(0, (-.9, -9.2, 11.9), (-.15, 0, 11.15), (0, -.1, 10.9)), (T(2.7), (-.55, -6.8, 11.5), (-.1, 0, 11.05), (0, -.1, 10.9))], fstop=1.9); return dict(exposure=.35)
@shot
def s_note(): return note('salon', .05, 3.6)
@shot
def s_smile():
    """she smiles and calls"""
    world('#FFE9E0', .4); salon_room(); window_light(.7)
    sh = mat('#E8D3E0', .85, bump=.1); g = person(0, -4, 10, 172, 'light', 'long', '#8A4322', m=sh, woman=True, length=2.6, arm_l=[(-1.1, -.1, -.6), (-1.7, .3, -2.5), (-1.0, 1.5, -3.6)], arm_r=[(1.1, -.1, -.6), (1.75, .5, -2.5), (1.25, 1.75, -1.55)])
    for o in list(g.children):
        if o.type == 'CURVE' and abs(o.data.splines[0].bezier_points[0].co.z + .5) < .02: bpy.data.objects.remove(o)
    sm = tube([(-.3, .8, -.43), (-.15, .9, -.53), (0, .93, -.565), (.15, .9, -.53), (.3, .8, -.43)], [.014, .032, .042, .032, .014], mat('#B5525A', .4)); sm.parent = g; sm.location = (0, .1, 1.5)
    alive(g, 172, 2.2, 1.5, .8)
    p = group(phone('salon-wallet-4', .9, '#E9D9D2') + grip(skin('light'), None, (.45, -.35, -1.75))); p.parent = g
    move(p, [(0, (.75, 2.0, .15), (-22, 0, 8)), (.95, (.75, 2.0, .2), (-22, 0, 8)), (1.45, (1.0, .95, 1.35), (-8, 22, 70)), (2.2, (1.0, .93, 1.37), (-8, 22, 70))])
    area((6, 4, 16), (0, -4, 11), 3, 130, '#FFD9BC'); area((-3, -16, 14), (0, -4, 11), 4, 90, '#FFF1E4'); camera(0, 0, keys=[(0, (1.5, -20, 12.2), (.1, -4, 11.6), (0, -5, 11.6)), (T(2.2), (1.0, -18.8, 12.1), (.1, -4, 11.6), (0, -5, 11.6))], fstop=1.6); return dict(exposure=-.3)
@shot
def s_end(): return closing('salon')

# ------------------------------------------------ cafe
@shot
def c_dash():
    """card number two, under the parking tickets"""
    world('#CFE0F2', .7); d = mat('#2A2D33', .7, bump=.3, bscale=40); blob([('e', (0, 1.5, 8.4), (9, 4.2, 1.5)), ('e', (4.5, .4, 8.5), (3, 2, 1.25))], d, .16, 10); box((40, .2, 20), (0, 16, 18), mat('#BFD9F2', .5, emit=1.0), 0)
    for k in range(7): box((3.4, 1, 5 + (k * 37 % 5)), (-12 + k * 4, 14, 10 + (k * 37 % 5) / 2), mat(('#C98A6A', '#D8B08C', '#B9A58C')[k % 3], .9), .1)
    tube([(-9, 5, 9), (-8, 4.6, 14), (-6, 4, 19)], .5, d); torus(3.1, .24, (-3.6, -2.6, 9.0), mat('#17181C', .5), (R(64), 0, R(8))); ball(.95, (-3.6, -2.4, 8.9), mat('#1E2025', .5), (1, .5, 1))
    ind = mat('#3BE06A', .4, emit=6); a = ball(.09, (-2.2, -1.9, 9.55), ind)
    for k in range(9): a.hide_render = k % 2 == 1; a.keyframe_insert('hide_render', frame=T(k * .33))
    flat = lambda n, w, h, a: group([quad(w, h, (0, 0, 0), pic(n, paper=True, rough=.7), (0, R(a), 0))]); c = paper_card('cafe-paper-3', (0, 0, 0), (0, 0, 0), .06); c.scale = (1.35,) * 3; c.location = (.55, -.61, 10.12); c.rotation_euler = (R(-58), R(-6), 0)
    for k, (t, l, r) in enumerate(((.75, (.95, -.66, 10.22), 14), (1.15, (.2, -.69, 10.27), -11), (1.5, (.75, -.72, 10.32), 5))): g = flat('ticket', 1.5, 2.55, r); move(g, [(0, (6, .6, 11.4), (-58, 0, 0)), (t - .42, (6, .6, 11.4), (-58, 0, 0)), (t, l, (-58, 0, 0))]); show(g, t - .42)
    area((-8, 8, 20), (0, 0, 9), 5, 520, '#FFE8CC'); area((6, -8, 18), (0, 0, 9), 6, 160, '#EAF0FF'); cm = camera(0, 0, keys=[(0, (.9, -11.5, 15.6), (.5, 0, 10.35), (.5, -.5, 10)), (T(2.6), (.5, -10.8, 15.2), (.5, 0, 10.3), (.5, -.5, 10))], fstop=2.4); handheld(cm, 2.6, .07, 9); return dict(exposure=-.5)
@shot
def c_coat():
    """card number three, in last winter's coat"""
    world('#20262F', .35); box((60, .4, 40), (0, 6, 14), wood('#2A1A12', '#4A3022', .5, .5, .2, 'Z'), 0); cyl(.16, 30, (0, 1, 19.5), mat(BRASS, .25, 1.), .02, (0, pi/2, 0))
    def coat(x, c, sway, y=1.):
        m = mat(c, .95, sheen=.3, bump=.4, bscale=35); o = [blob([('c', (-1.0, 0, -1.0), (1.0, 0, -1.0), .55, .55), ('e', (0, 0, -3.4), (1.55, .75, 2.6)), ('e', (0, 0, -6.6), (1.75, .8, 3.0)), ('c', (-1.5, 0, -1.3), (-1.85, .05, -6.2), .48, .42), ('c', (1.5, 0, -1.3), (1.85, .05, -6.2), .48, .42)], m, .08, 8), tube([(-1.1, 0, -.75), (0, 0, -.1), (0, 0, .35), (.18, 0, .6), (0, 0, .78), (-.17, 0, .6)], .05, mat('#D8DCE4', .16, 1.))]
        g = group(o, (x, y, 18.9)); [(setattr(g, 'rotation_euler', (0, 0, 0) if sway is None else (0, R(sway * math.cos(k * .9) * math.exp(-k * .22)), 0)), g.keyframe_insert('rotation_euler', frame=T(k * .3))) for k in range(13)]; return g, m
    for x, c in ((-6.6, '#5B2145'), (-3.5, '#C9A24A'), (4.2, '#2E5B4C'), (7.2, '#8A3B2A')): coat(x, c, 3.5, 1.6)
    g, m = coat(.3, '#46618F', 1.2, .2); pk = box((1.55, .22, 1.7), (.55, -.86, -6.2), m, .1); lip = box((1.62, .28, .3), (.55, -.9, -5.42), m, .08); pk.parent = lip.parent = g
    for z in (-2.6, -4.0, -5.4): b = cyl(.17, .08, (-.35, -.86, z), mat('#2A1A12', .3, coat=.6), .02, (pi/2, 0, 0)); b.parent = g
    c = paper_card('cafe-paper-3', (0, 0, 0), (0, 0, 0), .04); c.parent = g; c.location = (.55, -.84, -5.12); c.rotation_euler = (R(-3), R(7), 0); c.scale = (.8,) * 3
    s = spot((-5, -12, 20), (.6, 0, 13.4), 330, '#FFD9A8', 24, .8); area((8, -5, 15), (0, 0, 13), 3, 28, '#8FB0FF'); camera(0, 0, keys=[(0, (-1.6, -23, 15.2), (.3, 0, 14.6), (.5, -.8, 13.5)), (T(3.5), (.4, -10.5, 14.2), (.8, 0, 13.75), (.8, -.8, 13.6))], fstop=1.8); return dict(exposure=.25)
@shot
def c_zero():
    """a blank card, and she thinks about it"""
    ex = place('cafe'); b = person(2.3, 7.2, 13.4, 170, 'deep', 'crop', '#17100C', m=mat('#F6EEDF', .85, bump=.1, bscale=30), arm_l=[(-1.5, -.1, -.6), (-2.2, .5, -2.6), (-1.6, 1.6, -4.4)], arm_r=[(1.5, -.1, -.6), (2.2, .5, -2.6), (1.6, 1.6, -4.4)]); a = lathe([(1.5, -5.6), (1.53, -4), (1.36, -2.6), (1.42, -1.7)], (0, -.02, 0), mat(COB, .7, bump=.1), sub=1); a.parent = b
    alive(b, 170, 3.8, 3, .8)
    c = paper_card('cafe-paper-0', (0, 0, 0), (0, 0, 0), .06); c.scale = (1.15,) * 3; h = hand(skin('light'), 'hold', -1); h.location = (.62, 1.0, -.72); h.rotation_euler = (R(-4), R(-14), R(8)); th = blob([('c', (.72, .02, -.75), (.5, -.12, -.32), .14, .1)], skin('light'), .03, 6); sl = tube([(.8, .52, -1.9), (1.2, .7, -3), (2, 1.2, -5)], [.4, .5, .6], mat('#C9A24A', .9, bump=.2))
    g = group([c, h, th, sl]); move(g, [(0, (.9, -2.4, 9.3), (-6, 0, 10)), (.55, (0, -2.6, 11.45), (-6, 0, 4)), (1.9, (0, -2.6, 11.45), (-6, 0, 3)), (2.5, (.05, -2.6, 11.25), (-12, 3, 1)), (3.75, (.12, -2.6, 10.95), (-20, 5, 0))])
    cam('cafe', [(0, (.2, -9.6, 1.5), (.15, 0, .35), (0, 0, 0)), (3.75, (.1, -8.7, 1.4), (.15, 0, .25), (0, 0, -.1))], 2.); return dict(exposure=ex)
@shot
def c_match(): return fold_in('cafe', 'cafe-paper-7', 2.75, 1.45)
@shot
def c_scan(): return qr_scan('cafe', 2.6, 1.35)
def bar(cool=False):
    world('#EBD9BF' if not cool else '#B9CBE6', .4); cafe_room(20); box((70, 7, .7), (0, 2, 9.4), wood('#3E2719', '#6E4B34', .32, .5, .35), .15); counter_front(); machine((3.4, 11, 9.4), -10); box((70, 5, 2), (0, 11, 8.4), wood('#4A2C1B', '#7E5336'), .1)
    if not cool: morning(); area((2, 4, 12.5), (0, 0, 10), 1.5, 50, '#FFDDB0'); return
    area((-14, -4, 18), (0, 0, 10), 9, 330, '#AFC6F0'); area((9, 8, 17), (0, 0, 10), 5, 150, '#FFD3A0'); area((5, -14, 16), (0, 0, 10), 8, 110, '#C9D8FF'); area((2, 4, 12.5), (0, 0, 10), 1.5, 36, '#FFDDB0')
    box((9, .2, 12), (-4.4, 7.2, 15), mat('#8FA9CC', .5, emit=.8), 0); fr = mat('#4A2C1B', .5)
    for x in (-8.8, -4.4, 0): box((.35, .4, 12), (x, 7, 15), fr, .05)
    box((9, .4, .35), (-4.4, 7, 9.9), fr, .05); g = mat('#EAF4FF', .02, trans=1.); rnd = random.Random(2)
    for k in range(110): x, z, r = rnd.uniform(-8.6, -.2), rnd.uniform(10, 20), rnd.uniform(.09, .24); o = ball(r, (0, 0, 0), g, (1, .5, 1.5), 12); v = rnd.uniform(.4, 2.6); move(o, [(0, (x, 6.9, z + v), None), (2.7, (x, 6.9, z - v), None)])
def pstand(n0, hits, x=-.55): group(phone(S.stamps('cafe', n0, hits), .85), (x, -.1, 10.54), (R(-13), 0, R(12))); box((.85, .7, .1), (x, .1, 9.79), mat(ESP, .4), .04); tube([(x, .25, 9.8), (x, .33, 10.4)], .06, mat(ESP, .4))
def drop(o, t, l, r): move(o, [(0, (l[0] + .5, l[1] + .4, l[2] + 3.4), (0, 0, r + 12)), (t - .4, (l[0] + .5, l[1] + .4, l[2] + 3.4), (0, 0, r + 12)), (t - .08, (l[0] + .02, l[1], l[2] + .06), (0, 0, r)), (t, l, (0, 0, r))]); show(o, t - .4)
@shot
def c_cups():
    bar(); pstand(4, [.95, 2.25]); drop(group(cup()), .8, (.72, -.35, 9.75), -35); drop(group(cup(COB, '#8A5530')), 2.1, (2.15, .75, 9.75), -20)
    camera(0, 0, keys=[(0, (-.6, -12.5, 13.4), (.05, 0, 10.75), (-.4, -.2, 10.5)), (T(3.05), (1.2, -12.5, 13.3), (.55, 0, 10.75), (-.2, -.2, 10.5))], fstop=2.2); return dict(exposure=-.1)
@shot
def c_rain():
    bar(True); pstand(6, [1.72]); drop(group(cup('#F6EEDF', '#3B1F10', False), scale=.8), 1.5, (.55, -.4, 9.75), -30)
    camera(0, 0, keys=[(0, (.9, -12.5, 13.3), (-.35, 0, 10.8), (-.4, -.2, 10.5)), (T(2.6), (1.7, -12.3, 13.2), (-.25, 0, 10.75), (-.4, -.2, 10.5))], fstop=2.6); return dict(exposure=-.05)
@shot
def c_buzz():
    """face up on the bar, it moves by itself"""
    bar(); g = group(phone(S.notify('cafe', 99, 1.3), 1.0), (0, -.6, 9.8), (R(-90), 0, R(-8))); group(cup(), (1.15, .5, 9.75), (0, 0, R(30)))
    for k in range(17): t = 1.34 + k * .035; g.location = (.02 * (-1) ** k + k * .004, -.6 - k * .003, 9.8); g.rotation_euler = (R(-90), 0, R(-8 + .9 * (-1) ** k - k * .12)); g.keyframe_insert('location', frame=T(t)); g.keyframe_insert('rotation_euler', frame=T(t))
    camera(0, 0, keys=[(0, (.9, -6.6, 15.0), (.2, -.3, 9.95), (0, -.6, 9.85)), (T(2.0), (.6, -6.0, 14.4), (.2, -.3, 9.95), (0, -.6, 9.85))], fstop=2.6); return dict(exposure=-.1)
@shot
def c_note():
    bar(); group(phone(S.notify('cafe', .15), 1.0), (.068, -.65, 9.8), (R(-90), 0, R(-10))); group(cup(), (1.15, .5, 9.75), (0, 0, R(30)))
    camera(0, 0, keys=[(0, (.35, -3.6, 13.3), (.1, -.52, 9.85), (.05, -.55, 9.85)), (T(2.1), (.25, -3.3, 12.9), (.1, -.52, 9.85), (.05, -.55, 9.85))], fstop=2.8); return dict(exposure=-.1)
@shot
def c_proof():
    """wash-proof: the machine turns behind, out of focus"""
    world('#C9D3E6', .35); n = set(bpy.data.objects); washer(True); shift(n, (-.3, 6.5, .9)); area((-6, -6, 17), (0, 2, 11), 4, 260, '#FFE6C4'); area((7, 0, 13), (0, 4, 11), 3, 90, '#BFD4FF'); point((-.3, 7.4, 12.8), 26, '#E6F0FF', .4)
    group(phone('cafe-wallet-8', .85) + grip(skin('light'), mat('#C9A24A', .9, bump=.2)), (.1, -2.6, 11.5), (R(-6), R(-3), R(7))); cam('cafe', [(0, (.5, -8.4, .6), (0, 0, .15), (.1, -.1, 0)), (2.3, (.2, -7.6, .5), (0, 0, .13), (.1, -.1, 0))], 2.2); return dict(exposure=-.1)
@shot
def c_end(): return closing('cafe')
