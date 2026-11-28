"""Přiřadí stažená videa z Google Flow (Downloads/*_1080p*.mp4) k produktům a barvám: první snímek videa porovná
se startovními snímky img/raw-hero/start/<klíč>.png a nejpodobnější zkopíruje jako img/raw-hero/otocky/<klíč>.mp4.
Spuštění: python -I tools/prirad_videa.py [--od HH:MM]   (bere jen dnešní soubory, volitelně od zadaného času)"""
import os, sys, glob, io, subprocess, shutil, time, datetime
from PIL import Image, ImageChops, ImageStat
sys.stdout.reconfigure(encoding="utf-8")
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL = os.path.join(os.path.expanduser("~"), "Downloads")
dnes = datetime.datetime.combine(datetime.date.today(), datetime.time(0, 0)).timestamp()
if "--od" in sys.argv:
    h, m = sys.argv[sys.argv.index("--od") + 1].split(":"); dnes += int(h) * 3600 + int(m) * 60
mala = lambda im: im.convert("RGB").resize((96, 54), Image.BILINEAR)
start = {os.path.basename(f)[:-4]: mala(Image.open(f)) for f in glob.glob(os.path.join(K, "img", "raw-hero", "start", "*.png"))}
nej = {}   # klíč -> (rozdíl, soubor)
for f in glob.glob(os.path.join(DL, "*_1080p*.mp4")):
    if os.path.getmtime(f) < dnes: continue
    try:
        png = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"])
    except subprocess.CalledProcessError:
        continue
    im = mala(Image.open(io.BytesIO(png)))
    rozdily = sorted((sum(ImageStat.Stat(ImageChops.difference(im, s)).rms), k) for k, s in start.items())
    r, k = rozdily[0]
    if r > 60: print("NEPŘIŘAZENO", os.path.basename(f), round(r, 1), k); continue
    if k not in nej or r < nej[k][0]: nej[k] = (r, f)
os.makedirs(os.path.join(K, "img", "raw-hero", "otocky"), exist_ok=True)
for k, (r, f) in sorted(nej.items()):
    shutil.copyfile(f, os.path.join(K, "img", "raw-hero", "otocky", k + ".mp4"))
    print(f"{k:26s} rozdíl {r:5.1f}  {os.path.basename(f)}")
chybi = sorted(set(start) - set(nej))
print("přiřazeno", len(nej), "z", len(start), "| chybí:", ", ".join(chybi) or "nic")
