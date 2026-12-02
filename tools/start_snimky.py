"""Startovní snímky pro videa otáčení (Google Flow): výřez produktu z img/raw/<id>.png posadí doprostřed
vínového pozadí 1280×720 s měkkým stínem. Výstup img/raw-hero/start/<id>.png.
Spuštění: python -I tools/start_snimky.py id [id …]"""
import os, sys
from PIL import Image, ImageFilter, ImageDraw
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1280, 720
# pozadí: od 2. 12. 2026 světlé (produkty jsou líp vidět); --vino = původní vínové
SVETLE = "--vino" not in sys.argv
STRED, KRAJ = ((206, 197, 184), (176, 166, 152)) if SVETLE else ((126, 24, 31), (84, 15, 21))
STIN = (70, 60, 50, 255) if SVETLE else (30, 4, 8, 255)
def pozadi():
    # radiální přechod: uprostřed světlejší vínová, ke krajům tmavší
    m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m)
    d.ellipse([W // 4 * .12, H // 4 * -.25, W // 4 * .88, H // 4 * 1.25], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(38)).resize((W, H), Image.BICUBIC)
    return Image.composite(Image.new("RGB", (W, H), STRED), Image.new("RGB", (W, H), KRAJ), m)
os.makedirs(os.path.join(K, "img", "raw-hero", "start"), exist_ok=True)
for pid in [a for a in sys.argv[1:] if not a.startswith("--")]:
    im = Image.open(os.path.join(K, "img", "raw", pid + ".png")).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 12 else 0).getbbox())
    k = min(H * .74 / im.height, W * .46 / im.width); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    bg = pozadi().convert("RGBA"); x, y = (W - im.width) // 2, (H - im.height) // 2
    stin = Image.new("RGBA", (W, H), (0, 0, 0, 0)); a = im.getchannel("A").point(lambda v: int(v * (.4 if SVETLE else .5)))
    stin.paste(Image.new("RGBA", im.size, STIN), (x + 6, y + 22), a); bg.alpha_composite(stin.filter(ImageFilter.GaussianBlur(26)))
    bg.alpha_composite(im, (x, y)); bg.convert("RGB").save(os.path.join(K, "img", "raw-hero", "start", pid + ".png"))
    print(pid, im.size)
