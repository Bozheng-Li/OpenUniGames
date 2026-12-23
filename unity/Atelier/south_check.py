"""Check exported paper volumes, routes, art bounds and the hinged silhouettes.

Use blender -b --factory-startup --python-exit-code 1 -P Atelier/south_check.py -- ForeignLanguages
"""

from __future__ import annotations

import gzip
import itertools
import json
import sys
from dataclasses import dataclass
from math import ceil, cos, hypot, radians, sin
from pathlib import Path
from struct import unpack
from typing import BinaryIO

import bpy
import numpy as np
from mathutils import Vector

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[2] / "Studies" / "South"
SITES = json.loads((HERE / "south_sites.json").read_text(encoding="utf8"))
SCALE = json.loads((HERE.parent / "Assets" / "Resources" / "Measurements.json").read_text(encoding="utf8"))
ROLES = {"Deck", "Ramp", "Threshold", "Wall", "Trunk", "Table", "Pavilion", "Rail", "Bench", "Seat", "Planter"}
SURFACES = {"Deck", "Ramp", "Threshold"}
WALK_STEP = 0.266
RADIUS = 0.211
STREET = 0.029
TOLERANCE = 0.0002
Point = tuple[float, float]
P = tuple[float, float, float]


def _string(handle: BinaryIO) -> str:
    (size,) = unpack("<I", handle.read(4))
    return handle.read(size).decode("utf8")


@dataclass(frozen=True, slots=True, kw_only=True)
class _Volume:
    name: str
    role: str
    center: P
    yaw: float
    width: float
    height: float
    depth: float
    rise: float

    def at(self, x: float, z: float, radius: float) -> float | None:
        dx, dz = x - self.center[0], z - self.center[2]
        a = abs(dx * cos(self.yaw) - dz * sin(self.yaw)) - self.width / 2
        t = dx * sin(self.yaw) + dz * cos(self.yaw)
        b = abs(t) - self.depth / 2
        if max(a, 0) ** 2 + max(b, 0) ** 2 > radius * radius:
            return None
        if self.role == "Ramp":
            return self.center[1] + max(0, min(1, t / self.depth + 0.5)) * self.rise
        return self.center[1] + self.height


def _folio(name: str) -> tuple[list[_Volume], int, int, int]:
    colliders = []
    tris, vertices, meshes = 0, 0, 0
    with gzip.open(HERE / "Exports" / f"{name}.folio", "rb") as f:
        assert f.read(8) == b"FOLIO04\n"
        (count,) = unpack("<I", f.read(4))
        assert count == len(bpy.context.scene.objects)
        for i in range(count):
            key = _string(f)
            parent, *matrix = unpack("<i10f", f.read(44))
            assert parent < i and min(matrix[-3:]) > 0
            role = _string(f)
            w, h, d, rise = unpack("<4f", f.read(16))
            if role:
                assert role in ROLES and parent == -1 and min(w, h, d) > 0, (key, parent, role)
                a, b, c, e = matrix[3:7]
                assert abs(a) < TOLERANCE and abs(c) < TOLERANCE
                angle = float(2 * np.arctan2(b, e))
                colliders.append(
                    _Volume(
                        name=key, role=role, center=tuple(matrix[:3]), yaw=angle, width=w, height=h, depth=d, rise=rise
                    )
                )
            (shared,) = unpack("<i", f.read(4))
            if shared != i:
                assert shared < i
                continue
            meshes += 1
            points, slots = unpack("<II", f.read(8))
            data = np.frombuffer(f.read(points * 36), dtype=np.float32).reshape(points, 9)
            assert np.isfinite(data[:, :8]).all()
            assert np.min(np.linalg.norm(data[:, 3:6], axis=1)) > 0.9, f"Normals: {name} {key}"
            assert np.ptp(data[:, 6:8], axis=0).max() > 0.001
            vertices += points
            for _ in range(slots):
                stock = _string(f)
                (size,) = unpack("<I", f.read(4))
                assert stock and size > 0 and size % 3 == 0
                order = np.frombuffer(f.read(size * 4), dtype=np.uint32)
                assert order.max() < points
                tris += size // 3
        assert not f.read(1)
    return colliders, meshes, vertices, tris


def _step(x: float, z: float, feet: float, blocks: list[_Volume]) -> float:
    level = STREET
    ramp = False
    for shape in blocks:
        if shape.role not in SURFACES:
            continue
        h = shape.at(x, z, 0.016)
        if h is None:
            continue
        if h > feet + WALK_STEP:
            assert h >= feet + 1.375, ("high sill", shape.name, x, z, feet, h)
            continue
        ramp |= shape.role == "Ramp"
        level = max(h, level)
    for shape in blocks:
        if shape.role in SURFACES or (ramp and shape.role == "Pavilion"):
            continue
        top = shape.at(x, z, RADIUS)
        if top is None:
            continue
        assert level >= top - 0.047 or level + SCALE["avatar"] - 0.082 <= shape.center[1] + 0.045, (
            "blocked",
            shape.name,
            x,
            z,
            level,
            top,
        )
    assert abs(level - feet) <= WALK_STEP, ("drop", x, z, feet, level)
    return level


def _walk(path: list[Point], blocks: list[_Volume], feet: float = STREET) -> tuple[float, int]:
    count = 0
    for a, b in itertools.pairwise(path):
        v, w = Vector(a), Vector(b)
        n = max(1, ceil((w - v).length / 0.045))
        for j in range(n + 1):
            x, z = v.lerp(w, j / n)
            feet = _step(x, z, feet, blocks)
            count += 1
    return feet, count


def _xyz(node: bpy.types.Object) -> P:
    x, z, y = node.matrix_world.translation
    return x, y, z


def _trails(blocks: list[_Volume], approach: P, inside: P, door: P) -> int:
    count = 0
    for x in (-0.753, 0, 0.753):
        path = [(x, approach[2]), (x, door[2]), (x, inside[2]), (x, 3.582)]
        for route in (path, path[::-1]):
            y, n = _walk(route, blocks)
            assert abs(y - STREET) < TOLERANCE
            count += n
    x, level, z = _xyz(bpy.data.objects["Lookout"])
    inner = x - 1.49 if x > 0 else x + 1.49
    flight = [(0, approach[2]), (0, z), (inner, z), (inner, -z), (x, -z), (x, z)]
    y, n = _walk(flight, blocks)
    assert abs(y - level) < TOLERANCE, ("wrong landing", y, level)
    count += n
    y, n = _walk(flight[::-1], blocks, feet=y)
    assert abs(y - STREET) < TOLERANCE
    count += n
    spot = _xyz(bpy.data.objects["Spot"])
    path = [(0, approach[2]), (door[0], door[2]), (inside[0], inside[2]), (0, spot[2]), (spot[0], spot[2])]
    y, n = _walk(path, blocks)
    assert abs(y - spot[1]) < TOLERANCE
    count += n
    y, n = _walk(path[::-1], blocks, feet=y)
    assert abs(y - STREET) < TOLERANCE
    if "WestDoor" in bpy.data.objects:
        x, rise, z = _xyz(bpy.data.objects["WestDoor"])
        west = [(x - 1.418, z), (x, z), (0, z)]
        y, m = _walk(west, blocks)
        assert abs(y - rise) < TOLERANCE
        count += m
        y, m = _walk(west[::-1], blocks, feet=y)
        assert abs(y - STREET) < TOLERANCE
        count += m
    return count + n


def _clearance(door: P) -> tuple[float, float]:
    scene = bpy.context.scene
    graph = bpy.context.evaluated_depsgraph_get()
    floor = door[1]
    top = 100.0
    width = 100.0
    for side in (-1, 1):
        for station in (*np.linspace(-0.21, 0.541, 9), 0.487):
            z = (door[2] + station) * side
            for x in (-1.051, 0, 1.051):
                hit, point, *_ = scene.ray_cast(graph, (x, z, floor + 0.1), (0, 0, 1))
                if hit:
                    top = min(top, point.z - floor)
            for height in (0.241, 0.851, 1.062, 1.491, 2.214):
                bound = 0.0
                for u in (-1, 1):
                    hit, point, *_ = scene.ray_cast(graph, (0, z, floor + height), (u, 0, 0))
                    bound += abs(point.x) if hit else 30
                width = min(bound, width)
    assert top >= SCALE["door"] - 0.008 and width >= SCALE["doorWidth"] - 0.006, (top, width)
    return round(top, 3), round(width, 3)


def _bounds() -> tuple[list[float], list[float]]:
    limits = []
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH" or obj.name in ("SouthSteps", "PaperMarquee") or obj.name.startswith("CampusCycle"):
            continue
        assert obj.data.uv_layers.get("Grain") and obj.data.color_attributes.get("Pigment")
        raw = np.empty(len(obj.data.vertices) * 3, dtype=np.float32)
        obj.data.vertices.foreach_get("co", raw)
        mat = np.array(obj.matrix_world)
        limits.append((raw.reshape(-1, 3) @ mat[:3, :3].T + mat[:3, 3])[:, (0, 2, 1)])
    xyz = np.concatenate(limits)
    return [round(float(v), 4) for v in xyz.min(axis=0)], [round(float(v), 4) for v in xyz.max(axis=0)]


def _sightline(eye: P, target: P) -> tuple[str, float]:
    """Return the first object between an eye and a target, and the distance left behind it."""
    scene = bpy.context.scene
    graph = bpy.context.evaluated_depsgraph_get()
    start = Vector((eye[0], eye[2], eye[1]))
    tip = Vector((target[0], target[2], target[1]))
    d = tip - start
    hit, point, _, _, obj, _ = scene.ray_cast(graph, start, d.normalized(), distance=d.length)
    return (obj.name, (tip - point).length) if hit else ("", 0)


def _inspect(name: str, approach: P, door: P, visit: P, sign: P, angle: int) -> dict[str, object]:
    bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / f"{name}.blend"), load_ui=False)
    scene = bpy.context.scene
    assert scene.name == name
    assert not any(img.filepath for img in bpy.data.images if not img.packed_file)
    assert not bpy.data.libraries
    assert scene.objects["Sign"].parent == scene.objects["Reveal"]
    for key, q in (("Sign", sign), ("Entrance", door)):
        assert (Vector(_xyz(scene.objects[key])) - Vector(q)).length < 0.001
    blocks, meshes, corners, tris = _folio(name)
    n = _trails(blocks, approach, visit, door)
    height, width = _clearance(door)
    low, high = _bounds()
    hinge = scene.objects["Reveal"]
    symbol = scene.objects["Exhibit"]
    pin = _xyz(symbol)
    board = scene.objects["Sign"]
    spot = _xyz(scene.objects["Spot"])
    reach = hypot(spot[0] - pin[0], spot[2] - pin[2])
    assert reach < 1.89
    points = ("Spot", "Lookout", "Entrance", "Exit", "WestDoor", "Reveal", "UpperFold", "Sign", "VerticalSign")
    anchors = {key: [round(v, 4) for v in _xyz(scene.objects[key])] for key in points if key in scene.objects}
    for altitude in (1.463, 3.61):
        for x in np.linspace(-1.29, 1.29, 11):
            for y in (-0.105, 0.105):
                hit, gap = _sightline((0, altitude, approach[2]), (x, sign[1] + y, sign[2]))
                assert gap < 0.006, ("occluded marquee", name, hit, x, y, gap)
    radius = (Vector(_xyz(hinge)) - Vector(_xyz(board))).length
    farthest = 0.0
    for t in range(17):
        hinge.rotation_euler.x = -radians(angle * t / 16)
        if "UpperFold" in scene.objects:
            secondary = scene.objects["UpperFold"]
            assert secondary.parent == hinge
            secondary.rotation_euler.x = radians(angle * t / 16)
        symbol.rotation_euler.y = radians(360 * t / 16)
        bpy.context.view_layer.update()
        assert (Vector(pin) - Vector(_xyz(symbol))).length <= TOLERANCE
        length = (Vector(_xyz(hinge)) - Vector(_xyz(board))).length
        assert abs(length - radius) < TOLERANCE
        assert abs(hinge.scale.x - 1) < TOLERANCE
        farthest = max(farthest, _bounds()[1][2])
    assert farthest < 9.2, ("rear overhang", name, farthest)
    lifted = _bounds()[1]
    for eye in (
        (spot[0], spot[1] + 1.374, spot[2]),
        (0, door[1] + 1.374, door[2]),
        (visit[0], visit[1] + 1.374, visit[2]),
    ):
        hit, gap = _sightline(eye, pin)
        assert hit == "Exhibit" or gap < 0.16, ("occluded mechanism", name, eye, hit, gap)
    return {
        "id": name,
        "parts": len(scene.objects),
        "meshes": meshes,
        "corners": corners,
        "triangles": tris,
        "volumes": len(blocks),
        "samples": n,
        "clearHeight": height,
        "clearWidth": width,
        "min": low,
        "max": high,
        "openMax": lifted,
        "sweepMaxZ": farthest,
        "mechanism": [round(f, 4) for f in pin],
        "reach": round(reach, 4),
        "anchors": anchors,
    }


def main() -> None:
    selection = sys.argv[sys.argv.index("--") + 1 :]
    if not set(selection).issubset({row["id"] for row in SITES}):
        raise ValueError("Unknown school")
    output = []
    for row in SITES:
        if selection and row["id"] not in selection:
            continue
        record = _inspect(row["id"], row["approach"], row["door"], row["visit"], row["sign"], row["angle"])
        for axis, size in ((0, "width"), (2, "depth")):
            extent = 2 * max(abs(record["min"][axis]), abs(record["max"][axis]))
            assert extent <= row[size] <= extent + 0.011, (row["id"], extent, row[size])
        print(json.dumps(record), flush=True)
        output.append(record)
    if not selection:
        STUDY.mkdir(exist_ok=True, parents=True)
        (STUDY / "inspection.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf8")


if __name__ == "__main__":
    main()
