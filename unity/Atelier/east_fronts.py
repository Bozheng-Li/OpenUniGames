"""Single pieces of folded floor, reveal, glazed wall, stair flight and roof furniture."""

from __future__ import annotations

import itertools
from math import ceil

from craft import CORE, CREAM, CUT, PALE, Book, P, Part, Vector, tint
from east_binding import (
    CHARCOAL,
    MASONRY,
    RISE,
    SEA,
    STONE,
    STRAW,
    TOP,
    XZ,
    H,
    Line,
    position,
    rail,
)
from joinery import SILL, glass, wall


def floors(book: Book, parent: Part, name: str, count: int, *, base: float = TOP) -> Part:
    """Instance a fully editable course at the measured floor pitch."""
    master = book.part(name + "01", (0, base, 0), parent=parent)
    for j in range(1, count):
        book.link(master, name + f"{j + 1:02d}", (0, base + j * H, 0), parent=parent)
    return master


def section(p: Part, plan: Line, dye: str, *, base: float = 0) -> None:
    p.flat(plan, base - 0.033, 0.112, PALE, "Corrugated", SILL, CREAM)
    p.flat(plan, base, 0.034, STONE, "Card", dye, CUT)


def _slice(plan: Line, axis: int, boundary: float, side: int) -> list[XZ]:
    poly = []
    for a, b in zip(plan, (*plan[1:], plan[0])):
        da, db = a[axis] - boundary, b[axis] - boundary
        if da * side >= 0:
            poly.append(a)
        if da * db < 0:
            t = da / (da - db)
            poly.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return poly


def well(
    book: Book,
    parent: Part,
    sheet: Part,
    outline: Line,
    at: XZ,
    dye: str,
    count: int,
    *,
    base: float = TOP,
    run: float = 2.346,
) -> None:
    """Cut a return-stair opening in every intermediate slab and close it at the first landing."""
    x, z = at
    a, b = 0.925, run / 2 + 0.739
    for sign in (-1, 1):
        section(sheet, _slice(outline, 0, x + sign * a, sign), dye)
    middle = _slice(_slice(outline, 0, x - a, 1), 0, x + a, -1)
    for sign in (-1, 1):
        section(sheet, _slice(middle, 1, z + sign * b, sign), dye)
    plug = book.part("FirstLanding", (x, base, z), parent=parent)
    section(plug, [(-a, -b), (a, -b), (a, b), (-a, b)], dye)
    stairs = floors(book, parent, "Dogleg", count - 1, base=base)
    folded_stair(stairs, (x, 0, z), 0, dye, run=run)


def course(p: Part, path: Line, y: float, h: float, depth: float, color: str, *, offset: float = 0) -> None:
    for a, b in itertools.pairwise(path):
        w = position(p, a, b)
        wall(p, 0, y, offset, w + 0.011, h, depth, color, "Card", SILL, STONE)
    p.local()


def ribbon(
    p: Part,
    path: Line,
    trim: str,
    *,
    setback: float = 0.075,
    stool: float = 0.604,
    brow: float = 0.267,
    columns: int = 3,
    seed: int = 0,
    divider: float = 0.144,
    cream: str = CREAM,
) -> None:
    """Recess the glass into a solid perimeter, close all reveals, then add a score and projecting shade."""
    for k, (a, b) in enumerate(itertools.pairwise(path)):
        w = position(p, a, b)
        h = H - 0.141 - stool - brow
        if w <= divider + 0.153 or h < 0.518:
            raise ValueError("A ribbon bay no longer has a pane")
        sill = setback - 0.108
        wall(p, 0, stool * 0.5, sill, w + 0.013, stool + 0.012, 0.289, cream, "Card", CORE, PALE)
        wall(p, 0, H - 0.14 - brow * 0.5, sill + 0.018, w + 0.011, brow + 0.021, 0.286, STONE)
        glass(
            p,
            w - divider + 0.026,
            h + 0.012,
            0,
            stool + h * 0.5,
            setback,
            k + seed,
            columns,
            True,
            timber=trim,
            open_height=0.758,
        )
        wall(p, -w * 0.5, (H - 0.14) / 2, sill - 0.051, divider, H - 0.141, 0.377, CREAM, "Card", SILL, CUT)
        p.slab((0, H - 0.143 - brow + 0.046, sill - 0.069), (w + 0.049, 0.087, 0.234), CUT, "Card", SILL)
        wall(p, 0, 0.129, sill - 0.006, w - divider, 0.018, 0.027, MASONRY, "Kraft", CORE)
    p.local()


def narrow_lights(
    p: Part, path: Line, trim: str, *, slots: int = 2, base: str = STONE, height: float = 1.63
) -> None:
    """Punch alternating paired slit windows between broad stair cheeks."""
    for k, (a, b) in enumerate(itertools.pairwise(path)):
        w = position(p, a, b)
        wall(p, 0, (H - 0.14) / 2, 0.092, w + 0.013, H - 0.137, 0.207, base, "Card", CORE)
        for i in range(slots):
            x = (i - (slots - 1) * 0.5) * min(0.536, 0.8 * w / slots)
            glass(
                p,
                min(0.32, 0.45 * w / slots),
                height,
                x,
                H * 0.505,
                0.007,
                41 * k + i,
                1,
                True,
                timber=trim,
                open_height=0.634,
            )
        wall(p, -w * 0.5, (H - 0.15) * 0.5, -0.018, 0.103, H - 0.14, 0.321, CREAM, "Card", SILL)
        wall(p, 0, 0.118, 0.077, w, 0.024, 0.034, MASONRY, "Kraft")
        wall(p, 0, H - 0.223, 0.077, w, 0.041, 0.052, CUT, "Card")
    p.local()


def veranda(p: Part, path: Line, trim: str, recess: float, *, posts: int = 3, seed: int = 0) -> None:
    ribbon(p, path, trim, setback=recess, columns=3, seed=seed, stool=0.383)
    for a, b in itertools.pairwise(path):
        w = position(p, a, b)
        wall(p, -w * 0.5, (H - 0.147) * 0.5, 0.037, 0.173, H - 0.14, recess + 0.119, STONE, "Card", SILL)
        wall(p, -w * 0.5, (H - 0.147) * 0.5, -0.022, 0.089, H - 0.13, 0.097, CUT, "Card", CORE)
        p.slab((0, 0.028, recess * 0.5), (w + 0.021, 0.047, recess + 0.024), STONE, "Card", MASONRY)
        rail(p, (-w * 0.5 + 0.059, 0.047, 0.114), (w * 0.5 - 0.059, 0.047, 0.114), trim, panels=posts)
        wall(p, 0, 0.142, 0.098, w, 0.201, 0.093, CREAM, "Corrugated")
        wall(p, 0, H - 0.257, 0.071, w + 0.027, 0.227, 0.141, CREAM, "Card", SILL)
    p.local()


def gable(p: Part, a: XZ, b: XZ, trim: str, *, width: float = 0.426, base: str = STONE) -> None:
    """A folded stone end panel divided by two long shadow slots."""
    w = position(p, a, b)
    wall(p, 0, (H - 0.142) * 0.5, 0.147, w + 0.015, H - 0.134, 0.214, base, "Card", CORE)
    for x in (-w * 0.23, w * 0.23):
        glass(p, w * 0.414, width, x, H * 0.548, 0.041, round(x * 14), 2, True, timber=trim, open_height=0)
    for k in (-1, 1):
        wall(p, k * (w * 0.5 - 0.106), H * 0.472, -0.04, 0.214, H - 0.138, 0.38, CREAM)
        wall(p, k * (w * 0.5 - 0.106), H * 0.472, -0.06, 0.018, H - 0.14, 0.03, CORE)
    for k in (0.213, H - 0.331):
        wall(p, 0, k, 0.121, w - 0.317, 0.023, 0.034, MASONRY, "Kraft")
    p.local()


def folded_stair(p: Part, at: P, yaw: float, trim: str, *, width: float = 0.816, run: float = 2.38) -> None:
    """One complete two-run dogleg, viewed from behind glass or through the open stair well."""
    p.local(at, (0, yaw, 0))
    count = ceil(H / (2 * RISE))
    rise = H / (count * 2)
    span = width * 2 + 0.128
    for side in (-1, 1):
        x = (width + 0.093) * 0.5 * side
        z0 = 0.5 * run * side
        base = 0 if side < 0 else H / 2
        poly = []
        for j in range(count):
            z = z0 - side * run * j / count
            y = base + rise * j
            poly.extend(((y, z), (y + rise, z)))
        poly.append((base + H / 2, -z0))
        for (y, z), (yy, zz) in itertools.pairwise(poly):
            if y == yy:
                p.slab(
                    (x, y - 0.019, (z + zz) * 0.5), (width, 0.038, abs(z - zz) + 0.019), CREAM, "Card", SILL
                )
            else:
                p.slab((x, (y + yy) / 2 - 0.016, z), (width, yy - y, 0.026), STONE, "Card", CORE)
        p.beam(
            (x, base - 0.059, z0),
            (x, base + H / 2 - 0.07, -z0),
            0.099,
            trim,
            "Card",
            width * 0.74,
            Vector((1, 0, 0)),
        )
        edge = x - side * (width * 0.5 - 0.043)
        rail(p, (edge, base + rise, z0), (edge, base + H * 0.5, -z0), trim, panels=2)
        p.slab((0, base + H / 2 - 0.056, -z0 - side * 0.334), (span, 0.111, 0.731), PALE, "Corrugated", SILL)
    p.local()


def roof(p: Part, plan: Line, edge: str, *, y: float = 0, gutter: float = 0.208) -> None:
    """Layered cap with an open centre bounded by a raised, scored paper flashing."""
    section(p, plan, edge, base=y)
    p.flat(plan, y + 0.077, 0.092, tint(edge, 0.381), "Kraft", CORE, CREAM)
    closed = [*plan, plan[0]]
    for a, b in itertools.pairwise(closed):
        w = position(p, a, b, y)
        p.slab((0, gutter / 2 + 0.073, 0.08), (w + 0.028, gutter, 0.134), STONE, "Card", SILL)
        p.slab((0, gutter + 0.076, 0.083), (w + 0.048, 0.041, 0.176), CUT, "Card", CORE)
        wall(p, 0, 0.121, -0.002, w + 0.02, 0.034, 0.028, edge)
    p.local()


def skylight(p: Part, at: P, length: float, width: float, dye: str, *, bays: int, yaw: float = 0) -> None:
    """Pitched lantern of opaque woven frame and frosted blue leaves."""
    p.local(at, (0, yaw, 0))
    a, b = length / 2, width / 2
    p.slab((0, 0.143, 0), (length + 0.121, 0.149, width + 0.124), STONE, "Card", MASONRY)
    p.slab((0, 0.247, 0), (length - 0.019, 0.089, width - 0.088), CHARCOAL, "Window", dye)
    for side in (-1, 1):
        z = b * side
        p.panel(
            [(-a, 0.284, z), (-a, 0.63, 0), (a, 0.63, 0), (a, 0.284, z)], (0, -0.029, 0), SEA, "Frost", CREAM
        )
        p.beam((-a, 0.278, z), (a, 0.278, z), 0.064, CUT)
        for k in range(bays + 1):
            x = -a + length * k / bays
            p.beam((x, 0.279, z), (x, 0.628, 0), 0.044, CREAM)
        x = a * side
        p.panel([(x, 0.282, -b), (x, 0.629, 0), (x, 0.282, b)], (-0.037 * side, 0, 0), dye, "Card", CORE)
    p.beam((-a - 0.051, 0.637, 0), (a + 0.051, 0.637, 0), 0.087, STRAW)
    p.local()


def vent(p: Part, at: P, w: float, d: float, height: float, trim: str, *, yaw: float = 0) -> None:
    p.local(at, (0, yaw, 0))
    p.slab((0, height / 2, 0), (w, height, d), CREAM, "Corrugated", STONE)
    wall(p, 0, height * 0.495, -d / 2 - 0.016, w - 0.214, height * 0.76, 0.035, CHARCOAL)
    for k in range(5):
        wall(p, 0, height * (0.208 + k * 0.152), -d / 2 - 0.042, w - 0.244, height * 0.049, 0.071, trim)
    p.slab((0, height + 0.043, 0), (w + 0.127, 0.108, d + 0.118), CUT, "Card", SILL)
    for k in range(8):
        p.slab((0, height + 0.101, d * (k - 3.5) / 8), (w - 0.079, 0.027, 0.024), MASONRY, "Kraft")
    p.local()


def trellis(p: Part, a: XZ, b: XZ, count: int, *, depth: float, height: float = 0.721) -> None:
    width = position(p, a, b)
    for edge in (-1, 1):
        z = edge * depth * 0.5
        p.slab((0, height - 0.043, z), (width, 0.11, 0.085), PALE, "Card", SILL)
        for side in (-1, 1):
            p.slab((side * (width / 2 - 0.09), height / 2, z), (0.103, height, 0.103), STONE, "Card", CORE)
    for j in range(count):
        x = width * ((j + 0.5) / count - 0.5)
        p.slab((x, height + 0.033, 0), (width * 0.472 / count, 0.061, depth + 0.283), CREAM, "Card", SILL)
    p.local()


def stair_end(p: Part, a: XZ, b: XZ, trim: str) -> None:
    """Recessed open landings, broad parapets and twin vertical returns on the river approach."""
    w = position(p, a, b)
    for sign in (-1, 1):
        x = 0.361 * w * sign
        wall(p, x, (H - 0.141) * 0.5, 0.123, 0.281 * w, H - 0.134, 0.211, STONE, "Card", CORE)
        wall(
            p,
            x - sign * w * 0.121,
            (H - 0.143) * 0.5,
            -0.081,
            0.243,
            H - 0.138,
            0.487,
            CREAM,
            "Card",
            MASONRY,
        )
        for dz in (-0.2, 0.2):
            wall(p, x + dz, 0.538, 0.101, 0.029, 1.066, 0.054, MASONRY, "Kraft")
        wall(p, x, 1.152, 0.107, 0.269 * w, 0.019, 0.033, MASONRY, "Kraft")
    opening = 0.427 * w
    wall(p, 0, 0.359, -0.017, opening, 0.72, 0.172, STONE, "Card", SILL)
    wall(p, 0, 2.136, 0.079, opening, 0.481, 0.188, CHARCOAL, "Card", CORE)
    p.slab((0, 0.762, 0.054), (opening + 0.062, 0.096, 0.417), CREAM, "Card", CORE)
    p.slab((0, 1.889, 0.054), (opening + 0.062, 0.071, 0.359), CREAM, "Card", CORE)
    for j in range(7):
        x = (j - 3) * opening / 7
        p.beam((x, 0.797, 0.099), (x, 1.063, 0.099), 0.024, trim)
    p.beam((-opening / 2, 1.07, 0.101), (opening / 2, 1.07, 0.101), 0.048, trim)
    p.local()
