"""Check the saved Crescent against the original glass mechanism and the live campus atlas."""

from __future__ import annotations

import json
import sys
from itertools import pairwise
from math import radians
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from craft import ATLAS
from south_prism_check import sweep
from south_assembly import LAND, MID, NORTH_RUN, SOUTH_RUN, TURN, X0
from south_bays import BASE_PIN, FLOOR, FRONT_PIN, LANDING
from south_check import HERE, STREET, STUDY, TOLERANCE, _folio, _Volume, _walk, _xyz

LOCATION = ATLAS["site"][1]
ORIGIN = LOCATION["origin"]
ZONE = STUDY / "Crescent"


def _read(name: str) -> None:
    bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / f"{name}.blend"), load_ui=False)
    assert bpy.context.scene.name == name
    assert not any(img.filepath for img in bpy.data.images if not img.packed_file)
    assert not bpy.data.libraries


def _prism() -> dict[str, tuple]:
    names = ["SpringCourt", "Skylight", "April", "SpringCycle", "Parterre-1", "Parterre1", "Rest-1", "Rest1"]
    names += [head + str(i) for head in ("Axis", "Pane", "Pad", "Vane") for i in range(4)]
    names += [f"Fall{i}" for i in range(24)]
    data = {}
    for key in names:
        obj = bpy.data.objects[key]
        parent = obj.parent.name if obj.parent else ""
        frame = tuple(np.asarray(obj.matrix_local).ravel())
        vertices = tuple(tuple(v.co) for v in obj.data.vertices) if obj.data else ()
        data[key] = parent, frame, vertices
    return data


def _coords(point: dict[str, float]) -> tuple[float, float]:
    return point["x"] - ORIGIN["x"], point["z"] - ORIGIN["z"]


def _routes(shapes: list[_Volume]) -> dict[str, float]:
    record = {}
    samples = 0
    crossing = [_coords(v) for v in ATLAS["road"][1]["points"]]
    # Start on the north pad. The lake bridge and water are separate assets.
    ring = [(2.6, 0), (2.6, -2.6), (0, -2.6), (-2.6, -2.6), (-2.6, 0), (-2.6, 2.6), (0, 2.6), (2.6, 2.6), (2.6, 0)]
    gate = [(X0, 3.813), (X0, 5.31), (X0, 6.633), (X0, 8.027), (X0, 9.163)]
    staircase = [
        (X0, 3.813),
        (X0, 5.31),
        (X0, SOUTH_RUN),
        (LAND, SOUTH_RUN),
        (TURN + 0.373, SOUTH_RUN),
        (TURN + 0.373, NORTH_RUN),
        (2.911, NORTH_RUN),
    ]
    for name, path, start, dest in (
        ("pads", ring, 0.34, 0.34),
        ("lake", crossing, 0.34, STREET),
        ("hall", gate, STREET, STREET),
        ("lookout", staircase, STREET, LANDING),
    ):
        y, n = _walk(path, shapes, feet=start)
        assert abs(y - dest) < TOLERANCE, (name, y, dest)
        samples += n
        record[name] = round(y, 4)
        y, n = _walk(path[::-1], shapes, feet=dest)
        assert abs(y - start) < TOLERANCE, (name, y, start)
        samples += n
    for offset in (-0.839, 0.839):
        for path in (gate, gate[::-1]):
            y, n = _walk([(x + offset, z) for x, z in path], shapes)
            assert abs(y - STREET) < TOLERANCE
            samples += n
    for offset in (-1.41, 1.41):
        track = [(x + offset, z) for x, z in crossing[2:4]]
        for idx, path in enumerate((track, track[::-1])):
            y, n = _walk(path, shapes)
            # At the east edge the first point lands on the lowest .137-high sheet of the prism.
            target = 0.137 if idx and offset > 0 else STREET
            assert abs(y - target) < TOLERANCE, (offset, idx, y, target)
            samples += n
    record["samples"] = samples
    return record


def _walkway(points: np.ndarray, road: dict) -> float:
    """Horizontal clearance from projected vertices to the outer edge of each road segment."""
    best = 1000.0
    for a, b in pairwise(road["points"]):
        x0, z0 = _coords(a)
        x1, z1 = _coords(b)
        if min(x0, x1) > 21 or max(x0, x1) < -21 or min(z0, z1) > 22 or max(z0, z1) < -15:
            continue
        dx, dz = x1 - x0, z1 - z0
        u, v = points[:, 0] - x0, points[:, 2] - z0
        t = np.clip((u * dx + v * dz) / (dx * dx + dz * dz), 0, 1)
        distance = np.min((u - t * dx) ** 2 + (v - t * dz) ** 2) ** 0.5
        best = min(best, float(distance) - road["width"] * 0.5)
    return round(best, 4)


def _roof(x: float, z: float, level: float) -> float:
    scene = bpy.context.scene
    graph = bpy.context.evaluated_depsgraph_get()
    found, hit, *_ = scene.ray_cast(graph, (x, z, level + 0.108), (0, 0, 1))
    return round(hit.z - level, 4) if found else 100.0


def _door(z: float) -> tuple[float, float]:
    bottom = FLOOR
    gap = 100
    height = 100
    scene = bpy.context.scene
    graph = bpy.context.evaluated_depsgraph_get()
    for d in np.linspace(-0.207, 0.653, 19):
        for x in (-1.049, 0, 1.049):
            height = min(height, _roof(X0 + x, z + d, bottom))
        for h in (0.181, 0.919, 1.017, 1.739, 2.303):
            width = 0
            for sign in (-1, 1):
                hit, pt, *_ = scene.ray_cast(graph, (X0, z + d, bottom + h), (sign, 0, 0))
                width += abs(pt.x - X0) if hit else 100
            gap = min(gap, width)
    return round(gap, 4), round(height, 4)


def _vertices() -> dict[str, np.ndarray]:
    output = {}
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH":
            continue
        assert obj.data.uv_layers.get("Grain") and obj.data.color_attributes.get("Pigment")
        pts = np.empty(len(obj.data.vertices) * 3, dtype=np.float32)
        obj.data.vertices.foreach_get("co", pts)
        output[obj.name] = pts.reshape(-1, 3)
    return output


def _pose(geometry: dict[str, np.ndarray], progress: float) -> np.ndarray:
    scene = bpy.context.scene
    scene.objects["AtriumFold"].rotation_euler.x = -radians(72 * progress)
    scene.objects["AtriumReturn"].rotation_euler.x = radians(72 * progress)
    bpy.context.view_layer.update()
    blocks = []
    for key, pts in geometry.items():
        mat = np.asarray(scene.objects[key].matrix_world)
        blocks.append((pts @ mat[:3, :3].T + mat[:3, 3])[:, (0, 2, 1)])
    return np.concatenate(blocks)


def _report() -> dict[str, object]:
    _read("Assembly")
    registered = _prism()
    _read("Crescent")
    # The registered Assembly is the pre-cut version of this mechanism.
    # Preserve its axes, undisturbed parts and local frames. Check the new
    # glass cuts, vent pivots, petal launch and lamp in motion below.
    current = _prism()
    unchanged = 0
    for key, (parent, frame, vertices) in registered.items():
        node, pose, points = current[key]
        assert node == parent, key
        if not key.startswith(("Vane", "Fall")) and key != "April":
            assert frame == pose, key
        if key.startswith(("Pane", "Vane")) or key in {"SpringCourt", "April"}:
            assert points, key
        elif key in {"SpringCycle", "Parterre1", "Parterre-1"}:
            # The cut-outs split faces at a fixed silhouette.
            for bound in (np.min, np.max):
                assert np.allclose(bound(vertices, axis=0), bound(points, axis=0), atol=1e-4), key
        else:
            assert vertices == points, key
        unchanged += registered[key] == current[key]
    samples = sweep()
    scene = bpy.context.scene
    for key, q in (("AtriumFold", BASE_PIN), ("AtriumReturn", FRONT_PIN)):
        assert (Vector(_xyz(scene.objects[key])) - q).length < TOLERANCE
    assert scene.objects["AtriumReturn"].parent == scene.objects["AtriumFold"]
    tip = scene.objects["Skylight"].matrix_world.translation
    errors = []
    for j in range(4):
        top = scene.objects[f"Pane{j}"].matrix_world @ Vector((0, 0, 3.16))
        errors.append(round((top - tip).length, 7))
    assert max(errors) < 0.0001
    shapes, meshes, corners, triangles = _folio("Crescent")
    paths = _routes(shapes)
    geometry = _vertices()
    vertices = _pose(geometry, 0)
    front = _door(5.31)
    rear = _door(7.977)
    print("Closed", front, rear, paths, flush=True)
    assert min(front[0], rear[0]) >= 2.12 and min(front[1], rear[1]) >= 2.351
    west = min(_roof(x, z, STREET) for x in (-6.51, -5.17, -3.761) for z in np.linspace(4.58, 7.18, 13))
    assert west > 7.4
    low = [round(float(u), 4) for u in vertices.min(axis=0)]
    high = [round(float(u), 4) for u in vertices.max(axis=0)]
    assert high[0] - low[0] <= 29.0
    bound = -1
    doors = 100
    steps = 100
    gap = 100
    channel = 100
    targets = json.loads((ZONE / "landmarks.json").read_text(encoding="utf8"))
    north = [r for r in (*ATLAS["road"], *ATLAS["side"]) if r.get("name") == targets["northRoad"]]
    assert north, "The north road is missing from the current atlas"
    for progress in np.linspace(0, 1, 33):
        vertices = _pose(geometry, float(progress))
        bound = max(bound, float(vertices[:, 2].max()))
        envelope = vertices[vertices[:, 2] > 6]
        for road in north:
            space = _walkway(envelope, road)
            gap = min(gap, space)
            allowance = (road.get("channel", road["width"]) - road["width"]) / 2
            channel = min(channel, space - allowance)
        for x in (X0 - 0.884, X0, X0 + 0.884):
            for z in np.arange(4.48, 7.97, 0.126):
                doors = min(doors, _roof(x, z, FLOOR))
        for z, sense in ((SOUTH_RUN, 1), (NORTH_RUN, -1)):
            for j in range(8):
                level = (FLOOR if sense == 1 else MID) + (j + 1) * (MID - FLOOR) / 8
                x = (LAND if sense == 1 else TURN) + sense * (j + 0.5) * (TURN - LAND) / 8
                steps = min(steps, _roof(x, z, level))
        steps = min(steps, _roof(2.911, NORTH_RUN, LANDING))
    lobby = min(_roof(x, z, FLOOR) for x in (X0 - 0.886, X0, X0 + 0.886) for z in np.linspace(5.31, 7.35, 15))
    print("Opened", bound, gap, channel, lobby, steps, doors, flush=True)
    assert doors >= 2.33 and steps >= 1.75 and lobby > 2.751 and min(channel, gap) > 1.3
    return {
        "source": "Crescent",
        "registeredPrismParts": len(registered),
        "unchangedPrismParts": unchanged,
        "prismSweep": samples,
        "tipErrors": errors,
        "triangles": triangles,
        "parts": len(scene.objects),
        "meshes": meshes,
        "corners": corners,
        "colliders": len(shapes),
        "walks": paths,
        "front": front,
        "rear": rear,
        "underpassHeight": west,
        "closedMin": low,
        "closedMax": high,
        "openMax": [round(float(u), 4) for u in vertices.max(axis=0)],
        "sweepMaxZ": round(bound, 4),
        "roadsGap": gap,
        "channelGap": round(channel, 4),
        "openLobby": lobby,
        "stepClearance": steps,
        "throughClearance": doors,
    }


def main() -> None:
    report = _report()
    print(json.dumps(report))
    ZONE.mkdir(exist_ok=True, parents=True)
    (ZONE / "inspection.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")


if __name__ == "__main__":
    main()
