"""The original chalk chapter at a measured height, with articulated books and one letter desk."""

from __future__ import annotations

from math import cos, radians, sin

import teaching
from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    KRAFT,
    MINT,
    NAVY,
    PALE,
    RED,
    ROSE,
    SHADOW,
    SUN,
    TEAL,
    Book,
    Part,
    Vector,
)
from east_binding import CHARCOAL, DESK, SEAT, STONE
from east_interiors import note
from east_seminar_stairs import BUCKRAM, CELADON, LECTURE, SANDSTONE, WOOD
from fixtures import open_book
from joinery import SAND, SILL, SPINES, wall
from lettering import capitals, mail_plane

_DESKS = [
    (-2.424, -1.643, 3),
    (-1.174, -1.646, -2),
    (1.183, -1.668, 2),
    (2.437, -1.698, -4),
    # Leave a clear return along the wall as well as a centre aisle.
    (-2.212, 0.948, -3),
    (-0.941, 0.923, 0),
    (1.193, 0.904, 1),
    (2.456, 0.924, -2),
]
_BOOKS = (0, 3, 5, 6)


def _desk(p: Part, n: int) -> None:
    """A slotted desk with a thin storage cubby and a loose pencil."""
    p.flat(
        [
            (-0.532, -0.319),
            (-0.602, -0.239),
            (-0.602, 0.276),
            (0.602, 0.276),
            (0.602, -0.238),
            (0.539, -0.319),
        ],
        DESK - 0.017,
        0.072,
        WOOD,
        "Kraft",
        SHADOW,
        SAND,
    )
    p.flat(
        [
            (-0.513, -0.281),
            (-0.562, -0.216),
            (-0.562, 0.248),
            (0.562, 0.248),
            (0.562, -0.216),
            (0.513, -0.281),
        ],
        DESK,
        0.023,
        "e5a366",
        "Kraft",
        CORE,
    )
    p.slab((0, DESK - 0.239, 0.023), (1.071, 0.041, 0.413), SILL, "Kraft", KRAFT)
    for side in (-1, 1):
        x = 0.478 * side
        p.slab((side * 0.51, DESK - 0.161, 0.051), (0.053, 0.153, 0.403), SANDSTONE, "Kraft", KRAFT)
        p.stroke(
            [
                (x, DESK - 0.068, -0.149),
                (x, 0.035, -0.219),
                (x, 0.035, 0.196),
                (0.463 * side, DESK - 0.076, 0.131),
            ],
            0.047,
            BUCKRAM,
        )
        p.beam((x, 0.258, -0.18), (x, 0.258, 0.167), 0.044, TEAL)
        p.disc((x, DESK + 0.004, 0.178), 0.019, 0.008, SHADOW, "Kraft", 6)
    p.beam((-0.475, 0.232, 0.166), (0.475, 0.232, 0.166), 0.042, TEAL)
    for j in range(n % 3):
        p.local((-0.156 + j * 0.038, DESK - 0.197 + j * 0.062, -0.025), (0, 17 * j - 7, 0))
        p.slab((0, 0, 0), (0.47, 0.042, 0.36), CREAM, "Book", PALE)
        p.slab((0, 0.029, 0.003), (0.488, 0.017, 0.377), SPINES[(j + n + 1) % 9], "Book", SHADOW)
    p.local()
    p.rod(
        (-0.45, DESK + 0.032, -0.18),
        (-0.455, DESK + 0.032, 0.115),
        0.031,
        ("e05642", "edc249", TEAL)[n % 3],
        n=6,
    )
    p.rod((-0.455, DESK + 0.032, 0.109), (-0.455, DESK + 0.032, 0.184), 0.031, CORE, n=6, top=0.002)
    p.rod((-0.451, DESK + 0.032, -0.182), (-0.451, DESK + 0.032, -0.203), 0.033, GOLD, "Gold", 6)
    p.rod((-0.451, DESK + 0.032, -0.203), (-0.451, DESK + 0.032, -0.237), 0.031, ROSE, "Card", 6)
    p.slab((0.389, DESK + 0.004, 0.221), (0.191, 0.009, 0.038), PALE, "Stationery")
    wall(p, 0.42, DESK - 0.047, -0.326, 0.136, 0.051, 0.011, BUCKRAM, "Kraft", CORE)
    capitals(p, str(n + 1), (0.422, DESK - 0.046, -0.336), 0.034, CREAM)


def _chair(p: Part) -> None:
    p.slab((0, SEAT - 0.048, 0), (0.621, 0.078, 0.383), "b77143", "Kraft", SHADOW)
    p.slab((0, SEAT - 0.009, 0.013), (0.592, 0.019, 0.338), WOOD, "Kraft", CORE)
    for x in (-0.183, 0.183):
        for z in (-0.127, 0.127):
            p.beam((x, SEAT - 0.046, z), (x * 1.221, 0.013, z * 1.287), 0.049, NAVY)
        p.beam((x, SEAT - 0.026, -0.147), (x, SEAT + 0.477, -0.209), 0.043, TEAL)
    for j in range(2):
        y = SEAT + 0.218 + 0.151 * j
        z = -0.221 - 0.017 * j
        wall(p, 0, y, z, 0.613, 0.125, 0.057, "cf8344", "Kraft", CORE)
        for dx in (-0.184, 0.184):
            p.oval((dx, y, z - 0.017), 0.022, 0.022, 0.027, GOLD, "Gold", 6)


def _book(book: Book, base: Part, i: int) -> None:
    text = book.part(f"Text{i}", (0.084, DESK + 0.005, -0.014), (0, i * 4 - 12, 0), parent=base)
    open_book(text, 0.697, SPINES[i], True)
    for k in range(6):
        # Runtime resets six 0.055-wide scores to an arc on the first frame.
        page = book.part(f"Leaf{i}_{k}", (0.055 * k, 0.103, 0), parent=text)
        page.slab((0.0275, 0.002, 0), (0.055, 0.009, 0.457), CUT, "Book", CORE, PALE)
        if k in (1, 2, 3, 4):
            for j in range(6):
                if k == 4 and j % 2:
                    continue
                page.slab(
                    (0.027, 0.008, 0.148 - 0.054 * j),
                    (0.054, 0.004, 0.008),
                    TEAL if j < 5 else RED,
                    "Book",
                    TEAL,
                )
        if k == 5:
            page.flat([(0.012, 0.206), (0.052, 0.153), (0.052, 0.206)], 0.012, 0.006, ROSE, "Origami", CORE)


def _pad(book: Book, base: Part, i: int) -> None:
    p = book.part(f"Pad{i}", (-0.094, DESK + 0.019, 0.032), (0, -9 + i, 0), parent=base)
    p.slab((0, 0.015, 0), (0.494, 0.064, 0.396), PALE, "Book", CORE)
    p.slab((0, 0.057, 0), (0.52, 0.026, 0.408), SPINES[i], "Book", KRAFT)
    p.slab((-0.237, 0.029, 0), (0.031, 0.084, 0.419), TEAL, "Kraft", SHADOW)
    p.slab((0.035, 0.081, 0.093), (0.291, 0.011, 0.081), PALE, "Stationery")
    for j in range(5):
        p.rod(
            (0.347, 0.006, -0.175 + j * 0.061), (0.347, 0.03, -0.175 + j * 0.061), 0.017, BUCKRAM, "Card", 6
        )
    if i == 2:
        # A little addressed envelope sits on the front desk, directly below the task.
        p.local((0.078, 0.099, -0.057), (90, 0, -6))
        wall(p, 0, 0, 0, 0.332, 0.178, 0.027, CUT, "Stationery", SILL)
        p.cut([(-0.164, 0.091), (0.164, 0.091), (0, -0.037)], -0.012, 0.021, STONE, "Book", CORE)
        p.oval((0, -0.024, -0.029), 0.035, 0.035, 0.036, RED, "Kraft", 9)
        p.oval((0, -0.026, -0.035), 0.018, 0.018, 0.023, GOLD, "Gold", 7)


def _catalogue(book: Book) -> None:
    for i, (x, z, yaw) in enumerate(_DESKS):
        base = book.part(f"Bench{i}", (x, LECTURE, z), (0, yaw, 0))
        _desk(base, i)
        book.block((x, LECTURE, z - 0.018), 1.193, 0.603, DESK, yaw, "Table")
        theta = radians(yaw)
        u, v = x - 0.596 * sin(theta), z - 0.596 * cos(theta)
        spin = yaw - 3 + (i % 4) * 2
        _chair(book.part(f"StudentSeat{i}", (u, LECTURE, v), (0, spin, 0)))
        book.block((u, LECTURE, v - 0.016), 0.612, 0.442, SEAT + 0.475, spin, "Seat")
        if i in _BOOKS:
            _book(book, base, i)
        else:
            _pad(book, base, i)


def _instructor(book: Book) -> None:
    p = book.part("Lectern", (1.713, LECTURE, 1.737))
    p.slab((0, 0.092, 0), (1.153, 0.171, 0.467), SAND, "Card", SHADOW)
    p.cut(
        [(-0.508, 0.129), (-0.425, 0.901), (0.418, 0.901), (0.498, 0.133)],
        -0.201,
        0.373,
        WOOD,
        "Kraft",
        SAND,
        CORE,
    )
    p.slab((0, 0.894, 0), (1.202, 0.114, 0.509), PALE, "Kraft", WOOD)
    p.slab((0, 0.944, -0.226), (1.196, 0.093, 0.048), TEAL, "Card", CORE)
    p.local((0.113, 0.959, 0.023), (0, 165, 0))
    open_book(p, 0.608, TEAL)
    p.local()
    mail_plane(p, (0, 0.572, -0.243), 0.374, PALE)
    p.rod((-0.441, 0.936, 0.073), (-0.436, 1.168, 0.073), 0.023, NAVY, n=6)
    p.rod((-0.436, 1.168, 0.073), (-0.309, 1.234, 0.162), 0.037, CHARCOAL, n=7)
    book.block((1.713, LECTURE, 1.737), 1.192, 0.515, 1, role="Table")
    p = book.part("ReadingList", (-4.367, LECTURE, 2.016))
    wall(p, 0, 1.512, -0.021, 1.212, 1.516, 0.151, TEAL, "Card", SHADOW, CELADON)
    wall(p, 0, 1.511, -0.033, 1.131, 1.399, 0.041, "eaba8d", "Kraft", KRAFT)
    wall(p, 0, 2.435, -0.055, 1.196, 0.371, 0.159, CREAM, "Corrugated", SILL)
    for i in range(5):
        x = (i % 2 - 0.5) * 0.465
        y = 1.94 - i // 2 * 0.431
        note(
            p,
            (x, y, -0.053 - i * 0.023),
            0.362,
            0.406,
            (CUT, "f7c963", CREAM, ROSE, MINT)[i],
            roll=-17 + 9 * i,
        )
    for x in (-0.538, 0.538):
        p.beam((x, 0.056, 0.041), (x, 0.889, 0.041), 0.067, BUCKRAM)
        p.slab((x, 0.055, 0.028), (0.138, 0.127, 0.334), NAVY, "Card", CORE)
    book.block((-4.367, LECTURE, 2.016), 1.218, 0.251, 2.601)


def writing_surfaces(book: Book) -> None:
    # Preserve the numbered wall. The tray projects beyond the board only at wrist height.
    book.block((.196, LECTURE, 2.259), 7.802, .172, 3.122)
    book.part("Wall_Blackboard", (-.211, LECTURE+.6005, 2.14),
              role="Wall", extents=(6.25, 2.267, .084, 0))
    book.part("Wall_ChalkTray", (-.211, LECTURE+.6625, 2.043),
              role="Wall", extents=(6.26, .103, .337, 0))
    book.part("Wall_Timetable", (3.486, LECTURE+1.0975, 2.139),
              role="Wall", extents=(1.006, 1.461, .083, 0))


def _chalk(book: Book) -> None:
    # Reuse the original artwork and interaction hierarchy. Move only its unparented datum.
    first = len(book.parts)
    teaching.blackboard(book)
    p = book.parts[first]
    if p.name != "Blackboard" or p.parent is not None:
        raise ValueError("Unexpected chalk hierarchy")
    p.matrix.translation = Vector((0, LECTURE, 2.289))
    # Replace the worn timetable insert with a clean sheet, one class per cell.
    wall(p, 3.486, 1.695, -0.171, 0.846, 1.079, 0.017, CUT, "Stationery", CORE)
    for j in range(6):
        wall(p, 3.108 + 0.151 * j, 1.691, -0.176, 0.012, 1.011, 0.008, TEAL, "Stationery")
    for k in range(7):
        wall(p, 3.487, 1.183 + k * 0.169, -0.176, 0.757, 0.009, 0.008, TEAL, "Stationery")
    for k, cell in enumerate((0, 8, 2, 5, 17, 29, 10, 24, 21, 4, 19, 6, 18)):
        x = 3.184 + (cell % 5) * 0.151
        y = 1.274 + (cell // 5) * 0.169
        wall(p, x, y, -0.182, 0.126, 0.118, 0.009, (SUN, ROSE, CELADON)[k % 3], "Book", CORE)
    for j in range(4):
        x = -2.212 + j * 1.427
        p.oval((x, 0.657, -0.325), 0.032, 0.032, 0.073, GOLD, "Gold", 6)
    for sign in (-1, 1):
        x = -0.211 + 3.052 * sign
        for y in (0.65, 2.806):
            p.oval((x, y, -0.181), 0.038, 0.038, 0.048, GOLD, "Gold", 7)
    writing_surfaces(book)


def classroom(book: Book) -> None:
    _catalogue(book)
    _instructor(book)
    _chalk(book)
