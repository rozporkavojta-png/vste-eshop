import json,sys
from pathlib import Path
from PIL import Image,ImageDraw
p=Path(__file__).parent
for w in (375,768,1280,1920):
 files=[p/"po"/(r["name"]+"-"+str(w)+".png") for r in json.loads((p/"po-mereni.json").read_text(encoding="utf8")) if r["w"]==w]
 if not files: continue
 out=Image.new("RGB",(960,((len(files)+7)//8)*158),"#ddd")
 for i,f in enumerate(files):
  im=Image.open(f); im.thumbnail((117,140));x=i%8*120;y=i//8*158;out.paste(im,(x,y));ImageDraw.Draw(out).text((x,y+140),f.stem.rsplit("-",1)[0],fill="#222")
 out.save(p/f"vysledek-{w}.jpg")
