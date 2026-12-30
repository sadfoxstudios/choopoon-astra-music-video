"""Import a bundled skinned character, pose one arm and render a CPU still."""
from pathlib import Path
import math

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
output = root / "out" / "rig-smoke"
output.mkdir(parents=True, exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(root / "assets" / "rigs" / "female" / "Superhero_Female_FullBody.gltf"))
scene = bpy.context.scene
rigs = [obj for obj in scene.objects if obj.type == "ARMATURE"]
meshes = [obj for obj in scene.objects if obj.type == "MESH"]
assert len(rigs) == 1 and meshes, "Expected one skeleton and a visible character mesh"
rig = rigs[0]
assert any(mod.type == "ARMATURE" and mod.object == rig
           for mesh in meshes for mod in mesh.modifiers), "Mesh must bind to the skeleton"
arm = next((bone for bone in rig.pose.bones
            if "upperarm" in bone.name.lower().replace("_", "")
            and bone.name.lower().endswith((".l", "_l", "left"))), None)
assert arm is not None, f"Upper arm not found in {[bone.name for bone in rig.pose.bones]}"
arm.rotation_mode = "XYZ"
arm.keyframe_insert(data_path="rotation_euler", frame=1)
arm.rotation_euler.z = math.radians(22)
arm.keyframe_insert(data_path="rotation_euler", frame=18)
scene.frame_set(18)
corners = [mesh.matrix_world @ Vector(corner) for mesh in meshes for corner in mesh.bound_box]
lo = Vector(tuple(min(corner[i] for corner in corners) for i in range(3)))
hi = Vector(tuple(max(corner[i] for corner in corners) for i in range(3)))
center = (lo + hi) / 2
height = hi.z - lo.z
assert height > 0.05, "Character geometry has unexpected scale"

bpy.ops.object.camera_add(location=center + Vector((1.2, -3.2, 0.65)) * height)
scene.camera = bpy.context.object
scene.camera.rotation_euler = (center - scene.camera.location).to_track_quat("-Z", "Y").to_euler()
scene.camera.data.type = "ORTHO"
scene.camera.data.ortho_scale = height * 1.65

bpy.ops.object.light_add(type="AREA", location=center + Vector((1, -2, 2)) * height)
key = bpy.context.object
key.rotation_euler = (center - key.location).to_track_quat("-Z", "Y").to_euler()
key.data.energy = 500 * height ** 2
key.data.shape = "DISK"
key.data.size = height * 2
scene.world.color = (0.18, 0.18, 0.18)
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 8
scene.render.resolution_x = 480
scene.render.resolution_y = 360
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = "//posed-rig.png"
bpy.ops.wm.save_as_mainfile(filepath=str(output / "posed-rig.blend"))
bpy.ops.render.render(write_still=True)
assert (output / "posed-rig.png").stat().st_size > 1000, "Smoke render missing"
print(f"PASS: {len(rig.pose.bones)} pose bones, weighted mesh and CPU render")
