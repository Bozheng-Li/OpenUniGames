"""Press each single-node plant and its matched distant cut into Saplings.

From the project root run
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- south_parks
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from functools import partial
from pathlib import Path

from craft import Book, Part
from south_blossoms import azalea, crabapple, hedge, magnolia, weeping_cherry
from south_foliage import BARK, PATCHED, REDWOOD, SLATE, Palette, Plant
from south_trees import camphor, metasequoia, osmanthus, plane

STUDY = Path(__file__).resolve().parents[3] / "Studies" / "South" / "Saplings"


@dataclass(frozen=True, slots=True)
class Specimen:
    name: str
    form: Callable[[Plant, int], None]
    seed: int
    bark: Palette
    radius: float
    shrub: bool = False


NURSERY = (
    Specimen("Camphor", camphor, 34, BARK, 0.341),
    Specimen("CamphorB", partial(camphor, leaning=True), 158, BARK, 0.341),
    Specimen("Plane", plane, 11, PATCHED, 0.407),
    Specimen("Metasequoia", metasequoia, 79, REDWOOD, 0.254),
    Specimen("MetasequoiaAutumn", partial(metasequoia, fall=True), 15, REDWOOD, 0.254),
    Specimen("Osmanthus", osmanthus, 123, BARK, 0.227),
    Specimen("Magnolia", magnolia, 224, SLATE, 0.309),
    Specimen("WeepingCherry", weeping_cherry, 122, SLATE, 0.442),
    Specimen("Crabapple", crabapple, 33, BARK, 0.277),
    Specimen("Azalea", azalea, 85, REDWOOD, 0.398, True),
    Specimen("Hedge", hedge, 109, BARK, 0.281, True),
)


def _dimensions(p: Part) -> dict[str, object]:
    x, z, y = zip(*p.vertices, strict=True)
    return {
        "width": round(max(x) - min(x), 3),
        "height": round(max(y), 3),
        "depth": round(max(z) - min(z), 3),
        "canopy": round(max((a * a + b * b) ** 0.5 for a, b in zip(x, z, strict=True)), 3),
        "min": [round(min(v), 4) for v in (x, y, z)],
        "max": [round(max(v), 4) for v in (x, y, z)],
    }


def _metrics(spec: Specimen, near: Part, far: Part, label: str) -> dict[str, object]:
    full = sum(len(f) - 2 for f in near.faces)
    reduced = sum(len(f) - 2 for f in far.faces)
    if not 1800 <= full <= 4800 or not 0.05 <= reduced / full <= 0.2:
        raise ValueError(f"Mesh budget exceeded on {near.name} ({full} / {reduced})")
    near_size = _dimensions(near)
    row = {
        "id": spec.name,
        "label": label,
        "far": far.name,
        "shrub": spec.shrub,
        "radius": spec.radius,
        **near_size,
        "triangles": full,
        "farTriangles": reduced,
        "farRatio": round(reduced / full, 4),
        "stocks": sorted(set(near.grades)),
        "farStocks": sorted(set(far.grades)),
        "farSize": _dimensions(far),
    }
    if spec.name == "Hedge":
        row["block"] = [1.338, 0.493, 0.561]
    return row


def make() -> None:
    """The origin of every mesh is the soil line. Its scene translation is only for editing."""
    captions = json.loads((STUDY / "captions.json").read_text(encoding="utf8"))
    book = Book("Saplings")
    rows = []
    for i, spec in enumerate(NURSERY):
        x = (i % 4 - 1.5) * 8.49
        z = (i // 4 - 1.21) * 15.69
        near = book.part(spec.name, (x, 0, z))
        far = book.part(spec.name + "Far", (x, 0, z + 7.221))
        plant = Plant(near, far, spec.bark)
        spec.form(plant, spec.seed)
        rows.append(_metrics(spec, near, far, captions[spec.name]))
    book.save()
    STUDY.mkdir(exist_ok=True, parents=True)
    (STUDY / "pack.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
