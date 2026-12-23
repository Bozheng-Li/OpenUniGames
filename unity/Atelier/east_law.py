"""F: a riverside double setback, dark west stair and two suspended paper pans."""

from __future__ import annotations

import itertools
from math import cos, sin, tau

from craft import CORE, CREAM, CUT, GOLD, PALE, RED, Book, Part
from east_binding import (
    CHARCOAL,
    CHESTNUT,
    CINNAMON,
    DESK,
    FLOOR,
    JADE,
    LIME,
    STONE,
    STRAW,
    TIDAL,
    TOP,
    H,
    Survey,
    binding,
    counterfold,
    divide,
    letter,
    outside,
    piers,
    portals,
    rail,
)
from east_endpapers import plate
from east_fronts import (
    course,
    floors,
    gable,
    narrow_lights,
    ribbon,
    roof,
    section,
    skylight,
    trellis,
    vent,
    well,
)
from east_interiors import chair, gallery, planter, stack, stand, table
from fixtures import open_book
from joinery import SILL, glass, wall

_TOWER = "283b55"
_FELT = "833c46"
_OAK = "925333"
_BASE = [
    (-6.508, -3.109),
    (-4.089, -3.109),
    (-4.089, -2.853),
    (3.038, -2.853),
    (3.038, 3.183),
    (-6.508, 3.183),
]
_MEZZANINE = [(3.038, -2.853), (4.767, -2.853), (4.767, 3.183), (3.038, 3.183)]
_TERRACE = [(4.767, -2.853), (5.483, -2.853), (6.52, -1.821), (6.52, 2.393), (5.724, 3.183), (4.767, 3.183)]


def _setbacks(book: Book, s: Survey, cover: Part) -> None:
    inner = floors(book, cover, "MootWing", s.floors - 1)
    section(inner, _MEZZANINE, _FELT)
    ribbon(inner, _MEZZANINE[:2], _TOWER, columns=3, seed=4, stool=0.686, brow=0.336)
    narrow_lights(inner, _MEZZANINE[2:], _TOWER)
    tip = floors(book, cover, "CanalSeats", s.floors - 2)
    section(tip, _TERRACE, _FELT)
    narrow_lights(tip, _TERRACE[:2], _TOWER, slots=1)
    ribbon(tip, _TERRACE[1:3], _TOWER, columns=2, stool=0.33, brow=0.208, seed=7)
    ribbon(
        tip, divide(_TERRACE[2], _TERRACE[3], 3), _TOWER, columns=2, stool=0.552, brow=0.431, setback=0.077
    )
    narrow_lights(tip, _TERRACE[3:], _TOWER, slots=1)
    fourth = book.part("UpperSetback", (0, TOP + H * (s.floors - 2), 0), parent=cover)
    gable(fourth, _MEZZANINE[1], _MEZZANINE[2], _TOWER, width=0.849)
    fifth = book.part("UpperRiverside", (0, TOP + H * (s.floors - 1), 0), parent=cover)
    ribbon(fifth, divide(_BASE[3], _BASE[4], 3), _TOWER, columns=3, stool=0.521, brow=0.264, seed=19)
    for landing, plan, x in ((fourth, _TERRACE, 5.676), (fifth, _MEZZANINE, 3.877)):
        roof(landing, plan, _TOWER, gutter=0.123)
        for a, b in itertools.pairwise(plan):
            rail(landing, (a[0], 0.171, a[1]), (b[0], 0.171, b[1]), _TOWER, h=0.891, panels=2)
        for k in range(5):
            z = -1.835 + k * 0.884
            landing.slab((x, 0.113, z), (0.918, 0.046, 0.776), PALE, "Kraft", CORE)
        for z in (-1.328, 0.176, 1.682):
            landing.slab((x + 0.279, 0.278, z), (0.414, 0.369, 1.227), STONE, "Corrugated", CINNAMON)
            for j in range(7):
                high = 0.661 + 0.171 * sin(j * 0.993) ** 2
                landing.rod(
                    (x + 0.272, 0.417, z - 0.473 + 0.156 * j),
                    (x + 0.272, high, z - 0.473 + 0.156 * j),
                    0.131,
                    LIME if (round(z) + j) % 3 else JADE,
                    "Leaf",
                    6,
                    0.062,
                )


def _upper(book: Book, s: Survey, cover: Part) -> None:
    p = floors(book, cover, "LegalColonnade", s.floors)
    well(book, cover, p, _BASE, (-5.264, 0.055), _TOWER, s.floors)
    # A full-height shaded stair behind a deep translucent outer fold.
    for x in (-6.366, -4.231):
        wall(p, x, 1.152, -3.271, 0.297, 2.41, 0.624, _TOWER, "Corrugated", _TOWER)
        wall(p, x, 1.16, -3.292, 0.032, 2.235, 0.031, STRAW, "Gold")
    wall(p, -5.299, 0.254, -3.207, 1.894, 0.517, 0.292, _TOWER, "Card", _TOWER)
    wall(p, -5.299, 2.157, -3.207, 1.892, 0.469, 0.292, _TOWER, "Card", _TOWER)
    for x in (-5.962, -4.648):
        glass(p, 0.611, 1.551, x, 1.211, -3.156, 13, 1, True, timber=CHARCOAL)
    rail(p, (-5.664, 0.324, -3.098), (-4.953, 0.324, -3.098), _TOWER, h=0.598, panels=2)
    narrow_lights(p, divide(_BASE[-1], _BASE[0], 3), _TOWER, slots=2)
    front = divide(_BASE[2], _BASE[3], 4)
    ribbon(p, front, _TOWER, columns=3, seed=3, stool=0.681, brow=0.329)
    course(p, front, 0.378, 0.111, 0.149, CUT, offset=-0.117)
    for x, z in front:
        wall(p, x, H * 0.446, z - 0.114, 0.127, H - 0.177, 0.312, PALE, "Kraft", SILL)
        wall(p, x + 0.084, H * 0.482, z - 0.137, 0.076, H - 0.096, 0.382, CREAM, "Card", CORE)
    ribbon(p, divide(_BASE[4], _BASE[5], 5), _FELT, columns=3, seed=15, stool=0.585, brow=0.316)
    _setbacks(book, s, cover)
    y = TOP + H * s.floors
    cap = book.part("WestSkylight", (0, y, 0), parent=cover)
    roof(cap, _BASE, CHARCOAL)
    skylight(cap, (-5.172, 0, 0.203), 4.503, 1.825, _TOWER, yaw=90, bays=5)
    vent(cap, (-1.503, 0.071, 1.954), 2.652, 1.211, 0.786, _TOWER)
    trellis(cap, (-3.488, -0.468), (2.624, -0.468), 10, depth=2.73, height=0.936)
    for side in (-1, 1):
        x = -5.291 + side * 1.081
        cap.slab((x, 0.419, -2.989), (0.301, 0.93, 0.379), _TOWER, "Card", CHARCOAL)
    cap.slab((-5.294, 0.892, -2.983), (2.441, 0.131, 0.454), CUT, "Card", CORE)
    frame = book.part("SealOfTheCourt", parent=cover)
    wall(frame, -5.312, y - 1.271, -3.269, 1.901, 2.774, 0.158, _TOWER, "Card", CHARCOAL)
    letter(frame, "F", (-5.315, y - 1.206, -3.311), _FELT, size=1.424)
    # A narrow copper lip carries the front of the cantilevered canopy.
    frame.flat(
        [
            (-2.514, -2.736),
            (-2.514, -4.152),
            (-2.012, -4.791),
            (2.012, -4.791),
            (2.514, -4.152),
            (2.514, -2.736),
        ],
        TOP + 0.143,
        0.144,
        CREAM,
        "Corrugated",
        CORE,
    )
    for k in range(11):
        x = -0.5 * 4.049 + k * 0.405
        frame.slab((x, TOP + 0.167, -3.797), (0.239, 0.062, 1.807), _FELT, "Card", _OAK)
    frame.slab((0, TOP + 0.074, -4.814), (4.011, 0.166, 0.053), STRAW, "Gold", CHESTNUT)
    for x in (-2.094, 2.094):
        frame.beam((x, TOP + 0.073, -4.581), (x, TOP + 0.663, -2.826), 0.058, _TOWER)


def _balance(book: Book, p: Part) -> None:
    x, z = 2.384, 1.015
    y = FLOOR + DESK + 1.105
    stand(book, p, (x, z), 1.911, DESK, _FELT)
    p.disc((x, FLOOR + DESK + 0.117, z), 0.352, 0.117, _TOWER, "Kraft", 12, edge=STRAW)
    p.disc((x, FLOOR + DESK + 0.169, z), 0.276, 0.06, GOLD, "Gold", 12, edge=CHESTNUT)
    p.rod((x, FLOOR + DESK + 0.159, z), (x, y + 0.14, z), 0.087, _TOWER, "Card", 8, 0.062)
    p.rod((x, y + 0.136, z), (x, y + 0.394, z), 0.158, GOLD, "Gold", 8, 0.012)
    p.rod((x, y, z - 0.237), (x, y, z + 0.123), 0.087, STRAW, "Gold", 8)
    arm = book.part("Exhibit", (x, y, z - 0.122))
    arm.cut(
        [
            (-0.884, 0.112),
            (-0.799, -0.046),
            (-0.229, -0.044),
            (0, -0.182),
            (0.229, -0.044),
            (0.799, -0.046),
            (0.884, 0.112),
            (0.749, 0.049),
            (0.178, 0.126),
            (0, 0.186),
            (-0.178, 0.126),
            (-0.749, 0.049),
        ],
        -0.063,
        0.106,
        _OAK,
        "Kraft",
        CORE,
        _FELT,
    )
    arm.stroke([(-0.809, 0.047, -0.075), (0, 0.112, -0.075), (0.809, 0.047, -0.075)], 0.034, GOLD, "Gold")
    arm.oval((0, 0, -0.127), 0.129, 0.129, 0.079, GOLD, "Gold", 11)
    arm.oval((0, 0, -0.146), 0.071, 0.071, 0.037, _FELT, "Card", 10)
    for name, sign in (("PanLeft", -1), ("PanRight", 1)):
        pan = book.part(name, (0.734 * sign, 0.006, -0.022), parent=arm)
        pan.oval((0, 0, -0.081), 0.046, 0.046, 0.114, GOLD, "Gold", 9)
        for k in range(3):
            a = tau * k / 3 + 0.36
            pan.rod((0, 0.006, -0.027), (0.312 * cos(a), -0.626, 0.312 * sin(a)), 0.015, STRAW, "Gold", 5)
        pan.rod((0, -0.767, 0), (0, -0.627, 0), 0.137, CINNAMON, "Kraft", 14, 0.322)
        pan.disc((0, -0.613, 0), 0.334, 0.047, GOLD, "Gold", 14, edge=CHESTNUT)
        pan.disc((0, -0.604, 0), 0.268, 0.026, "fff3b6", "Card", 14)
        pan.slab((0, -0.571, 0.031), (0.263, 0.061, 0.163), RED if sign < 0 else _TOWER, "Book", CORE)
        pan.slab((0, -0.534, 0.031), (0.273, 0.021, 0.179), CREAM, "Book", SILL)
    book.block((x, FLOOR + DESK, z - 0.059), 2.103, 0.474, 1.47)


def _moot(book: Book, cover: Part) -> None:
    p = book.part("Chambers")
    level = gallery(book, p, -3.962, 0.976, 3.187, 2.484, _TOWER)
    table(book, p, (-3.966, 1.139), 2.768, 0.696, _OAK, base=level)
    wall(p, -3.961, level + 0.372, 0.774, 2.758, 0.77, 0.103, _FELT, "Kraft", CORE)
    for k in range(9):
        wall(p, -5.138 + k * 0.292, level + 0.361, 0.755, 0.034, 0.57, 0.033, STRAW, "Kraft")
    for j in range(3):
        x = -4.849 + 0.893 * j
        chair(book, p, (x, 1.772), _FELT, yaw=180, base=level)
        p.slab((x, level + DESK + 0.068, 0.924), (0.349, 0.126, 0.057), STRAW, "Card", _OAK)
        wall(p, x, level + DESK + 0.064, 0.885, 0.188, 0.022, 0.016, _FELT)
        p.rod((x + 0.272, level + DESK, 0.98), (x + 0.266, level + DESK + 0.344, 1.078), 0.022, _TOWER, n=6)
        p.rod(
            (x + 0.266, level + DESK + 0.344, 1.078),
            (x + 0.265, level + DESK + 0.333, 1.21),
            0.041,
            CHARCOAL,
            n=6,
        )
    # A turned wooden block and a rolled gavel, both on the judges' elevated table.
    y = level + DESK
    p.disc((-4.193, y + 0.054, 1.176), 0.153, 0.067, CHESTNUT, "Kraft", 13, edge=STRAW)
    p.rod((-4.193, y + 0.13, 1.029), (-4.193, y + 0.13, 1.289), 0.077, _OAK, "Kraft", 8)
    p.rod((-4.192, y + 0.133, 1.156), (-3.853, y + 0.057, 1.293), 0.039, CHESTNUT, "Kraft", 8)
    p.rod((-4.193, y + 0.13, 1.159), (-4.193, y + 0.13, 1.226), 0.079, GOLD, "Gold", 8)
    for x in (-5.015, -2.925):
        chair(book, p, (x, -2.062), _TOWER)
    _balance(book, p)
    table(book, p, (4.997, -0.052), 2.214, 0.839, _OAK, yaw=-90)
    chair(book, p, (5.686, -0.061), _FELT, yaw=-90)
    stack(p, (4.987, FLOOR + DESK, -0.687), 4, 7)
    p.local((4.985, FLOOR + DESK, 0.429), (0, -82, 0))
    open_book(p, 0.743, _FELT)
    p.local()
    planter(book, p, (5.536, 2.231), 11)
    planter(book, p, (-5.987, -2.449), 12)
    p = plate(book, cover, "f1d9ad")
    # Twin ribbons of precedent and a balancing beam cast a short shadow over the open folios.
    for sign in (-1, 1):
        for i in range(4):
            x = sign * (1.994 + i * 0.442)
            high = 0.914 + 0.267 * sin(i * 1.45)
            p.cut(
                [(x - 0.169, -1.048), (x + 0.177, -1.048), (x + 0.121, high), (x - 0.211, high)],
                -0.075,
                0.031,
                (_TOWER, _FELT, _OAK, TIDAL)[i],
                "Book",
                CORE,
            )
            for j in (-0.855, high - 0.235, high - 0.124):
                wall(p, x - 0.014, j, -0.081, 0.304, 0.053, 0.017, STRAW, "Gold")
        for dx in (-0.51, 0.51):
            p.beam((sign * 1.096, 0.635, -0.078), (sign * 1.096 + dx, -0.478, -0.078), 0.034, _TOWER)
        p.cut(
            [
                (sign * 1.096 - 0.536, -0.461),
                (sign * 1.096 + 0.536, -0.461),
                (sign * 1.096 + 0.262, -0.761),
                (sign * 1.096 - 0.262, -0.761),
            ],
            -0.097,
            0.049,
            _FELT,
            "Origami",
            CORE,
        )
    p.beam((-1.238, 0.689, -0.084), (1.238, 0.689, -0.084), 0.094, _OAK)
    p.beam((0, -0.967, -0.096), (0, 1.079, -0.096), 0.152, _TOWER)
    p.oval((0, 0.669, -0.121), 0.193, 0.193, 0.062, STRAW, "Gold", 10)


def law(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth / 2
    plan = [_BASE[0], _BASE[1], (-3.581, -d), (3.138, -d), *_TERRACE[:-1], (3.032, d), (-6.508, d)]
    cover = binding(book, s, plan, _FELT, "edce9f")
    portals(book, s, cover, _FELT, width=4.287)
    p = book.part("BinderyStanchions")
    piers(
        book,
        p,
        [
            (-6.293, -2.887),
            (-3.167, -3.097),
            (-1.826, -3.097),
            (1.826, -3.097),
            (3.166, -3.011),
            (5.446, -2.456),
        ],
        0.269,
    )
    outside(
        book,
        p,
        [
            (-1.253, d - 0.099),
            (-2.942, d - 0.099),
            (-4.756, d - 0.099),
            (-6.412, d - 0.099),
            (-6.412, 1.331),
            (-6.412, -0.881),
            (-6.412, -2.796),
        ],
        _TOWER,
    )
    outside(
        book,
        p,
        [
            _TERRACE[1],
            _TERRACE[2],
            (6.52, 0.234),
            _TERRACE[3],
            _TERRACE[4],
            (3.997, 3.223),
            (2.546, 3.284),
            (1.255, 3.341),
        ],
        _FELT,
    )
    _upper(book, s, counterfold(book, s, cover, plan, _TOWER))
    _moot(book, cover)
    book.save()
