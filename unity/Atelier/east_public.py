"""D: a meeting room above the waterside, with a tapered annex of a different height."""

from __future__ import annotations

from math import cos, sin, tau

from craft import CORE, CREAM, CUT, NAVY, PALE, RED, Book, Part, tint
from east_binding import (
    CHARCOAL,
    CHESTNUT,
    CINNAMON,
    DESK,
    FLOOR,
    JADE,
    LIME,
    MASONRY,
    SEA,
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
    position,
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
    stair_end,
    vent,
    veranda,
    well,
)
from east_interiors import chair, gallery, planter, stack, table
from joinery import SILL, glass, wall
from lettering import capitals

_MAIN = [(-6.917, -2.369), (-5.424, -2.369), (-5.424, -3.246), (3.244, -3.246), (3.244, 3.31), (-6.917, 3.31)]
_WING = [(3.674, -3.37), (5.63, -3.37), (6.956, -2.041), (6.956, 2.952), (3.674, 2.952)]
_CONNECT = [(3.202, -0.903), (3.707, -0.903), (3.707, 1.959), (3.202, 1.959)]
_GREEN = "316956"
_BROWN = "874330"
_HONEY = "d88c42"


def _wing(book: Book, s: Survey, cover: Part) -> None:
    course_count = 1
    p = floors(book, cover, "CivicAnnex", course_count)
    section(p, _WING, _GREEN)
    narrow_lights(p, _WING[:2], CHARCOAL, slots=2)
    ribbon(p, _WING[1:3], _GREEN, setback=0.118, stool=0.236, columns=4, brow=0.147)
    ribbon(
        p, divide(_WING[2], _WING[3], 3), _GREEN, setback=0.079, stool=0.759, columns=3, brow=0.196, seed=31
    )
    p.local((6.967, 0, 0.476), (0, -90, 0))
    for k in range(17):
        x = -0.5 * 4.777 + k * 4.777 / 16
        p.slab((x, 1.397, -0.083), (0.051, 1.741, 0.223), CREAM, "Card", SILL)
    p.local()
    gable(p, _WING[3], _WING[4], _BROWN)
    narrow_lights(p, divide(_WING[4], _WING[0], 3), CHARCOAL)
    section(p, _CONNECT, CHARCOAL)
    for a, b in ((_CONNECT[0], _CONNECT[1]), (_CONNECT[2], _CONNECT[3])):
        w = position(p, a, b)
        glass(p, w + 0.011, H - 0.179, 0, (H - 0.145) * 0.5, 0, 9, 1, True, timber=_GREEN, clear=True)
        p.beam((-w * 0.473, 0.053, -0.091), (w * 0.473, H - 0.16, -0.091), 0.059, CUT)
    p.local()
    y = TOP + course_count * H
    cap = book.part("PavilionFlashing", (0, y, 0), parent=cover)
    roof(cap, _WING, _GREEN)
    roof(cap, _CONNECT, CHARCOAL)
    skylight(cap, (5.335, 0.011, 1.844), 1.682, 0.963, _GREEN, bays=4)
    for k in range(3):
        cap.slab((5.333, 0.111, -0.097 - k * 0.553), (2.911, 0.038, 0.041), CORE, "Kraft")
    for i in range(3):
        x = 4.073 + i * 0.549
        cap.slab((x, 0.134, -2.526), (0.421, 0.086, 0.823), STONE, "Kraft", MASONRY)
    facade = book.part("PublicDeskMarker", parent=cover)
    eave = TOP + s.floors * H
    wall(facade, -6.161, eave - 1.143, -2.493, 1.514, 3.208, 0.365, STONE, "Corrugated", CORE)
    letter(facade, "D", (-6.161, eave - 1.04, -2.542), _GREEN, size=1.138)
    for x, z in _WING[1:3]:
        facade.slab((x, y - H * 0.5, z), (0.149, H + 0.536, 0.213), CUT, "Card", MASONRY)


def _upper(book: Book, s: Survey, cover: Part) -> None:
    front = divide(_MAIN[2], _MAIN[3], 5)
    p = floors(book, cover, "PublicArcade", s.floors)
    well(book, cover, p, _MAIN, (2.103, 0.371), _GREEN, s.floors)
    veranda(p, front, _GREEN, 0.98, posts=2, seed=11)
    course(p, front, 0.233, 0.266, 0.154, STONE, offset=-0.063)
    for x, z in front:
        wall(p, x, 0.577, z - 0.065, 0.234, 1.154, 0.335, CREAM)
        p.slab((x, H - 0.342, z + 0.353), (0.298, 0.164, 0.948), PALE, "Card", MASONRY)
    narrow_lights(p, _MAIN[:3], _BROWN, slots=2)
    gable(p, _MAIN[-1], _MAIN[0], _GREEN, width=0.565)
    stair_end(p, _MAIN[3], _MAIN[4], CHARCOAL)
    rear = divide(_MAIN[4], _MAIN[5], 6)
    ribbon(p, rear, CHARCOAL, columns=3, seed=12, stool=0.566, brow=0.391)
    # A wide scored roof shades the south gallery and its planters.
    y = TOP + H * s.floors
    cap = book.part("CouncilRoof", (0, y, 0), parent=cover)
    roof(cap, _MAIN, _GREEN)
    vent(cap, (-5.622, 0.091, 1.589), 1.886, 1.968, 0.916, CHARCOAL, yaw=90)
    for k in range(2):
        skylight(cap, (-1.277, 0, -0.478 + 1.603 * k), 5.534, 1.103, _GREEN, bays=12)
    cap.slab((-1.076, 0.547, -2.881), (9.085, 0.141, 1.077), CUT, "Corrugated", CORE)
    for i in range(6):
        cap.slab((-5.406 + 1.724 * i, 0.281, -2.912), (0.087, 0.539, 0.655), STONE, "Card", CORE)
    for x in (2.323, 2.646):
        cap.beam((x, 0.147, -2.764), (x, 0.147, 2.662), 0.044, CORE, "Kraft")
    piers_top = book.part("ScreenShadows", parent=cover)
    for i in range(s.floors):
        x = front[(3 * i + 1) % 5][0] + 0.846
        y = TOP + i * H
        piers_top.slab((x, y + 0.415, -3.255), (0.897, 0.233, 0.262), CINNAMON, "Kraft", CHESTNUT)
        for k in range(8):
            dx = (k - 3.5) * 0.094
            piers_top.rod(
                (x + dx, y + 0.487, -3.265),
                (x + dx, y + 0.654 + 0.043 * sin(k * 3), -3.304),
                0.094,
                JADE if k % 2 else LIME,
                "Leaf",
                6,
                0.054,
            )
    for z, dx, h in ((-3.674, 5.73, 0.081), (-4.222, 5.083, 0.122), (-4.678, 4.543, 0.16)):
        piers_top.slab((0, TOP + h, z), (dx, 0.133, 0.611), CREAM, "Corrugated", SILL)
        piers_top.slab((0, TOP + h + 0.089, z), (dx - 0.121, 0.044, 0.53), _GREEN, "Card", STRAW)
    for x in (-1.885, 1.885):
        piers_top.stroke(
            [(x, TOP + 0.69, -3.224), (x, TOP + 0.236, -4.826), (x, TOP + 0.052, -3.137)], 0.049, _BROWN
        )
    _wing(book, s, cover)


def _pinwheel(p: Part, scale: float) -> None:
    for j, c in enumerate((_HONEY, RED, _GREEN, "6fb7b5")):
        p.local(rot=(0, 0, j * 90), scale=(scale, scale, scale))
        p.panel(
            [(0, 0, -0.057), (0.438, 0.428, 0.05), (0.071, 0.426, 0.056)], (0, 0, 0.024), c, "Origami", CUT
        )
        p.panel(
            [(0, 0, -0.067), (0.071, 0.426, 0.056), (-0.142, 0.216, -0.098)],
            (0, 0, 0.017),
            tint(c, 0.236),
            "Origami",
            CORE,
        )
        p.beam((0, 0, -0.071), (0.438, 0.428, 0.041), 0.019, CUT, "Book")
    p.local()
    p.oval((0, 0, -0.124), 0.092, 0.092, 0.207, STRAW, "Gold", 10)
    p.oval((0, 0, -0.141), 0.045, 0.045, 0.021, CREAM, "Card", 8)


def _village(book: Book) -> None:
    x, z, y = 2.773, 1.026, FLOOR + DESK
    p = book.part("NeighbourhoodModel")
    table(book, p, (x, z), 2.886, 1.548, _GREEN)
    p.slab((x, y + 0.039, z), (2.729, 0.077, 1.421), "a5be77", "Corrugated", CORE)
    for k in range(2):
        p.slab((x, y + 0.087 + k * 0.006, z + 0.098 * k), (2.71, 0.019, 0.148), STONE if k == 0 else SEA)
        p.slab((x - 0.61 + k * 1.286, y + 0.103, z), (0.111, 0.029, 1.393), PALE, "Card")
    for j in range(6):
        u = x - 1.066 + 1.057 * (j % 3)
        v = z - 0.366 + (j // 3) * 0.779
        h = y + 0.299 + 0.041 * (j % 4)
        p.slab((u, (y + h) * 0.5 + 0.046, v), (0.393, h - y - 0.082, 0.294), CUT, "Card", CREAM)
        for sign in (-1, 1):
            p.panel(
                [
                    (u - 0.238, h, v + 0.182 * sign),
                    (u + 0.238, h, v + 0.182 * sign),
                    (u + 0.238, h + 0.129, v),
                    (u - 0.238, h + 0.129, v),
                ],
                (0, -0.033, 0),
                _BROWN if j % 2 else CINNAMON,
                "Origami",
                CORE,
            )
            wall(p, u + 0.103 * sign, h - 0.112, v - 0.169, 0.067, 0.088, 0.03, _GREEN)
    for j in range(10):
        u, v = x - 1.125 + (j % 5) * 0.551, z - 0.553 + (j // 5) * 1.148
        p.rod((u, y + 0.08, v), (u, y + 0.213, v), 0.017, CHESTNUT, "Kraft", 5)
        p.rod((u, y + 0.189, v), (u, y + 0.423, v), 0.092, JADE, "Leaf", 6, 0.011)
    at = (2.071, 2.187, 0.929)
    p.rod((at[0], y + 0.081, at[2] + 0.119), (at[0], at[1], at[2] + 0.119), 0.048, CHESTNUT, "Kraft", 8)
    p.rod((at[0], at[1], at[2] - 0.041), (at[0], at[1], at[2] + 0.211), 0.047, STRAW, "Gold", 8)
    _pinwheel(book.part("Exhibit", at), 1.136)
    book.block((2.151, y, 1.113), 0.643, 0.418, 1.366)


def _meeting(book: Book, cover: Part) -> None:
    p = book.part("RoundTable")
    x, z = -2.943, -0.416
    p.disc((x, FLOOR + DESK, z), 1.296, 0.102, STRAW, "Kraft", 18, 0.866, CHESTNUT)
    p.ring((x, FLOOR + DESK + 0.006, z), 1.205, 0.028, 0.016, _GREEN, "Kraft", 18, ratio=0.665)
    p.disc((x, FLOOR + 0.103, z), 0.569, 0.105, CHARCOAL, "Card", 9, edge=CORE)
    p.rod((x, FLOOR + 0.094, z), (x, FLOOR + DESK - 0.092, z), 0.316, _GREEN, "Card", 9, 0.435)
    book.block((x, FLOOR, z), 2.414, 1.571, DESK, role="Table")
    for i in range(5):
        a = tau * (i / 5 + 0.25)
        u, v = x + 1.472 * cos(a), z + 1.166 * sin(a)
        chair(book, p, (u, v), _GREEN, yaw=270 - 360 * (i / 5 + 0.25))
        ax, az = x + 0.967 * cos(a), z + 0.606 * sin(a)
        p.disc((ax, FLOOR + DESK + 0.037, az), 0.077, 0.043, NAVY, n=7)
        p.rod(
            (ax, FLOOR + DESK + 0.037, az),
            (ax + 0.137 * cos(a), FLOOR + DESK + 0.287, az + 0.121 * sin(a)),
            0.017,
            NAVY,
            n=6,
            top=0.029,
        )
    stack(p, (x, FLOOR + DESK, z), 2, 2)
    hall = gallery(book, p, 5.73, 0.398, 1.892, 2.356, _GREEN)
    wall(p, 5.725, hall + 1.056, 1.449, 1.684, 1.366, 0.128, _BROWN, "Kraft", CORE)
    wall(p, 5.725, hall + 1.056, 1.428, 1.596, 1.262, 0.033, STONE, "Book", CORE)
    for j in range(5):
        h = (0.28, 0.486, 0.351, 0.636, 0.611)[j]
        wall(
            p,
            5.195 + j * 0.258,
            hall + 0.607 + h * 0.5,
            1.396,
            0.16,
            h,
            0.041,
            (TIDAL, CINNAMON, JADE, _BROWN, _HONEY)[j],
            "Origami",
            CORE,
        )
    capitals(p, "D 325", (5.719, hall + 1.476, 1.392), 0.161, _GREEN)
    table(book, p, (-5.874, 1.318), 2.323, 0.864, _BROWN, yaw=90)
    for i in range(3):
        stack(p, (-5.766, FLOOR + DESK, 0.571 + i * 0.68), 2 + i, 2 * i, yaw=90)
    for i in range(4):
        y = FLOOR + DESK + 0.084 + 0.042 * (i % 2)
        x = -6.021 - 0.104 * (i // 2)
        p.rod((x, y, 0.418), (x, y, 2.139), 0.065, PALE, "Book", 10)
        p.rod((x, y, 1.233), (x, y, 1.341), 0.075, _BROWN, "Kraft", 10)
    planter(book, p, (-4.937, 2.633), 5)
    planter(book, p, (3.946, -2.592), 6)
    # A paper site plan is legible when lifted clear of the room.
    p = plate(book, cover, "f6d99b")
    for j in range(3):
        y = 1.081 - j * 0.934
        p.beam((-3.372, y, -0.059), (3.319, y - 0.179, -0.059), 0.094, CREAM, "Book", 0.017)
        for k in range(5):
            x = -2.876 + k * 1.428 + (j % 2) * 0.272
            wall(
                p,
                x,
                y - 0.469,
                -0.078,
                0.808,
                0.392,
                0.031,
                (JADE, _GREEN, SEA, STONE, STRAW)[(k + j * 2) % 5],
                "Book",
                CORE,
            )
            wall(p, x - 0.171, y - 0.467, -0.091, 0.059, 0.307, 0.017, CREAM, "Book")
    for k in range(5):
        x = -2.163 + k * 1.176
        p.beam((x, -1.392, -0.087), (x + 0.462, 1.319, -0.087), 0.078, CREAM, "Book", 0.021)
    p.stroke(
        [
            (-2.622, -1.133, -0.106),
            (-1.744, -0.851, -0.106),
            (-0.294, 0.204, -0.106),
            (1.08, 0.041, -0.106),
            (2.314, 0.873, -0.106),
        ],
        0.066,
        RED,
        "Book",
    )
    for x, y in ((-2.622, -1.133), (-0.294, 0.204), (2.314, 0.873)):
        p.oval((x, y, -0.138), 0.152, 0.152, 0.046, _BROWN, "Gold", 9)
        p.oval((x, y, -0.143), 0.072, 0.072, 0.016, CREAM, "Card", 8)


def public(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth / 2
    plan = [
        _MAIN[0],
        _MAIN[1],
        (-5.424, -d),
        (3.244, -d),
        (3.244, -0.903),
        (3.674, -0.903),
        *_WING,
        (3.674, 1.959),
        (3.244, 1.959),
        (3.244, d),
        (-6.917, d),
    ]
    cover = binding(book, s, plan, _GREEN, "f3d9a7")
    portals(book, s, cover, _GREEN, width=4.325)
    p = book.part("RiparianSupports")
    piers(
        book,
        p,
        [
            (-6.587, -2.126),
            *[(x, z) for x in (-5.187, -3.411, -1.745, 1.729, 3.018) for z in (-3.094, -2.239)],
        ],
        0.211,
    )
    outside(
        book,
        p,
        [
            (-1.251, d - 0.136),
            (-3.319, d - 0.136),
            (-5.289, d - 0.136),
            (-6.782, d - 0.136),
            (-6.782, 1.266),
            (-6.782, -0.522),
            (-6.782, -2.271),
        ],
        _GREEN,
    )
    outside(
        book,
        p,
        [
            *_WING[:3],
            (6.956, 0.324),
            *_WING[3:],
            (3.674, 1.959),
            (3.244, 1.959),
            (3.244, d - 0.129),
            (1.257, d - 0.129),
        ],
        _GREEN,
    )
    outside(book, p, [(3.244, -2.966), (3.244, -0.903), (3.674, -0.903), _WING[0]], _GREEN, sill=0.416)
    _upper(book, s, counterfold(book, s, cover, plan, _GREEN))
    _meeting(book, cover)
    _village(book)
    book.save()
