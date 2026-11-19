"""Kontaktní list všech 3D renderů na béžovém pozadí (pro kontrolu). python tools/nahled-renderu.py <vystup.jpg>"""
import os, sys
from PIL import Image, ImageDraw
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(K, "img/raw"); fs = sorted(f for f in os.listdir(RAW) if f.endswith(".png"))
S, C = 300, 6; rows = (len(fs) + C - 1) // C
out = Image.new("RGB", (S * C, (S + 24) * rows), (245, 242, 236)); d = ImageDraw.Draw(out)
for i, f in enumerate(fs):
    im = Image.open(os.path.join(RAW, f)).convert("RGBA"); im.thumbnail((S - 10, S - 10))
    bg = Image.new("RGBA", (S, S), (233, 228, 220, 255)); bg.alpha_composite(im, ((S - im.width) // 2, (S - im.height) // 2))
    x, y = (i % C) * S, (i // C) * (S + 24); out.paste(bg.convert("RGB"), (x, y)); d.text((x + 6, y + S + 5), f, fill=(30, 30, 30))
out.save(sys.argv[1], quality=85); print(len(fs), "renderů")
