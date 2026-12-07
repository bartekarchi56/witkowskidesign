# Character sheet for approval: front, side, three-quarter, face.
#   blender -b --factory-startup -P blender/sheet.py
import bpy, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inna import build_inna, setup_render
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'sheet'); os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
setup_render(sc, 540, 960)
w = bpy.data.worlds.new('w'); sc.world = w; w.color = (.93, .9, .86)
bpy.ops.mesh.primitive_plane_add(size=20); fl = bpy.context.object; m = bpy.data.materials.new('fl'); m.diffuse_color = (.93, .9, .86, 1); fl.data.materials.append(m)
P = build_inna()
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
def shot(name, loc, target, lens):
    cam.location = loc; cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
    sc.render.filepath = os.path.join(OUT, name + '.png'); bpy.ops.render.render(write_still=True)
shot('1-front', (0, -4.2, 1.0), (0, 0, .9), 50)
shot('2-side', (4.2, 0, 1.0), (0, 0, .9), 50)
shot('3-three-quarter', (-2.6, -3.2, 1.2), (0, 0, .95), 50)
shot('4-face', (.3, -1.25, 1.75), (0, 0, 1.68), 50)
