"""Serialize evaluated Blender parts for the native Unity mesh press.

Run with blender -b Atelier/Models/FlightGate.blend -P Atelier/press.py.
The blend file is the artist's master. This exporter also supports edited meshes.
"""
from __future__ import annotations

import gzip
from pathlib import Path
from struct import pack
from typing import BinaryIO

import bpy
import numpy as np
from mathutils import Matrix

HERE = Path(__file__).resolve().parent
SWAP = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))


def _string(stream: BinaryIO, value: str) -> None:
    raw = value.encode("utf-8")
    stream.write(pack("<I", len(raw)))
    stream.write(raw)


def _read(collection: object, prop: str, stride: int, dtype: type = np.float32) -> np.ndarray:
    target = np.empty((len(collection), stride), dtype=dtype)
    collection.foreach_get(prop, target.reshape(-1))
    return target


def _store_mesh(out: BinaryIO, mesh: bpy.types.Mesh) -> None:
    mesh.calc_loop_triangles()
    loops = _read(mesh.loops, "vertex_index", 1, np.int32).ravel()
    xyz = _read(mesh.vertices, "co", 3)[loops]
    normal = _read(mesh.corner_normals, "vector", 3)
    uv = _read(mesh.uv_layers.active.uv, "vector", 2) if mesh.uv_layers.active else xyz[:, :2]
    paint = mesh.color_attributes.get("Pigment")
    rgba = _read(paint.data, "color_srgb", 4) if paint else np.ones((len(loops), 4))
    if paint and paint.domain == "POINT":
        rgba = rgba[loops]
    buf = np.empty(len(loops), dtype=[("pos","<f4",3),("n","<f4",3),("uv","<f4",2),("c","u1",4)])
    buf["pos"] = xyz[:, [0, 2, 1]]
    buf["n"] = normal[:, [0, 2, 1]]
    buf["uv"] = uv
    buf["c"] = np.rint(np.clip(rgba, 0, 1)*255)
    triangles = _read(mesh.loop_triangles, "loops", 3, np.int32)[:, [0, 2, 1]]
    materials = _read(mesh.loop_triangles, "material_index", 1, np.int32).ravel()
    slots = np.unique(materials)
    out.write(pack("<II", len(buf), len(slots)))
    out.write(buf.tobytes())
    for index in slots:
        mat = mesh.materials[int(index)]
        _string(out, mat.get("stock", mat.name))
        selected = triangles[materials == index]
        out.write(pack("<I", selected.size))
        out.write(selected.tobytes())


def export(path: Path) -> None:
    """Write the open scene with part names, pivots, collision volumes and linked geometry."""
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    objects = [o for o in bpy.context.scene.objects if o.type in ("MESH", "EMPTY") and not o.get("reference")]
    def depth(o: bpy.types.Object) -> int:
        return 1+depth(o.parent) if o.parent else 0
    objects.sort(key=lambda o:(depth(o),o.name))
    indices = {o.name:i for i,o in enumerate(objects)}
    linked: dict[str, int] = {}
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.GzipFile(str(path), mode="wb", compresslevel=3, mtime=0) as out:
        out.write(b"FOLIO04\n")
        out.write(pack("<I",len(objects)))
        for idx, obj in enumerate(objects):
            _string(out, obj.name)
            node = obj.evaluated_get(graph)
            transform = SWAP @ node.matrix_local @ SWAP
            pos, q, scale = transform.decompose()
            parent = indices[obj.parent.name] if obj.parent else -1
            out.write(pack("<i10f", parent, *pos, q.x, q.y, q.z, q.w, *scale))
            role = obj.get("role", "")
            _string(out, role)
            out.write(pack("<4f", *obj.get("extents", [0,0,0,0])))
            if obj.type == "EMPTY":
                out.write(pack("<i",-1))
                continue
            key = obj.data.name if not obj.modifiers else "evaluated/" + obj.name
            match = linked.get(key)
            if match is not None:
                out.write(pack("<i",match))
                continue
            linked[key]=idx
            out.write(pack("<i",idx))
            _store_mesh(out,node.data)
    print(f"EXPORTED {path.stem} | {len(objects)} parts | {len(linked)} meshes | {path.stat().st_size:,} bytes", flush=True)


if __name__ == "__main__":
    if not bpy.data.filepath:
        raise RuntimeError("Open a blended model first")
    export(HERE / "Exports" / (Path(bpy.data.filepath).stem + ".folio"))

