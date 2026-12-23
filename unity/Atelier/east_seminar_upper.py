"""Movable B101 leaf, stable four-storey classroom section and a hand-cut skyline."""

from __future__ import annotations

import itertools
from math import cos, sin, tau

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    KRAFT,
    NAVY,
    PALE,
    SHADOW,
    SUN,
    TEAL,
    Book,
    Part,
)
from east_binding import CHARCOAL, CINNAMON, SEA, STONE, H, divide, position, rail
from east_fronts import (
    course,
    floors,
    folded_stair,
    narrow_lights,
    ribbon,
    roof,
    section,
    skylight,
    trellis,
    vent,
)
from east_seminar_stairs import (
    BUCKRAM,
    EAVE,
    LANDING,
    LEVELS,
    LIMESTONE,
    PAGE,
    RUSSET,
    SANDSTONE,
    SPINE,
)
from garden import CANOPY, LEMON
from joinery import BLUE_GREY, SAND, SILL, glass, wall
from lettering import capitals, mail_plane

_SOUTH = [(-5.154, -3.067), (6.739, -3.067)]
_NORTH = [(6.739, 3.96), (-5.154, 3.96)]
_PLAN = [*_SOUTH, *_NORTH]


def _glazing(p: Part) -> None:
    south = divide(*_SOUTH, 9)
    ribbon(p, south, BUCKRAM, columns=3, stool=0.532, brow=0.321, seed=15, setback=0.188, divider=0.118)
    course(p, south, 0.199, 0.228, 0.251, LIMESTONE, offset=-0.066)
    course(p, south, H - 0.231, 0.098, 0.354, CUT, offset=-0.177)
    for k, (x, z) in enumerate(south):
        wall(p, x, 1.172, z - 0.154, 0.196, H - 0.137, 0.621, CREAM, "Card", SILL)
        wall(p, x, 1.187, z - 0.166, 0.027, 2.299, 0.049, SANDSTONE, "Kraft")
        if k in (0, 9):
            wall(p, x, 1.179, z - 0.179, 0.247, 2.354, 0.668, LIMESTONE, "Card", CORE)
    for sign in (-1, 1):
        if sign == -1:
            side = divide(_NORTH[-1], _SOUTH[0], 5)
        else:
            side = divide(_SOUTH[-1], _NORTH[0], 5)
        for k, (a, b) in enumerate(itertools.pairwise(side)):
            if k in (0, 2, 4):
                narrow_lights(p, [a, b], BLUE_GREY, slots=2, height=1.653)
            else:
                w = position(p, a, b)
                wall(p, 0, 1.179, 0.013, w + 0.043, 2.36, 0.194, LIMESTONE, "Card", SILL)
                for j in range(4):
                    wall(p, 0, 0.426 + j * 0.519, 0.004, w, 0.016, 0.033, SANDSTONE, "Kraft")
                for j in range(3):
                    wall(p, (j - 1) * 0.47, 1.18, -0.007, 0.014, 2.34, 0.037, STONE, "Kraft")
        p.local()
    # Only this recessed skin meets the first public balcony. No duplicate balustrade below.
    walkway = divide((4.447, 2.343), (-5.023, 2.343), 6)
    ribbon(p, walkway, BUCKRAM, setback=0.088, stool=0.447, brow=0.352, columns=3, seed=45)
    for x, z in (walkway[0], walkway[-1]):
        p.slab((x, 1.162, z - 0.016), (0.126, H - 0.141, 0.318), CREAM, "Card", SILL)
    for k in range(9):
        x = -5.044 + k * 1.447
        p.slab((x, 1.163, 3.839), (0.119, 2.361, 0.141), STONE, "Card", SILL)
        p.beam((x, 1.969, 3.836), (x, 2.263, 3.243), 0.092, CUT)
    p.slab((0.811, 2.263, 3.862), (11.716, 0.192, 0.187), PALE, "Card", SILL)
    p.slab((0.807, 2.337, 3.967), (11.748, 0.074, 0.085), BUCKRAM, "Kraft", CORE)


def _slab(p: Part) -> None:
    # A stair opening is cut from the upper three slabs, with a return on every side.
    left, right = 4.613, 6.463
    front, rear = -1.578, 2.244
    for x0, x1, z0, z1 in (
        (-5.154, left, -3.067, 3.96),
        (right, 6.739, -3.067, 3.96),
        (left, right, -3.067, front),
        (left, right, rear, 3.96),
    ):
        section(p, [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], BUCKRAM)
    rail(p, (-4.998, 0.014, 3.811), (6.598, 0.014, 3.811), BUCKRAM, panels=16)
    for x in (-4.998, 6.598):
        rail(p, (x, 0.014, 2.414), (x, 0.014, 3.811), BUCKRAM, panels=2)
    for j in range(8):
        x = -4.321 + j * 1.449
        wall(p, x, 0.381, 3.815, 1.381, 0.51, 0.067, SEA, "Frost", SILL)
        wall(p, x, 0.139, 3.788, 1.402, 0.236, 0.146, CREAM, "Card", SILL)


def _tower(book: Book, upper: Part) -> None:
    p = book.part("LetteredButtress", (0, LANDING, 0), parent=upper)
    high = H * LEVELS
    wall(
        p, -3.362, high * 0.5 + 0.108, -3.61, 1.292, high + 0.536, 0.978, LIMESTONE, "Corrugated", SILL, PALE
    )
    for k in range(4):
        wall(
            p, -3.832 + 0.313 * k, high * 0.5 + 0.108, -3.626, 0.016, high + 0.531, 0.031, SANDSTONE, "Kraft"
        )
    for j in range(18):
        wall(p, -3.36, 0.218 + 0.573 * j, -3.634, 1.283, 0.019, 0.047, SANDSTONE, "Kraft")
    wall(p, -3.362, high - 1.168, -3.689, 1.137, 1.652, 0.111, TEAL, "Card", CORE)
    capitals(p, "B", (-3.362, high - 1.159, -3.771), 1.161, CUT)
    for sign in (-1, 1):
        for h in (high - 1.886, high - 0.461):
            p.oval((-3.362 + sign * 0.492, h, -3.711), 0.042, 0.042, 0.052, GOLD, "Gold", 8)
    # The eastern through-light breaks the rhythm of the teaching windows.
    wall(p, 4.848, high * 0.5 + 0.181, -3.353, 1.362, high + 0.236, 0.887, NAVY, "Card", CORE)
    for i in range(LEVELS):
        glass(p, 1.282, H - 0.287, 4.847, 1.204 + i * H, -3.406, 21 * i, 4, True, timber=TEAL)
        p.slab((4.851, i * H + 0.088, -3.419), (1.402, 0.097, 0.216), CUT, "Card", SILL)
    p.slab((4.862, high + 0.352, -2.849), (1.612, 0.153, 1.473), PALE, "Corrugated", CORE)
    for i, k in enumerate((2, 4, 3, 5)):
        x = -5.154 + (k + 0.5) * (6.739 + 5.154) / 9
        p.slab((x, 0.521 + i * H, -3.146), (0.979, 0.177, 0.263), CINNAMON, "Kraft", CORE)
        for j in range(6):
            q = x + (j - 2.5) * 0.141
            y = i * H + 0.583
            p.blade(
                (q, y, -3.152),
                (q + 0.074 * sin(j), y + 0.154 + 0.076 * cos(j), -3.317),
                (0.081, 0, 0),
                (0, 0.041, -0.026),
                CANOPY[j % 4],
                "Leaf",
            )


def _top(book: Book, upper: Part) -> None:
    p = book.part("RoofNotebooks", (0, EAVE, 0), parent=upper)
    roof(p, _PLAN, CHARCOAL)
    p.slab((0.801, 0.117, 0.442), (11.419, 0.075, 6.431), "839294", "Kraft", CORE)
    for j in range(18):
        x = -4.791 + j * 0.648
        p.slab((x, 0.167, 0.432), (0.038, 0.026, 6.457), SILL, "Kraft", CORE)
    for z in (-2.411, 3.279):
        p.slab((0.821, 0.196, z), (11.31, 0.089, 0.124), CUT, "Card", SAND)
    # A trapezoidal louvred shed occupies the stair shaft, paired lanterns face the south garden.
    vent(p, (5.378, 0.174, 0.167), 1.731, 3.476, 0.983, BUCKRAM, yaw=180)
    for x in (1.755, 3.242):
        vent(p, (x, 0.163, 1.311), 1.227, 1.746, 0.736, BUCKRAM, yaw=180)
    for x in (-3.404, -0.692):
        skylight(p, (x, 0.147, -0.768), 2.156, 1.414, BUCKRAM, bays=4)
    trellis(p, (-4.546, 2.264), (0.589, 2.264), 17, depth=1.421, height=0.812)
    p.slab((1.907, 0.209, -1.842), (3.689, 0.083, 0.853), BUCKRAM, "Card", CORE)
    for k in range(6):
        x = 0.412 + k * 0.581
        p.slab((x, 0.261, -1.844), (0.513, 0.043, 0.723), SEA, "Frost", SILL)


def _wing(book: Book, cover: Part) -> None:
    fold = book.part("Counterfold", PAGE - SPINE, parent=cover)
    upper = book.part("TeachingWing", -PAGE, parent=fold)
    _glazing(floors(book, upper, "TeachingRibbon", LEVELS, base=LANDING))
    _slab(floors(book, upper, "GallerySlab", LEVELS - 1, base=LANDING + H))
    stairs = floors(book, upper, "UpperReturn", LEVELS - 1, base=LANDING + H)
    folded_stair(stairs, (5.538, 0, 0.333), 0, BUCKRAM, run=2.34)
    _tower(book, upper)
    _top(book, upper)


def _daydream(book: Book, lid: Part) -> None:
    """The reference skyline recut around a real eastern staircase opening."""
    p = book.part("DayDream", (-0.283, -0.192, -4.449), (-90, 0, 0), parent=lid)
    wall(p, 0, 0, 0.015, 9.151, 4.714, 0.064, CREAM, "Book", SILL)
    wall(p, 0, 0.043, -0.013, 8.833, 4.326, 0.044, "96dbdc", "Book", CORE)
    p.oval((2.351, 1.041, -0.041), 0.789, 0.789, 0.041, "ffbd54", "Gold", 29)
    p.oval((2.351, 1.041, -0.057), 0.638, 0.638, 0.028, SUN, "Card", 29)
    for j in range(29):
        a = tau * j / 29
        p.beam(
            (2.351 + 0.823 * cos(a), 1.041 + 0.823 * sin(a), -0.048),
            (2.351 + 0.943 * cos(a), 1.041 + 0.943 * sin(a), -0.048),
            0.036,
            PALE,
        )
    for j in range(3):
        points = []
        for k in range(49):
            x = -4.394 + k * 8.788 / 48
            h = 0.256 - j * 0.296 + 0.281 * sin(x * (1.28 + j * 0.36) + j) + 0.212 * cos(x * 3.12 + j * 1.32)
            points.append((x, h))
        p.cut(
            [(-4.394, -1.472), *points, (4.394, -1.472)],
            -0.062 - j * 0.025,
            0.021,
            ("78bca9", "52978c", "287b7b")[j],
            "Torn",
            PALE,
        )
    for x in (-3.613, -1.617, 0.86):
        y = 1.581 + 0.17 * cos(x)
        for j in range(3):
            p.oval(
                (x - 0.247 + j * 0.254, y - 0.104 * abs(j - 1), -0.042 - 0.004 * j),
                0.276,
                0.158 + (j % 2) * 0.145,
                0.024,
                CUT,
                "Book",
                14,
            )
    # The reading hall bends in eleven chords, with separate ribs and limestone end walls.
    for j in range(11):
        x = -3.476 + j * 0.179
        depth = -0.146 - 0.016 * abs(j - 5)
        wall(p, x, -0.257, depth, 0.183, 1.464, 0.047, NAVY, "Card", CORE)
        for k in range(5):
            wall(p, x, -0.832 + k * 0.306, depth - 0.011, 0.187, 0.071, 0.031, CUT)
        wall(p, x, -0.257, depth - 0.017, 0.027, 1.462, 0.036, TEAL)
    for x in (-3.667, -1.459):
        wall(p, x, -0.237, -0.228, 0.349, 1.652, 0.073, CREAM, "Card", KRAFT)
        for k in range(3):
            wall(p, x, -0.549 + k * 0.236, -0.257, 0.156, 0.135, 0.042, SHADOW, "Stationery", CORE)
    p.cut([(-1.229, -0.981), (-0.112, 0.421), (0.904, -0.981)], -0.197, 0.081, BLUE_GREY, "Card", CORE)
    for sign in (-1, 1):
        p.beam((-0.116, 0.43, -0.248), (sign * 0.929 - 0.105, -0.991, -0.248), 0.068, PALE)
        p.cut(
            [
                (2.427, -0.847),
                (2.471, -0.162),
                (2.476 + sign * 1.693, 0.685),
                (2.473 + sign * 1.663, 0.321),
                (2.472 + sign * 0.66, -0.693),
                (2.467 + sign * 0.595, -1.113),
            ],
            -0.249,
            0.083,
            PALE,
            "Card",
            KRAFT,
        )
        p.beam((2.479 + sign * 0.118, -0.148, -0.271), (2.48 + sign * 1.537, 0.577, -0.271), 0.087, TEAL)
    p.beam((-0.111, 0.421, -0.248), (-0.141, -0.984, -0.248), 0.066, CREAM)
    p.beam((-0.688, -0.419, -0.231), (0.493, -0.419, -0.231), 0.049, "b1e5dd")
    wall(p, 2.459, -0.491, -0.297, 0.784, 0.768, 0.101, RUSSET, "Card", CORE)
    for j in range(16):
        x = -4.132 + j * 0.549
        r = 0.176 + 0.228 * abs(cos(j * 2.18))
        y = -1.148 + 0.164 * abs(cos(j * 2.18))
        p.beam((x, -1.548, -0.311), (x, y, -0.311), 0.052, SHADOW)
        for i in range(3):
            p.oval(
                (x + 0.142 * (i - 1), y - 0.124 * abs(i - 1), -0.335 - 0.026 * i),
                r * 0.665,
                r * 0.88,
                0.042,
                (CANOPY if j % 3 else LEMON)[i + 1],
                "Origami",
                9,
                edge=CORE,
            )
    p.beam((-4.407, -1.533, -0.396), (4.395, -1.533, -0.396), 0.094, TEAL)
    for k in range(13):
        x = (k - 6) * 0.617
        p.beam(
            (x - 0.162, -1.799 + 0.031 * sin(k), -0.067),
            (x + 0.206, -1.799 + 0.031 * sin(k), -0.067),
            0.032,
            CUT,
            "Book",
        )
    for x in (-4.218, 4.218):
        for y in (-1.898, 1.941):
            p.oval((x, y, -0.097), 0.078, 0.078, 0.057, GOLD, "Gold", 10)
    mail_plane(p, (0.016, 1.067, -0.128), 0.873, PALE)


def cassette(book: Book) -> Part:
    lid = book.part("ClassCover", SPINE)
    p = book.part("HingedCeiling", -SPINE, parent=lid)
    # Keep the eastern flight free over its entire run, including the upper step and landing.
    for a, b, c, d in (
        (-5.066, 4.517, -3.112, 2.149),
        (4.517, 6.662, -3.112, -1.743),
        (6.468, 6.662, -1.743, 2.149),
    ):
        p.slab(
            ((a + b) / 2, LANDING - 0.087, (c + d) / 2),
            (b - a, 0.169, d - c),
            PALE,
            "Corrugated",
            CORE,
            CREAM,
        )
        p.slab(((a + b) / 2, LANDING - 0.007, (c + d) / 2), (b - a, 0.024, d - c), CUT, "Card", SILL)
    fixed = book.part("RivetBar")
    for k in range(12):
        x = -4.971 + k * 0.97
        fixed.rod(
            (x, LANDING, SPINE.z), (x + 0.948, LANDING, SPINE.z), 0.074, CORE if k % 2 else GOLD, "Gold", 8
        )
        p.rod((x, LANDING, PAGE.z), (x + 0.941, LANDING, PAGE.z), 0.05, TEAL if k % 2 else CORE, "Kraft", 7)
    fixed.slab((-0.275, LANDING - 0.093, 2.288), (9.573, 0.163, 0.301), CREAM, "Card", CORE)
    for x in (-4.935, 4.419, 6.568):
        p.slab((x, LANDING - 0.051, 3.071), (0.145, 0.085, 1.86), TEAL, "Kraft", SILL)
        p.slab((x, LANDING - 0.011, 3.071), (0.041, 0.027, 1.863), GOLD, "Gold")
    _daydream(book, lid)
    _wing(book, lid)
    return lid
