"""Marca una captura con recuadros rojos y etiquetas numeradas.
Uso: python marcar.py entrada.png salida.png "x1,y1,x2,y2[,texto]" ["..."]
Las coordenadas son píxeles de la imagen original."""
import sys
from PIL import Image, ImageDraw, ImageFont

src, dst, boxes = sys.argv[1], sys.argv[2], sys.argv[3:]
im = Image.open(src).convert('RGB')
d = ImageDraw.Draw(im)
try:
    font = ImageFont.truetype('arialbd.ttf', 18)
except OSError:
    font = ImageFont.load_default()
RED = (220, 20, 20)
for b in boxes:
    p = b.split(',', 4)
    x1, y1, x2, y2 = map(int, p[:4])
    if len(p) > 4 and p[4] == '#':  # tapar (dato sensible)
        d.rectangle([x1, y1, x2, y2], fill=(60, 60, 60))
        continue
    d.rectangle([x1, y1, x2, y2], outline=RED, width=4)
    if len(p) > 4 and p[4]:
        t = p[4]
        below = t.startswith('v:')
        t = t[2:] if below else t
        tw, th = d.textbbox((0, 0), t, font=font)[2:]
        ty = y2 + 4 if below or y1 - th - 10 < 0 else y1 - th - 10
        d.rectangle([x1, ty, x1 + tw + 10, ty + th + 6], fill=RED)
        d.text((x1 + 5, ty + 2), t, fill='white', font=font)
im.save(dst)
print('ok', dst, im.size)
