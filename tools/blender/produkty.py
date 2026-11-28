"""Run with blender -b -P tools/blender/produkty.py."""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).parent))
from geometry import *
from mathutils import Matrix

OUT=ROOT/'modely'
OUT.mkdir(exist_ok=True)


def palette():
    global wine, ash, ivory, steel, shell, glass, lens
    wine=material('PLA / Bordeaux','9e1b19')
    ash=material('PLA / Graphite','2b2b2e')
    ivory=material('PLA / Porcelain','f2efe9')
    steel=material('Brushed steel','a8acaf',.34,.78)
    shell=material('Anodised graphite','28292e',.38,.55)
    glass=material('Smoked glass','141820',.24,.18)
    lens=material('Optical glass','384752',.23,.35)


def keychain():
    body=slab('Tag',70,22,4,6,wine,edge=0)
    cut(body,cylinder('Eye',3.5,10,None,(-28,0,2),sides=64))
    bevel(body,.65)
    label('Anna',32,1,ivory,(-4,0,4))
    label('VŠTE',12,.5,ivory,(22,0,4))
    bpy.ops.mesh.primitive_torus_add(major_segments=72,minor_segments=12,major_radius=10,minor_radius=.9,
                                    location=(-38,0,2),rotation=(RAD(29),0,0))
    obj=bpy.context.object
    obj.name='Steel key ring'
    obj.data.materials.append(steel)
    for p in obj.data.polygons:
        p.use_smooth=True
    return ((.12,-.66,1),100)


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


def stand():
    slab('Base',80,90,6,7,ash,edge=1.35)
    dock(0,-19,6,65,95)
    label('VŠTE',13,.55,ivory,(0,-38,6))
    return ((.67,-1,.62),175)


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
    label('VŠTE',20,.65,ivory,(-44,-47,36),RAD(90))
    return ((.39,-1,.62),215)


def bounds(objs):
    pts=[o.matrix_world@v.co for o in objs for v in o.data.vertices]
    return [Vector([fn(p[i] for p in pts) for i in range(3)]) for fn in (min,max)]


def build(name,fn):
    reset()
    palette()
    direction,span=fn()
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.convert(target='MESH')
    bpy.context.view_layer.update()
    objects=list(bpy.context.selected_objects)
    lo,hi=bounds(objects)
    offset=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
    for o in objects:
        o.location-=offset
    sc=setup_render(800,800)
    camera(sc,(0,0,(hi.z-lo.z)*.50),direction,span)
    bpy.context.view_layer.update()
    inv=sc.camera.matrix_world.inverted()
    projected=[inv @ (o.matrix_world @ v.co) for o in objects for v in o.data.vertices]
    left,right=min(v.x for v in projected),max(v.x for v in projected)
    bottom,top=min(v.y for v in projected),max(v.y for v in projected)
    sc.camera.location+=sc.camera.rotation_euler.to_matrix() @ Vector(((left+right)/2,(bottom+top)/2,0))
    sc.camera.data.ortho_scale=max(right-left,top-bottom)*1.15
    render(sc,OUT/f'nahled-{name}.png')
    for o in objects:
        o.location*=.001
        o.scale*=.001
    sc.unit_settings.system='METRIC'
    path=OUT/f'{name}.glb'
    bpy.ops.export_scene.gltf(filepath=str(path),use_selection=True,export_yup=True,export_cameras=False,
                              export_draco_mesh_compression_enable=False)
    reset()
    bpy.ops.import_scene.gltf(filepath=str(path))
    objects=[o for o in bpy.context.scene.objects if o.type=='MESH']
    lo,hi=bounds(objects)
    assert abs(lo.z)<1e-6 and path.stat().st_size<=1500000
    assert max(abs((lo+hi)[i]) for i in (0,1))<1e-6
    print('VERIFIED',name,len(objects),'meshes',sum(len(o.data.vertices) for o in objects),'verts',
          tuple(round(v*1000,2) for v in hi-lo),'mm',path.stat().st_size,'bytes',flush=True)


for name,fn in [('klicenka-jmeno',keychain),('stojanek-mobil',stand),('organizer',organizer)]:
    build(name,fn)

