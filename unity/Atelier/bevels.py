"""Cut only verified coplanar overlaps on inclined faces of rigid Blender parts.

Use Blender's Python with the same Shapely path as trimming.py. Work on
backed up, seated masters. Pass public prefab names after the -- argument.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trimming import export, process


def fit(master: str, labels: list[str]) -> None:
    model = HERE / "Models" / f"{master}.blend"
    bpy.ops.wm.open_mainfile(filepath=str(model), load_ui=False)
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    if scene.get("foldbook_bevels"):
        print("Already fitted", master)
        return
    touched: set[str] = set()
    count = 0
    area = 0.
    for label in labels:
        piece = scene.objects[label]
        mesh = piece.data
        if piece.modifiers or piece.animation_data or mesh.name in touched:
            continue
        touched.add(mesh.name)
        changes, removed = process(mesh, {}, glazing=True, bevels=True)
        if changes:
            print("REBATE", master, label, changes, round(removed, 6), flush=True)
            count += changes
            area += removed
    if count:
        scene["foldbook_bevels"] = 1
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(model), compress=True)
        export(HERE / "Exports" / f"{master}.folio")
    print("BEVELS", master, count, round(area, 6), flush=True)


if __name__ == "__main__":
    cuts = json.loads((HERE / "ActiveCuts.json").read_text())["cuts"]
    aliases = {c["prefab"]: c["master"] for c in cuts}
    plan = json.loads((HERE / "bevels.json").read_text())
    for name in sys.argv[sys.argv.index("--") + 1:]:
        fit(aliases.get(name, name), plan[name])
