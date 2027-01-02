# Camera finish and rain: frames/SHOT/0000.jpg -> graded/SHOT/0000.jpg, four at a time.   python3 grade.py [SHOT ...]      one picture: python3 grade.py --one IN OUT SHOT SECOND
import sys, os, numpy as np; from multiprocessing import Pool; from PIL import Image, ImageFilter, ImageDraw
W, H = 1080, 1920; y_, x_ = np.mgrid[0:H, 0:W].astype(np.float32); VIG = (1 - .34 * np.clip(np.hypot((x_ / W - .5) * 1.1, y_ / H - .5) / .74, 0, 1) ** 2.4)[..., None]; BL = np.array([0, .003, .012], np.float32)
RAIN = dict(story=1, drove=1, paper=.7, do=0, bay=-1, stamp=.35, phone=.35, free=.35, tue=1.25, double=1, weeks=1, writes=.3, friend=1, both=.35, bday=.8, wax=.5, once=1, week=1, end=.9)
def rain(im, t, k):
    """three depths of falling streaks; they only show where light is behind or around them"""
    spray = k < 0; k = abs(k); S = 2; L = Image.new('L', (W // S, H // S), 0); d = ImageDraw.Draw(L)
    for z, (n, v, ln, wd, al) in enumerate(((150, 1500, 46, 1, 70), (70, 2300, 92, 1, 105), (16, 3600, 190, 2, 90))):
        q = np.random.default_rng(40 + z)
        for a, b, c, e in zip(q.uniform(-60, W + 60, n), q.uniform(0, H + 400, n), q.uniform(.75, 1.25, n), q.uniform(.5, 1, n)):
            y = (b + v * c * t) % (H + 400) - 300; x = a - .05 * y + (60 * np.sin(3 * t + a) if spray else 0); q2 = ln * c * (.5 if spray else 1); d.line((x / S, y / S, (x - .05 * q2) / S, (y + q2) / S), fill=int(al * e * k), width=wd)
    L = L.filter(ImageFilter.GaussianBlur(.6)).resize((W, H), Image.BICUBIC); g = np.asarray(im.resize((54, 96), Image.BOX).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC), np.float32) / 255
    return np.asarray(L, np.float32)[..., None] / 255 * (.26 + 2.2 * g)
def grade(im, t=0., shot='end', seed=1):
    im = im.convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 50, 2)); a = np.asarray(im, np.float32) / 255; s = (W // 4, H // 4); hi = Image.fromarray((np.clip((a - .62) / .38, 0, 1) * 255).astype(np.uint8)).resize(s, Image.BOX); g = 0
    for r, k in ((5, .28), (18, .24), (46, .2)): g = g + k * np.asarray(hi.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    g = np.asarray(Image.fromarray((np.clip(g, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255; k = RAIN.get(shot, 1)
    if k: a = a + rain(im, t, k)
    a = 1 - (1 - np.clip(a, 0, 1)) * (1 - g); a = a * VIG; l = a.mean(2, keepdims=True); a = a + (1 - l) ** 6 * BL + np.random.default_rng(seed).normal(0, .009, (H, W, 1)).astype(np.float32); return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def job(j):
    p, q, t, s, i = j
    if not os.path.exists(q) or os.path.getmtime(q) < os.path.getmtime(p): grade(Image.open(p), t, s, i).save(q + '.part', 'JPEG', quality=95); os.replace(q + '.part', q)
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['--one']: grade(Image.open(A[1]), float(A[4]), A[3]).save(A[2], quality=94); sys.exit()
    J = []
    for s in A or sorted(os.listdir('frames')):
        os.makedirs(f'graded/{s}', exist_ok=True); J += [(f'frames/{s}/{f}', f'graded/{s}/{f}', int(f[:4]) / 30, s, int(f[:4])) for f in sorted(os.listdir(f'frames/{s}')) if f[:4].isdigit()]
    with Pool(4) as P: P.map(job, J, 4)
    print('graded', len(J))
