"""Startovní snímky pro videa otáčení (Google Flow): výřez produktu z img/raw/<id>.png posadí doprostřed
vínového pozadí 1280×720 s měkkým stínem. Výstup img/raw-hero/start/<id>.png.
Spuštění: python -I tools/start_snimky.py id [id …]"""
import os, sys
from PIL import Image, ImageFilter, ImageDraw
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1280, 720
def pozadi():
    # radiální přechod: uprostřed světlejší vínová, ke krajům tmavší
    m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m)
    d.ellipse([W // 4 * .12, H // 4 * -.25, W // 4 * .88, H // 4 * 1.25], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(38)).resize((W, H), Image.BICUBIC)
    return Image.composite(Image.new("RGB", (W, H), (126, 24, 31)), Image.new("RGB", (W, H), (84, 15, 21)), m)
os.makedirs(os.path.join(K, "img", "raw-hero", "start"), exist_ok=True)
for pid in sys.argv[1:]:
    im = Image.open(os.path.join(K, "img", "raw", pid + ".png")).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 12 else 0).getbbox())
    k = min(H * .74 / im.height, W * .46 / im.width); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    bg = pozadi().convert("RGBA"); x, y = (W - im.width) // 2, (H - im.height) // 2
    stin = Image.new("RGBA", (W, H), (0, 0, 0, 0)); a = im.getchannel("A").point(lambda v: int(v * .5))
    stin.paste(Image.new("RGBA", im.size, (30, 4, 8, 255)), (x + 6, y + 22), a); bg.alpha_composite(stin.filter(ImageFilter.GaussianBlur(26)))
    bg.alpha_composite(im, (x, y)); bg.convert("RGB").save(os.path.join(K, "img", "raw-hero", "start", pid + ".png"))
    print(pid, im.size)
