"""Render with Blender in background mode. System Python supplies Pillow."""
import sys
import subprocess
import tempfile
from pathlib import Path
from math import sin, cos, pi

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from geometry import *
from mathutils import Matrix

OUT = ROOT / 'img/tisk-organizer'
SAMPLES = [1, 7, 14, 20, 27, 33, 40, 46, 53, 59, 66, 72]

def bed():
    slab('Lower chassis',202,124,4,6,graphite,(0,0,-7),1)
    slab('Spring steel build sheet',205,127,3,5,edge,(0,0,-3),.7)
    slab('Build surface',202,124,.35,4,plate,(0,0,-.35),.12)
    for x in range(-80,81,10):
        slab('Grid X',.19,110,.025,.07,grid,(x,0,.005),0)
    for y in range(-40,41,10):
        slab('Grid Y',187,.19,.025,.07,grid,(0,y,.005),0)
    for x in (-95,95):
        for y in (-56,56):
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


def palette():
    global wine, ash, ivory, steel, shell, glass, lens
    wine=material('PLA / Bordeaux','87243e')
    ash=material('PLA / Graphite','2b2b2e')
    ivory=material('PLA / Porcelain','f2efe9')
    steel=material('Brushed steel','a8acaf',.34,.78)
    shell=material('Anodised graphite','28292e',.38,.55)
    glass=material('Smoked glass','141820',.24,.18)
    lens=material('Optical glass','384752',.23,.35)


def dock(x,y,z,angle,back_height):
    a=RAD(angle)
    up=Vector((0,math.cos(a),math.sin(a)))
    normal=Vector((0,-math.sin(a),math.cos(a)))
    origin=Vector((x,y,z))
    def panel(name,w,h,d,r,mat,along,offset,edge):
        obj=slab(name,w,h,d,r,mat,origin+up*along+normal*offset,edge)
        obj.rotation_euler.x=a
        return obj
    panel('Inclined support',75,back_height,4,5,ash if back_height>80 else wine,back_height/2,-4,.8)
    panel('Phone / chassis',72,150,8,8,shell,75,0,.95)
    panel('Phone / display',68.8,146.4,.45,6.7,glass,75,7.95,.16)
    panel('Earpiece',11,1,.15,.48,shell,145,8.4,.04)
    eye=cylinder('Front camera',.95,.18,lens,origin+up*141+normal*8.47)
    eye.rotation_euler.x=a
    for dx in (-23,23):
        slab('Retaining lip',22,9,10,3,ash if back_height>80 else wine,(x+dx,y-10,z-1),1.4)


def cup(name,x,y,w,d,h):
    rings=[]
    for ww,dd,r,z in [(w,d,6,0),(w,d,6,h),(w-5,d-5,3.5,h),(w-5,d-5,3.5,2.6)]:
        rings.append([(xx,yy,z) for xx,yy in outline(ww,dd,r)])
    obj=solid(name,rings,wine)
    obj.location=(x,y,9)
    bevel(obj,.55)


def pen(x,y,height,tilt,col):
    base=Vector((x,y,14))
    rot=Matrix.Rotation(RAD(tilt),3,'Y')
    def part(name,r,h,offset,mat,r2=None):
        obj=cylinder(name,r,h,mat,base+rot@Vector((0,0,offset+h/2)),r2)
        obj.rotation_euler.y=RAD(tilt)
        bevel(obj,.13,2)
        return obj
    part('Nib',.4,8,0,steel,3.5)
    part('Barrel',3.5,height-15,8,col)
    part('Collar',3.55,2,height-7,steel)
    part('Push button',2,5,height-5,steel)
    clip=slab('Pen clip',1.8,1.4,18,.6,steel,base+rot@Vector((0,-3.6,height-25)),.4)
    clip.rotation_euler.y=RAD(tilt)


def organizer():
    base=slab('Organizer / base',160,100,9,7,wine,edge=0)
    # Open cable race from the front edge to the centre of the cradle.
    tool=slab('Cable channel',11,38,9,4,None,(38,-40,4),0)
    cut(base,tool)
    bevel(base,.9)
    cup('Front pencil well',-44,-26,61,42,49)
    cup('Rear pencil well',-44,20,61,46,72)
    for x,y,h,t,c in [(-57,-26,83,-8,ash),(-46,-22,80,-5,ivory),(-54,16,109,8,ivory),(-37,24,116,6,ash)]:
        pen(x,y,h,t,c)
    dock(38,-37,9,48,80)


def smooth(t):
    t = min(1, max(0, t))
    return t*t*(3-2*t)


def nozzle(z, progress):
    # Alternate horizontal passes along the active wall or the inclined panel.
    phase = (1-cos(progress*16*pi))/2
    if z <= 9:
        return -74+148*phase, -40+78*progress/.111
    if z >= 67:
        return -70+53*phase, 41
    if phase < .46:
        return -72+58*phase/.46, -45 if z < 57 else 41
    x = -14+87*(phase-.46)/.54
    panel_y = -37+(z-9)/math.tan(RAD(48))+3
    return x, panel_y


ENCODE = """
from pathlib import Path
from PIL import Image
import sys
src, dst = map(Path, sys.argv[1:3])
samples = [int(s) for s in sys.argv[3:]]
files = sorted(src.glob('f*.png'))
assert len(files) == 72
size = (1280, 720)
for quality in (80, 76, 72, 68, 64):
    for f in files:
        with Image.open(f) as im:
            assert im.mode == 'RGBA' and im.size == size
            im.save(dst / f.with_suffix('.webp').name, quality=quality, method=5)
    sheet = Image.new('RGB', (1920, 360), '#f7f4ef')
    total = 0
    for i in range(1, 73):
        f = dst / f'f{i:03}.webp'
        total += f.stat().st_size
        with Image.open(f) as im:
            assert im.size == size and im.mode == 'RGBA'
            assert im.getchannel('A').getextrema() == (0, 255)
            if i in samples:
                j = samples.index(i)
                tile = im.resize((320, 180), Image.Resampling.LANCZOS)
                sheet.paste(tile, (j%6*320, j//6*180), tile)
    sheet.save(dst/'prehled.jpg', quality=92)
    if total + (dst/'prehled.jpg').stat().st_size <= 4000000:
        print('Verified', total, 'WebP bytes, quality', quality, flush=True)
        break
else:
    raise RuntimeError('Exceeded sequence budget')
"""


def main():
    global plate, graphite, grid, edge, brass
    reset()
    palette()
    organizer()
    printed = []
    accessories = []
    for obj in list(bpy.context.scene.objects):
        if obj.name.startswith(('Organizer', 'Front pencil', 'Rear pencil', 'Inclined', 'Retaining')):
            printed.append(obj)
        else:
            accessories.append((obj, obj.location.copy(), obj.name.startswith(('Phone', 'Front camera', 'Earpiece'))))
    bpy.ops.mesh.primitive_cube_add(size=1)
    clip = bpy.context.object
    clip.name = 'Build height'
    clip.scale = (200, 140, 120)
    clip.hide_render = True
    for obj in printed:
        mod = obj.modifiers.new('Printed cross section', 'BOOLEAN')
        mod.operation = 'INTERSECT'
        mod.object = clip

    plate = material('Build plate', '383c43')
    graphite = material('Graphite', '22252b')
    grid = material('Etched grid', '474c53')
    edge = material('Gunmetal', '626973', .42, .54)
    brass = material('Brass', 'b98a47', .4, .55)
    bed()
    head = printhead()
    head.scale = (.84, .84, .84)
    scene = setup_render(1280, 720)
    scene.display.shading.shadow_intensity = .18
    scene.display.render_aa = '8'
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='vste-organizer-') as temp:
        folder = Path(temp)
        preview = '--preview' in sys.argv
        for frame in ([1, 35, 60, 66, 72] if preview else range(1, 73)):
            t = (frame-1)/71
            progress = min(1, (frame-1)/59)
            z = 81.05*progress
            clip.location.z = z-60
            for obj in printed:
                obj.hide_render = frame == 1
            depart = smooth((frame-60)/8)
            x, y = nozzle(z, progress)
            head.location = (x-120*depart, y+12*depart, z+.35+88*depart)
            for obj, start, phone in accessories:
                obj.hide_render = frame <= 61
                lift = 1-smooth((frame-61)/11)
                obj.location = start + Vector((0, 15*lift if phone else 0, (174 if phone else 191)*lift))
            angle = RAD(-9+30*smooth(t))
            camera(scene, (0, 0, 13+37*smooth(progress)+10*smooth((frame-60)/12)),
                   (sin(angle), -cos(angle), .65), 260+91*smooth(progress)-13*smooth((frame-60)/12))
            render(scene, (Path(tempfile.gettempdir()) if preview else folder)/f'{"org-preview-" if preview else "f"}{frame:03}.png')
        if not preview:
            subprocess.run(['python', '-c', ENCODE, str(folder), str(OUT), *map(str, SAMPLES)], check=True)


if __name__ == '__main__':
    main()

