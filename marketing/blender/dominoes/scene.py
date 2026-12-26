# One coffee leads to the next: eight dominoes, eight stamps. One continuous shot, Cycles.
#   /opt/bpy5/bin/python scene.py en [--at 3.2 OUT.jpg] [--pct 60] [--samples 12] [--fstop 8] [--from 0 --to 58]
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'three-shops'))
from PIL import Image, ImageDraw
from kit import *
import kit, ui, screens as S
HERE = os.path.dirname(os.path.abspath(__file__)); from timing import *
A = sys.argv[1:]; LANG = A[0]; opt = lambda k, d: type(d)(A[A.index('--' + k) + 1]) if '--' + k in A else d
if LANG == 'it':
    W = {'STAMPS': 'TIMBRI', 'REWARD': 'PREMIO', 'REWARD READY': 'PREMIO PRONTO', 'FREE': 'GRATIS', 'NAME': 'NOME'}; ui.SHOPS['cafe']['reward'] = 'Caffè gratis'; tx = ImageDraw.ImageDraw.text
    def text(d, xy, s, *a, **k):
        if s == 'FREE' and k.get('font'): k['font'] = k['font'].font_variant(size=int(k['font'].size * .72))
        return tx(d, xy, W.get(s, s), *a, **k)
    ImageDraw.ImageDraw.text = text
BLUE, CREAM, BACK = '#1F3FD6', '#FBF3E4', '#FFB48A'
BW, BH, BT, GAP = .50, .92, .12, .50          # domino width, height, thickness, spacing
Y = [i * GAP for i in range(8)]
SC = math.asin((GAP - BT) / BH)               # lean at which one domino touches the next

def angles(t):
    """lean of every domino at t: the front one is driven, those behind rest on the next (corner on face)"""
    a = [0.] * 8; k = max([i for i in range(8) if t >= HIT[i]], default=-1)
    if k < 0: return a
    if k < 7: u = (t - HIT[k]) / STEP; a[k] = SC * (.45 * u + .55 * u * u)
    else:
        u = (t - HIT[7]) / (LAND - HIT[7]); a[7] = pi / 2 * (.18 * u + .82 * u ** 2.4) if u < 1 else pi / 2 - .07 * abs(math.sin((t - LAND) * 17)) * math.exp(-(t - LAND) * 9)
    for i in range(k - 1, -1, -1): a[i] = a[i + 1] + math.asin(max(-1, min(1, (GAP * math.cos(a[i + 1]) - BT) / BH)))
    return a

def face(i):
    n = 500; h = int(n * BH / BW); last = i == 7; bg, ink = (CREAM, BLUE) if last else (BLUE, CREAM)
    im = Image.new('RGB', (n, h), bg); d = ImageDraw.Draw(im); d.ellipse((85, 120, 415, 450), fill=ink); ui.icon(d, 'cup', 250, 285, 128, bg, ink)
    d.text((250, 680), str(i + 1), font=ui.F('k', 270), fill=ink, anchor='mm'); p = f'/tmp/domino-{LANG}-{i}.png'; im.save(p); return p

def build():
    reset(); floor = mat(BACK, .62, spec=.25)
    lathe([(0, 0), (30, 0)], (0, 8, 0), floor); wall = [(0, 9), (0, 11)]                       # seamless background
    vs = []; fs = []; prof = [(11, 0)] + [(11 + 5 * math.sin(R(q)), 5 - 5 * math.cos(R(q))) for q in range(0, 91, 9)] + [(16, 40)]
    for y, z in prof: vs += [(-40, y, z), (40, y, z)]
    for i in range(len(prof) - 1): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new('cyc'); me.from_pydata(vs, [], fs); o = bpy.data.objects.new('cyc', me); bpy.context.collection.objects.link(o); add(o, floor)
    D = []
    for i in range(8):
        mt = bpy.data.materials.new('f'); mt.use_nodes = True; nt = mt.node_tree; b = nt.nodes['Principled BSDF']; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(face(i))
        ti.extension = 'EXTEND'; nt.links.new(ti.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .45
        body = box((BW, BT, BH), (0, -BT / 2, BH / 2), mat(CREAM if i == 7 else BLUE, .3, coat=.5), .03); q = rquad(BW - .05, BH - .05, .03, (0, -BT - .0012, BH / 2), mt)
        D.append(group([body, q], (0, Y[i] + BT / 2, 0)))                                      # pivot: the far bottom edge
    c = group(cup(saucer=False), (0, 0, 0), (0, 0, R(-38)), .92)
    c2 = group(cup(), (0, 0, 0), (0, 0, R(-30)), .95)
    ph = group(phone(S.stamps('cafe', 0, [h + .04 for h in HIT], REWARD), 1.0), (0, PHONE_Y, 1.27), (R(-9), 0, 0), 1.55)
    box((.95, .55, .12), (0, PHONE_Y - .02, .06), wood('#6B4128', '#9A6540'), .03)
    area((-5, -3, 8), (0, 2, 0), 3.2, 105, '#FFF0DC'); area((6, 1, 5), (0, 3, .5), 5, 38, '#FFD9C0'); area((0, 9, 7), (0, 3, 0), 4, 34, '#FFFFFF'); world('#FFE6D6', .75)
    cam = camera((0, -6, 4), (0, 1, .5), 60); return D, c, c2, cam

KEYS = [(0, (2.15, -4.75, 2.0), (.26, .75, 1.22), (0, 0, .5)), (1.75, (2.0, -4.8, 2.15), (.24, .85, 1.28), (0, 0, .5)), (HIT[3], (1.05, -4.35, 3.3), (.06, 2.6, 1.42), (0, 1.8, .5)), (HIT[7] + .2, (.3, -3.2, 3.1), (0, 4.0, 1.62), (0, PHONE_Y, 1.3)),
        (REWARD + .5, (.1, -1.75, 2.5), (.2, 4.75, 1.62), (0, PHONE_Y, 1.3)), (END3D, (.05, -1.45, 2.35), (.27, 4.8, 1.6), (0, PHONE_Y, 1.3))]
def smooth(t):
    """Catmull-Rom through the camera keys, so the move never stops on a key"""
    ts = [k[0] for k in KEYS]; t = min(max(t, 0), ts[-1]); j = max(i for i in range(len(ts) - 1) if ts[i] <= t); a, b = ts[j], ts[j + 1]; u = (t - a) / (b - a); r = []
    for c in (1, 2, 3):
        P = [V(k[c]) for k in KEYS]; tan = lambda i: (P[i + 1] - P[i - 1]) / (ts[i + 1] - ts[i - 1]) if 0 < i < len(P) - 1 else V((0, 0, 0))
        r.append(P[j] * (2*u**3 - 3*u*u + 1) + tan(j) * (b - a) * (u**3 - 2*u*u + u) + P[j + 1] * (3*u*u - 2*u**3) + tan(j + 1) * (b - a) * (u**3 - u*u))
    return r
eo = lambda x: 1 - (1 - max(0, min(1, x))) ** 3
def pose(t, D, c, c2, cam):
    for o, a in zip(D, angles(t)): o.rotation_euler[0] = -a
    s = min(1, max(0, (t - .25) / (HIT[0] - .25))); y1 = -BT / 2 - .47; y = -3.4 + (y1 + 3.4) * (s * s * (3 - 2 * s) * .55 + s * .45) + (.10 * eo((t - HIT[0]) / .35) if t > HIT[0] else 0)
    c.location = (0, y, -.055); c.rotation_euler[2] = R(-38 + 10 * (1 - s))
    q = eo((t - CUP2) / .75); c2.location = (3.6 - 2.67 * q, PHONE_Y - .75, 0); c2.rotation_euler[2] = R(60 - 100 * q)
    l, a, f = smooth(t); cam.location = l; cam.rotation_quaternion = (a - l).to_track_quat('-Z', 'Y'); cam.data.dof.focus_distance = (f - l).dot((a - l).normalized())

if __name__ == '__main__':
    import time, hashlib
    parts = build(); parts[3].animation_data_clear(); parts[3].data.animation_data_clear(); setup('CYCLES', opt('pct', 60), opt('samples', 12), exposure=.22); sc = bpy.context.scene; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 97
    parts[3].data.dof.aperture_fstop = opt('fstop', .55)
    def frame(t, p):
        pose(t, *parts)
        for node, fn in LIVE:
            im = fn(t).convert('RGB'); q = f'/tmp/screen-{LANG}-{os.getpid()}.png'; im.resize((720, 1500), 1).save(q, compress_level=1); old = node.image; node.image = bpy.data.images.load(q); node.image.pack()
            if old: bpy.data.images.remove(old)
        sc.render.filepath = p + '.part.jpg'; bpy.ops.render.render(write_still=True); os.replace(p + '.part.jpg', p)
    if '--at' in A: i = A.index('--at'); [frame(float(t), A[i + 2] % float(t)) for t in A[i + 1].split(',')]; sys.exit()
    d = os.path.join(HERE, 'frames', LANG); os.makedirs(d, exist_ok=True); t0 = time.time()
    for i in range(opt('from', 0), opt('to', round(END3D * FPS))):
        p = f'{d}/{i:04d}.jpg'
        if not os.path.exists(p): frame(i / FPS, p)
    print('DONE', LANG, round(time.time() - t0), 's')
