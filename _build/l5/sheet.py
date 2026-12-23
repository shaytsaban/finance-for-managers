# contact sheets: python3 sheet.py dir [cols] [width]
import sys, glob, os
from PIL import Image
d = sys.argv[1]; c = int(sys.argv[2]) if len(sys.argv) > 2 else 2; w = int(sys.argv[3]) if len(sys.argv) > 3 else 780
fs = sorted(glob.glob(d + '/[0-9]*.jpg')); per = c * 3
for k in range(0, len(fs), per):
    ims = [Image.open(f).convert('RGB') for f in fs[k:k + per]]; h = int(w * ims[0].height / ims[0].width); sh = Image.new('RGB', (c * (w + 6), -(-len(ims) // c) * (h + 6)), '#222')
    for i, im in enumerate(ims): sh.paste(im.crop((0, 0, im.width, im.height)).resize((w, h), Image.LANCZOS), ((i % c) * (w + 6), (i // c) * (h + 6)))
    sh.save(f'{d}/sheet{k // per:02d}.jpg', quality=84)
print(len(fs), 'shots')
