"""Read the editable Crescent and render the public approaches, returns and open hall."""

from __future__ import annotations

import sys
from math import radians
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from south_preview import HERE, STUDY, _daylight, _snap


def main() -> None:
    selected = sys.argv[sys.argv.index("--") + 1 :]
    folder = STUDY / "Crescent"
    folder.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / "Crescent.blend"), load_ui=False)
    scene = bpy.context.scene
    _daylight(scene)
    scene.cycles.samples = 6
    scene.render.resolution_x = 1100
    scene.render.resolution_y = 976
    closed = (
        ("Court", (2.013, -53.4, 15.683), (0, 3.265, 15.063), 49.822, True),
        ("Arc", (-23, -41, 39), (0, 3, 14.428), 42.829, False),
        ("North", (12, 47, 34), (0, 2, 14.579), 41.474, False),
        ("East", (35, -14, 27.79), (0, 2, 15.132), 44.514, False),
        ("West", (-41.441, -5.886, 35), (0.187, 1, 15.332), 45.736, False),
        ("Lantern", (-3.776, -9.141, 55.413), (0, 2, 28.791), 32.697, False),
        ("Crossing", (-3.125, -3.31, 2.433), (-4.878, 4.887, 1.79), 25.173, True),
        ("Bridge", (-5.207, 14.461, 4.19), (-5.107, 4.289, 5.716), 20.718, True),
        ("Door", (2.109, 1.658, 1.709), (1.089, 6.419, 1.923), 26, True),
        ("NorthExit", (0.71, 11.946, 1.673), (1.022, 6.052, 1.688), 25.811, True),
        ("Prism", (-3.56, -5.183, 2.657), (0, 0, 1.873), 25.114, True),
    )
    opened = (
        ("Open", (-9.785, -42.781, 28.679), (0, 4, 15.936), 45.37, False),
        ("Lobby", (0.735, 0.938, 4.191), (1.159, 6.387, 1.455), 20.292, True),
        ("Desk", (0.811, 5.339, 1.842), (-1.421, 6.592, 1.376), 28, True),
        ("Stairs", (2.199, 4.948, 2.378), (4.337, 6.367, 2.112), 15.471, True),
        ("Landing", (2.915, 6.718, 4.321), (0.251, 1.186, 1.882), 22.27, True),
    )
    if not set(selected).issubset({p[0] for p in (*closed, *opened)}):
        raise ValueError("Unknown Crescent camera")
    for group in (closed, opened):
        if group is opened:
            scene.objects["AtriumFold"].rotation_euler.x = -radians(72)
            scene.objects["AtriumReturn"].rotation_euler.x = radians(72)
        for name, eye, target, extent, perspective in group:
            if not selected or name in selected:
                _snap(scene, folder / f"{name}.jpg", eye, target, extent, perspective)


if __name__ == "__main__":
    main()
