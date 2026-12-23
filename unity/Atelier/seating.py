"""Seat the glazing, closing leaves and articulated stays of the Xiasha book.

Apply once to a working copy of the fitted masters. The Blender object origin,
its parent and all travel/collision data stay registered. Positive depth faces
north in Unity. Lining counts are in 1.08 mm sheets in the scale of the book.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

import bpy
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trimming import FACULTIES, export, process, _read


# A plate carried on its own hinge must retain the paper behind an overlap.
# The small underlays below seat it in front of or behind the neighbouring
# edge in its closed pose. Nothing is cut from the independent hinge.
LININGS = {
    "Activities": {"ConcertFoyer": (3, 3, 0), "RehearsalLoggias": (0, 4, 0)},
    "Assembly": {
        "AtriumSoffit": (0, -4, 0), "ServiceCasements": (0, 3, 0),
        "SkyOffice": (0, 4, 0), "RoofPanel": (0, 4, 0),
        "MullionNorthJamb": (0, 3, 0), "Crown": (0, -3, 0),
    },
    "Bindings": {
        "Trestle1": (0, 0, -3), "Trestle2": (0, 0, 3),
        "Trestle3": (-3, 0, 0), "Trestle6": (0, 0, 3),
    },
    "Business": {"Address": (0, 3, 0), "Corridor2": (-3, 4, -4), "ArcadeCrown0": (3, 0, -4), "ArcadeCrown1": (-3, 0, -4)},
    "Clinic": {"OutpatientFacade": (3, 4, 0)},
    "Economy": {"Fan2": (3, 3, -4)},
    "ExerciseRow": {"HangingRings": (0, 3, 0), "ShoulderWheels": (0, 3, 0)},
    "FieldHouse": {"PracticeWestEntry": (-4, 0, 0)},
    "FlowerClock": {"HourWheel": (0, 4, 0)},
    "Humanities": {"NameRibbon": (0, 0, -4), "PrintshopRoof": (4, 0, 0)},
    "Library": {"GalleryBraces": (0, -4, 0)},
    "Qingfeng": {"UprightReturn": (3, 4, 3)},
    "Quay": {"EndDrum": (0, -4, 0)},
    "TeachingA": {"ObliqueLink": (0, 4, 0)},
    "TeachingB": {
        "HibiscusBalcony": (0, 3, -4), "RoofNotebooks": (0, 4, 0),
        "SecondFloor": (4, 0, 0), "RivetBar": (3, 0, 0),
    },
    "TeachingC": {"ReturnSupports": (0, 0, -4)},
    "TeachingD": {"RoundTable": (0, 4, 0)},
    "TeachingE": {"PaperFanRoof": (0, -3, 0)},
    "TwinBridges": {"Canal": (4, 0, 0)},
    "Xingyun": {"UprightReturn": (3, 4, 3)},
    "YueyaLake": {"JadeBridge": (0, 3, 0), "RussetBridge": (0, 3, 0)},
}
CUTS = json.loads((HERE/"pane_cuts.json").read_text())
ALIASES = {c["prefab"]: c["master"] for c in json.loads((HERE/"ActiveCuts.json").read_text())["cuts"]}


def lining(building: str, piece: str) -> tuple[int, int, int]:
    if building == "FirstPitch" and (piece == "ReturnHoop" or piece.startswith("Rim")):
        # The two basket carriers face in opposite directions at a shared post.
        return (2, 0, 0)
    if building == "Chulan" and piece.startswith(("TaozhuFlight", "SouthPoolFlight")):
        return (0, -3, 0)
    if building in FACULTIES:
        if piece == "SouthCasements":
            return (3, 4, -4)
        if piece == "ReturnFlights":
            return (0, 3, 0)
    # Alternate the jaws of the accordion. The two middle tabs overlap in
    # plan but their paper edges must sit on opposite sides of the rivet.
    if building == "FieldHouse" and (link := re.fullmatch(r"Link(-?1)_([0-9]+)", piece)):
        side, index = map(int, link.groups())
        return (0, 0, side * (3 if index % 2 else -3))
    if building == "TeachingB" and re.fullmatch(r"WheelBay-?1_1", piece):
        return (0, 4, 0)
    if building == "TeachingD" and piece.startswith("PublicArcade"):
        return (0, 4, 0)
    if building == "TeachingE" and piece.startswith("SeminarSpandrels"):
        return (0, 4, 0)
    if building == "TeachingF" and piece.startswith(("LegalColonnade", "CanalSeats")):
        return (0, 4, -4)
    if building == "Grounds" and "Coping" in piece:
        if piece in {"LawWaterfrontCoping2", "WestWalkCoping2"}:
            return (0, -3, 0)
        if piece.endswith("1"):
            return (0, 3, 0)
    return LININGS.get(building, {}).get(piece, (0, 0, 0))


def scribe(height: np.ndarray, joint: float, foot: bool) -> None:
    """Ease the end of a mullion into its storey bar. Keep the centre of the light fixed."""
    direction = 1 if foot else -1
    distance = (height - joint) * direction
    end = distance.min()
    if end >= .002:
        return
    if end < -.11:
        raise ValueError("This light is no longer registered to its floor")
    shoulder = .24
    mask = distance < shoulder
    distance = .002 + (distance[mask] - end) * (shoulder - .002) / (shoulder - end)
    height[mask] = joint + distance * direction


def fit_edges(building: str, piece: str, xyz: np.ndarray, storey: float, step: float) -> None:
    y = xyz[:, 2]
    if building == "Assembly" and piece == "AtriumSoffit":
        # The curved facade crosses the straight edge of the stair reveal at
        # the first jamb. Carry that return around the rail as a narrow gusset.
        left = (np.abs(xyz[:, 0] - 2.282) < .0001) & (np.abs(xyz[:, 1] - 5.076) < .0001)
        xyz[left, 1] = 5.201
    elif building == "TeachingD" and piece == "LayeredPlinth":
        # Recess only the underside of the corrugated footing. Never move the step.
        y[np.abs(y + .011) < .00005] = -.0153
    elif building == "Grounds" and piece == "SidePath5":
        # The crossing's printed dash returns underneath the road liner.
        y[np.abs(y - .0085) < .00005] = .0058
    elif building == "Innovation" and piece.startswith("Mullion"):
        scribe(y, 0, True)
        scribe(y, storey, False)
    elif building == "Swimming":
        if piece.startswith("Lockers"):
            scribe(y, 2 * step + storey, False)
        if piece.startswith("HighBay"):
            floor = int(piece.rsplit("_", 1)[-1])
            scribe(y, 2 * step + floor * storey, True)
            if floor == 1:
                scribe(y, 2 * step + 2 * storey, False)
    elif (building == "Digital" and piece.startswith("BroadcastRibbon")
          or building == "Humanities" and piece.startswith("TypesetterGallery")):
        # The floor board on the light above is 145 mm deep.
        scribe(y, storey - .145, False)


def petal_folds(mesh) -> dict:
    """Fan each petal around its crease. Remove the two caps inside the same fold."""
    fans, seams = {}, {}
    xyz = _read(mesh.vertices, "co", 3)
    for face in mesh.polygons:
        vertices = list(face.vertices)
        if len(vertices) != 7:
            continue
        radius = np.linalg.norm(xyz[vertices][:, (0, 2)], axis=1)
        root, tip = int(radius.argmin()), int(radius.argmax())
        if abs(radius[root] - .188) > .0001 or radius[tip] < .39:
            continue
        # Each half starts at the root and returns from the tip along the crease.
        x, z = xyz[vertices[root], (0, 2)]
        cross = xyz[vertices, 0] * z - xyz[vertices, 2] * x
        turn = 1 if abs(cross[(root + 1) % 7]) < abs(cross[(root - 1) % 7]) else -1
        pivot = (root + turn) % 7
        tip = (root + 2 * turn) % 7
        if max(abs(cross[pivot]), abs(cross[tip])) > .00001 or radius[tip] < .39:
            raise ValueError(f"Petal outline on {mesh.name} has changed")
        fans[face.index] = [(pivot, (pivot + q) % 7, (pivot + q + 1) % 7) for q in range(1, 6)]
        for index in (root, tip):
            edge = frozenset((vertices[pivot], vertices[index]))
            seams[edge] = seams.get(edge, 0) + 1
    for face in mesh.polygons:
        if len(face.vertices) != 4:
            continue
        v = list(face.vertices)
        if sum(seams.get(frozenset((i, j)), 0) >= 2 for i, j in zip(v, v[1:] + v[:1])) == 2:
            fans[face.index] = []
    return fans


def extend_grain(mesh, old: np.ndarray, new: np.ndarray) -> None:
    """Continue the same fibre directions across the new stair-mouth gusset."""
    uv = _read(mesh.uv_layers.active.uv, "vector", 2)
    for face in mesh.polygons:
        ids = list(face.vertices)
        if np.array_equal(old[ids], new[ids]):
            continue
        corners = list(face.loop_indices)
        original = np.column_stack((old[ids], np.ones(len(ids))))
        basis = np.linalg.lstsq(original, uv[corners], rcond=None)[0]
        if np.max(np.abs(original @ basis - uv[corners])) > .0003:
            raise ValueError(f"Hand painted stair trim on {mesh.name}")
        uv[corners] = np.column_stack((new[ids], np.ones(len(ids)))) @ basis
    mesh.uv_layers.active.uv.foreach_set("vector", uv.ravel())


def seat(building: str, storey: float, step: float) -> None:
    master = ALIASES.get(building, building)
    model = HERE/"Models"/(master+".blend")
    bpy.ops.wm.open_mainfile(filepath=str(model), load_ui=False)
    bpy.context.view_layer.update()
    if bpy.context.scene.get("foldbook_seated"):
        print("ALREADY SEATED", building, flush=True)
        return
    scene = bpy.context.scene.objects
    for label in LININGS.get(building, {}):
        if label not in scene:
            raise KeyError(label)
    touched = set()
    changed, panes, maximum = 0, 0, 0.
    for obj in scene:
        if obj.type != "MESH" or obj.modifiers or obj.data.shape_keys:
            continue
        mesh = obj.data
        if mesh.name in touched:
            continue
        touched.add(mesh.name)
        dx, dy, dz = lining(building, obj.name)
        if mesh.users > 1:
            for sibling in scene:
                if sibling.type == "MESH" and sibling.data == mesh:
                    if lining(building, sibling.name) != (dx, dy, dz):
                        raise ValueError(f"Shared sheet {sibling.name} needs a separate seat")
        original = _read(mesh.vertices, "co", 3).astype("f8")
        xyz = original.copy()
        fit_edges(building, obj.name, xyz, storey, step)
        # Hand-cut liners are 1.08 mm stock. Three or four leaves carry
        # a joint above its frame without lifting it by a full tread.
        if building == "Assembly" and obj.name == "AtriumSoffit":
            extend_grain(mesh, original, xyz)
        xyz += np.array((dx, dz, dy)) * .00108
        if not np.array_equal(xyz, original):
            if mesh.has_custom_normals:
                raise ValueError(f"Preserve the hand normals on {obj.name}")
            maximum = max(maximum, np.linalg.norm(xyz - original, axis=1).max())
            mesh.vertices.foreach_set("co", np.asarray(xyz, "f4").ravel())
            mesh.update()
            if mesh.validate(verbose=True):
                raise ValueError(f"Invalid seat on {obj.name}")
            changed += 1
    fitted = set()
    labels = set(CUTS.get(building, []))
    if building == "SunField":
        labels.update(o.name for o in scene if re.fullmatch(r"Disc[0-2]_[0-7]", o.name))
    for label in sorted(labels):
        obj = scene[label]
        if obj.data.name not in touched:
            raise ValueError(f"Unexpected change of sheet {label}")
        # Every linked storey already reads this pane from one mesh.
        if obj.data.name in fitted:
            continue
        fitted.add(obj.data.name)
        fans = petal_folds(obj.data) if building == "SunField" and label.startswith("Disc") else None
        panes += process(obj.data, {}, glazing=True, fans=fans)[0]
    if changed or panes:
        bpy.context.scene["foldbook_seated"] = 1
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(model), compress=True)
        export(HERE/"Exports"/(master+".folio"))
    print("SEATED", building, changed, panes, round(maximum, 6), flush=True)


if __name__ == "__main__":
    from xiasha import MEASURE
    for name in sys.argv[sys.argv.index("--") + 1:]:
        if not name.isidentifier():
            raise ValueError(name)
        seat(name, MEASURE["storey"], MEASURE["step"])

