"""Roztřídí videa stažená z Google Flow podle prvního snímku: porovná ho se startovními snímky (img/raw-hero/flow3/s3-*.png)
a soubor přejmenuje na <klíč prvního snímku>__<pořadí>.mp4. Spuštění: python -I tools/roztrid_flow.py"""
import os, glob, subprocess, io, sys
from PIL import Image, ImageChops, ImageStat
sys.stdout.reconfigure(encoding="utf-8")
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(K, "img", "raw-hero", "flow3")
V = (256, 144)
ref = {os.path.basename(f)[3:-4]: Image.open(f).convert("RGB").resize(V) for f in glob.glob(os.path.join(D, "s3-*.png"))}
def snimek(v):
    png = subprocess.check_output(["ffmpeg", "-v", "error", "-i", v, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"])
    return Image.open(io.BytesIO(png)).convert("RGB").resize(V)
pocty = {}
for v in sorted(glob.glob(os.path.join(D, "video", "*1080p*.mp4"))):
    f = snimek(v); d = sorted((sum(ImageStat.Stat(ImageChops.difference(f, r)).rms), k) for k, r in ref.items())
    k = d[0][1]
    if d[0][0] > 60: print("NEZNÁMÉ (nepodobá se žádnému startovnímu snímku), nechávám:", os.path.basename(v)); continue
    n = 1
    while os.path.exists(os.path.join(D, "video", f"{k}__{n}.mp4")): n += 1          # nikdy nepřepisovat dřívější soubor
    pocty[k] = n; cil = os.path.join(D, "video", f"{k}__{n}.mp4"); os.replace(v, cil)
    print(f"{k:28s} {d[0][0]:6.1f}  (druhý {d[1][1]} {d[1][0]:.1f})  {os.path.basename(v)[:40]}")
print("chybí:", sorted(set(ref) - set(pocty)))
