from PIL import Image,ImageDraw
import sys
from pathlib import Path
folder=Path(__file__).parent/sys.argv[1]
files=sorted(folder.glob('*-'+sys.argv[2]+'.png'));w=146;h=225
canvas=Image.new('RGB',(w*8,h*((len(files)+7)//8)), '#aaa')
d=ImageDraw.Draw(canvas)
for i,f in enumerate(files):
 im=Image.open(f); im.thumbnail((w-3,h-20)); x=i%8*w;y=i//8*h;canvas.paste(im,(x,y));d.text((x,y+h-18),f.stem.rsplit('-',1)[0],fill='black')
canvas.save(folder.parent/'prehled.jpg')
