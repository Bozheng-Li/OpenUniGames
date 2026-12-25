"""Create a first editable master from the neutral Unity pose, preserving the animator's hinges."""
from __future__ import annotations

import json

import bpy
from mathutils import Matrix, Quaternion, Vector

from craft import _stock
from press import HERE, SWAP, export


def _vector(value: dict[str, float]) -> Vector:
    return Vector(tuple(value[key] for key in "xyz"))


def make() -> None:
    destination = HERE / "Models" / "Student.blend"
    if destination.exists():
        raise FileExistsError(f"Edit the existing master instead: {destination.name}")
    pieces = json.loads((HERE.parent / "Build" / "Student.json").read_text(encoding="utf-8"))["pieces"]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "Student"
    scene.unit_settings.system = "METRIC"
    stock = _stock("Card")
    for part in pieces:
        mesh = None
        if part["vertices"]:
            mesh = bpy.data.meshes.new(part["name"])
            corners = part["triangles"]
            triangles = [(a, c, b) for a, b, c in zip(*[iter(corners)] * 3, strict=True)]
            xyz = [(v["x"], v["z"], v["y"]) for v in part["vertices"]]
            mesh.from_pydata(xyz, [], triangles)
            mesh.materials.append(stock)
            uv = mesh.uv_layers.new(name="Fibre")
            pigment = mesh.color_attributes.new(name="Pigment", type="BYTE_COLOR", domain="CORNER")
            for loop in mesh.loops:
                source = loop.vertex_index
                texel = part["uv"][source]
                uv.data[loop.index].uv = (texel["x"], texel["y"])
                colour = part["colours"][source]
                pigment.data[loop.index].color_srgb = tuple(colour[k] / 255 for k in "rgba")
            mesh.update()
        obj = bpy.data.objects.new(part["name"], mesh)
        scene.collection.objects.link(obj)
        if part["owner"]:
            obj.parent = bpy.data.objects[part["owner"]]
        q = Quaternion(tuple(part["rotation"][k] for k in "wxyz"))
        obj.matrix_local = SWAP @ Matrix.LocRotScale(_vector(part["position"]), q, _vector(part["scale"])) @ SWAP
        obj["hinge"] = part["name"]
        if not mesh:
            obj.empty_display_size = .05
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            view = area.spaces.active
            view.overlay.show_extras = False
            view.shading.color_type = "VERTEX"
            view.shading.show_cavity = True
            view.region_3d.view_distance = 1.9
            view.region_3d.view_location = (.19, 0., .56)
    bpy.ops.wm.save_as_mainfile(filepath=str(destination), compress=True)
    export(HERE / "Exports" / "Student.folio")
