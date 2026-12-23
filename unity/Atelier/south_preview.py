"""Render south school proof views without altering the Blender masters.

Run blender -b --factory-startup --python-exit-code 1 -P Atelier/south_preview.py -- ForeignLanguages
"""

from __future__ import annotations

import json
import sys
from math import radians
from pathlib import Path

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[2] / "Studies" / "South"
SITES = json.loads((HERE / "south_sites.json").read_text(encoding="utf8"))
P = tuple[float, float, float]


def _daylight(scene: bpy.types.Scene) -> None:
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 5
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 3
    scene.cycles.transparent_max_bounces = 5
    scene.render.resolution_x = 850
    scene.render.resolution_y = 850
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 94
    scene.view_settings.view_transform = "Standard"
    scene.world = bpy.data.worlds.new("PearlSky")
    scene.world.color = (0.605, 0.697, 0.773)
    bpy.ops.object.light_add(type="SUN", location=(-6, -7, 13))
    key = bpy.context.active_object
    key.data.energy = 2.39
    key.data.color = (1, 0.869, 0.741)
    key.data.angle = radians(8)
    key.rotation_euler = Vector((0.541, 0.61, -0.758)).to_track_quat("-Z", "Y").to_euler()
    bpy.ops.mesh.primitive_plane_add(size=150, location=(0, 0, -0.012))
    ground = bpy.data.materials.new("Sheet")
    ground.diffuse_color = (0.783, 0.723, 0.607, 1)
    bpy.context.active_object.data.materials.append(ground)
    bpy.ops.object.camera_add()
    scene.camera = bpy.context.active_object


def _snap(scene: bpy.types.Scene, path: Path, at: P, to: P, extent: float, perspective: bool = False) -> None:
    lens = scene.camera
    lens.location = Vector(at)
    lens.rotation_euler = (Vector(to) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    lens.data.type = "PERSP" if perspective else "ORTHO"
    if perspective:
        lens.data.lens = extent
    else:
        lens.data.ortho_scale = extent
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def _render(name: str, floors: int, angle: float) -> None:
    bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / f"{name}.blend"), load_ui=False)
    scene = bpy.context.scene
    folder = STUDY / name
    folder.mkdir(exist_ok=True, parents=True)
    _daylight(scene)
    height = floors * 1.25 + 0.495
    width = 18.16 if floors == 5 else 14.791
    _snap(scene, folder / "Street.jpg", (-12, -25, height + 12), (0, -0.07, height), width)
    _snap(scene, folder / "Court.jpg", (13, 19, height + 17), (0, 0, height), width)
    _snap(scene, folder / "Entrance.jpg", (1.583, -9.235, 2.011), (0, -2, 2.537), 25.8, True)
    hinge = scene.objects["Reveal"]
    # Swapping Y and Z between authoring spaces reverses the handedness of the hinge.
    hinge.rotation_euler.x = -radians(angle)
    if "UpperFold" in scene.objects:
        scene.objects["UpperFold"].rotation_euler.x = radians(angle)
    target = scene.objects["Exhibit"].matrix_world.translation
    sign = 1 if target.x > 0 else -1
    _snap(scene, folder / "Open.jpg", (-1, -13, 10.666), (0, -0.244, 1.461), 13.337)
    _snap(scene, folder / "Approach.jpg", (-0.47, -5.227, 3.583), (0.06 * sign, 0.18, 1.249), 22, True)
    _snap(
        scene,
        folder / "Mechanism.jpg",
        (target.x - sign * 0.944, target.y - 2.999, target.z + 0.469),
        tuple(target),
        42.3,
        True,
    )


def main() -> None:
    names = sys.argv[sys.argv.index("--") + 1 :]
    available = {site["id"] for site in SITES}
    if not set(names).issubset(available):
        raise ValueError("Preview needs a south school from south_sites.json")
    for site in SITES:
        if not names or site["id"] in names:
            _render(site["id"], site["floors"], site["angle"])


if __name__ == "__main__":
    main()
