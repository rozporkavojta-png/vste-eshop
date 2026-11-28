"""Blender 5.2 geometry helpers. Design dimensions are in millimetres."""
import math
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
RAD = math.radians


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def material(name, color, roughness=.62, metal=0):
    rgb = [int(color[i:i+2], 16) / 255 for i in (0, 2, 4)]
    linear = tuple(v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb)
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*linear, 1)
    m.use_nodes = True
    node = m.node_tree.nodes.get('Principled BSDF')
    for key, value in [('Base Color', (*linear, 1)), ('Roughness', roughness), ('Metallic', metal)]:
        node.inputs[key].default_value = value
    return m


def mesh(name, verts, faces, mat):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    bm = bmesh.new()
    bm.from_mesh(data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(data)
    bm.free()
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    if mat:
        obj.data.materials.append(mat)
    return obj


def bevel(obj, width, segments=3):
    if width:
        mod = obj.modifiers.new('Rounded edges', 'BEVEL')
        mod.width = width
        mod.segments = segments
        mod.harden_normals = True
        normal = obj.modifiers.new('Face normals', 'WEIGHTED_NORMAL')
        normal.keep_sharp = True
    return obj


def outline(w, d, r):
    result = []
    for j, (x,y) in enumerate([(w/2-r,d/2-r),(-w/2+r,d/2-r),(-w/2+r,-d/2+r),(w/2-r,-d/2+r)]):
        for i in range(9):
            a = math.pi/2*(j+i/8)
            result.append((x+r*math.cos(a), y+r*math.sin(a)))
    return result


def solid(name, rings, mat):
    n = len(rings[0])
    faces = [tuple(reversed(range(n)))]
    for k in range(len(rings)-1):
        faces.extend((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n))
    faces.append(tuple(range((len(rings)-1)*n,len(rings)*n)))
    return mesh(name, sum(rings, []), faces, mat)


def slab(name, w, d, h, r, mat, pos=(0,0,0), edge=.45):
    points = outline(w,d,r)
    obj = solid(name, [[(x,y,z) for x,y in points] for z in (0,h)], mat)
    obj.location = pos
    return bevel(obj,edge)


def cylinder(name,r,h,mat,pos,r2=None,sides=32):
    bpy.ops.mesh.primitive_cone_add(vertices=sides, radius1=r,radius2=r if r2 is None else r2,depth=h, location=pos)
    obj=bpy.context.object
    obj.name=name
    if mat:
        obj.data.materials.append(mat)
    return obj


def cut(obj, tool):
    mod=obj.modifiers.new('Cutout','BOOLEAN')
    mod.operation='DIFFERENCE'
    mod.object=tool
    bpy.context.view_layer.objects.active=obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(tool,do_unlink=True)


def label(body, width, depth, mat, pos, angle=0):
    bpy.ops.object.text_add()
    obj=bpy.context.object
    obj.name=body
    obj.data.body=body
    obj.data.font=bpy.data.fonts.load('C:/Windows/Fonts/segoeuib.ttf',check_existing=True)
    obj.data.align_x='CENTER'
    obj.data.align_y='CENTER'
    obj.data.resolution_u=6
    obj.data.extrude=.03
    bpy.ops.object.convert(target='MESH')
    verts=[v.co for v in obj.data.vertices]
    center=(Vector([min(p[i] for p in verts) for i in range(3)])+Vector([max(p[i] for p in verts) for i in range(3)]))/2
    scale=width/obj.dimensions.x
    for p in verts:
        p.x=(p.x-center.x)*scale
        p.y=(p.y-center.y)*scale
        p.z=(p.z-center.z)*depth/.06+depth/2
    obj.location=pos
    obj.rotation_euler.x=angle
    obj.data.materials.append(mat)
    return obj


def setup_render(w,h):
    sc=bpy.context.scene
    sc.render.engine='BLENDER_WORKBENCH'
    sc.display.render_aa='8'
    sh=sc.display.shading
    sh.light='STUDIO'
    sh.studio_light='paint.sl'
    sh.color_type='MATERIAL'
    sh.show_shadows=True
    sh.show_cavity=True
    sh.cavity_type='WORLD'
    sh.cavity_ridge_factor=.65
    sh.cavity_valley_factor=1.05
    sc.display.matcap_ssao_distance=4
    sc.view_settings.view_transform='Standard'
    sc.render.film_transparent=True
    sc.render.resolution_percentage=100
    sc.render.resolution_x=w
    sc.render.resolution_y=h
    sc.render.image_settings.color_mode='RGBA'
    camera=bpy.data.cameras.new('Studio')
    camera.type='ORTHO'
    camera.clip_end=3000
    obj=bpy.data.objects.new('Studio',camera)
    sc.collection.objects.link(obj)
    sc.camera=obj
    return sc


def camera(sc,target,direction,span):
    obj=sc.camera
    obj.location=Vector(target)+Vector(direction).normalized()*600
    obj.rotation_euler=(-Vector(direction)).to_track_quat('-Z','Y').to_euler()
    obj.data.ortho_scale=span


def render(sc,path):
    sc.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
