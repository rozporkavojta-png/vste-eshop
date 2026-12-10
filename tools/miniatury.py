"""Malé náhledy fotek (480 px, WebP) pro katalog, miniatury galerie a menu.
img/produkty/x.webp -> img/mini/produkty/x.webp, img/terka3/y.jpg -> img/mini/terka3/y.webp, modely/nahled-z.png -> img/mini/modely/nahled-z.webp
Spuštění: python tools/miniatury.py   (přeskočí hotové a novější náhledy)"""
import os, sys
from pathlib import Path
from PIL import Image
KOREN = Path(__file__).resolve().parent.parent
ZDROJE = ["img/produkty", "img/terka3", "img/sceny", "modely"]
VEL = 480
n = 0
for d in ZDROJE:
    for f in sorted((KOREN / d).glob("*")):
        if f.suffix.lower() not in (".webp", ".jpg", ".jpeg", ".png"): continue
        if d == "modely" and not f.name.startswith("nahled-"): continue
        cil = KOREN / "img/mini" / Path(d).name / (f.stem + ".webp")
        if cil.exists() and cil.stat().st_mtime >= f.stat().st_mtime: continue
        im = Image.open(f); im.load()
        if im.mode not in ("RGB", "RGBA"): im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
        if max(im.size) > VEL: im.thumbnail((VEL, VEL), Image.LANCZOS)
        cil.parent.mkdir(parents=True, exist_ok=True)
        im.save(cil, "WEBP", quality=80, method=4); n += 1
print("hotovo náhledů:", n)
