"""Render paired botanical samples from the saved meshes without modifying Saplings."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from south_preview import HERE, STUDY, _daylight, _snap

FOLDER = STUDY / "Saplings"


def _show(scene: bpy.types.Scene, names: tuple[str, ...]) -> None:
    for item in scene.collection.children["Cut paper"].objects:
        item.hide_render = item.name not in names


def _pair(scene: bpy.types.Scene, row: dict[str, object]) -> None:
    item = scene.objects[row["id"]]
    distant = scene.objects[row["far"]]
    y = row["height"] * 0.486
    base = (row["max"][0] + row["min"][0]) * 0.5
    span = max(row["width"] * 2.322, row["height"] * 2.188)
    _show(scene, (item.name, distant.name))
    item.location = (-span * 0.248 - base, 0, 0)
    distant.location = (span * 0.248 - base, 0, 0)
    _snap(scene, FOLDER / f"{item.name}.jpg", (0, -13.1, 4.098 + y), (0, 0, y), span)


def _overview(scene: bpy.types.Scene, rows: list[dict[str, object]]) -> None:
    scene.render.resolution_x = 1710
    scene.render.resolution_y = 975
    scene.cycles.samples = 8
    _show(scene, tuple(r["id"] for r in rows))
    spots = [
        (-9.6, 4.61),
        (5.74, 4.13),
        (-0.66, 6.45),
        (-5.99, 7.68),
        (9.81, 8.779),
        (8.001, -2.05),
        (-6.397, -2.58),
        (2.794, -2.119),
        (-2.217, -0.96),
        (0.477, -3.332),
        (-1.117, -3.041),
    ]
    for row, (x, z) in zip(rows, spots, strict=True):
        scene.objects[row["id"]].location = (x, z, 0)
    for i in (1, 2, 3, 4):
        for name, x, z, dx, angle in (("Hedge", -1.115, -3.071, -1.355, 0), ("Azalea", 0.538, -3.319, 1.114, 0.817)):
            copy = scene.objects[name].copy()
            scene.collection.objects.link(copy)
            copy.location = (x + dx * i, z - 0.184 * i + 0.071 * i * i, 0)
            copy.rotation_euler.z = angle * i
    _snap(scene, FOLDER / "Arboretum.jpg", (3.41, -25.911, 10.247), (0, 1.34, 2.854), 32.3, True)
    _snap(scene, FOLDER / "Street.jpg", (-0.159, -7.337, 1.637), (-0.381, 1.11, 3.361), 24.6, True)


def main() -> None:
    selected = sys.argv[sys.argv.index("--") + 1 :]
    rows = json.loads((FOLDER / "pack.json").read_text(encoding="utf8"))
    known = {r["id"] for r in rows}
    if not set(selected).issubset(known | {"Arboretum"}):
        raise ValueError("Unknown tree")
    bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / "Saplings.blend"), load_ui=False)
    scene = bpy.context.scene
    _daylight(scene)
    scene.cycles.samples = 6
    scene.render.resolution_x = 1352
    scene.render.resolution_y = 683
    for row in rows:
        if not selected or row["id"] in selected:
            _pair(scene, row)
    if not selected or "Arboretum" in selected:
        _overview(scene, rows)


if __name__ == "__main__":
    main()
