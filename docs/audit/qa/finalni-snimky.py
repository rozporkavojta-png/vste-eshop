"""Vyfotí stav z manifestu měření, včetně mobilního výřezu bez okolí iframe."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlencode
from PIL import Image
import json, subprocess
qa=Path(__file__).resolve().parent
edge=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
def capture(width):
    height={375:812,768:1024,1280:800,1920:1080}[width]
    rows=json.loads((qa/"pred-mereni.json").read_text(encoding="utf8"))
    with TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        for row in rows:
            if row["w"]!=width: continue
            name=row["name"]
            page="katalog.html"
            state=""
            if name.startswith("index-"):
                page="index.html"
                _,idx,part=name.split("-")
                state="mrizka"+part if idx=="mrizka" else f"scena-{idx}-"+dict(zacatek="0",stred=".5",konec="1")[part]
            elif name in ["mikina","organizer","dres-black-dogs","velikosti"]:
                page="produkt.html?id="+("mikina" if name=="velikosti" else name)
                if name=="velikosti": state=name
            elif name.startswith("kosik"):
                page="kosik.html"
                state=name.split("-")[1]
            elif name.startswith("katalog-"): page+="?kat="+name.split("-")[1]
            elif name in ["sluzby","plan","o-nas"]: page=name+".html"
            elif name!="katalog":
                if name=="kategorie" and width==375: page+="?kat=obleceni"
                else: state=name
            url="http://127.0.0.1:5322/docs/audit/qa/ramec.html?"+urlencode(dict(w=width,h=height,page=page,state=state))
            image=qa/"po"/f"{name}-{width}.png"
            for attempt in range(3):
                subprocess.run([edge,"--headless=new","--disable-gpu","--hide-scrollbars","--no-first-run","--user-data-dir="+profile,f"--window-size={max(500,width)},{height}","--virtual-time-budget=9000","--screenshot="+str(image),url],check=True,capture_output=True,timeout=60)
                with Image.open(image) as im: crop=im.crop((0,0,width,height))
                if len(crop.resize((100,100)).getcolors(10000))>40: break
            else: raise RuntimeError(image)
            if width<500: crop.save(image)
    print(width,flush=True)
if __name__=="__main__":
    with ThreadPoolExecutor(3) as pool: list(pool.map(capture,[375,768,1280,1920]))
