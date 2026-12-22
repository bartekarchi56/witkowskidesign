# Contact sheet of stills: python3 sheet.py OUT.png COLUMNS shot...
import sys; from PIL import Image
o, c, n = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; ims = [Image.open(f'stills/{x}_C.png').convert('RGB') for x in n]; w, h = 480, 853
s = Image.new('RGB', (c * (w + 8), -(-len(n) // c) * (h + 8)), '#888')
for i, m in enumerate(ims): s.paste(m.resize((w, h), Image.LANCZOS), (i % c * (w + 8), i // c * (h + 8)))
s.save(o)
