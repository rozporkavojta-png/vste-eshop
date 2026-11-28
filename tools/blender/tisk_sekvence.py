"""blender -b --factory-startup -P tools/blender/tisk_sekvence.py
The system Python handles the reference mask and PNG -> WebP conversion.
"""
import sys
import json
import subprocess
from pathlib import Path
from math import sin, cos, pi
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).parent))
from geometry import *

OUT=ROOT/'img/tisk-sekvence'
OUT.mkdir(exist_ok=True)
REF=ROOT/'img/logo/vste-logo-ref.png'
TRACE="""
import cv2, json, sys
im=cv2.imread(sys.argv[1])
b,g,r=cv2.split(im)
mask=((r.astype('int16')-g>40)&(r.astype('int16')-b>40)).astype('uint8')
contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
print(json.dumps([cv2.approxPolyDP(c,.85,True)[:,0,:].tolist() for c in contours if cv2.contourArea(c)>100]))
"""
ENCODE="""
import sys
from pathlib import Path
from PIL import Image
folder=Path(sys.argv[1])
for path in sorted(folder.glob('f[0-9][0-9][0-9].png')):
    with Image.open(path) as im:
        assert im.mode=='RGBA' and im.size==(1280,720)
        dst=path.with_suffix('.webp')
        for quality in range(81,29,-4):
            im.save(dst,'WEBP',quality=quality,method=5)
            if dst.stat().st_size<=60000: break
        assert dst.stat().st_size<=60000
    path.unlink()
frames=sorted(folder.glob('f[0-9][0-9][0-9].webp'))
assert len(frames)==72
sheet=Image.new('RGB',(1920,360),(174,174,174))
for j,k in enumerate([1,7,14,20,27,33,40,46,53,59,66,72]):
    with Image.open(frames[k-1]) as im:
        small=im.resize((320,180),Image.Resampling.LANCZOS)
        sheet.paste(small,((j%6)*320,(j//6)*180),small)
sheet.save(folder/'prehled.jpg',quality=90)
total=sum(f.stat().st_size for f in frames)
assert total+(folder/'prehled.jpg').stat().st_size<4000000
with Image.open(frames[0]) as im: print('VERIFIED',len(frames),total,im.mode,im.size,im.getextrema()[-1])
"""


def bed():
    slab('Lower chassis',181,96,4,6,graphite,(0,0,-7),1)
    slab('Spring steel build sheet',184,99,3,5,edge,(0,0,-3),.7)
    slab('Build surface',181,96,.35,4,plate,(0,0,-.35),.12)
    for x in range(-80,81,10):
        slab('Grid X',.19,83,.025,.07,grid,(x,0,.005),0)
    for y in range(-40,41,10):
        slab('Grid Y',171,.19,.025,.07,grid,(0,y,.005),0)
    for x in (-85,85):
        for y in (-43,43):
            cylinder('Flush fastener',1.55,.14,edge,(x,y,.07))
            cylinder('Hex socket',.72,.05,graphite,(x,y,.15),sides=6)


def printhead():
    previous=set(bpy.context.scene.objects)
    cylinder('Brass nozzle',.48,4,brass,(0,0,2),3.4)
    cylinder('Nozzle nut',3.6,2.8,brass,(0,0,5.3),sides=6)
    slab('Heater block',10,8,4,1,graphite,(0,0,6.5))
    for n in range(4):
        slab('Heat sink fin',12,9,1.3,1.3,edge,(0,0,10.7+1.8*n),.28)
    slab('Toolhead housing',23,18,15,3,wine,(0,0,17.0),1.0)
    slab('Fan grille',15,1,10,.46,graphite,(0,-8.9,19.5),.38)
    for n in range(4):
        slab('Grille louvre',12,.9,.58,.39,edge,(0,-9.5,21+n*1.85),.15)
    for x in (-9,9):
        bolt=cylinder('Cover screw',.88,.4,edge,(x,-8.98,29))
        bolt.rotation_euler.x=pi/2
    cylinder('Filament fitting',3.1,3,edge,(0,0,33.45),sides=6)
    cylinder('Feed collar',2.1,2.2,graphite,(0,0,35.5))
    moving=set(bpy.context.scene.objects)-previous
    root=bpy.data.objects.new('Tool motion',None)
    bpy.context.collection.objects.link(root)
    for obj in moving:
        obj.parent=root
    return root


reset()
wine=material('PLA Bordeaux','9e1b19')
plate=material('Build plate','30343b')
graphite=material('Graphite','22252b')
grid=material('Etched grid','444951')
edge=material('Gunmetal','626973',.42,.54)
brass=material('Brass','b98a47',.4,.55)
bed()
head=printhead()
head.scale=(.8,.8,.8)
contours=json.loads(subprocess.check_output(['python','-c',TRACE,str(REF)]))
# Upright, gently inclined relief. Keep the sliced top closed on every frame.
paths=[[(x*.12-66,(649-y)*.12) for x,y in c] for c in contours]
bpy.ops.mesh.primitive_cube_add(size=1)
clip=bpy.context.object
clip.name='Horizontal build limit'
clip.scale=(200,120,100)
clip.hide_render=True
clip.display_type='WIRE'
for i,path in enumerate(paths):
    n=len(path)
    rings=[[(x,-5+z*.12+depth,z+.06) for x,z in path] for depth in (0,6)]
    obj=solid('Logo contour %02d'%i,rings,wine)
    mod=obj.modifiers.new('Deposited layers','BOOLEAN')
    mod.operation='INTERSECT'
    mod.object=clip
    bevel(obj,.22,2)

def sweep_limits(z):
    cross=[]
    for path in paths:
        for (x1,z1),(x2,z2) in zip(path,path[1:]+path[:1]):
            if min(z1,z2)<=z<max(z1,z2):
                cross.append(x1+(x2-x1)*(z-z1)/(z2-z1))
    return (min(cross),max(cross)) if cross else (-62,-34)

sc=setup_render(1280,720)
sc.display.shading.shadow_intensity=.18
sc.display.render_aa='5'
# Fixed studio lighting keeps individual scroll frames consistent.
for frame in range(1,73):
    t=(frame-1)/71
    progress=min(1,(frame-1)/61)
    height=progress*78.2
    clip.location.z=-50+height
    xa,xb=sweep_limits(min(77.6,max(.32,height-.16)))
    phase=(1-cos(progress*14*pi))/2
    x=xa+(xb-xa)*phase
    depart=max(0,(frame-62)/10)
    ease=depart*depart*(3-2*depart)
    head.location=(x+ease*95,-2+height*.12+ease*5,height+.45+ease*7)
    angle=RAD(19-25*t)
    camera(sc,(0,0,16+26*t),(sin(angle),-cos(angle),.42),282-12*t)
    render(sc,OUT/f'f{frame:03}.png')
subprocess.run(['python','-c',ENCODE,str(OUT)],check=True)

