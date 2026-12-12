# Timbro, "The Invisible Regular": the whole film, 8 scenes cut to voice-en.json (30 fps).
# Each scene has its own set, far apart in one world; timeline markers switch the cameras.
#   blender -b -P film.py -- OUT_DIR [--preview] [--still FRAME ...] [--range A B]
# Headlines, labels and pills are added afterwards by overlay.py (type in edit, not in Blender).
import bpy, math, os, sys, random
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import importlib, lib; importlib.reload(lib)
from lib import *

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0] if argv else os.path.join(HERE, 'frames')
PREVIEW = '--preview' in argv
STILLS = [int(argv[i + 1]) for i, a in enumerate(argv) if a == '--still']
RANGE = next(((int(argv[i + 1]), int(argv[i + 2])) for i, a in enumerate(argv) if a == '--range'), None)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
FPS, END = 30, 915
scene.render.fps = FPS; scene.frame_start, scene.frame_end = 0, END
random.seed(47)
m = Mats()
SETS, _seen = {}, set()
def mark(name):
    new = [o for o in bpy.data.objects if o.name not in _seen]
    SETS.setdefault(name, []).extend(o.name for o in new); _seen.update(o.name for o in new)
FONT = bpy.data.fonts.load(os.path.join(HERE, 'fonts', 'archivo-black.ttf'))
FONT_C = bpy.data.fonts.load(os.path.join(HERE, 'fonts', 'archivo-bold-cond.ttf'))

YAW = 45
R = Vector((math.cos(math.radians(YAW)), math.sin(math.radians(YAW)), 0))   # screen right on the ground
F = Vector((R.y, -R.x, 0))                                                  # towards the camera
BILL = (math.radians(35), 0, math.radians(YAW))                             # faces the iso camera

def v(*a):
    return Vector(a if len(a) == 3 else (*a, 0))

def area_light(c, energy=1900, size=9.0):
    bpy.ops.object.light_add(type='AREA', location=(c[0] + 1.5, c[1] - 2.0, 9.0))
    k = bpy.context.object.data; k.shape = 'DISK'; k.size = size; k.energy = energy
    k.color = lin('#C9D8FF')[:3]
    bpy.ops.object.light_add(type='AREA', location=(c[0] - 3, c[1] + 6, 3), rotation=(math.radians(-60), 0, math.radians(200)))
    r = bpy.context.object.data; r.size = 6; r.energy = 500; r.color = lin('#5C86FF')[:3]

# ---------- ground and world ----------
def ground():
    mt = bpy.data.materials.new('ground'); mt.use_nodes = True
    b = mt.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin('#081538')
    b.inputs['Roughness'].default_value = 0.45; b.inputs['Specular IOR Level'].default_value = 0.2
    bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, -0.3))
    bpy.context.object.data.materials.append(mt)
ground()
world = bpy.data.worlds.new('world'); scene.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = lin('#050B1F')
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(38), 0, math.radians(-35)))
s = bpy.context.object.data; s.energy = 1.4; s.angle = math.radians(18); s.color = lin('#AFC6FF')[:3]

mark('common')
# =====================================================================
# SET A, the cafe (scenes 1 and 2)
# =====================================================================
A = v(0, 0)
TABLES = [(-1.85, -0.35), (0.2, -0.35), (2.2, -0.35), (-1.85, -2.35), (0.2, -2.35), (2.2, -2.35)]
seatsA = cafe(m, A.x, A.y, 3.1, TABLES)
area_light(A)
for i, (x, y, fc) in enumerate(seatsA):
    if i not in (7, 9):
        seated(m, f'a_cust{i}', x, y, fc)
for (tx, ty) in TABLES[:5]:
    cyl('cup', 0.06, 0.08, (tx + 0.12, ty + 0.1, 0.84), m.cup, 0.015)

# Giulia, with her own fading materials (scene 2)
gm = [clay('g_coat', COAT, 0.42, alpha=True), clay('g_cream', CREAM, 0.55, alpha=True), clay('g_head', HEAD, 0.4, alpha=True)]
G1 = giulia(m, 'giulia_a', 0, 0, gm)
glide(G1, [(0, (3.1, 1.25)), (16, (3.1, 1.25)), (58, (-1.15, 1.45))])
for mt in gm:
    a = mt.node_tree.nodes['Principled BSDF'].inputs['Alpha']
    key_value(a, 118, 1.0); key_value(a, 150, 0.22)

# scene 2: receipts pile up on the counter, question pills float
REG = A + v(3.1 * 0.22 - 3.1 * 1.03 * 0.16 + 0.35, 3.1 - 0.75 - 0.05)
for i in range(26):
    r = box('receipt', (0.32, 0.42, 0.022), (REG.x, REG.y, 1.1 + i * 0.03), m.white, 0.006, random.uniform(-0.25, 0.25))
    pop(r, 113 + int(i * 1.6), 5)
for i, (dx, dz, f) in enumerate(((-0.55, 1.95, 128), (0.45, 2.15, 136), (-0.1, 2.45, 144))):
    p = v(-1.15, 1.45)
    c = p + R * dx
    pill = box('qpill', (0.42, 0.42, 0.42), (c.x, c.y, dz), m.dark, 0.2)
    q = text('q', '?', (c.x, c.y, dz), 0.42, m.label, FONT, BILL)
    fwd = Euler(BILL).to_matrix() @ Vector((0, 0, 1)); q.location = Vector((c.x, c.y, dz)) + fwd * 0.24
    g = group('qp', (c.x, c.y, dz)); adopt(g, pill, q)
    pop(g, f, 8)
    g.location = (c.x, c.y, dz); g.keyframe_insert('location', frame=f)
    g.location = (c.x, c.y, dz + 0.35); g.keyframe_insert('location', frame=170)

mark('A')
# =====================================================================
# SET B, the calendar (scene 1, "47 times")
# =====================================================================
B = v(60, 0)
area_light(B)
box('cal_slab', (7.2, 7.2, 0.3), (B.x, B.y, -0.15), m.slab, 0.07)
box('cal_edge', (7.3, 7.3, 0.04), (B.x, B.y, -0.27), m.neon, 0.015)
order = [(r, c) for r in range(7) for c in range(7)]
skip = {(2, 5), (5, 1)}
k = 0
for (r, c) in order:
    x, y = B.x - 2.85 + c * 0.95, B.y + 2.85 - r * 0.95
    box('tile', (0.8, 0.8, 0.1), (x, y, 0.05), m.tile, 0.05)
    if (r, c) in skip:
        continue
    t = box('lit', (0.82, 0.82, 0.16), (x, y, 0.08), m.lit, 0.06)
    pop(t, 68 + int(k * 0.62), 6); k += 1
coin = group('coin47', (B.x, B.y, 2.3))
cface = cyl('coin', 1.05, 0.26, (B.x, B.y, 2.3), m.gold, 0.06, 64, BILL)
fwd = Euler(BILL).to_matrix() @ Vector((0, 0, 1))
n47 = text('n47', '47', Vector((B.x, B.y, 2.3)) + fwd * 0.15, 1.05, m.dark, FONT, BILL, 0.03)
ring = torus('coin_ring', 1.18, 0.05, (B.x, B.y, 2.3), m.lit, BILL)
adopt(coin, cface, n47, ring)
pop(coin, 98, 10)

mark('B')
# =====================================================================
# SET C, three doors and the return bars (scene 3)
# =====================================================================
C = v(0, 60)
area_light(C, 2200, 11)
bpy.ops.mesh.primitive_cube_add(location=(C.x, C.y, -0.15), rotation=(0, 0, math.radians(YAW)))
o = bpy.context.object; o.scale = (6.2, 4.2, 0.15); bpy.ops.object.transform_apply(scale=True); finish(o, m.slab, 0.07)
for k, (pct, f) in enumerate(((27, 170), (45, 235), (54, 327))):
    d = C + R * (-3.4 + 3.4 * k) + F * 0.6
    yaw = math.radians(YAW)
    for side in (-1, 1):
        p = d + R * 0.62 * side; box('post', (0.24, 0.3, 2.5), (p.x, p.y, 1.25), m.furn, 0.08, yaw)
    box('lintel', (1.5, 0.32, 0.3), (d.x, d.y, 2.6), m.furn, 0.09, yaw)
    box('door_neon', (1.0, 0.04, 2.3), (d.x - F.x * 0.05, d.y - F.y * 0.05, 1.15), m.neon, 0.015, yaw)
    box('door_mat', (1.1, 0.7, 0.03), (d.x + F.x * 0.5, d.y + F.y * 0.5, 0.015), m.pale, 0.01, yaw)
    glow(m, d.x, d.y, 1.3)
    lbl = text('lbl', ('1ST', '2ND', '3RD')[k] + ' VISIT', (d.x + F.x * 1.35, d.y + F.y * 1.35, 0.08), 0.36, m.label, FONT_C, BILL, 0.01)
    # the bar behind the door grows to its percentage
    h = pct * 0.075; b = d - F * 1.9
    bar = box('bar', (0.95, 0.95, h), (b.x, b.y, h / 2), m.lit, 0.08, yaw)
    bar.scale = (1, 1, TINY); bar.location.z = 0; bar.keyframe_insert('scale', frame=f); bar.keyframe_insert('location', frame=f)
    bar.scale = (1, 1, 1); bar.location.z = h / 2; bar.keyframe_insert('scale', frame=f + 22); bar.keyframe_insert('location', frame=f + 22)
    tp_ = b + F * 0.7; t = text('pct', f'{pct}%', (tp_.x, tp_.y, h + 0.75), 0.7, m.label, FONT, BILL, 0.03)
    pop(t, f + 18, 9)
    # customers stream towards the door
    for j in range(7 - k):
        start = d + F * 3.3 + R * random.uniform(-1.6, 1.6)
        fig = standing(m, f'c{k}_{j}', start.x, start.y, scale=0.62, seg=20)
        f0 = f - 10 + j * 7; f1 = f0 + 30; end = d + F * 0.35
        glide(fig, [(f0, start.xy), (f1, end.xy)], 0.04, 5)
        pop(fig, f0, 6, 0.62)
        unpop(fig, f1, 5, 0.62)

mark('C')
# =====================================================================
# SET D, Saturday and Tuesday side by side (scenes 4, 5, 7, 8)
# =====================================================================
D = v(60, 60)
area_light(D, 2600, 14)
SAT, TUE = D - R * 3.15, D + R * 3.15
T2 = [(-0.9, -0.7), (0.9, -0.7)]
seatsS = cafe(m, SAT.x, SAT.y, 1.85, T2, windows=True)
seatsT = cafe(m, TUE.x, TUE.y, 1.85, T2, windows=True)
for i, (x, y, fc) in enumerate(seatsS):
    seated(m, f's_cust{i}', x, y, fc)
for i, dx in enumerate((-0.6, 0.2)):
    standing(m, f's_q{i}', SAT.x + dx, SAT.y + 0.45)
# pavement in front, Giulia walks past in the rain
pv = D + F * 3.55
bpy.ops.mesh.primitive_cube_add(location=(pv.x, pv.y, -0.22), rotation=(0, 0, math.radians(YAW)))
o = bpy.context.object; o.scale = (11, 0.75, 0.08); bpy.ops.object.transform_apply(scale=True); finish(o, m.wall, 0.04)
G4 = giulia(m, 'giulia_d', 0, 0)
a, b = pv - R * 8.5, pv + R * 8.5
mid = pv + R * 0.6
glide(G4, [(366, (a.x, a.y)), (448, (mid.x, mid.y)), (466, (a.x + R.x * 2, a.y + R.y * 2))], 0.05, 6)
visible_until(G4, 470)
# rain streaks (scenes 4 and 5 only)
for i in range(70):
    p = D + R * random.uniform(-9, 9) + F * random.uniform(-4, 5)
    st = cyl('rain', 0.012, 0.7, (p.x, p.y, 6), m.rain, 0.0, 6)
    ph = random.randint(0, 9)
    for fr, z in ((ph, 7.5), (ph + 10, -0.3)):
        st.location.z = z; st.keyframe_insert('location', index=2, frame=fr)
    fc = st.animation_data.action.fcurves.find('location', index=2)
    for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    fc.modifiers.new('CYCLES')
    hidden_until(st, 360); st.hide_render = True; st.keyframe_insert('hide_render', frame=470)
# tram passing along the top edge
tp = D - F * 4.8
tram = group('tram', (tp.x, tp.y, 0))
tb = box('tram_body', (5.5, 1.4, 1.5), (tp.x, tp.y, 0.85), m.deep, 0.25, math.radians(YAW))
tw = box('tram_win', (5.0, 1.45, 0.35), (tp.x, tp.y, 1.15), m.neon, 0.1, math.radians(YAW))
adopt(tram, tb, tw)
for fr, off in ((372, -16), (446, 16)):
    q = tp + R * off; tram.location = (q.x, q.y, 0); tram.keyframe_insert('location', frame=fr)
visible_until(tram, 470)

# scene 7: Tuesday fills, Giulia and a friend come in, coins drop
for i, (x, y, fc) in enumerate(seatsT):
    p = seated(m, f't_cust{i}', x, y, fc); pop(p, 690 + i * 3, 8)
G7 = giulia(m, 'giulia_t', TUE.x - 0.5, TUE.y + 0.45); pop(G7, 692, 9)
fr7 = standing(m, 'friend', TUE.x + 0.15, TUE.y + 0.5); pop(fr7, 696, 9)
for k, (tx, ty) in enumerate(T2):
    for side in (-0.18, 0.18):
        p = TUE + v(tx + side, ty)
        cn = cyl('coin', 0.2, 0.06, (p.x, p.y, 4), m.gold, 0.02)
        f0 = 698 + k * 6 + (side > 0) * 3
        for fr, z in ((f0, 4.0), (f0 + 7, 0.83), (f0 + 11, 1.15), (f0 + 15, 0.83)):
            cn.location.z = z; cn.keyframe_insert('location', index=2, frame=fr)
        hidden_until(cn, f0)
        rg = torus('coin_ring', 0.25, 0.025, (p.x, p.y, 0.82), m.glow_gold if False else m.lit)
        pop(rg, f0 + 7, 6); unpop(rg, f0 + 16, 8, 1.6)

mark('D')
# scene 8: hundreds of regulars around the two cafes, some with name tags
crowd = []
for gx in [x * 1.6 for x in range(-15, 16)]:
    for gy in [y * 1.6 for y in range(-15, 16)]:
        p = D + R * (gx + random.uniform(-0.5, 0.5)) + F * (gy + random.uniform(-0.5, 0.5))
        rr_ = gx * 1.0, gy * 1.0
        if abs(gx) < 8 and -6.5 < gy < 4.6:
            continue  # the cafes and the pavement
        dist = math.hypot(gx, gy * 1.4)
        if dist > 26:
            continue
        crowd.append((dist, p))
crowd.sort(key=lambda t: t[0])
cb, ch = m.lit, m.pale
for i, (dist, p) in enumerate(crowd):
    g = group('crowd', (p.x, p.y, -0.3))
    bd = capsule('cb', 0.22, 0.7, (p.x, p.y, -0.3), cb, 16)
    hd = ball('ch', 0.17, (p.x, p.y, 1.03), ch, 16)
    adopt(g, bd, hd)
    pop(g, 772 + int((dist - 6) * 2.6), 8, 1.0)
    if random.random() < 0.13:
        tag = box('tag', (0.95, 0.1, 0.3), (p.x, p.y, 1.75), m.white, 0.12, math.radians(YAW))
        pop(tag, 838 + random.randint(0, 22), 8)

mark('D8')
# =====================================================================
# SET E, the phone (scenes 5, 6, 7)
# =====================================================================
E = v(120, 0)
area_light(E, 1500, 8)
box('ph_slab', (4.2, 2.4, 0.3), (E.x - 0.5, E.y + 0.3, -0.15), m.slab, 0.07)
box('ph_edge', (4.3, 2.5, 0.04), (E.x - 0.5, E.y + 0.3, -0.27), m.neon, 0.015)
PZ = 1.0
phone = group('phone', (E.x, E.y, PZ))
body = box('ph_body', (0.86, 0.1, 1.72), (E.x, E.y, PZ), m.dark, 0.08)
rim = box('ph_rim', (0.9, 0.06, 1.76), (E.x, E.y + 0.03, PZ), m.neon, 0.09)
SW, SH = 0.78, 0.78 * 1900 / 900
def screen(name, png, y_off=0.052, alpha=False, w=SW, h=SH):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(E.x, E.y - y_off, PZ), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object; o.name = name; o.scale = (w, h, 1)
    o.data.materials.append(image_mat(name, os.path.join(HERE, 'tex', png), 1.0, alpha))
    return o
wallet = screen('wallet', 'wallet.png')
lock = screen('lock', 'lock.png', 0.053)
adopt(phone, body, rim, wallet, lock)
visible_until(wallet, 590); hidden_until(lock, 590)
for fr, z in ((468, -1.9), (482, PZ)):
    phone.location.z = z; phone.keyframe_insert('location', index=2, frame=fr)
def px(xp, yp):   # screen pixel → world point on the screen
    return Vector((E.x + (xp / 900 - 0.5) * SW, E.y - 0.064, PZ + (0.5 - yp / 1900) * SH))
# QR scan (scene 5)
scan = box('scan', (0.34, 0.01, 0.012), px(450, 1290), m.lit, 0.004)
for fr, yp in ((490, 1290), (504, 1670)):
    scan.location = px(450, yp); scan.keyframe_insert('location', frame=fr)
hidden_until(scan, 490); scan.hide_render = True; scan.keyframe_insert('hide_render', frame=506)
qr_ring = torus('qr_ring', 0.2, 0.012, px(450, 1480), m.lit, (math.pi / 2, 0, 0))
pop(qr_ring, 505, 6); unpop(qr_ring, 512, 7, 1.7)
# stamps (scene 6): 9 of 10 pop in with a ripple
SLOTS = [(150 + 150 * (k % 5), 640 + 150 * (k // 5)) for k in range(10)]
for k, (xp, yp) in enumerate(SLOTS[:9]):
    c = px(xp, yp)
    st = cyl('stamp', 0.046, 0.016, c, m.pop, 0.006, 32, (math.pi / 2, 0, 0))
    dot = cyl('stamp_dot', 0.016, 0.02, c - Vector((0, 0.004, 0)), m.white, 0.004, 24, (math.pi / 2, 0, 0))
    g = group('st', c); adopt(g, st, dot)
    f = 527 + k * 4; pop(g, f, 6)
    rp = torus('ripple', 0.05, 0.006, c - Vector((0, 0.006, 0)), m.lit, (math.pi / 2, 0, 0))
    pop(rp, f + 2, 4); unpop(rp, f + 6, 6, 1.9)
    visible_until(g, 590); visible_until(rp, 590)
badge_c = px(700, 1105) - Vector((0, 0.03, 0))
badge = box('badge', (0.3, 0.04, 0.13), badge_c, m.gold, 0.05)
b9 = text('b9', '9/10', badge_c - Vector((0, 0.03, 0)), 0.085, m.dark, FONT, (math.pi / 2, 0, 0), 0.006)
bg_ = group('badge', badge_c); adopt(bg_, badge, b9)
pop(bg_, 565, 9); visible_until(bg_, 590)
# notification (scene 7)
note = screen('note', 'notification.png', 0.07, True, 0.72, 0.72 * 300 / 820)
nz = PZ + (0.5 - 720 / 1900) * SH
note.location.z = nz + 0.25; note.keyframe_insert('location', index=2, frame=652)
note.location.z = nz; note.keyframe_insert('location', index=2, frame=660)
ng = group('note_g', note.location.copy()); adopt(ng, note); pop(ng, 652, 10)
# Giulia next to the phone, solid again, glowing on the scan
G5 = giulia(m, 'giulia_e', E.x - 1.05, E.y + 0.35)
g5glow = glow(m, E.x - 1.05, E.y + 0.35, 1.2, z=0.01); pop(g5glow, 504, 10, 1.2, 1.3)

mark('E')
# =====================================================================
# cameras and cuts
# =====================================================================
camA1 = iso_cam('camA1', A + v(0.1, -0.1, 0.5), 15.2)
cam_at(camA1, A + v(0.1, -0.1, 0.5), 0, 15.2); cam_at(camA1, A + v(-0.2, 0.2, 0.5), 64, 13.2)
camB = iso_cam('camB', B + v(0, 0, 0.9), 11.5)
cam_at(camB, B + v(0, 0, 0.9), 64, 11.5); cam_at(camB, B + v(0, 0, 1.1), 111, 10.2)
camA2 = iso_cam('camA2', v(-0.7, 1.7, 1.5), 6.6)
cam_at(camA2, v(-0.7, 1.7, 1.4), 111, 6.8); cam_at(camA2, v(-0.8, 1.7, 1.6), 168, 6.0)
camC = iso_cam('camC', C - R * 1.2 + v(0, 0, 1.4), 12.5)
cam_at(camC, C - R * 0.3 + v(0, 0, 1.5), 168, 17.0); cam_at(camC, C + R * 0.3 + v(0, 0, 1.6), 366, 15.8)
camD4 = iso_cam('camD4', D + v(0, 0, 0.4), 22)
cam_at(camD4, D + v(0, 0, 0.4), 366, 22); cam_at(camD4, D + v(0, 0, 0.4), 468, 20.5)
camE5 = iso_cam('camE5', E + v(-0.55, 0, 0.95), 5.0, pitch_down=12, yaw=0, shift_y=0.0)
cam_at(camE5, E + v(-0.55, 0, 0.95), 468, 5.0); cam_at(camE5, E + v(-0.5, 0, 0.95), 522, 4.6)
cardc = px(450, 720)
camE6 = iso_cam('camE6', cardc, 1.75, pitch_down=8, yaw=0, shift_y=0.1)
cam_at(camE6, cardc, 522, 1.9); cam_at(camE6, cardc, 590, 1.65)
camE7 = iso_cam('camE7', E + v(-0.5, 0, 1.0), 4.4, pitch_down=10, yaw=0, shift_y=0.0)
cam_at(camE7, E + v(-0.5, 0, 1.0), 590, 4.4); cam_at(camE7, E + v(-0.1, 0, 1.25), 690, 2.6)
camD7 = iso_cam('camD7', TUE + v(0, 0, 0.6), 9)
cam_at(camD7, TUE + v(0, 0, 0.6), 690, 9.5); cam_at(camD7, TUE + v(0, 0, 0.6), 732, 8.8)
cam_at(camD7, D + v(0, 0, 0.6), 852, 34); cam_at(camD7, D + v(0, 0, 0.6), 915, 35.5)
for f, c in ((0, camA1), (64, camB), (111, camA2), (168, camC), (366, camD4), (468, camE5), (522, camE6), (590, camE7), (690, camD7)):
    scene.timeline_markers.new(c.name, frame=f).camera = c
scene.camera = camA1

# =====================================================================
# render
# =====================================================================
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
scene.render.resolution_percentage = 50 if PREVIEW else 100
ee = scene.eevee
ee.taa_render_samples = 8 if PREVIEW else int(os.environ.get('SAMPLES', 16))
ee.use_bloom = True; ee.bloom_intensity = 0.06; ee.bloom_threshold = 0.9; ee.bloom_radius = 6.0
ee.use_gtao = True; ee.gtao_distance = 0.6; ee.gtao_factor = 1.2
ee.use_ssr = True; ee.ssr_quality = 0.5
ee.use_soft_shadows = True
ee.shadow_cube_size = '512'; ee.shadow_cascade_size = '1024'
scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Punchy'
scene.render.image_settings.file_format = 'PNG'
os.makedirs(OUT, exist_ok=True)
# keep only the sets the frames to render can see (Eevee syncs every object on every frame)
USE = {'A': [(0, 64), (111, 168)], 'B': [(64, 111)], 'C': [(168, 366)], 'D': [(366, 468), (690, 916)],
       'D8': [(714, 916)], 'E': [(468, 690)]}
want = STILLS and [(f, f + 1) for f in STILLS] or [(RANGE[0], RANGE[1] + 1)] if (STILLS or RANGE) else [(0, END + 1)]
for name, spans in USE.items():
    if not any(a < wb and wa < b for a, b in spans for wa, wb in want):
        for n in SETS.get(name, []):
            o = bpy.data.objects.get(n)
            if o: bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'film.blend'))
if STILLS:
    for f in STILLS:
        scene.frame_set(f)
        scene.render.filepath = os.path.join(OUT, f'still_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
elif RANGE or not STILLS:
    a, b = RANGE or (0, END)
    scene.frame_start, scene.frame_end = a, b
    scene.render.filepath = os.path.join(OUT, '####')
    scene.render.use_overwrite = False   # a restarted render skips frames already on disk
    bpy.ops.render.render(animation=True)
