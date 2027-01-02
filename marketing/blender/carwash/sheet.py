# python sheet.py DIR OUT.jpg [columns] [name filter...]: many test stills on one page
import sys, glob, os; from PIL import Image
import cut
d, out, c = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8; o = list(cut.CUT); fs = sorted(glob.glob(d + '/*.jpg'), key=lambda p: (o.index(os.path.basename(p).split('-')[0]), float(p[:-4].split('-')[-1]))); fs = [f for f in fs if len(sys.argv) < 5 or os.path.basename(f).split('-')[0] in sys.argv[4:]]
w = 250 if c > 5 else 400; h = w * 16 // 9; s = Image.new('RGB', (c * w, -(-len(fs) // c) * h))
for i, f in enumerate(fs): s.paste(Image.open(f).convert('RGB').resize((w, h), 1), (i % c * w, i // c * h))
s.save(out, quality=90); print(len(fs))
