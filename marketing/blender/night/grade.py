# camera finish: light blooms, a cool shadow tone, soft corners, fine grain.   python3 grade.py IN OUT
import sys, numpy as np; from PIL import Image, ImageFilter
def grade(im, seed=1, size=(1080, 1920)):
    im = im.convert('RGB').resize(size, Image.LANCZOS); a = np.asarray(im, np.float32) / 255; hi = Image.fromarray((np.clip((a - .62) / .38, 0, 1) * 255).astype(np.uint8)); s = (size[0] // 4, size[1] // 4); g = 0
    for r, k in ((5, .30), (18, .26), (48, .22)): g = g + k * np.asarray(hi.resize(s, Image.BOX).filter(ImageFilter.GaussianBlur(r)).resize(size, Image.BICUBIC), np.float32) / 255
    a = 1 - (1 - a) * (1 - np.clip(g, 0, 1)); y, x = np.mgrid[0:size[1], 0:size[0]]; v = 1 - .34 * np.clip(np.hypot((x / size[0] - .5) * 1.1, (y / size[1] - .5)) / .74, 0, 1)[..., None] ** 2.4
    a = a * v; l = a.mean(2, keepdims=True); a = a + (1 - l) ** 6 * np.array([0, .003, .012], np.float32); a = a + np.random.default_rng(seed).normal(0, .011, (size[1], size[0], 1)).astype(np.float32); return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
if __name__ == '__main__': grade(Image.open(sys.argv[1])).save(sys.argv[2], quality=94)
