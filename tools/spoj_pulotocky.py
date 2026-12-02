"""Spojí dvě půlotočky z Google Flow (předek→záda a záda→předek) do jedné otočky pro tools/otocky.py.
Která půlka je která, pozná podle prvního snímku (porovná ho se startovním snímkem zepředu).
Spuštění: python -I tools/spoj_pulotocky.py <klíč> <start-predek.png> <video1> <video2>
Výstup: img/raw-hero/otocky/<klíč>.mp4 (původní soubor se uloží do img/raw-hero/otocky-stare/<klíč>-pred-v15.mp4)"""
import os, sys, subprocess, io, shutil
from PIL import Image, ImageChops, ImageStat
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
klic, start, v1, v2 = sys.argv[1:5]
def prvni(v):
    png = subprocess.check_output(["ffmpeg", "-v", "error", "-i", v, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"])
    return Image.open(io.BytesIO(png)).convert("RGB").resize((320, 180))
ref = Image.open(start).convert("RGB").resize((320, 180)); ref2 = Image.open(start.replace("-predek", "-zada")).convert("RGB").resize((320, 180))
def rozdil(v):       # záporné = první snímek je předek, kladné = záda
    f = prvni(v); return sum(ImageStat.Stat(ImageChops.difference(f, ref)).mean) - sum(ImageStat.Stat(ImageChops.difference(f, ref2)).mean)
d1, d2 = rozdil(v1), rozdil(v2)
assert d1 * d2 < 0, "obě videa začínají stejným pohledem"
a, b = (v1, v2) if d1 < d2 else (v2, v1)
print(klic, "A =", os.path.basename(a), "B =", os.path.basename(b), "rozdíly", round(d1, 1), round(d2, 1))
cil = os.path.join(K, "img", "raw-hero", "otocky", klic + ".mp4"); stare = os.path.join(K, "img", "raw-hero", "otocky-stare", klic + "-pred-v15.mp4")
os.makedirs(os.path.dirname(stare), exist_ok=True)
if os.path.exists(cil) and not os.path.exists(stare): shutil.copy2(cil, stare)
# B bez prvního snímku (je stejný jako poslední snímek A); výsledek 48 sn./s, aby otocky.py dopočítal jen 2× (stejná délka jako dřív)
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", a, "-i", b, "-filter_complex",
    "[1:v]trim=start_frame=1,setpts=PTS-STARTPTS[b];[0:v][b]concat=n=2:v=1,setpts=N/48/TB[v]", "-map", "[v]", "-r", "48", "-an",
    "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", cil])
print(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames,r_frame_rate,width,height", "-of", "csv=p=0", cil]).decode().strip())
