"""Render an assembly proof, both isolated cuts and a rear view from the saved StreetKit."""

from __future__ import annotations

import json
import sys
from math import cos, radians, sin
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from south_preview import HERE, _daylight, _snap
from south_street_stock import STUDY


def _at(scene: bpy.types.Scene, row: dict, pos: tuple[float, float], yaw: float, t: float = 0) -> None:
    obj = scene.objects[row["id"]]
    obj.hide_render = False
    obj.location = (*pos, 0)
    obj.rotation_euler.z = -radians(yaw)
    if "animation" in row:
        mark = row["animation"]
        page = scene.objects[mark["node"]]
        page.hide_render = False
        page.parent = obj
        x, y, z = mark["pivot"]
        page.location = (x, z, y)
        page.rotation_euler.x = -radians(t * mark["angle"])


def _show(scene: bpy.types.Scene) -> None:
    for obj in scene.collection.children["Cut paper"].objects:
        obj.hide_render = True


def _pair(scene: bpy.types.Scene, row: dict) -> None:
    _show(scene)
    scene.render.resolution_x = 1408
    scene.render.resolution_y = 684
    scene.cycles.samples = 6
    key = row["id"]
    tilt = 28.0
    elevation = 39 if row["height"] < 0.9 else 14
    center = row["height"] * 0.482
    depth = row["depth"]
    width = row["width"]
    radians_yaw = radians(tilt)
    breadth = width * cos(radians_yaw) + depth * sin(radians_yaw)
    pitch = radians(elevation)
    height = row["height"] * cos(pitch) + (width * sin(radians_yaw) + depth * cos(radians_yaw)) * sin(pitch)
    span = 2.243 * max(breadth, height)
    _at(scene, row, (-0.244 * span, 0), tilt, 0.813)
    far = scene.objects[row["far"]]
    far.hide_render = False
    far.location = (0.244 * span, 0, 0)
    far.rotation_euler.z = -radians_yaw
    _snap(scene, STUDY / f"{key}.jpg", (0, -12 * cos(pitch), center + 12 * sin(pitch)), (0, 0, center), span)
    _show(scene)
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 861
    scene.cycles.samples = 8
    _at(scene, row, (0, 0), 0, 0.825)
    zoom = 1.123 * max(breadth, height * 1.393)
    lens = Vector((sin(radians_yaw) * cos(pitch), -cos(radians_yaw) * cos(pitch), sin(pitch))) * 12
    target = Vector((0, 0, center))
    if key == "CycleShelter":
        lens.x = -lens.x
    _snap(scene, STUDY / f"{key}Detail.jpg", lens + target, target, zoom)
    _snap(scene, STUDY / f"{key}Back.jpg", (-lens.x, -lens.y, center + lens.z * 1.21), target, zoom * 1.045)


def _street(scene: bpy.types.Scene, rows: list[dict]) -> None:
    _show(scene)
    scene.render.resolution_x = 1728
    scene.render.resolution_y = 948
    scene.cycles.samples = 10
    positions = [
        ((-4.11, 2.839), -21),
        ((3.062, -2.383), 21),
        ((0.219, 1.795), -8),
        ((4.511, 2.691), 25),
        ((-3.318, -2.176), -29),
        ((-0.534, -1.516), -14),
        ((0.63, -2.913), -8),
    ]
    for row, (loc, yaw) in zip(rows, positions, strict=True):
        _at(scene, row, loc, yaw, 0.87)
    _snap(scene, STUDY / "Walk.jpg", (-0.611, -19.737, 13.109), (-0.309, 0.197, 1.252), 49.1, True)
    _snap(scene, STUDY / "UnderTheCanopy.jpg", (-1.497, -3.909, 1.543), (-0.126, 1.254, 1.353), 27.2, True)


def main() -> None:
    rows = json.loads((STUDY / "pack.json").read_text(encoding="utf8"))
    selected = sys.argv[sys.argv.index("--") + 1 :]
    if not set(selected).issubset({row["id"] for row in rows} | {"Walk"}):
        raise ValueError("Unknown street miniature")
    bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / "StreetKit.blend"), load_ui=False)
    scene = bpy.context.scene
    _daylight(scene)
    for row in rows:
        if not selected or row["id"] in selected:
            _pair(scene, row)
    if not selected or "Walk" in selected:
        _street(scene, rows)


if __name__ == "__main__":
    main()
