# "The Perfectionist" reel: sets, props, Inna's acting and cameras. Renders 1080x1920 frames at 30 fps (Workbench).
#   xvfb-run -a blender -b --factory-startup -P blender/anim.py -- [first last]
# Frames go to frames/NNNN.png. Existing frames are skipped. 21-26 s (phone) and 30-34 s (end) are drawn in compose.py.
import bpy, os, sys, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inna import build_inna, setup_render, part, empty, meta, mat
from mathutils import Vector, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'frames'); os.makedirs(OUT, exist_ok=True)
FPS, DUR = 30, 34
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
F0, F1 = (int(argv[0]), int(argv[1])) if len(argv) >= 2 else (0, FPS * DUR - 1)
f = lambda t: round(t * FPS); D = math.radians

bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = FPS
setup_render(sc, 1080, 1920); sc.display.render_aa = '5'
w = bpy.data.worlds.new('w'); sc.world = w; w.color = (.97, .94, .9)

def key(o, path, t, v, interp='BEZIER'):
    setattr(o, path, v); o.keyframe_insert(path, frame=f(t))
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == path:
            for kp in fc.keyframe_points:
                if kp.co[0] == f(t): kp.interpolation = interp; kp.easing = 'AUTO'
def box(name, at, size, col): return part(name, 'cube', None, at, size, col, smooth=False)

# ---------- SALON A (x = 0): the old salon, blush pink ----------
box('A_wall', (0, 1.2, 1.5), (3, .05, 1.6), '#f3d6d0'); box('A_floor', (0, 0, -.01), (3, 3, .01), '#e9d2c4')
box('A_shelf', (.7, 1.1, 1.45), (.45, .1, .015), '#ffffff'); box('A_shelf2', (.7, 1.1, 1.15), (.45, .1, .015), '#ffffff')
for i, c in enumerate(('#e0457b', '#c22a5a', '#f08fb0', '#8a2be2', '#ff6f61', '#d4a72c')):
    part(f'A_pol{i}', 'cyl', None, (.4 + i * .12, 1.08, 1.5 + (i % 2) * .0), (.025, .025, .045), c); part(f'A_cap{i}', 'cyl', None, (.4 + i * .12, 1.08, 1.56), (.012, .012, .02), '#222')
box('A_mirror', (-.75, 1.14, 1.55), (.35, .02, .45), '#d9eef2'); box('A_mirrorF', (-.75, 1.15, 1.55), (.38, .02, .48), '#d4a72c')
box('A_counter', (0, -.5, .5), (.75, .25, .5), '#ffffff'); box('A_counterTop', (0, -.5, 1.01), (.78, .28, .015), '#e8b4b8')
sign = part('A_sign', 'cube', None, (-.4, -.62, 1.13), (.16, .01, .11), '#ffffff', smooth=False)
sign.rotation_euler = (D(-12), 0, 0)
# paper card sitting on the counter? no: it is lost. A "NO CARD, NO FREE MANICURE" sign is drawn in compose.py
# ---------- handbag + props (on the counter) ----------
bag = empty('bag', (.15, -.5, 1.02))
part('bagBody', 'cube', bag, (.15, -.5, 1.12), (.17, .07, .1), '#17171c', sub=2)
part('bagHandle', 'cyl', bag, (.15, -.5, 1.22), (.09, .09, .008), '#17171c', rot=(D(90), 0, 0))
part('bagClasp', 'cube', bag, (.15, -.575, 1.17), (.03, .005, .015), '#d4a72c')
props = []
for name, col, size, kind in (('ruler', '#e9c46a', (.02, .008, .2), 'cube'), ('tape', '#f2d024', (.07, .03, .07), 'cyl'),
                              ('loupe', '#c0c6cc', (.06, .012, .06), 'cyl'), ('pencil2', '#e9b931', (.01, .01, .14), 'cyl'),
                              ('receipt', '#ffffff', (.07, .004, .12), 'cube'), ('lipstick', '#b23a48', (.018, .018, .06), 'cyl')):
    o = part('prop_' + name, kind, None, (0, 0, 0), size, col, rot=(D(90), 0, 0) if kind == 'cyl' and name in ('tape', 'loupe') else (0, 0, 0))
    o.location = (.15, -.5, 1.05); o.scale = (0, 0, 0); props.append(o)
landing = [(-.45, -.55), (-.25, -.42), (.45, -.45), (.6, -.58), (-.1, -.62), (.32, -.66)]
for i, o in enumerate(props):
    t0 = 8.6 + i * .5
    key(o, 'scale', t0 - .02, (0, 0, 0), 'CONSTANT'); key(o, 'scale', t0, (1, 1, 1))
    key(o, 'location', t0, (.15, -.5, 1.12)); key(o, 'location', t0 + .2, (.15 + (landing[i][0] - .15) * .5, (landing[i][1] - .5) * .5 - .25, 1.45))
    key(o, 'location', t0 + .45, (landing[i][0], landing[i][1], 1.035)); key(o, 'rotation_euler', t0, (0, 0, 0)); key(o, 'rotation_euler', t0 + .45, (D(90) if i != 1 else 0, 0, D(30 * i)))
key(bag, 'scale', 8, (1, 1, 1)); key(bag, 'scale', 13, (1, 1, 1))
key(bag, 'location', 12.99, (.15, -.5, 1.02), 'CONSTANT'); key(bag, 'location', 13, (50, 0, -5), 'CONSTANT')
for o in props: key(o, 'location', 13, (50, 0, -5), 'CONSTANT')

# ---------- STREET (x = 40) ----------
X = 40
box('S_road', (X, -1.5, -.01), (6, 2, .01), '#4a4e5a'); box('S_walk', (X, .6, .02), (6, .9, .03), '#d9d2c7')
box('S_sky', (X, 3, 3), (8, .05, 4), '#bfe3f2')
for i in range(5): box(f'S_lane{i}', (X - 2.4 + i * 1.2, -1.5, .005), (.3, .04, .003), '#ffffff')
box('S_shopA', (X - 1.3, 1.6, 1.6), (1.1, .1, 1.6), '#f3d6d0'); box('S_winA', (X - 1.3, 1.49, 1.1), (.7, .02, .55), '#8a9aa8')
box('S_signA', (X - 1.3, 1.45, 2.4), (.8, .04, .16), '#e8b4b8')
box('S_shopB', (X + 1.3, 1.6, 1.6), (1.1, .1, 1.6), '#0f8a5f'); box('S_winB', (X + 1.3, 1.49, 1.1), (.7, .02, .55), '#fff4dc')
box('S_signB', (X + 1.3, 1.45, 2.4), (.8, .04, .16), '#ffffff')
box('S_doorB', (X + 1.75, 1.48, .75), (.2, .02, .72), '#0a5c40')
for i, x in enumerate((X - .2, X + .2)): part(f'S_tree{i}', 'sphere', None, (x, 1.3, 1.5), (.28, .28, .32), '#5cae6e'); box(f'S_trunk{i}', (x, 1.3, .6), (.04, .04, .6), '#7a5a3a')
def text(name, s, at, size, col, rot=(D(90), 0, 0)):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = s; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .004
    cu.font = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf')
    o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o); o.location = at; o.rotation_euler = rot; cu.materials.append(mat(col)); return o
text('S_txtA', 'NAILS', (X - 1.3, 1.4, 2.4), .17, '#a8344a'); text('S_txtB', 'NAIL STUDIO', (X + 1.3, 1.4, 2.4), .13, '#0f8a5f')
text('S_txtB2', 'Wallet card ✓', (X + 1.3, 1.46, 1.5), .07, '#0f8a5f')
text('A_txt', 'NAILS', (-.75, 1.1, 2.15), .12, '#a8344a')
# ---------- SALON B (x = 60): the salon with Timbro, emerald and white ----------
B = 60
box('B_wall', (B, 1.2, 1.5), (3, .05, 1.6), '#e9f5ef'); box('B_floor', (B, 0, -.01), (3, 3, .01), '#ffffff')
box('B_stripe', (B, 1.15, .45), (3, .02, .45), '#0f8a5f')
box('B_frame', (B + .7, 1.14, 1.6), (.3, .02, .3), '#ffffff'); box('B_qr', (B + .7, 1.13, 1.6), (.22, .02, .22), '#17171c')
text('B_txt', 'NAIL STUDIO', (B - .5, 1.13, 1.85), .14, '#0f8a5f')
part('B_chairSeat', 'cube', None, (B, .1, .5), (.32, .3, .06), '#0f8a5f', sub=2); part('B_chairBack', 'cube', None, (B, .38, .85), (.32, .06, .35), '#0f8a5f', sub=2)
box('B_chairLeg', (B, .1, .22), (.04, .04, .22), '#c0c6cc')
for i in range(12):
    s = part(f'spark{i}', 'sphere', None, (B + math.cos(i * 2.1) * .55, -.2, 1.2 + math.sin(i * 1.7) * .55), (.025, .01, .025), '#d4a72c')
    key(s, 'scale', 26.5 + i * .08, (0, 0, 0)); key(s, 'scale', 26.8 + i * .08, (1.4, 1.4, 1.4)); key(s, 'scale', 29.8, (1, 1, 1))

# ---------- Inna ----------
P = build_inna((0, 0, 0)); R = P['root']
loupe = empty('loupeH', (.225, -.02, .85), P['elbow1'])
part('loupeRing', 'cyl', loupe, (.225, -.06, .78), (.045, .045, .006), '#c0c6cc', rot=(D(90), 0, 0))
part('loupeGlass', 'cyl', loupe, (.225, -.061, .78), (.038, .038, .004), '#dff3fb', rot=(D(90), 0, 0))
part('loupeHandle', 'cyl', loupe, (.225, -.04, .85), (.008, .008, .05), '#17171c')
for o in (loupe,): key(o, 'scale', 0, (1, 1, 1)); key(o, 'scale', 7.99, (1, 1, 1), 'CONSTANT'); key(o, 'scale', 8, (0, 0, 0), 'CONSTANT')

def pose(t, arms=None, elbows=None, head=None, brows=None, mouth=None, interp='BEZIER'):
    for pre, d in (('arm', arms), ('elbow', elbows)):
        if d:
            for s, v in d.items(): key(P[f'{pre}{s}'], 'rotation_euler', t, tuple(D(a) for a in v), interp)
    if head is not None: key(P['head'], 'rotation_euler', t, tuple(D(a) for a in head), interp)
    if brows is not None:
        for s in (-1, 1): key(P[f'brow{s}'], 'location', t, Vector(BROW0[s]) + Vector((0, 0, brows[0 if s < 0 else 1] * .01)), interp)
    if mouth is not None: key(P['mouth'], 'scale', t, mouth, interp)
BROW0 = {s: P[f'brow{s}'].location.copy() for s in (-1, 1)}
DOWN = {-1: (0, 0, 0), 1: (0, 0, 0)}
key(R, 'location', 0, (0, 0, 0), 'CONSTANT'); key(R, 'rotation_euler', 0, (0, 0, 0), 'CONSTANT')
# 0-4.5: holds her right hand up by her chin and studies the nails through the loupe
pose(0, arms={-1: (-25, 0, 18), 1: (-45, 0, -22)}, elbows={-1: (-125, 0, 15), 1: (-85, 0, -10)}, head=(10, 0, -8), brows=(0, 1.4), mouth=(1, 1, 1))
pose(1.5, arms={-1: (-28, 0, 20), 1: (-48, 0, -26)}, elbows={-1: (-128, 0, 18), 1: (-90, 0, -14)}, head=(12, 0, -12))
pose(2.8, arms={-1: (-24, 0, 16), 1: (-42, 0, -18)}, elbows={-1: (-122, 0, 10), 1: (-82, 0, -6)}, head=(8, 0, -4), brows=(0, 1.8))
pose(4.2, arms={-1: (-28, 0, 20), 1: (-48, 0, -26)}, elbows={-1: (-128, 0, 18), 1: (-90, 0, -14)}, head=(12, 0, -10))
# 4.5-8: shows off her nails by her cheek, proud
pose(4.9, arms={-1: (-20, 0, 12), 1: (0, 0, 0)}, elbows={-1: (-150, 0, 25), 1: (-5, 0, 0)}, head=(-4, 0, 8), brows=(.8, .8), mouth=(1.4, 1, .8))
pose(6.2, arms={-1: (-24, 0, 14)}, elbows={-1: (-145, 0, 30)}, head=(-6, 0, 4))
pose(7.6, arms={-1: (-10, 0, 0)}, elbows={-1: (-20, 0, 0)}, head=(0, 0, 0))
# 8-13: digs in the bag, then shocked: no card
pose(8.2, arms={-1: (-50, 0, 12), 1: (-50, 0, -12)}, elbows={-1: (-30, 0, 0), 1: (-30, 0, 0)}, head=(24, 0, 0), brows=(0, 0), mouth=(1, 1, 1))
for k in range(6):
    tt = 8.5 + k * .5; sw = 1 if k % 2 else -1
    pose(tt, arms={-1: (-50 - 6 * sw, 0, 12), 1: (-50 + 6 * sw, 0, -12)}, elbows={-1: (-30 + 10 * sw, 0, 0), 1: (-30 - 10 * sw, 0, 0)}, head=(24, 0, 6 * sw))
pose(11.6, arms={-1: (-50, 0, 12), 1: (-50, 0, -12)}, elbows={-1: (-30, 0, 0), 1: (-30, 0, 0)}, head=(22, 0, 0), brows=(0, 0), mouth=(1, 1, 1))
pose(11.9, arms={-1: (-20, 0, 30), 1: (-20, 0, -30)}, elbows={-1: (-140, 0, 20), 1: (-140, 0, -20)}, head=(-8, 0, 0), brows=(2.4, 2.4), mouth=(.75, 1, 3.2))
pose(12.9, arms={-1: (-22, 0, 32), 1: (-22, 0, -32)}, elbows={-1: (-142, 0, 22), 1: (-142, 0, -22)}, head=(-6, 0, 4))
# 13-17: arms crossed at the counter, one brow up
pose(13.3, arms={-1: (-30, 0, 20), 1: (-34, 0, -20)}, elbows={-1: (-95, 0, 75), 1: (-100, 0, -75)}, head=(4, 0, -8), brows=(-.3, 1.6), mouth=(1.1, 1, .6))
pose(15.0, head=(2, 0, 8)); pose(16.6, head=(4, 0, -6))
# 17-21: walks across the street
key(R, 'location', 16.99, (0, 0, 0), 'CONSTANT'); key(R, 'location', 17, (X - 1.6, .45, 0), 'LINEAR'); key(R, 'location', 20.2, (X + 1.6, .45, 0), 'LINEAR')
key(R, 'rotation_euler', 16.99, (0, 0, 0), 'CONSTANT'); key(R, 'rotation_euler', 17, (0, 0, D(80))); key(R, 'rotation_euler', 20.2, (0, 0, D(80))); key(R, 'rotation_euler', 20.7, (0, 0, D(170)))
key(R, 'location', 20.99, (X + 1.75, .9, 0))
pose(17, elbows={-1: (-15, 0, 0), 1: (-15, 0, 0)}, head=(0, 0, 0), brows=(1, 1), mouth=(1, 1, 1))
t = 17; i = 0
while t < 20.3:
    sw = 1 if i % 2 else -1
    for s in (-1, 1):
        key(P[f'hip{s}'], 'rotation_euler', t, (D(22 * s * sw), 0, 0)); key(P[f'arm{s}'], 'rotation_euler', t, (D(-18 * s * sw), 0, D(-4 * s)))
    t += .4; i += 1
for s in (-1, 1): key(P[f'hip{s}'], 'rotation_euler', 20.6, (0, 0, 0)); key(P[f'arm{s}'], 'rotation_euler', 20.6, (0, 0, 0))
# 26-30: delighted in salon B's chair
key(R, 'location', 25.99, (X + 1.75, .9, 0), 'CONSTANT'); key(R, 'location', 26, (B, .1, -.38), 'CONSTANT'); key(R, 'rotation_euler', 26, (0, 0, 0), 'CONSTANT')
for s in (-1, 1): key(P[f'hip{s}'], 'rotation_euler', 25.99, (0, 0, 0), 'CONSTANT'); key(P[f'hip{s}'], 'rotation_euler', 26, (D(-88), 0, 0), 'CONSTANT')
pose(26, arms={-1: (-40, 0, 10), 1: (-40, 0, -10)}, elbows={-1: (-30, 0, 0), 1: (-30, 0, 0)}, head=(0, 0, 0), brows=(.5, .5), mouth=(1, 1, 1), interp='CONSTANT')
pose(26.5, arms={-1: (-10, 0, -40), 1: (-10, 0, 40)}, elbows={-1: (-110, 0, 0), 1: (-110, 0, 0)}, head=(-8, 0, 0), brows=(1.8, 1.8), mouth=(1.8, 1, 2.2))
pose(27.6, arms={-1: (-14, 0, -48), 1: (-14, 0, 48)}, elbows={-1: (-120, 0, 0), 1: (-120, 0, 0)}, head=(-6, 0, 8))
pose(28.7, arms={-1: (-10, 0, -40), 1: (-10, 0, 40)}, elbows={-1: (-110, 0, 0), 1: (-110, 0, 0)}, head=(-8, 0, -6))
pose(29.9, head=(-6, 0, 0))

# ---------- cameras ----------
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
def look(t, loc, target, lens, interp='BEZIER'):
    cam.location = loc; cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
    for path in ('location', 'rotation_euler'): key(cam, path, t, getattr(cam, path), interp)
    cam.data.keyframe_insert('lens', frame=f(t))
    for fc in cam.data.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if kp.co[0] == f(t): kp.interpolation = interp
SHOTS = [  # start, end, (cam, target, lens) at start, at end
 (0, 4.5, ((.5, -1.6, 1.75), (0, 0, 1.6), 50), ((.35, -1.3, 1.75), (0, 0, 1.62), 50)),
 (4.5, 8, ((0, -1.4, 1.72), (0, 0, 1.68), 55), ((0, -1.2, 1.72), (0, 0, 1.68), 55)),
 (8, 13, ((-.9, -2.6, 1.75), (.05, -.3, 1.25), 40), ((-.7, -2.3, 1.7), (.05, -.3, 1.3), 40)),
 (13, 17, ((0, -2.8, 1.45), (0, 0, 1.25), 42), ((0, -2.5, 1.5), (0, 0, 1.3), 42)),
 (17, 21, ((X, -5.2, 1.4), (X, .6, 1.2), 32), ((X + .3, -5.0, 1.4), (X + .3, .6, 1.2), 32)),
 (21, 26, ((X + 1.2, -3, 1.4), (X + 1.4, .6, 1.2), 35), ((X + 1.2, -3, 1.4), (X + 1.4, .6, 1.2), 35)),
 (26, 30, ((B - .7, -1.7, 1.6), (B, 0, 1.38), 40), ((B - .55, -1.5, 1.6), (B, 0, 1.4), 40)),
]
for t0, t1, a, b in SHOTS: look(t0, *a, interp='LINEAR'); look(t1 - 1 / FPS, *b, interp='CONSTANT')
json.dump({'sign': None}, open(os.path.join(HERE, 'anim.json'), 'w'))

for n in range(F0, F1 + 1):
    p = os.path.join(OUT, f'{n:04d}.png')
    if os.path.exists(p) or f(21) <= n < f(26) and n != f(21) or n >= f(30): continue
    sc.frame_set(n); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
print('done', F0, F1)
