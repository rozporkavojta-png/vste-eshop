"""Připraví obrázky produktů pro web (jen nové nebo změněné soubory).
img/raw/<id>.png       produktová fotka z Codexu, průhledné pozadí -> img/produkty/<id>.webp (oříznuto, čtverec 900 px)
img/raw-akce/<id>.png  fotka „v akci“ (co produkt dělá)            -> img/sceny/<id>.jpg (max 1600 px)
Zapíše js/fotky.js: FOTKY (produkty s fotkou) a doplní SCENY (produkty s fotkou v akci).
Spuštění: python tools/fotky.py   (--vse = převést znovu všechno)
"""
import os, sys, json
from PIL import Image

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW, OUT = os.path.join(KOREN, "img/raw"), os.path.join(KOREN, "img/produkty")
AKCE, SCENY = os.path.join(KOREN, "img/raw-akce"), os.path.join(KOREN, "img/sceny")
for d in (OUT, SCENY, RAW, AKCE): os.makedirs(d, exist_ok=True)
VSE = "--vse" in sys.argv
novejsi = lambda a, b: VSE or not os.path.exists(b) or os.path.getmtime(a) > os.path.getmtime(b)

hotove, chyby = [], []
for f in sorted(os.listdir(RAW)):
    if not f.endswith(".png"): continue
    pid, cil = f[:-4], os.path.join(OUT, f[:-4] + ".webp")
    if novejsi(os.path.join(RAW, f), cil):
        im = Image.open(os.path.join(RAW, f)).convert("RGBA")
        alfa = im.getchannel("A")
        if alfa.getextrema()[0] > 10:
            chyby.append(f); continue
        im = im.crop(alfa.point(lambda a: 255 if a > 12 else 0).getbbox())
        strana = int(max(im.size) * 1.06)
        ctverec = Image.new("RGBA", (strana, strana), (0, 0, 0, 0))
        ctverec.paste(im, ((strana - im.width) // 2, (strana - im.height) // 2))
        ctverec.resize((900, 900), Image.LANCZOS).save(cil, quality=86, method=4)
    hotove.append(pid)

sceny = {}
for f in sorted(os.listdir(AKCE)):
    if not f.endswith(".png"): continue
    pid, cil = f[:-4], os.path.join(SCENY, f[:-4] + ".jpg")
    if novejsi(os.path.join(AKCE, f), cil):
        im = Image.open(os.path.join(AKCE, f)).convert("RGB"); im.thumbnail((1600, 1600))
        im.save(cil, quality=82, optimize=True, progressive=True)
    sceny[pid] = pid

with open(os.path.join(KOREN, "js/fotky.js"), "w", encoding="utf-8") as w:
    w.write("/* Vygenerováno tools/fotky.py – NEUPRAVOVAT RUČNĚ */\n")
    w.write("const FOTKY = new Set(" + json.dumps(hotove) + ");\n")
    w.write("Object.assign(SCENY, " + json.dumps(sceny) + ");\n")
print(len(hotove), "produktových fotek,", len(sceny), "fotek v akci", ("| BEZ PRŮHLEDNOSTI: " + ", ".join(chyby)) if chyby else "")
