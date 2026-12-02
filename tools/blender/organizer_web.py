"""Organizér Poskládej si svůj stůl pro web: kalíšek + stojánek na telefon + zásobník na bločky v jednom GLB.
Kalíšek a stojánek se berou z tiskového modelu (Plocha/3d tisk/stul-vste/podklady/postav_stul.py), zásobník na bločky
je stejný systém (hloubka 95 mm, rybina vpravo, drážka vlevo). 1 jednotka = 1 mm, v GLB převedeno na metry.
Spuštění: blender -b -P tools/blender/organizer_web.py
Výstup:   modely/organizer-stul.glb, modely/nahled-organizer-stul.png, img/raw/organizer-stul.png (průhledný náhled)"""
import bpy, bmesh, math, os, sys

K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ZDROJ = os.path.join(os.path.expanduser("~"), "OneDrive", "Plocha", "3d tisk", "stul-vste", "podklady")
sys.path.insert(0, ZDROJ)
kod = open(os.path.join(ZDROJ, "postav_stul.py"), encoding="utf-8").read()
kod = kod[:kod.rindex("main()")]
# lehčí síť kalíšku pro web (tiskový model má kroužek po 1 mm)
for a, b in (("N_ROH, kroky_rovne = 36, None", "N_ROH, kroky_rovne = 14, None"), ("(1, 0), 32)", "(1, 0), 10)"), ("(-1, 0), 32)", "(-1, 0), 10)"),
             ("for z in range(0, int(K_V) + 1)]", "for z in range(0, int(K_V) + 1, 2)]")):
    assert a in kod, a
    kod = kod.replace(a, b)
exec(compile(kod, "postav_stul.py", "exec"))

B_S, B_V = 120.0, 28.0     # zásobník na bločky: šířka a výška


def blocky():
    ob = hranol("Zasobnik na blocky", zaobleny_obdelnik(0, B_S, 0, HLOUBKA, 12, 4), "z", 0, B_V)
    # kapsa na bločky 76 × 76 mm (vůle 2 mm) a úzká přihrádka na záložky a sponky
    bool_op(ob, hranol("kapsa", zaobleny_obdelnik(8, 88, 8.5, 88.5, 3, 3, 4), "z", 4, B_V + 5), "DIFFERENCE")
    bool_op(ob, hranol("prihradka", zaobleny_obdelnik(92, 112, 8.5, 88.5, 3, 3, 4), "z", 4, B_V + 5), "DIFFERENCE")
    for i in range(7):
        c = kvadr("vlna", -1.5, 1.5, -0.6, 0.6, -40, 40)
        c.rotation_euler = (0, math.radians(38), 0); c.location = (24 + i * 12, 0, 12)
        bpy.context.view_layer.update()
        bool_op(ob, c, "DIFFERENCE")
    bool_op(ob, lista("l", B_S, +1), "UNION")
    bool_op(ob, drazka("d", 0, +1), "DIFFERENCE")
    return ob


def hladke(ob, uhel=32):
    """Hladké stínování s ostrými hranami nad daný úhel (menší soubor než ploché stínování)."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    for f in bm.faces: f.smooth = True
    for e in bm.edges:
        e.smooth = not (len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(uhel))
    bm.to_mesh(ob.data); bm.free()


def main_web():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    k, s, b = kalisek(), stojanek(), blocky()
    ok = kontrola(k) & kontrola(s) & kontrola(b)
    material(k, "Bezova", "#E6D9C0"); material(s, "Vinova", "#7A2333"); material(b, "Zelena", "#8FA688")
    k.name, s.name, b.name = "kalisek", "stojanek", "blocky"
    # složená poloha: kalíšek vlevo, stojánek uprostřed, bločky vpravo; střed sestavy v počátku
    k.location.x = -(K_S / 2) - MEZERA; b.location.x = S_S + MEZERA
    bpy.context.view_layer.update()
    for a, c in ((k, s), (s, b)):       # zkouška, že se díly ve složené poloze neprolínají
        kopie = a.copy(); kopie.data = a.data.copy(); sc.collection.objects.link(kopie)
        nastroj = c.copy(); nastroj.data = c.data.copy(); sc.collection.objects.link(nastroj)
        bpy.context.view_layer.update(); bool_op(kopie, nastroj, "INTERSECT")
        bm = bmesh.new(); bm.from_mesh(kopie.data); pr = abs(bm.calc_volume()) if len(bm.faces) else 0.0; bm.free()
        print(f"KONTROLA spoj {a.name}+{c.name}: průnik {pr:.3f} mm3"); bpy.data.objects.remove(kopie, do_unlink=True)
    stred_x = (-(K_S) - MEZERA + S_S + MEZERA + B_S) / 2
    for ob in (k, s, b):
        hladke(ob)
        ob.location.x -= stred_x; ob.location.y -= HLOUBKA / 2
        ob.data.transform(__import__("mathutils").Matrix.Scale(0.001, 4)); ob.location *= 0.001
        print(ob.name, "trojúhelníků", sum(len(p.vertices) - 2 for p in ob.data.polygons))
    bpy.context.view_layer.update()
    os.makedirs(os.path.join(K, "modely"), exist_ok=True)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.export_scene.gltf(filepath=os.path.join(K, "modely", "organizer-stul.glb"), export_format="GLB", use_selection=True,
                              export_apply=True, export_yup=True, export_normals=True, export_texcoords=False, export_materials="EXPORT")
    # náhled (obrázek produktu na průhledném pozadí)
    from mathutils import Vector
    cam = bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.lens = 70; cam.data.clip_start = .01; cam.data.clip_end = 10
    cam.location = (.16, -.62, .34); cam.rotation_euler = (Vector((0, 0, .03)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    try: sc.render.engine = "BLENDER_WORKBENCH"
    except TypeError as e: print(e)
    sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "OBJECT"
    sc.display.shading.show_cavity = True; sc.display.shading.show_shadows = False
    sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = 1400
    sc.view_settings.view_transform = "Standard"
    sc.render.filepath = os.path.join(K, "img", "raw", "organizer-stul.png"); bpy.ops.render.render(write_still=True)
    print("HOTOVO", "OK" if ok else "POZOR: síť není uzavřená")


main_web()
