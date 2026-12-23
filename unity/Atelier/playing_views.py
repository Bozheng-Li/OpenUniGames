"""Read-only scale proofs in the private study, after saving all six masters."""

import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from playing_stock import HERE, STUDY
from south_preview import _daylight, _snap

VIEWS = {
    "FirstPitch": ((8, -19, 22), (0.0, 0.0, 0.71), 26.7, (-1.49, -11.43, 2.01), (-3.84, -2.93, 1.04)),
    "SkyTennis": ((12, -7, 10), (0, 0, 0.93), 16.7, (1.243, -9.97, 2.13), (0, -3.48, 1.491)),
    "SkateCourt": ((-10, 6, 13), (0, 0, 0.47), 14.8, (-0.68, -8.11, 1.87), (0.184, -2.611, 0.371)),
    "GateFour": ((5, -11, 5), (0, 0, 1.61), 9.74, (-2.444, -8.2, 1.71), (0, 0, 1.83)),
    "GarageOne": ((-8, -9, 6), (0, 0, 1.39), 8.63, (0.53, -6.27, 1.684), (0, -0.261, 1.387)),
    "ExerciseRow": ((-6, -11, 6), (0, 0, 1), 10.0, (3.85, -5.981, 1.771), (0.677, 0.56, 0.938)),
}


def main() -> None:
    for key in sys.argv[sys.argv.index("--") + 1 :] or VIEWS:
        bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / f"{key}.blend"), load_ui=False)
        scene = bpy.context.scene
        _daylight(scene)
        scene.cycles.samples = 5
        scene.cycles.max_bounces = 2
        scene.render.resolution_x = 1060
        scene.render.resolution_y = 751
        pos, aim, width, entry, look = VIEWS[key]
        _snap(scene, STUDY / f"{key}.jpg", pos, aim, width)
        _snap(scene, STUDY / f"{key}Walk.jpg", entry, look, 26, True)


if __name__ == "__main__":
    main()
