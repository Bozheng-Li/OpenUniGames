"""Rebate coplanar paper joins inside each rigid Blender mesh.

Uses Blender 5.3 Python and Shapely 2.1. Only process the named masters in
a working copy. The tool will not cut between two hinges or two materials
that rely on transparency. Smaller inlays take precedence over a backing.
Run with blender -b --factory-startup --python-exit-code 1 -P Atelier/trimming.py -- FlightGate
"""
from __future__ import annotations

from collections import defaultdict
import json
import os
from pathlib import Path
import sys

import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
if os.getenv("FOLDBOOK_DIECUT"):
    sys.path.insert(0, os.environ["FOLDBOOK_DIECUT"])
import shapely
from press import export, _read


def planes(mesh, vertices, face_loops, offsets, glazing=False, *, bevels=False, lettering=False):
    """Work in local coordinates. A shared dormitory is cut only once."""
    normals = _read(mesh.polygons, "normal", 3).astype("f8")
    areas = _read(mesh.polygons, "area", 1).flat
    if glazing:
        # Thin glass strips often have a long diagonal. Treat an axis-aligned
        # sheet as a single plane despite roundoff on its smaller triangles.
        snapped = np.rint(normals)
        axial = np.max(abs(snapped - normals), axis=1) < .00014
        normals[axial] = snapped[axial]
    # Nearly parallel faces are only candidates. carve() checks every vertex
    # against the physical plane before allowing a rebate.
    ns = np.rint(normals * (5000 if bevels else 100000)).astype(int)
    depth = np.einsum("ij,ij->i", normals, vertices[face_loops[offsets[:-1]]])
    keys = np.column_stack((ns, np.rint(depth * (2500 if bevels else 10000 if glazing else 50000)).astype(int)))
    masked = {"Leaf", "Snow", "Ripple", "Window", "Cellophane", "Gauze", "Tracing", "Frost"}
    if glazing:
        masked -= GLAZING
    stocks = {j for j, m in enumerate(mesh.materials) if m.get("stock", m.name) in masked}
    groups = defaultdict(list)
    for i, face in enumerate(mesh.polygons):
        if bevels and np.max(abs(normals[i])) >= .99999999:
            continue
        if areas[i] > .00009 and face.material_index not in stocks:
            groups[tuple(keys[i])].append(i)
    for faces in groups.values():
        if len(faces)>1 or lettering or mesh.name.startswith("Hand"):
            yield faces, normals[faces[0]], depth[faces[0]]


def subtract(poly, overlap, sign):
    """Return signed two-dimensional pieces with holes cut out, or no pieces."""
    rest = poly.difference(overlap)
    if rest.area < 1.e-8:
        return []
    tris = shapely.constrained_delaunay_triangles(rest)
    if abs(tris.area-rest.area) > 1.e-5:
        raise ValueError("Incomplete polygon after cutting an inlay")
    return [list(tri.exterior.coords)[:3] for tri in
            shapely.orient_polygons(tris, exterior_cw=sign < 0).geoms if tri.area > 1.e-8]


GLAZING = {"Window", "Frost", "Cellophane", "Tracing"}


def carve(mesh, xyz, loops, starts, glazing=False, *, bevels=False, lettering=False):
    # Recess panes behind the opaque frame, never shave an opaque frame
    # to match a translucent pane. Carve only inside the same rigid sheet.
    panes = {j for j, m in enumerate(mesh.materials) if m.get("stock", m.name) in GLAZING}
    result = {}
    trimmed = 0.
    for group, normal, depth in planes(mesh, xyz, loops, starts, glazing, bevels=bevels, lettering=lettering):
        k = int(np.abs(normal).argmax())
        a, b = (k+1)%3, (k+2)%3
        polygons, faces = [], []
        brush = set()
        for j in group:
            vertices = xyz[loops[starts[j]:starts[j+1]]]
            if np.abs(vertices @ normal - depth).max() > (.000038 if glazing else .000018):
                continue
            poly = shapely.Polygon(vertices[:, [a, b]])
            if (lettering or mesh.name.startswith("Hand")) and not poly.is_valid:
                # The nib can cross itself at a sharp return. Keep the filled
                # contour of this original stroke and its raised paper edge.
                poly = poly.buffer(0)
                if not poly.is_empty and poly.area > 1.e-5:
                    brush.add(len(polygons))
            if poly.is_valid and poly.area > 1.e-5:
                polygons.append(poly)
                faces.append(j)
        if len(faces) < 2 and not brush:
            continue
        candidates = defaultdict(list)
        for i in brush:
            candidates[i].append(shapely.GeometryCollection())
        sizes = [poly.area for poly in polygons]
        priority = [(glazing and mesh.polygons[f].material_index in panes, sizes[i], -i)
                    for i, f in enumerate(faces)]
        index = shapely.STRtree(polygons)
        for i, j in index.query(polygons).T:
            if i == j or priority[i] < priority[j]:
                continue
            if polygons[i].intersection(polygons[j]).area < 2.e-6:
                continue
            candidates[i].append(polygons[j])
        for i, others in candidates.items():
            if len(others) > 1:
                overlap = shapely.union_all(others)
            else:
                overlap = others[0]
            poly = polygons[i]
            trimmed += poly.intersection(overlap).area / abs(normal[k])
            result[faces[i]] = []
            for tri in subtract(poly, overlap, normal[k]):
                points = []
                for x, y in tri:
                    point = [0., 0., 0.]
                    point[a], point[b] = x, y
                    point[k] = (depth - normal[a]*x - normal[b]*y) / normal[k]
                    points.append(tuple(point))
                result[faces[i]].append(points)
    return result, trimmed


FACULTIES = {"Computing","International","ForeignLanguages","Environment","Food","Design","Oriental","Electronics"}


def laminated(components, frames=None):
    """Find contacts between different cuts rigidly pinned to the same leaf.

    Use a scratch mesh for the boolean test only. Keep object names, individual
    pivots, per-face UVs and stock indices in all exported pieces.
    """
    positions, faces, owners, indices = [], [], [], []
    stocks = {}
    for mesh in components:
        offset = len(positions)
        cloud = _read(mesh.vertices, "co", 3)
        if frames:
            basis = frames[mesh.name]
            cloud = cloud @ basis[:3, :3].T + basis[:3, 3]
        positions.extend(cloud)
        remap = [stocks.setdefault(stock,len(stocks)) for stock in mesh.materials]
        for j, face in enumerate(mesh.polygons):
            faces.append([offset+v for v in face.vertices])
            owners.append((mesh.name, j))
            indices.append(remap[face.material_index])
    scratch = bpy.data.meshes.new("Rigid contact proof")
    try:
        scratch.from_pydata(positions, [], faces)
        for stock in stocks:
            scratch.materials.append(stock)
        scratch.polygons.foreach_set("material_index", np.asarray(indices,"i4"))
        scratch.update()
        vertices = _read(scratch.vertices, "co", 3).astype("f8")
        loops = _read(scratch.loops, "vertex_index", 1, np.int32).ravel()
        starts = _read(scratch.polygons, "loop_start", 1, np.int32).ravel()
        replaced, area = carve(scratch, vertices, loops, np.append(starts, len(loops)))
        changes = {m.name:{} for m in components}
        inverse = {name:np.linalg.inv(basis) for name, basis in frames.items()} if frames else {}
        for j, pieces in replaced.items():
            mesh, face = owners[j]
            if inverse:
                basis = inverse[mesh]
                pieces = [(np.asarray(tri) @ basis[:3, :3].T + basis[:3, 3]).tolist()
                          for tri in pieces]
            changes[mesh][face] = pieces
        return changes, area
    finally:
        bpy.data.meshes.remove(scratch)


def process(mesh, edits, glazing=False, fans=None, *, bevels=False, lettering=False):
    if mesh.shape_keys or mesh.has_custom_normals or len(mesh.uv_layers)!=1:
        return 0, 0.
    ink = mesh.color_attributes.get("Pigment")
    if ink is None or ink.domain != "CORNER" or len(mesh.color_attributes)!=1:
        return 0, 0.
    xyz = _read(mesh.vertices, "co", 3).astype("f8")
    loops = _read(mesh.loops, "vertex_index", 1, np.int32).ravel()
    offsets = _read(mesh.polygons, "loop_start", 1, np.int32).ravel()
    offsets = np.append(offsets,len(loops))
    if mesh.name in edits:
        replacements, area = edits[mesh.name], 0.
    else:
        replacements, area = carve(mesh, xyz, loops, offsets, glazing, bevels=bevels, lettering=lettering)
    if not replacements and not fans:
        return 0, 0.

    # Keep artist-authored stock slots, face paint, grain projection and vertex order.
    old_uv = _read(mesh.uv_layers.active.uv, "vector", 2)
    old_ink = _read(ink.data, "color_srgb", 4)
    coords = list(map(tuple, xyz))
    lookup = {tuple(np.round(row, 6)):i for i,row in enumerate(coords)}
    faces, paint, grain, materials = [], [], [], []
    for j, poly in enumerate(mesh.polygons):
        span = slice(offsets[j], offsets[j+1])
        if fans and j in fans:
            # Fold non-planar petals about the scored centre. Keep each corner
            # linked to its original UV and print, including the reverse.
            for tri in fans[j]:
                ids = np.asarray(tri) + offsets[j]
                faces.append(loops[ids].tolist())
                paint.extend(old_ink[ids])
                grain.extend(old_uv[ids])
                materials.append(poly.material_index)
            continue
        if j not in replacements:
            faces.append(loops[span].tolist())
            paint.extend(old_ink[span])
            grain.extend(old_uv[span])
            materials.append(poly.material_index)
            continue
        points = xyz[loops[span]]
        basis = np.column_stack((points, np.ones(len(points))))
        uv_projection = np.linalg.lstsq(basis, old_uv[span], rcond=None)[0]
        if np.max(np.abs(basis @ uv_projection - old_uv[span])) > .0003:
            raise ValueError(f"Hand UVs on {mesh.name}, leave this piece to the artist")
        if np.max(np.ptp(old_ink[span],axis=0)) > .0001:
            raise ValueError(f"Gradient join on {mesh.name}")
        for cut in replacements[j]:
            vertices = []
            for row in cut:
                code = tuple(np.round(row, 6))
                if code not in lookup:
                    lookup[code] = len(coords)
                    coords.append(row)
                vertices.append(lookup[code])
            if len(set(vertices)) != 3:
                continue
            faces.append(vertices)
            paint.extend([old_ink[offsets[j]]]*3)
            grain.extend(np.column_stack((np.array(cut),np.ones(3))) @ uv_projection)
            materials.append(poly.material_index)
    # Some folded stock has two identically indexed end caps. Keep one
    # inked cap for the two-sided shader, with its UVs and stock intact.
    unique = {tuple(sorted(face)):j for j, face in enumerate(faces)}
    if len(unique) < len(faces):
        ends = np.cumsum([0]+list(map(len,faces)))
        order = sorted(unique.values())
        grain = [item for j in order for item in grain[ends[j]:ends[j+1]]]
        paint = [item for j in order for item in paint[ends[j]:ends[j+1]]]
        materials = [materials[j] for j in order]
        faces = [faces[j] for j in order]
    if not faces:
        raise ValueError("A whole piece would be lost")
    stocks = list(mesh.materials)
    name = mesh.name
    target = bpy.data.meshes.new(name+".rebated")
    target.from_pydata(coords, [], faces)
    for stock in stocks:
        target.materials.append(stock)
    target.polygons.foreach_set("material_index", np.asarray(materials, "i4"))
    colour = target.color_attributes.new(name=ink.name,type=ink.data_type,domain=ink.domain)
    colour.data.foreach_set("color_srgb", np.asarray(paint,"f4").ravel())
    layer = target.uv_layers.new(name=mesh.uv_layers.active.name)
    layer.uv.foreach_set("vector", np.asarray(grain,"f4").ravel())
    target.update()
    if target.validate(verbose=True):
        raise ValueError(f"Edited mesh failed validation for {name}")
    mesh.user_remap(target)
    bpy.data.meshes.remove(mesh)
    target.name = name
    return len(replacements) + len(fans or {}), area


def press(name):
    model=HERE/"Models"/(name+".blend")
    bpy.ops.wm.open_mainfile(filepath=str(model), load_ui=False)
    results = []
    edits = {}
    if name in FACULTIES:
        plates = defaultdict(list)
        for obj in bpy.context.scene.objects:
            if obj.type != "MESH" or obj.data.users != 1:
                continue
            hinge = obj.parent.name if obj.parent else ""
            if hinge not in ("Reveal","UpperFold") and not (
                not hinge and (obj.name=="GroundGlass" or obj.name.startswith("LowApron"))
            ):
                continue
            transform = tuple(coordinate for row in obj.matrix_local for coordinate in row)
            plates[hinge, transform].append(obj.data)
        for (hinge, transform), group in plates.items():
            if len(group) < 2:
                continue
            correction, area = laminated(group)
            edits.update(correction)
            results.append((hinge, 0, area))
    for mesh in list(bpy.data.meshes):
        if not mesh.users or not mesh.polygons:
            continue
        label=mesh.name
        count, area = process(mesh, edits)
        if count:
            results.append((label,count,round(area,6)))
    if results:
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(model), compress=True)
        export(HERE/"Exports"/(name+".folio"))
    print("REBATE",name,len(results),sum(x[1] for x in results),round(sum(x[2] for x in results),4),flush=True)


if __name__=="__main__":
    aliases={row["prefab"]:row["master"] for row in json.loads((HERE/"ActiveCuts.json").read_text())["cuts"]}
    for arg in sys.argv[sys.argv.index("--")+1:]:
        if not arg.isidentifier():
            raise ValueError(arg)
        press(aliases.get(arg,arg))

