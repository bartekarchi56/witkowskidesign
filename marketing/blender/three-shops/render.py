# Renders shots frame by frame into frames/SHOT/0000.jpg. Resumable; a frame identical to the one before is linked, not rendered again.
#   /opt/bpy5/bin/python render.py barber salon cafe | SHOT ... [--pct 60] [--samples 12] [--at 1.2 --out DIR --tag X]  (--at: only that second)
import sys, os, time, hashlib, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shots import *
import film, tempfile
A = sys.argv[1:]; opt = {}; names = []
while A:
    a = A.pop(0)
    if a.startswith('--'): opt[a[2:]] = A.pop(0)
    else: names += [s for s, _, _ in film.frames(a)] if a in film.CUT else [a]
N = {s: n for f in film.CUT for s, _, n in film.frames(f)}; tmp = tempfile.mkdtemp()
def screens_at(t, seen):
    k = ''
    for i, (node, fn) in enumerate(LIVE):
        im = fn(t).convert('RGB'); h = hashlib.md5(im.tobytes()).hexdigest(); k += h
        if seen.get(i) != h:
            p = os.path.join(tmp, h + '.png'); im.resize((im.width * 2 // 3, im.height * 2 // 3), 1).save(p, compress_level=1); old = node.image; node.image = bpy.data.images.load(p); seen[i] = h
            if old: bpy.data.images.remove(old)
    return k
def state(sc):
    r = []
    for o in sc.objects:
        if o.hide_render: continue
        r.append((o.name, [round(x, 5) for v in o.matrix_world for x in v]))
        if o.type == 'LIGHT': r.append((round(o.data.energy, 3), tuple(round(c, 4) for c in o.data.color)))
    b = sc.world.node_tree.nodes['Background'].inputs[1].default_value; return repr((r, round(sc.camera.data.dof.focus_distance, 4), round(b, 4)))
for n in names:
    d = opt.get('out') or os.path.join(HERE, 'frames', n); os.makedirs(d, exist_ok=True); ts = [round(float(opt['at']) * 24)] if 'at' in opt else range(N[n]); path = lambda i: os.path.join(d, f'{n}{opt.get("tag", "")}.jpg' if 'at' in opt else f'{i:04d}.jpg')
    if 'at' not in opt and all(os.path.exists(path(i)) for i in ts): continue
    reset(); t0 = time.time(); ex = SHOTS[n]() or {}; setup('CYCLES', int(opt.get('pct', 60)), int(opt.get('samples', 12)), **ex); sc = bpy.context.scene; im = sc.render.image_settings; im.file_format = 'JPEG'; im.quality = 97; seen = {}; last = None; done = 0
    for i in ts:
        f = i / 24 * 30; sc.frame_set(int(f), subframe=f % 1); k = screens_at(i / 24, seen) + state(sc); p = path(i)
        if not ('at' not in opt and os.path.exists(p)):
            if k == last: os.link(path(i - 1), p)
            else: sc.render.filepath = os.path.join(d, 'part.jpg'); bpy.ops.render.render(write_still=True); os.replace(sc.render.filepath, p); done += 1
        last = k
    print('SHOT', n, 'frames', len(ts), 'rendered', done, 'seconds', round(time.time() - t0), flush=True)
