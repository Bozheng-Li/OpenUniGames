"""Register the last rigid seams in fitted Xiasha masters, before Press.Import.

Run in a copy from the project root with Blender and FOLDBOOK_DIECUT.
Only the named fixed neighbours share cuts. Hinged pages keep their own meshes.
"""
from pathlib import Path
import sys

import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trimming import export, laminated, process


PINS = {
    "JinshaNine": ("CommonRoomWalls", "ResidenceCeramics"),
    "QianjiangPair": ("CommonRoomWalls", "ResidenceCeramics"),
    "SeminarBlock": ("LiteratureCourt", "Pilotis"),
}
PANES = {
    "Crescent": ("MullionEast", "FlaredWings"),
    "SeminarBlock": ("Passage", "TeachingRibbon01", "TeachingRibbon02", "TeachingRibbon03", "TeachingRibbon04"),
}


def register(master: str) -> int:
    scene = bpy.context.scene.objects
    changes = 0
    if master in PINS:
        panels = [scene[name] for name in PINS[master]]
        if any(p.parent or p.data.users != 1 or p.modifiers or p.animation_data for p in panels):
            raise ValueError(f"Check the independent floor and wall pivots in {master}")
        frames = {p.data.name: np.asarray(p.matrix_world, "f8") for p in panels}
        edits, _ = laminated([p.data for p in panels], frames)
        for p in panels:
            changes += process(p.data, edits)[0]
    if master == "Crescent":
        for i in range(4):
            pane = scene[f"Pane{i}"]
            for bevels in (False, True, False):
                changes += process(pane.data, {}, glazing=True, bevels=bevels)[0]
    for name in PANES.get(master, ()):
        panel = scene[name]
        # Work in leaf coordinates so the rebate follows the hinge.
        changes += process(panel.data, {}, glazing=True)[0]
    return changes


if __name__ == "__main__":
    for name in sorted(set(PINS) | set(PANES)):
        path = HERE / "Models" / (name + ".blend")
        bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False)
        bpy.context.view_layer.update()
        count = register(name)
        print("Inlaid", name, count)
        if count:
            bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
            export(HERE / "Exports" / (name + ".folio"))
