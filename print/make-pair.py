# One picture for the e-mail: the two iPhone cards side by side.   python3 print/make-pair.py kit-a/card-a-iphone.png kit-b/card-b-iphone.png OUT.jpg
import sys, os
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); W, HH = 2400, 1760; g = Image.new('RGB', (W, HH), '#EFE9E2'); a, b, out = sys.argv[1:4]
for i, p in enumerate((a, b)):
    m = Image.open(os.path.join(H, p)).convert('RGB').crop((3, 5, 1017, 1430)); m = m.resize((960, int(m.height * 960 / m.width)), 1); r = Image.new('L', (m.width * 2, m.height * 2), 0); ImageDraw.Draw(r).rounded_rectangle((0, 0, m.width * 2 - 1, m.height * 2 - 1), 84, fill=255); r = r.resize(m.size, 1)
    x, y = 200 + i * 1040, (HH - m.height) // 2; sh = Image.new('L', (W, HH), 0); sh.paste(r.point(lambda v: v * 90 // 255), (x, y + 44)); g.paste('#4A2A1A', (0, 0), sh.filter(ImageFilter.GaussianBlur(46))); g.paste(m, (x, y), r)
g.save(os.path.join(H, out), quality=92)
