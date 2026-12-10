"""Z videí otáčení (img/raw-hero/otocky/<klíč>.mp4, Google Flow, nejlépe 1080p) udělá čtvercová videa pro web
img/otocky/<klíč>.mp4: výřez středu, nejvýš 1080 px, každý 2. snímek klíčový (plynulé převíjení posunem), bez zvuku.
Klíč = id fotky (mikina, mikina-cerna …). Přepíše js/otocky.js (seznam hotových + barva pozadí videa).
Spuštění: python -I tools/otocky.py [klíč …]   (bez klíčů převede jen nová nebo změněná videa)"""
import os, sys, glob, subprocess, json, io
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZDROJ, CIL = os.path.join(K, "img", "raw-hero", "otocky"), os.path.join(K, "img", "otocky")
os.makedirs(CIL, exist_ok=True)
chci = [a for a in sys.argv[1:] if not a.startswith("--")]
VSE = "--vse" in sys.argv
STRANA, FPS = 720, 96      # čtverec 864 px (zobrazuje se nejvýš 720 px); 96 sn./s = 4× dopočítané mezisnímky → jemné otáčení
def preved(src):
    k = os.path.basename(src)[:-4]; cil = os.path.join(CIL, k + ".mp4"); tmp = cil + ".tmp.mp4"
    w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src]).decode().strip().split(",")[:2])
    s = min(h, STRANA)
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf",
                           f"crop={h}:{h}:{(w - h) // 2}:0,scale={s}:{s}:flags=lanczos,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
                           "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-g", "3", "-bf", "0", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp])
    os.replace(tmp, cil)
    print(k, f"{w}x{h} -> {s}x{s} @{FPS}", round(os.path.getsize(cil) / 1e6, 1), "MB", flush=True)
ukoly = []
for src in sorted(glob.glob(os.path.join(ZDROJ, "*.mp4")), key=lambda f: ("-" in os.path.basename(f).replace("dres-black-dogs", "dres"), f)):   # nejdřív hlavní barvy
    k = os.path.basename(src)[:-4]; cil = os.path.join(CIL, k + ".mp4")
    if chci and k not in chci: continue
    if not chci and not VSE and os.path.exists(cil) and os.path.getmtime(cil) > os.path.getmtime(src): continue
    ukoly.append(src)
if ukoly:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex: list(ex.map(preved, ukoly))
hotove, bg, sv = [], {}, {}
for f in sorted(glob.glob(os.path.join(CIL, "*.mp4"))):
    k = os.path.basename(f)[:-4]; hotove.append(k)
    png = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"])
    im = Image.open(io.BytesIO(png)).convert("RGB"); w, h = im.size
    # pozadí videa: uprostřed světlejší svislý pruh (sv), ke krajům celého záběru tmavne (bg = odhad podle startovního snímku)
    px = [im.getpixel(p) for p in [(w // 2, 5), (w // 2, h - 6), (w // 2 - 60, 5), (w // 2 + 60, h - 6)]]
    svetla = tuple(sum(c[i] for c in px) // len(px) for i in range(3))
    sv[k] = "#%02x%02x%02x" % svetla
    bg[k] = "#%02x%02x%02x" % tuple(round(svetla[i] * q) for i, q in enumerate((176 / 206, 166 / 197, 152 / 184)))   # poměr kraj/střed světlého pískového pozadí (start_snimky.py)
open(os.path.join(K, "js", "otocky.js"), "w", encoding="utf-8").write(
    "/* Hotová videa otáčení (img/otocky/<klíč>.mp4, klíč = id fotky produktu nebo jeho barvy) a barva pozadí videa.\n   VYGENEROVÁNO skriptem tools/otocky.py – neupravovat ručně. */\n"
    f"const OTOCKY_HOTOVE = {json.dumps(hotove)};\nconst OTOCKY_BG = {json.dumps(bg)};\nconst OTOCKY_SV = {json.dumps(sv)};\n")
print("hotové:", len(hotove), hotove)
