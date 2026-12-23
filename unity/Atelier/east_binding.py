"""Measured paper joints, thresholds and stone coursing used on the east bank."""

from __future__ import annotations

import itertools
import json
from collections.abc import Sequence
from dataclasses import dataclass
from math import atan2, ceil, cos, degrees, hypot, sin, tau
from pathlib import Path

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    PALE,
    Book,
    P,
    Part,
    Vector,
    Y,
    arc,
)
from joinery import SILL, column, glass, wall
from lettering import capitals

_HERE = Path(__file__).resolve().parent
_MEASURE = json.loads((_HERE.parent / "Assets" / "Resources" / "Measurements.json").read_text())
BODY = _MEASURE["avatar"]
H = _MEASURE["storey"]
DOOR = _MEASURE["door"]
OPEN = _MEASURE["doorWidth"] / 2
RISE = _MEASURE["step"]
TREAD = _MEASURE["tread"]
RAIL = _MEASURE["rail"]
SEAT = _MEASURE["chair"]
DESK = _MEASURE["desk"]
FLOOR = RISE * 2
HEAD = FLOOR + DOOR
PLATE = HEAD + 0.24
BIND = PLATE + 0.30
TOP = BIND + 0.14
if min(BODY, H, DOOR, OPEN, RISE, TREAD, RAIL, SEAT, DESK) <= 0 or DOOR <= BODY:
    raise ValueError("Invalid workshop dimensions")

STONE, SHALE, MASONRY = "eadac4", "577386", "d7b58d"
JADE, TIDAL, BLUE, CHARCOAL = "5ea69b", "337375", "366480", "29475b"
STRAW, CINNAMON, CHESTNUT, CHERRY = "edb568", "b7603a", "884031", "be423e"
LIME, TURQUOISE, SEA, CLOTH = "97b563", "66bbab", "9ed6d2", "fff6d9"
XZ = tuple[float, float]
Line = Sequence[XZ]


@dataclass(frozen=True, slots=True, kw_only=True)
class Survey:
    """Pose a document from the campus dimensions. Example: print(PLOTS[0].depth)."""

    title: str
    width: float
    depth: float
    floors: int
    plaque: float
    door: P
    sign: P
    angle: float

    def __post_init__(self) -> None:
        if not self.title.isidentifier() or min(self.width, self.depth) <= OPEN * 2:
            raise ValueError("Invalid east bank footprint")
        if self.door != (0, FLOOR, -self.depth / 2) or self.sign != (
            0,
            round(PLATE, 3),
            round(-self.depth / 2 - 0.23, 3),
        ):
            raise ValueError(f"Regenerate the threshold and plaque for {self.title}")
        if self.floors < 1 or not 0 < self.angle <= 90:
            raise ValueError(f"Check upper folios for {self.title}")


PLOTS = tuple(
    Survey(
        title=s["id"],
        width=s["width"],
        depth=s["depth"],
        floors=s["floors"],
        plaque=s["signWidth"],
        door=tuple(s["door"]),
        sign=tuple(s["sign"]),
        angle=s["angle"],
    )
    for s in json.loads((_HERE / "east_sites.json").read_text())
)


def curve(x: float, z: float, rx: float, rz: float, start: float, end: float, count: int) -> list[XZ]:
    return [(q.x, q.z) for q in arc((x, 0, z), rx, count, start, end, rz)]


def aim(a: XZ, b: XZ) -> float:
    return -degrees(atan2(b[1] - a[1], b[0] - a[0]))


def position(p: Part, a: XZ, b: XZ, height: float = 0) -> float:
    p.local(((a[0] + b[0]) / 2, height, (a[1] + b[1]) / 2), (0, aim(a, b), 0))
    return hypot(b[0] - a[0], b[1] - a[1])


def divide(a: XZ, b: XZ, n: int) -> list[XZ]:
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


def barrier(book: Book, a: XZ, b: XZ, y: float, h: float, width: float = 0.17, role: str = "Wall") -> None:
    length = hypot(a[0] - b[0], a[1] - b[1])
    book.block(((a[0] + b[0]) * 0.5, y, (a[1] + b[1]) * 0.5), length, width, h, aim(a, b), role)


def _walkway(book: Book, plan: Line) -> None:
    """Pack a convex or indented base into walkable horizontal strips."""
    edges = list(zip(plan, (*plan[1:], plan[0])))
    stops = sorted({round(z, 4) for _, z in plan})
    for z0, z1 in itertools.pairwise(stops):
        if z1 - z0 < 0.005:
            continue
        mid = (z0 + z1) / 2
        cut = sorted(
            (x + (mid - z) * (xx - x) / (zz - z), (xx - x) / (zz - z))
            for (x, z), (xx, zz) in edges
            if min(z, zz) < mid < max(z, zz)
        )
        if len(cut) % 2:
            raise ValueError("Footprint has an open edge")
        for (left, dl), (right, dr) in zip(cut[::2], cut[1::2]):
            n = max(1, ceil(max(abs(dl), abs(dr)) * (z1 - z0) / 0.28))
            step = (z1 - z0) / n
            for j in range(n):
                z = z0 + step * (j + 0.5)
                a, b = left + (z - mid) * dl, right + (z - mid) * dr
                if b > a:
                    book.block(((a + b) * 0.5, 0, z), b - a, step, FLOOR, role="Deck")


def binding(book: Book, s: Survey, plan: Line, dye: str, floor_color: str) -> Part:
    """Keep the upper shell in drawing coordinates while rotating about its true back seam."""
    spine = (0, BIND, s.depth * 0.5)
    cover = book.part("Reveal", spine)
    pages = book.part("FoldedStoreys", (0, -BIND, -s.depth * 0.5), parent=cover)
    base = book.part("LayeredPlinth")
    base.flat(plan, FLOOR - 0.081, FLOOR - 0.07, STONE, "Corrugated", MASONRY)
    base.flat(plan, FLOOR - 0.052, 0.032, CORE, "Kraft", dye)
    base.flat(plan, FLOOR, 0.055, floor_color, "Card", CUT)
    _walkway(book, plan)
    # Printed brass stitches continue past both thresholds without creating raised curbs.
    for side in (-1, 1):
        x = side * 0.921
        base.slab((x, FLOOR + 0.003, 0), (0.046, 0.006, s.depth - 0.094), dye, "Book")
        for k in range(13):
            z = (k - 6) * (s.depth - 0.62) / 12
            base.slab((x + side * 0.097, FLOOR + 0.004, z), (0.021, 0.007, 0.219), CINNAMON, "Kraft")
    seam = book.part("ThreadedSpine", spine)
    reach = min(s.width / 2 - 1.25, 4.17)
    total = 12
    for k in range(total):
        x = reach * (2 * k / total - 1)
        end = x + reach * 2 / total
        seam.rod((x, 0, 0), (end - 0.012, 0, 0), 0.069, CORE if k % 2 else STRAW, "Kraft", 7)
        seam.rod((x, 0, 0), (x + 0.036, 0, 0), 0.077, GOLD, "Gold", 7)
    return pages


def counterfold(book: Book, s: Survey, pages: Part, plan: Line, dye: str) -> Part:
    """A second fold in the first floor keeps the complete upper building upright."""
    depth = s.depth / 2
    back = book.part("InsideCover", parent=pages)
    back.flat(plan, BIND - 0.005, 0.027, PALE, "Corrugated", SILL, CUT)
    hinge = book.part("Counterfold", (0, BIND, -depth), parent=pages)
    upper = book.part("RisingBlock", (0, -BIND, depth), parent=hinge)
    # Stitch the two hinges to opposite edges of one continuous cardboard sheet.
    for j in range(8):
        start = -1.761 + 0.441 * j
        back.rod(
            (start, BIND, -depth), (start + 0.424, BIND, -depth), 0.044, dye if j % 2 else STRAW, "Kraft", 6
        )
    for x in (-1.523, 1.523):
        back.slab((x, BIND - 0.024, 0.008), (0.177, 0.027, s.depth - 0.015), CORE, "Kraft", STRAW)
        back.slab((x, BIND - 0.039, 0.008), (0.067, 0.012, s.depth - 0.011), dye, "Book", SILL)
    return upper


def _landing(book: Book, p: Part, s: Survey, sign: int, width: float, fan: float, dye: str) -> None:
    edge = s.depth * 0.5
    p.local((0, 0, sign * edge), (0, 180 if sign > 0 else 0, 0))
    for j in range(2):
        w = width * 0.5 + (1 - j) * 0.124
        height = (j + 1) * RISE
        near = -(2 - j) * TREAD
        # The front of each tread can bow, with a matching sloped walk surface below.
        ridge = [(-w * cos(tau * k / 24), near - fan * sin(tau * k / 24)) for k in range(13)]
        shape = [*ridge, (w, 0.005), (-w, 0.005)]
        p.flat(shape, height - 0.037, height - 0.033, PALE, "Corrugated", MASONRY)
        p.flat(shape, height, 0.043, CREAM, "Card", SILL)
        p.stroke([(x, height + 0.003, z + 0.038) for x, z in ridge], 0.014, dye, "Kraft", 0.01, Y)
        # Distinct horizontal proxies match the risers, including the fan of the auditorium.
        spans = 12 if fan else 1
        for k in range(spans):
            x = w * (2 * (k + 0.5) / spans - 1)
            reach = -near + fan * (1 - (x / w) ** 2) ** 0.5
            book.block((x, 0, sign * (edge + reach * 0.5)), 2 * w / spans, reach, height, role="Deck")
    p.local()


def portals(
    book: Book, s: Survey, cover: Part, dye: str, *, fan: float = 0, width: float = 3.65, posts: bool = True
) -> None:
    p = book.part("FoldedThresholds")
    _landing(book, p, s, -1, width, fan, dye)
    _landing(book, p, s, 1, 2.66, 0, dye)
    d = s.depth / 2
    for sign in (-1, 1):
        z = sign * d
        p.local((0, FLOOR, z), (0, 180 if sign > 0 else 0, 0))
        for side in (-1, 1):
            x = side * (OPEN + 0.093)
            if posts or sign > 0:
                wall(p, x, (BIND - FLOOR) / 2, -0.038, 0.186, BIND - FLOOR, 0.228, CREAM, "Card", SILL)
                wall(p, x, DOOR / 2, -0.056, 0.098, DOOR, 0.029, dye, "Card", CORE)
                for h in (0.111, DOOR - 0.105):
                    p.slab((x, h, 0.066), (0.219, 0.109, 0.263), STRAW, "Card", CHESTNUT)
                book.block((x, FLOOR, z - sign * 0.073), 0.201, 0.237, BIND - FLOOR)
            # The two already opened leaves reveal both their skins and folded handles.
            q = side * (OPEN + 0.072)
            p.slab((q, DOOR / 2, 0.608), (0.074, DOOR, 0.843), STONE, "Card", dye)
            p.slab((q - side * 0.041, DOOR * 0.65, 0.599), (0.023, 1.184, 0.667), SEA, "Frost")
            p.rod((q - side * 0.058, 0.92, 0.839), (q - side * 0.058, 1.289, 0.839), 0.029, GOLD, "Gold", 6)
            book.block((q, FLOOR, z - sign * 0.62), 0.1, 0.843, DOOR)
        if sign > 0:
            wall(p, 0, DOOR + 0.263, -0.051, OPEN * 2 + 0.413, 0.526, 0.292, CREAM, "Card", SILL)
            for k in range(7):
                wall(p, (k - 3) * 0.261, DOOR + 0.241, -0.076, 0.231, 0.229, 0.04, dye, "Punched")
    p.local()
    q = book.part("NameRibbon", (0, PLATE, -d), parent=cover)
    book.part("Sign", (0, 0, -0.23), parent=q)
    width = s.plaque + 0.224
    wall(q, 0, 0.026, -0.098, width + 0.241, 0.529, 0.275, PALE, "Corrugated", CORE)
    wall(q, 0, 0.003, -0.154, width, 0.481, 0.089, STRAW, "Kraft", CHESTNUT)
    wall(q, 0, 0, -0.202, s.plaque + 0.131, 0.413, 0.057, dye, "Card", SILL)
    for side in (-1, 1):
        x = side * (width * 0.5 + 0.027)
        q.oval((x, 0.011, -0.177), 0.057, 0.057, 0.086, GOLD, "Gold", 7)
        q.oval((x, 0.011, -0.183), 0.019, 0.019, 0.014, CHESTNUT, "Kraft", 6)


def outside(book: Book, p: Part, path: Line, dye: str, *, sill: float = 0.54, clear: bool = True) -> None:
    """A glazed ground wall with room-side paper return and a physical pilaster at each bay."""
    height = BIND - FLOOR
    for j, (a, b) in enumerate(itertools.pairwise(path)):
        w = position(p, a, b, FLOOR)
        barrier(book, a, b, FLOOR, height, 0.222)
        wall(p, 0, sill * 0.5, -0.056, w + 0.021, sill, 0.236, STONE, "Card", CORE, PALE)
        wall(p, 0, 0.136, -0.064, w + 0.014, 0.071, 0.261, dye, "Kraft", CORE, dye)
        wall(p, 0, height - 0.2, -0.047, w + 0.024, 0.399, 0.229, CREAM, "Card", SILL, STONE)
        if w > 0.32:
            h = height - sill - 0.394
            glass(
                p,
                w - 0.112,
                h,
                0,
                sill + h / 2,
                0.011,
                j,
                max(1, round(w / 0.702)),
                timber=dye,
                clear=clear,
                night=True,
                open_height=0.791,
            )
        else:
            wall(p, 0, height / 2, -0.04, w, height, 0.236, PALE)
        wall(p, -w / 2, height / 2, -0.093, 0.148, height, 0.265, CREAM, "Card", CORE, CUT)
    p.local()


def piers(
    book: Book, p: Part, points: Sequence[XZ], size: float = 0.249, *, round_post: bool = False
) -> None:
    for x, z in points:
        column(p, (x, FLOOR, z), BIND - FLOOR, size, STONE, round_post)
        book.block((x, FLOOR, z), size * 1.258, size * 1.258, BIND - FLOOR, role="Trunk")


def rail(p: Part, a: P, b: P, dye: str, h: float = RAIL, *, panels: int = 3) -> None:
    """Folded rectangular posts and one continuous cap with a paper edge."""
    start, end = Vector(a), Vector(b)
    for j in range(panels + 1):
        point = start.lerp(end, j / panels)
        p.slab(point + Y * h * 0.5, (0.052, h, 0.052), dye)
        p.slab(point + Y * h * 0.089, (0.08, 0.118, 0.077), STRAW, "Kraft", CORE)
    for z, r, pigment in ((0.26, 0.026, dye), (0.6, 0.026, dye), (0.974, 0.063, dye), (1.022, 0.022, CORE)):
        p.beam(start + Y * (z * h), end + Y * (z * h), r, pigment, "Card", r)


def canopy(p: Part, s: Survey, dye: str, *, extent: float, width: float, folds: int) -> None:
    """A shallow mountain fold well above the passage and the printed name."""
    d = s.depth / 2
    start, end = [], []
    for k in range(folds + 1):
        x = width * (k / folds - 0.5)
        dy = 0.103 * (k % 2)
        start.append((x, TOP + 0.037 + dy, -d + 0.14))
        end.append((x, TOP + 0.061 + dy, -d - extent))
    p.band(start, end, (0, -0.077, 0), CUT, "Corrugated", SILL, CREAM)
    p.stroke([(x, y - 0.054, z) for x, y, z in end], 0.046, dye, "Card", 0.069)
    for k in range(0, folds + 1, 2):
        p.beam(start[k], end[k], 0.021, STRAW, "Kraft")
    for side in (-1, 1):
        x = width * 0.414 * side
        p.rod((x, TOP + 0.09, -d - extent + 0.103), (x, TOP + 0.814, -d + 0.221), 0.031, dye, n=6)


def letter(p: Part, symbol: str, at: P, dye: str, *, size: float = 1.21, yaw: float = 0) -> None:
    """A double-cut hanging tab with the college initial inset in the centre."""
    p.local(at, (0, yaw, 0), (size, size, size))
    p.cut(
        [(-0.61, 0.7), (0.61, 0.7), (0.61, -0.55), (0.421, -0.74), (-0.61, -0.74)],
        -0.048,
        0.127,
        STRAW,
        "Corrugated",
        CORE,
    )
    p.cut(
        [(-0.56, 0.643), (0.56, 0.643), (0.56, -0.528), (0.388, -0.682), (-0.56, -0.682)],
        -0.088,
        0.049,
        dye,
        "Card",
        PALE,
    )
    p.cut([(0.381, -0.678), (0.381, -0.52), (0.56, -0.52)], -0.094, 0.017, GOLD, "Origami", SILL)
    for side in (-1, 1):
        p.oval((0.459 * side, 0.553, -0.108), 0.038, 0.038, 0.027, GOLD, "Gold", 7)
    capitals(p, symbol, (0, -0.011, -0.122), 0.77, CREAM, "Book")
    p.local()
