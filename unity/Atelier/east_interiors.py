"""Plywood seating, raised galleries and small printed exhibits for east-campus halls."""

from __future__ import annotations

from math import cos, sin, tau

from craft import CORE, CREAM, CUT, GOLD, PALE, RED, Book, P, Part, Vector, tint, turn
from east_binding import (
    CHARCOAL,
    CHESTNUT,
    CINNAMON,
    DESK,
    FLOOR,
    JADE,
    LIME,
    MASONRY,
    RAIL,
    RISE,
    SEAT,
    STONE,
    STRAW,
    TIDAL,
    TREAD,
    XZ,
    rail,
)
from joinery import SILL, SPINES, wall


def table(
    book: Book, p: Part, at: XZ, width: float, depth: float, dye: str, *, yaw: float = 0, base: float = FLOOR
) -> None:
    a, b = width / 2, depth / 2
    p.local((at[0], base, at[1]), (0, yaw, 0))
    top = [(-a, -b + 0.09), (-a + 0.09, -b), (a - 0.075, -b), (a, -b + 0.06), (a, b), (-a, b)]
    p.flat(top, DESK - 0.019, 0.097, CINNAMON, "Kraft", CHESTNUT)
    p.flat(top, DESK, 0.024, STRAW, "Kraft", CORE)
    p.slab((0, DESK - 0.149, b - 0.127), (width - 0.141, 0.162, 0.072), dye, "Card", MASONRY)
    for side in (-1, 1):
        x = side * (a - 0.114)
        p.stroke(
            [
                (x, DESK - 0.063, -b + 0.126),
                (x, 0.039, -b + 0.091),
                (x, 0.039, b - 0.091),
                (x, DESK - 0.063, b - 0.126),
            ],
            0.071,
            dye,
        )
        p.beam((x, 0.301, -b + 0.097), (x, 0.301, b - 0.097), 0.038, dye)
        for sign in (-1, 1):
            p.disc((x, 0.092, sign * (b - 0.097)), 0.058, 0.083, CHARCOAL, n=7)
            p.disc((x, DESK + 0.005, sign * (b - 0.097)), 0.026, 0.007, CHESTNUT, n=6)
    p.local()
    book.block((at[0], base, at[1]), width, depth, DESK, yaw, "Table")


def chair(book: Book, p: Part, at: XZ, dye: str, *, yaw: float = 0, base: float = FLOOR) -> None:
    """A bent seat faces local +Z, with a separate paper back edge."""
    p.local((at[0], base, at[1]), (0, yaw, 0))
    shape = [
        (-0.264, -0.217),
        (0.264, -0.217),
        (0.264, 0.183),
        (0.213, 0.247),
        (-0.213, 0.247),
        (-0.264, 0.183),
    ]
    p.flat(shape, SEAT, 0.081, tint(dye, 0.169), "Card", CORE, CHESTNUT)
    for side in (-1, 1):
        x = side * 0.211
        p.stroke(
            [
                (x, SEAT - 0.025, 0.142),
                (x, 0.028, 0.187),
                (x, 0.028, -0.208),
                (x, SEAT, -0.177),
                (x, SEAT + 0.512, -0.27),
            ],
            0.046,
            CHARCOAL,
        )
    p.panel(
        [
            (-0.25, SEAT + 0.217, -0.213),
            (0.25, SEAT + 0.217, -0.213),
            (0.29, SEAT + 0.506, -0.269),
            (-0.29, SEAT + 0.506, -0.269),
        ],
        (0, 0, -0.053),
        dye,
        "Kraft",
        SILL,
        dye,
    )
    p.slab((0, SEAT + 0.458, -0.313), (0.434, 0.018, 0.019), STRAW, "Kraft")
    for side in (-1, 1):
        p.oval((side * 0.197, SEAT + 0.347, -0.309), 0.019, 0.019, 0.029, GOLD, "Gold", 6)
    p.local()
    book.block((at[0], base, at[1]), 0.559, 0.558, SEAT + 0.5, yaw, "Seat")


def stack(p: Part, at: P, count: int, seed: int, *, yaw: float = 0) -> None:
    for j in range(count):
        p.local((at[0], at[1] + j * 0.064, at[2]), (0, yaw + 5 * ((j * 7) % 3), 0))
        c = SPINES[(seed + j) % len(SPINES)]
        p.slab((0, 0.027, 0), (0.417, 0.052, 0.316), CREAM, "Book", PALE)
        p.slab((0, 0.057, 0.004), (0.439, 0.014, 0.334), c, "Book", CORE)
        p.slab((-0.203, 0.026, 0), (0.024, 0.057, 0.322), c, "Kraft", c)
        p.slab((0.051, 0.067, 0.044), (0.176, 0.008, 0.061), CUT, "Stationery")
    p.local()


def note(p: Part, at: P, width: float, height: float, color: str, *, roll: float = 0) -> None:
    p.local(at, (0, 0, roll))
    a, b = width / 2, height / 2
    p.cut([(-a, -b), (a, -b), (a, b * 0.51), (0.529 * a, b), (-a, b)], 0, 0.019, color, "Book", CORE)
    p.cut([(a, b * 0.51), (0.529 * a, b), (0.529 * a, b * 0.51)], -0.012, 0.018, STRAW, "Origami", SILL)
    for j, factor in enumerate((0.435, 0.73, 0.622, 0.56, 0.689)):
        ink = RED if j == 0 else CHARCOAL
        wall(
            p,
            (factor - 0.739) * a,
            (0.25 - 0.119 * j) * height,
            -0.008,
            width * factor,
            height * 0.029,
            0.011,
            ink,
            "Stationery",
            ink,
            ink,
        )
    p.oval((-0.189 * width, height * 0.401, -0.028), 0.031, 0.031, 0.044, RED, "Card", 7)
    p.local()


def gallery(
    book: Book,
    p: Part,
    x: float,
    z: float,
    width: float,
    length: float,
    dye: str,
    *,
    yaw: float = 0,
    rear_rail: bool = True,
) -> float:
    """Four scored steps join a low viewing deck. A screen may replace the rear guard."""
    n = 4
    height = RISE * n
    base = Vector((x, FLOOR, z))
    rot = turn(0, yaw, 0)
    a, b = width * 0.5, length * 0.5
    p.local(base, (0, yaw, 0))
    p.slab((0, height * 0.5, 0), (width, height, length), STONE, "Corrugated", MASONRY)
    p.slab((0, height - 0.021, 0), (width + 0.039, 0.048, length + 0.032), PALE, "Kraft", SILL)
    book.block(base, width, length, height, yaw, "Deck")
    for i in range(n):
        dz = -b - (n - i - 0.5) * TREAD
        high = (i + 1) * RISE
        p.slab((0, high / 2, dz), (width, high, TREAD), CUT, "Card", MASONRY)
        p.slab((0, high - 0.018, dz - 0.021), (width + 0.027, 0.039, TREAD + 0.027), CREAM, "Card", SILL)
        p.slab((0, high + 0.006, dz - 0.109), (width - 0.132, 0.011, 0.017), dye)
        book.block(base + rot @ Vector((0, 0, dz)), width, TREAD, high, yaw, "Deck")
    for side in (-1, 1):
        dx = side * (a - 0.046)
        rail(p, (dx, height, -b), (dx, height, b), dye, panels=2)
        rail(p, (dx, RISE, -b - n * TREAD), (dx, height, -b), dye, panels=2)
        book.block(
            base + rot @ Vector((dx, 0, -0.5 * n * TREAD)),
            0.087,
            length + n * TREAD,
            height + RAIL,
            yaw,
            "Rail",
        )
    if rear_rail:
        rail(p, (-a, height, b - 0.032), (a, height, b - 0.032), dye, panels=3)
        book.block(base + rot @ Vector((0, 0, b - 0.032)), width, 0.078, height + RAIL, yaw, "Rail")
    p.local()
    return FLOOR + height


def planter(book: Book, p: Part, at: XZ, seed: int, *, base: float = FLOOR) -> None:
    x, z = at
    p.rod((x, base, z), (x, base + 0.406, z), 0.156, CINNAMON, "Kraft", 8, 0.273)
    p.disc((x, base + 0.418, z), 0.282, 0.087, STRAW, "Kraft", 8, edge=CHESTNUT)
    p.disc((x, base + 0.429, z), 0.235, 0.027, CHESTNUT, "Kraft", 8)
    for k in range(11):
        angle = (k + seed) * tau * 0.38196
        dx, dz = cos(angle), sin(angle)
        length = 0.251 + 0.123 * (k % 3)
        stem = Vector((x, base + 0.431, z))
        point = stem + Vector((dx * length, 0.44 + 0.127 * ((k * 3) % 5), dz * length))
        p.blade(
            stem,
            point,
            (-dz * 0.134, 0, dx * 0.134),
            (0, 0.164, 0),
            (JADE, LIME, TIDAL, "73ab69")[k % 4],
            "Leaf",
            vein=k % 3 == 0,
        )
    book.block((x, base, z), 0.49, 0.49, 0.607, role="Planter")


def stand(book: Book, p: Part, at: XZ, width: float, height: float, dye: str, *, base: float = FLOOR) -> None:
    x, z = at
    p.local((x, base, z))
    p.slab((0, 0.071, 0), (width, 0.14, 0.69), CHESTNUT, "Kraft", CORE)
    p.cut(
        [
            (-0.415 * width, 0.125),
            (0.415 * width, 0.125),
            (0.353 * width, height - 0.038),
            (-0.353 * width, height - 0.038),
        ],
        -0.281,
        0.551,
        dye,
        "Card",
        MASONRY,
        STONE,
    )
    for j in range(6):
        q = (j - 2.5) * width * 0.112
        wall(p, q, height / 2, -0.296, 0.029, height * 0.62, 0.021, STRAW, "Kraft")
    p.slab((0, height - 0.045, 0), (width, 0.091, 0.742), CUT, "Card", STRAW)
    p.local()
    book.block((x, base, z), width, 0.72, height, role="Table")
