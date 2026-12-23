"""Contact and motion checks for the seven single-mesh street props."""

from __future__ import annotations

from math import cos, radians, sin

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from craft import ZERO, Part
from south_check import RADIUS, ROLES, SCALE, TOLERANCE, _Volume
from south_cycles import RIDES, _frame
from south_street import _hull


def _local_blocks(row: dict) -> list[_Volume]:
    blocks = []
    for i, (data, role) in enumerate(zip(row["blocks"], row["kinds"], strict=True)):
        x, y, z, w, h, d, yaw = data
        assert role in ROLES and min(w, h, d) > 0
        blocks.append(
            _Volume(
                name=f"{role}_{i}", role=role, center=(x, y, z), yaw=radians(yaw), width=w, height=h, depth=d, rise=0
            )
        )
    return blocks


def _within(polygon: list[tuple[float, float]], points: np.ndarray) -> None:
    for i, (x, z) in enumerate(polygon):
        u, v = polygon[i - 1]
        cross = (points[:, 1] - v) * (x - u) - (points[:, 0] - u) * (z - v)
        assert cross.min() > -TOLERANCE, (i, cross.min())


def _sit(row: dict) -> dict:
    blocks = _local_blocks(row)
    limits = []
    approaches = 0
    for seat, approach in zip(row["seats"], row["approaches"], strict=True):
        x, y, z, yaw = seat
        assert abs(y - SCALE["chair"]) < TOLERANCE
        assert any(b.role == "Seat" and b.at(x, z, 0) == y for b in blocks)
        # Both meshes must put real wood under the local sit marker.
        for key in (row["id"], row["far"]):
            obj = bpy.context.scene.objects[key]
            hit, loc, _, _ = obj.ray_cast(Vector((x, z, y + 0.087)), Vector((0, 0, -1)), distance=0.121)
            assert hit and abs(loc.z - y) < TOLERANCE, (key, seat, hit, loc)
        direction = radians(yaw)
        for b in blocks:
            clearance = b.at(x, z, RADIUS)
            assert clearance is None or clearance <= y + 0.001, (seat, b.name)
            if b.role == "Bench":
                dx = x - b.center[0]
                dz = z - b.center[2]
                gap = np.hypot(max(0, abs(dx) - b.width * 0.5), max(0, abs(dz) - b.depth * 0.5))
                if dx * sin(direction) + dz * cos(direction) < 0:
                    limits.append(gap - RADIUS)
        for distance in np.linspace(0.02, 0.216, 11):
            px = x - sin(direction) * distance
            pz = z - cos(direction) * distance
            assert all((b.at(px, pz, 0.086) or 0) <= y + 0.001 for b in blocks)
        start = np.array(approach)
        assert approach[1] == 0 and all(b.at(approach[0], approach[2], RADIUS) is None for b in blocks)
        stopped = False
        for k in np.linspace(0, 1, 39):
            u, _, v = start * (1 - k) + np.array(seat[:3]) * k
            contacts = [b for b in blocks if b.at(u, v, RADIUS) is not None]
            assert all(b.role == "Seat" for b in contacts)
            if contacts:
                stopped = True
            else:
                assert not stopped
                approaches += 1
        assert stopped
    metrics = {"seats": len(row["seats"]), "walkSamples": approaches}
    if limits:
        metrics["minBackGapAfterRadius"] = round(float(min(limits)), 5)
    return metrics


def _gap(first: np.ndarray, other: np.ndarray) -> float:
    result = 0.0
    for body in (first, other):
        for i, c in enumerate(body):
            e = c - body[i - 1]
            axis = np.array((-e[1], e[0])) / np.linalg.norm(e)
            a, b = first @ axis, other @ axis
            result = max(result, float(a.min() - b.max()), float(b.min() - a.max()))
    return result


def _bikes(row: dict, near: np.ndarray) -> dict:
    chassis = []
    highest = 0.0
    artwork = {tuple(np.round(v.astype(float), 5)) for v in near}
    for frame, (x, y, z, yaw) in zip(RIDES, row["bicycles"], strict=True):
        cut = Part(name="Cycle", parent=None, at=ZERO, rot=ZERO, scale=(1, 1, 1))
        cut.local((x, 0, z), (0, yaw, 0))
        _frame(cut, frame, False)
        coords = np.array(cut.vertices)
        assert all(tuple(v) in artwork for v in np.round(coords[:, [0, 2, 1]], 5))
        assert abs(coords[:, 2].min() - y) < 0.021
        highest = max(highest, float(coords[:, 2].max()))
        chassis.append(np.array(_hull([tuple(v) for v in coords[:, :2]])))
    gaps = [_gap(u, v) for i, u in enumerate(chassis) for v in chassis[i + 1 :]]
    assert min(gaps) > 0.015, gaps
    return {"bikes": len(chassis), "closestBays": round(min(gaps), 5), "highestHandle": round(highest, 5)}


def _animation(row: dict, leaf: np.ndarray) -> dict:
    mark = row["animation"]
    assert np.allclose(mark["axis"], [1, 0, 0])
    assert abs(leaf[:, 1].max()) < TOLERANCE
    master = bpy.context.scene.objects[row["id"]]
    item = bpy.context.scene.objects[mark["node"]]
    loc = item.location - master.location
    assert np.allclose(mark["pivot"], (loc.x, loc.z, loc.y), atol=TOLERANCE)
    xp, yp, zp = mark["pivot"]
    x, y, z = leaf.T
    base = [v.co for v in master.data.vertices]
    board = BVHTree.FromPolygons(base, [f.vertices[:] for f in master.data.polygons])
    loose = [f.vertices[:] for f in item.data.polygons]
    poses = []
    on_pins = 0
    for value in np.linspace(0, mark["angle"], 25):
        c, s = cos(radians(value)), sin(radians(value))
        verts = np.stack((x + xp, y * c - z * s + yp, y * s + z * c + zp), axis=1)
        moving = BVHTree.FromPolygons(verts[:, [0, 2, 1]].tolist(), loose)
        contacts = board.overlap(moving)
        assert contacts, (value, "The pins should pass through the top edge")
        for index, _ in contacts:
            center = master.data.polygons[index].center
            assert abs(center.z - yp) < 0.055 and abs(abs(center.x - xp) - 0.176) < 0.047, (value, index)
        on_pins += len(contacts)
        poses.append(verts)
    all_points = np.concatenate(poses, axis=0)
    for actual, expected in ((all_points.min(axis=0), mark["sweepMin"]), (all_points.max(axis=0), mark["sweepMax"])):
        assert np.allclose(actual, expected, atol=TOLERANCE)
    _within(row["outline"], all_points[:, [0, 2]])
    return {
        "movingPoses": len(poses),
        "frontLimit": round(float(all_points[:, 2].min()), 5),
        "contactsAtPinsOnly": on_pins,
    }


def street_metrics(row: dict, near: np.ndarray, far: np.ndarray, page: np.ndarray | None) -> dict:
    assert len(row["stocks"]) <= 3 and len(row["farStocks"]) <= 3
    assert row["farRatio"] <= 0.2
    _within(row["outline"], near[:, [0, 2]])
    _within(row["outline"], far[:, [0, 2]])
    xs, zs = zip(*row["outline"], strict=True)
    assert np.allclose([min(xs), min(zs), max(xs), max(zs)], row["xz"], atol=TOLERANCE)
    report = _sit(row)
    if "bicycles" in row:
        report.update(_bikes(row, near))
    if page is not None:
        report.update(_animation(row, page))
    return report
