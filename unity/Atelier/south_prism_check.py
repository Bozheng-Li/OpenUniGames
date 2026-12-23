"""Sweep the saved glass faces, shutters and blossom without editing the master.

Run with Blender's bundled Python. The sampling mirrors Campus.UpdateSkylight
in Frontispiece.cs. The other end of each hinge and its neighbours stay present.
"""
from __future__ import annotations

from itertools import combinations
from math import asin, cos, degrees, pi, radians, sin, sqrt
from pathlib import Path

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

PEAK = degrees(asin(1.55 / 3.16))
PANES = tuple(f"Pane{i}" for i in range(4))
VENTS = tuple(f"Vane{i}" for i in range(4))
FIXED = ("SpringCourt", "Skylight", "VentSeats")


def _turn(axis: str, angle: float) -> Matrix:
    # The press exchanges Y and Z, which also reverses handedness.
    return Matrix.Rotation(-radians(angle), 4, axis)


def _smooth(x: float) -> float:
    u = min(1., max(0., x))
    return u * u * (3 - 2 * u)


def _surface(name: str, rotation: Matrix | None = None, at=None) -> BVHTree:
    obj = bpy.data.objects[name]
    frame = obj.matrix_world
    if rotation is not None:
        local = Matrix.Translation(obj.location if at is None else at) @ rotation
        frame = obj.parent.matrix_world @ local
    return BVHTree.FromPolygons([frame @ v.co for v in obj.data.vertices],
                                [p.vertices[:] for p in obj.data.polygons])


def _clear(name: str, surface: BVHTree, neighbours: dict[str, BVHTree], sample) -> None:
    for key, other in neighbours.items():
        pairs = surface.overlap(other)
        if pairs:
            raise ValueError(f"{name} touches {key} at {sample}, polygons {pairs[0]}")


def _open(assembly: dict[str, BVHTree], fraction: float) -> None:
    for i, key in enumerate(VENTS):
        angle = 27 - 99 * _smooth((fraction - i * .08) / .689)
        surface = _surface(key, _turn("X", angle))
        _clear(key, surface, assembly, fraction)
        assembly[key] = surface


def _flower(fraction: float, seconds: float) -> BVHTree:
    size = .111 + .889 * _smooth((fraction - .36) / .64)
    pose = _turn("Z", seconds * 24) @ Matrix.Diagonal((size, size, size, 1))
    return _surface("April", pose, (0, 0, .179 + .187 * size))


def _petal(i: int, seconds: float) -> tuple[Matrix, Vector]:
    u = (seconds * (.278 + .039 * cos(i)) + i * .481) % 1
    a = i * 2.398 + u * 3.37
    r = .588 + sqrt(u) * (2.391 + .827 * sin(3 * i))
    at = Vector((r * cos(a), r * sin(a), .884 + .889 * sin(pi * u) - 3.132 * u))
    pose = _turn("Z", i * 37 + seconds * 46) @ _turn("X", u * 452) @ _turn("Y", u * 172 + i * 71)
    return pose, at


def sweep() -> dict[str, int]:
    items = bpy.data.objects
    assert items["VentSeats"].parent == items["Skylight"]
    assert items["April"].parent == items["Skylight"]
    assert abs(items["April"].location.z - .366) < 1e-5
    stem = min(v.co.z for v in items["April"].data.vertices)
    assert 0 < stem + .187 < .0005
    for i, vent in enumerate(VENTS):
        obj = items[vent]
        assert obj.parent == items[f"Axis{i}"]
        top = items["Skylight"].location.z
        assert (obj.location - Vector((0, -.233, top - .34 + .10))).length < 1e-5
    for i in range(24):
        obj = items[f"Fall{i}"]
        pose, pos = _petal(i, 0)
        assert (obj.location - pos).length < 1e-4
        assert abs(obj.rotation_euler.to_quaternion().dot(pose.to_quaternion())) > .9999

    fixed = {k: _surface(k) for k in FIXED}
    for a, b in combinations(FIXED, 2):
        _clear(a, fixed[a], {b: fixed[b]}, "support")
    # The reader moves one pane at a time. Neighbouring panes may already be
    # latched or standing at rest. The two over-travel marks rebound outwards.
    paused = {k: {k + suffix: _surface(k, _turn("X", angle))
                  for suffix, angle in ((" closed", PEAK), (" upright", PEAK - 34.8))}
              for k in PANES}
    for key in PANES:
        targets = fixed.copy()
        for neighbour in PANES:
            if neighbour != key:
                targets.update(paused[neighbour])
        for j in range(241):
            angle = PEAK - 34.8 * j / 240
            _clear(key, _surface(key, _turn("X", angle)), targets, angle)

    closed = {**fixed, **{k: _surface(k) for k in PANES}}
    for j in range(361):
        fraction = j / 360
        parts = closed.copy()
        _open(parts, fraction)
        for spin in range(13):
            seconds = fraction / .81 + 15 * spin / 13
            _clear("April", _flower(fraction, seconds), parts, (j, spin))
    # Free fall with the reader outside the updraft.
    for j in range(1701):
        seconds = 16 * j / 1700
        fraction = min(1, seconds * .81)
        parts = closed.copy()
        _open(parts, fraction)
        parts["April"] = _flower(fraction, seconds)
        for i in range(24):
            key = f"Fall{i}"
            _clear(key, _surface(key, *_petal(i, seconds)), parts, seconds)
    return {"panePoses": 241 * 4, "openingPoses": 361, "flowerPoses": 361 * 13,
            "petalPoses": 1701 * 24}


if __name__ == "__main__":
    model = Path(__file__).resolve().parent / "Models" / "Crescent.blend"
    bpy.ops.wm.open_mainfile(filepath=str(model), load_ui=False)
    print("PRISM", sweep())
