"""Read back the plant or street library and compare placed meshes with the export."""

from __future__ import annotations

import json
import sys
from math import cos, radians, sin, tau
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from south_check import HERE, SCALE, STUDY, TOLERANCE, _folio
from south_street_check import street_metrics


def _mesh(name: str, expected: int, stocks: list[str]) -> np.ndarray:
    obj = bpy.context.scene.objects[name]
    assert obj.type == "MESH" and obj.parent is None and not obj.modifiers
    assert np.allclose(np.asarray(obj.matrix_local)[:3, :3], np.eye(3), atol=TOLERANCE)
    mesh = obj.data
    assert not mesh.library and mesh.color_attributes.get("Pigment") and mesh.uv_layers.get("Grain")
    assert sorted(slot.name for slot in mesh.materials) == stocks
    mesh.calc_loop_triangles()
    assert len(mesh.loop_triangles) == expected, (name, len(mesh.loop_triangles), expected)
    vertices = np.empty((len(mesh.vertices), 3), dtype=np.float32)
    mesh.vertices.foreach_get("co", vertices.ravel())
    assert np.isfinite(vertices).all()
    return vertices[:, [0, 2, 1]]


def _bounds(points: np.ndarray, meta: dict) -> None:
    assert np.allclose(points.min(axis=0), meta["min"], atol=TOLERANCE)
    assert np.allclose(points.max(axis=0), meta["max"], atol=TOLERANCE)
    assert abs(points[:, 1].max() - meta["height"]) < 0.00051
    assert abs(np.ptp(points[:, 0]) - meta["width"]) < 0.00051
    assert abs(np.ptp(points[:, 2]) - meta["depth"]) < 0.00051
    assert abs(points[:, 1].min()) < 0.16


def _displacement(full: np.ndarray, reduced: np.ndarray) -> float:
    axes = []
    for angle in (-90, -45, 0, 45, 90):
        pitch = radians(angle)
        for i in range(24 if abs(angle) != 90 else 1):
            turn = tau * i / 24
            axes.append([cos(pitch) * cos(turn), sin(pitch), cos(pitch) * sin(turn)])
    normals = np.array(axes).T
    near = (full @ normals).max(axis=0)
    far = (reduced @ normals).max(axis=0)
    return float(abs(near - far).max())


def _static_checks(row: dict, points: np.ndarray, far: np.ndarray) -> dict:
    _bounds(points, row)
    _bounds(far, row["farSize"])
    drift = _displacement(points, far)
    dim = max(row["width"], row["height"], row["depth"])
    ratio = row["farTriangles"] / row["triangles"]
    assert drift / dim < 0.105, (row["id"], drift / dim)
    assert 0.05 <= ratio <= 0.25 and abs(ratio - row["farRatio"]) < 0.0001
    return {"id": row["id"], "maxSupportShift": round(drift, 5), "fractionOfLargestSpan": round(drift / dim, 5)}


def _nursery(row: dict, points: np.ndarray) -> None:
    assert 0.05 <= row["farRatio"] <= 0.2 and 1800 <= row["triangles"] <= 4800
    assert len(row["stocks"]) <= 3 and len(row["farStocks"]) <= 3
    assert row["radius"] > 0
    if row["shrub"]:
        assert 0 < row["height"] < SCALE["desk"]
        return
    assert 5 <= row["height"] <= 8
    stem = points[(points[:, 1] > 0.43) & (points[:, 1] < 1.183)]
    assert stem.size
    assert np.linalg.norm(stem[:, [0, 2]], axis=1).max() < row["radius"] + 0.055


def check(name: str) -> None:
    folder = STUDY / name
    rows = json.loads((folder / "pack.json").read_text(encoding="utf8"))
    bpy.ops.wm.open_mainfile(filepath=str(HERE / "Models" / f"{name}.blend"), load_ui=False)
    assert bpy.context.scene.name == name
    assert not bpy.data.libraries and not any(im.filepath for im in bpy.data.images if not im.packed_file)
    blocks, meshes, vertices, tris = _folio(name)
    assert not blocks
    report = {
        "library": name,
        "meshes": meshes,
        "loopVertices": vertices,
        "triangles": tris,
        "samples": 74,
        "pairs": [],
    }
    listed = set()
    for row in rows:
        assert row["far"] == row["id"] + "Far"
        assert not listed.intersection({row["id"], row["far"]})
        listed.update((row["id"], row["far"]))
        points = _mesh(row["id"], row["triangles"], row["stocks"])
        far = _mesh(row["far"], row["farTriangles"], row["farStocks"])
        result = _static_checks(row, points, far)
        if "radius" in row:
            _nursery(row, points)
        else:
            page = None
            if "animation" in row:
                mark = row["animation"]
                assert mark["node"] not in listed
                listed.add(mark["node"])
                page = _mesh(mark["node"], mark["triangles"], mark["stocks"])
            result.update(street_metrics(row, points, far, page))
        report["pairs"].append(result)
    assert listed == set(bpy.context.scene.objects.keys())
    assert tris == sum(
        row["triangles"] + row["farTriangles"] + row.get("animation", {}).get("triangles", 0) for row in rows
    )
    path = folder / "inspection.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    print(json.dumps(report))


if __name__ == "__main__":
    for requested in sys.argv[sys.argv.index("--") + 1 :]:
        check(requested)
