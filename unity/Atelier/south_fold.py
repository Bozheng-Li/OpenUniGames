"""Cut the five-storey wings into two hinged leaves at the third-floor sill."""

from __future__ import annotations

from collections.abc import Iterator, Sequence

from mathutils import Matrix, Vector

from craft import CORE, CREAM, CUT, GOLD, PALE, Book, P, Part
from south_joinery import LANDING, PITCH, SPINE, Outline

AXIS = Vector((0, LANDING + PITCH, -3.202))
EPSILON = 1e-5
LEAF = "UpperFold"


def _pieces(points: Sequence[P], upper: bool) -> Iterator[P]:
    for a, b in zip(points, (*points[1:], points[0])):
        above = a[1] - AXIS.y
        end = b[1] - AXIS.y
        if above >= -EPSILON if upper else above <= EPSILON:
            yield a
        if (above > EPSILON and end < -EPSILON) or (above < -EPSILON and end > EPSILON):
            t = above / (above - end)
            yield a[0] + (b[0] - a[0]) * t, AXIS.y, a[2] + (b[2] - a[2]) * t


def _slice(book: Book, src: Part, fold: Part) -> None:
    # Source solids share an identity frame in the closed pose. Preserve their face-corner colours.
    if (src.matrix.translation + SPINE).length > EPSILON:
        raise ValueError(f"Foldable mesh {src.name} must use the campus modelling frame.")
    bottom = min(p[2] for p in src.vertices)
    top = max(p[2] for p in src.vertices)
    if top <= AXIS.y + EPSILON:
        return
    if bottom >= AXIS.y - EPSILON:
        src.parent = fold
        src.matrix = Matrix.Translation(-AXIS)
        return
    upper = book.part(f"{src.name}Top", -AXIS, parent=fold)
    verts = [(x, y, z) for x, z, y in src.vertices]
    faces, colors, grades = src.faces, src.shades, src.grades
    src.vertices, src.faces, src.shades, src.grades, src.lookup = [], [], [], [], {}
    src.local()
    for indices, rgba, stock in zip(faces, colors, grades, strict=True):
        coords = [verts[i] for i in reversed(indices)]
        color = bytes(rgba[:3]).hex()
        if max(pt[1] for pt in coords) <= AXIS.y + EPSILON:
            src.face(coords, color, stock)
        elif min(pt[1] for pt in coords) >= AXIS.y - EPSILON:
            upper.face(coords, color, stock)
        else:
            src.face(_pieces(coords, False), color, stock)
            upper.face(_pieces(coords, True), color, stock)


def _seam(book: Book, base: Part, fold: Part, half: float, plates: Sequence[Outline]) -> None:
    lower = book.part("TopOfFirstLeaf", -SPINE, parent=base)
    upper = book.part("LiningOfSecondLeaf", -AXIS, parent=fold)
    for plate in plates:
        lower.flat(plate, AXIS.y - 0.001, 0.094, PALE, "Corrugated", CORE)
        upper.flat(plate, AXIS.y + 0.073, 0.072, CREAM, "Corrugated", CORE, CUT)
    lower.slab((0, AXIS.y - 0.069, -2.896), (half * 2, 0.129, 0.617), CREAM, "Corrugated", CORE)
    upper.slab((0, AXIS.y + 0.044, -2.896), (half * 2, 0.082, 0.617), CUT, "Card", CORE)
    count = 16
    for i in range(count):
        x = half * ((i + 0.5) * 2 / count - 1)
        p = upper if i % 2 else lower
        pitch = 2 * half / count
        p.rod(
            (x - pitch * 0.47, AXIS.y, AXIS.z),
            (x + pitch * 0.47, AXIS.y, AXIS.z),
            0.056,
            CORE if i % 2 else GOLD,
            "Gold",
            7,
        )


def bind(book: Book, *, half: float, plates: Sequence[Outline] = ()) -> None:
    """Add a counter-rotating leaf without changing the closed building coordinates."""
    base = next(part for part in book.parts if part.name == "Reveal")
    fold = book.part(LEAF, AXIS - SPINE, parent=base)
    # Parent before child is required by the Blender object linker as well as the folio press.
    book.parts.remove(fold)
    book.parts.insert(book.parts.index(base) + 1, fold)
    for p in tuple(book.parts):
        if p.parent is not base or p is fold:
            continue
        if p.faces:
            _slice(book, p, fold)
        elif p.matrix.translation.y + SPINE.y > AXIS.y:
            p.parent = fold
            p.matrix = Matrix.Translation(SPINE - AXIS) @ p.matrix
    standard = [(-half, -3.014), (half, -3.014), (half, 2.579), (-half, 2.579)]
    _seam(book, base, fold, half, plates or [standard])
