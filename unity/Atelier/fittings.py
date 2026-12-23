"""Fit fixed window and threshold inlays to the matching paper leaf.

Run from a working copy, after trimming.py. The export retains local
transforms for doors and upper storeys. The four folded covers are still
independent of the frame below them. Objects sharing a source mesh are
left alone so a distant instance can never acquire a local cut.
"""
from pathlib import Path
import json
import sys

import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trimming import export, laminated, process


def fit(master, groups):
    model = HERE/"Models"/(master+".blend")
    bpy.ops.wm.open_mainfile(filepath=str(model), load_ui=False)
    bpy.context.view_layer.update()
    count, area = 0, 0.
    for parent, labels in groups.items():
        objects = [bpy.context.scene.objects[n] for n in labels]
        eligible, frames = [], {}
        for obj in objects:
            if obj.type != "MESH" or obj.data.users != 1 or obj.modifiers:
                continue
            if obj.animation_data or obj.data.shape_keys or obj.data.has_custom_normals:
                continue
            if parent == "*":
                # The east arch and its masonry faces are a single fixed frame.
                if master != "EastGate":
                    raise ValueError("Cross-leaf cuts are reserved for the fixed east arch")
                frame = obj.matrix_world
            else:
                hinge = obj.parent.name if obj.parent else "-"
                if hinge != parent:
                    raise ValueError(f"{obj.name} was moved from {parent} to {hinge}")
                frame = obj.matrix_local
            frames[obj.data.name] = np.asarray(frame, "f8")
            eligible.append(obj.data)
        if len(eligible) < 2:
            continue
        edits, loss = laminated(eligible, frames)
        area += loss
        for mesh in eligible:
            count += process(mesh, edits)[0]
    if count:
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(model), compress=True)
        export(HERE/"Exports"/(master+".folio"))
    print("FITTED", master, count, round(area, 5), flush=True)


if __name__ == "__main__":
    aliases = {r["prefab"]:r["master"] for r in json.loads((HERE/"ActiveCuts.json").read_text())["cuts"]}
    plan = json.loads((HERE/"fittings.json").read_text())
    for name in sys.argv[sys.argv.index("--")+1:]:
        fit(aliases.get(name, name), plan[name])
