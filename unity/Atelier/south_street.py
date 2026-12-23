"""Publish the local geometry, clearances and animation pivots of seven street props.

In the Foldbook project use
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- south_street
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from math import cos, radians, sin

from craft import Book, P, Part
from south_cycles import PITCH, RIDES, shelter
from south_kiosk import kiosk
from south_notice import hanging_page, notice
from south_parasol import SEAT_X as CAFE
from south_parasol import parasol
from south_parks import _dimensions
from south_street_stock import ANGLE, CHAIR, DESK, STUDY, TAB
from south_trellis import POST, SEAT_X, SEAT_Z, trellis
from south_verge import drift, verge

Point = tuple[float, float]
Block = tuple[float, float, float, float, float, float, float]
Seat = tuple[float, float, float, float]


@dataclass(frozen=True, slots=True)
class Scene:
    name: str
    cut: Callable[[Part, Part], None]
    solids: tuple[tuple[str, Block], ...] = ()
    seats: tuple[Seat, ...] = ()
    approaches: tuple[P, ...] = ()


SHELTER = Scene("CycleShelter", shelter, (("Pavilion", (0, 0, 0.012, 4.649, 1.263, 2.116, 0)),))
UMBRELLA = Scene(
    "Parasol",
    parasol,
    (
        ("Table", (0, 0, 0, 1.153, DESK, 0.617, 0)),
        ("Table", (0, 0, 0, 0.684, DESK, 1.153, 0)),
        *(("Seat", (s * CAFE, 0, 0, 0.472, CHAIR, 0.516, 0)) for s in (-1, 1)),
        *(("Bench", (s * (CAFE + 0.281), CHAIR, 0, 0.089, 0.531, 0.527, 0)) for s in (-1, 1)),
    ),
    tuple((s * CAFE, CHAIR, 0, s * 90) for s in (-1, 1)),
    tuple((s * CAFE, 0, -0.749) for s in (-1, 1)),
)
KIOSK = Scene("Newsstand", kiosk, (("Wall", (0, 0, -0.063, 2.445, 2.276, 1.564, 0)),))
BOARD = Scene(
    "Noticeboard",
    notice,
    (
        ("Wall", (0, 0, 0, 2.797, 2.214, 0.282, 0)),
        *(("Rail", (s * 1.344, 0, 0, 0.245, 0.258, 0.471, 0)) for s in (-1, 1)),
    ),
)
BENCH = Scene(
    "VineBench",
    trellis,
    (
        ("Seat", (0, 0, SEAT_Z, 2.107, CHAIR, 0.566, 0)),
        ("Bench", (0, CHAIR, 0.272, 2.331, 1.752, 0.224, 0)),
        *(("Rail", (s * 0.894, CHAIR, -0.069, 0.094, 0.287, 0.491, 0)) for s in (-1, 1)),
        *(("Bench", (s * POST, 0, 0.318, 0.158, 2.268, 0.158, 0)) for s in (-1, 1)),
    ),
    tuple((s * SEAT_X, CHAIR, SEAT_Z, 0) for s in (-1, 1)),
    tuple((s * SEAT_X, 0, -0.872) for s in (-1, 1)),
)
BEDS = Scene("WaysideFlowers", verge)
GOLD = Scene("GinkgoDrift", drift)
SCENES = (SHELTER, UMBRELLA, KIOSK, BOARD, BENCH, BEDS, GOLD)


def _hull(points: list[Point]) -> list[Point]:
    """Counterclockwise local XZ envelope including the movable sheet."""
    ordered = sorted(set(points))

    def chain(sequence: list[Point]) -> list[Point]:
        stack = []
        for point in sequence:
            while len(stack) > 1:
                a, b = stack[-2:]
                cross = (b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0])
                if cross > 1e-8:
                    break
                stack.pop()
            stack.append(point)
        return stack[:-1]

    edges = chain(ordered) + chain(ordered[::-1])
    return [(round(x, 5), round(z, 5)) for x, z in edges]


def _sweep(tab: Part) -> list[P]:
    x, y, z = TAB
    poses = []
    for j in range(25):
        angle = radians(ANGLE * j / 24)
        c, s = cos(angle), sin(angle)
        poses.extend((x + u, y + v * c - w * s, z + v * s + w * c) for u, w, v in tab.vertices)
    return poses


def _count(p: Part) -> int:
    return sum(len(f) - 2 for f in p.faces)


def _stocks(p: Part) -> list[str]:
    return sorted(set(p.grades))


def _pack(spec: Scene, near: Part, far: Part, caption: str, leaf: Part | None) -> dict:
    full, reduced = _count(near), _count(far)
    if full > 7600 or not 0.05 <= reduced / full <= 0.2 or len(_stocks(near)) > 3 or len(_stocks(far)) > 3:
        raise ValueError(f"{spec.name} exceeds the mesh budget {full}, {reduced}")
    xz = [(x, z) for part in (near, far) for x, z, _ in part.vertices]
    row = {
        "id": near.name,
        "label": caption,
        "far": far.name,
        **_dimensions(near),
        "triangles": full,
        "farTriangles": reduced,
        "farRatio": round(reduced / full, 4),
        "stocks": _stocks(near),
        "farStocks": _stocks(far),
        "farSize": _dimensions(far),
        "blocks": [solid for _, solid in spec.solids],
        "kinds": [kind for kind, _ in spec.solids],
        "seats": spec.seats,
        "approaches": spec.approaches,
    }
    if spec is SHELTER:
        row["bicycles"] = [[(i - 2) * PITCH, 0.018, ride.offset, ride.yaw] for i, ride in enumerate(RIDES)]
    if leaf:
        motion = _sweep(leaf)
        xz.extend((x, z) for x, _, z in motion)
        row["animation"] = {
            "node": leaf.name,
            "pivot": TAB,
            "axis": [1, 0, 0],
            "angle": ANGLE,
            "triangles": _count(leaf),
            "stocks": _stocks(leaf),
            "sweepMin": [round(min(q), 5) for q in zip(*motion, strict=True)],
            "sweepMax": [round(max(q), 5) for q in zip(*motion, strict=True)],
        }
    row["outline"] = _hull(xz)
    x, z = zip(*xz, strict=True)
    row["xz"] = [round(v, 5) for v in (min(x), min(z), max(x), max(z))]
    return row


def make() -> None:
    """Scene offsets arrange the master for editing. Instance the meshes at the local origin."""
    captions = json.loads((STUDY / "captions.json").read_text(encoding="utf8"))
    book = Book("StreetKit")
    rows = []
    for i, spec in enumerate(SCENES):
        x, z = (i % 4 - 1.5) * 5.739, (i // 4 - 0.73) * 7.794
        main = book.part(spec.name, (x, 0, z))
        far = book.part(spec.name + "Far", (x, 0, z + 3.929))
        spec.cut(main, far)
        leaf = None
        if spec is BOARD:
            leaf = book.part("NoticeLeaf", (x + TAB[0], TAB[1], z + TAB[2]))
            hanging_page(leaf)
        rows.append(_pack(spec, main, far, captions[spec.name], leaf))
    book.save()
    (STUDY / "pack.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
