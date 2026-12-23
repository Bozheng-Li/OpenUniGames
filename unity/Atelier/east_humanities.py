"""A five-storey open gallery, a pleated east wall and a small relief-printing studio."""

from __future__ import annotations

import itertools
from math import cos, sin, tau

from craft import CORE, CREAM, CUT, GOLD, Book, Part
from east_binding import (
    CHARCOAL,
    CHESTNUT,
    CINNAMON,
    DESK,
    FLOOR,
    MASONRY,
    SEA,
    STONE,
    STRAW,
    TOP,
    H,
    Survey,
    binding,
    counterfold,
    divide,
    outside,
    piers,
    portals,
    position,
    rail,
)
from east_endpapers import plate
from east_fronts import course, floors, narrow_lights, ribbon, roof, trellis, vent, veranda, well
from east_interiors import chair, gallery, planter, stack, table
from joinery import SILL, glass, wall

_RED = "953b32"
_INK = "1e4651"
_PAPER = "f3e4c0"
_CLAY = "c56843"
_BLUE = "347475"
_WHITE = "fff9eb"
_BLACK = "27363f"
_WALL = [
    (-5.899, -1.939),
    (-3.696, -1.939),
    (-3.696, -3.079),
    (3.917, -3.079),
    (5.262, -2.954),
    (5.986, -2.183),
]
_PLEATS = [(5.986 - 0.378 * (j % 2), -2.183 + 0.483 * j) for j in range(11)]
_PLAN = [*_WALL, *_PLEATS[1:], (5.501, 3.101), (-3.696, 3.101), (-3.696, 2.843), (-5.899, 2.843)]


def _pleats(p: Part) -> None:
    """The short east face alternates deep return lights and scored, folded stone."""
    for j, (a, b) in enumerate(itertools.pairwise(_PLEATS)):
        width = position(p, a, b)
        if j % 2:
            wall(p, 0, 1.18, -0.043, width + 0.095, H - 0.139, 0.188, STONE, "Card", SILL, CUT)
            for k in range(4):
                wall(p, 0, 0.263 + k * 0.553, -0.056, width, 0.013, 0.018, MASONRY, "Kraft")
        else:
            wall(p, 0, 0.193, 0.042, width + 0.059, 0.387, 0.196, CREAM, "Card", CORE)
            wall(p, 0, H - 0.29, 0.021, width + 0.041, 0.299, 0.196, CREAM)
            glass(p, width - 0.046, 1.684, 0, 1.221, 0.088, j, 1, clear=True, timber=_BLUE)
            wall(p, -width / 2, 0.977, -0.04, 0.094, 2.103, 0.179, CUT, "Card", SILL)
    p.local()
    for edge in (0.025, H - 0.164):
        course(p, _PLEATS, edge, 0.104, 0.161, _INK, offset=-0.041)
    ribbon(p, [_PLEATS[-1], _PLAN[-4]], _INK, columns=1, stool=0.951, brow=0.689)
    ribbon(p, _WALL[3:], _BLUE, columns=2, stool=0.314, divider=0.082)
    for a, b in itertools.pairwise(_WALL[3:]):
        width = position(p, a, b)
        for j in range(3):
            wall(p, 0, 0.277 + 0.086 * j, -0.197, width + 0.023, 0.039, 0.186, CUT, "Card", SILL)
    p.local()


def _spine(p: Part) -> None:
    """A separate stair return and a deep cut that faces the conference wing."""
    a, b, c = _WALL[:3]
    width = position(p, a, b)
    glass(p, width - 0.209, 2.08, 0, 1.198, 0.511, 61, 3, timber=_BLUE)
    rail(p, (-width / 2, 0.034, 0.087), (width / 2, 0.034, 0.087), _INK, panels=6)
    for sign in (-1, 1):
        x = sign * (width * 0.5 - 0.084)
        wall(p, x, H * 0.467, 0.021, 0.171, H - 0.141, 0.572, STONE, "Corrugated", SILL, CREAM)
    wall(p, 0, 0.065, -0.098, width + 0.051, 0.166, 0.687, CREAM, "Card", SILL)
    wall(p, 0, H - 0.214, -0.103, width, 0.185, 0.694, CUT, "Card", SILL)
    p.local()
    ribbon(p, [b, c], _INK, columns=2, stool=0.219)
    west = divide(_PLAN[-1], a, 3)
    for j, (u, v) in enumerate(itertools.pairwise(west)):
        width = position(p, u, v)
        wall(p, 0, 0.486, -0.017, width + 0.062, 0.972, 0.232, CREAM, "Card", SILL, STONE)
        wall(p, 0, H - 0.528, -0.031, width + 0.053, 0.787, 0.217, STONE, "Card", SILL)
        glass(p, width - 0.163, 0.618, 0, 1.271, 0.034, j * 2, 2, True, timber=_BLUE)
        wall(p, -width * 0.5, 1.256, -0.04, 0.183, 0.674, 0.236, CUT, "Card", SILL)
        for k in range(3):
            x = -width * 0.48 + k * 0.49
            wall(p, x, 0.461, -0.027, 0.016, 0.916, 0.024, MASONRY, "Kraft")
    p.local()
    narrow_lights(p, [_PLAN[-2], _PLAN[-1]], _INK, slots=2, height=1.796)
    # The north balcony stops at the return of the west stair.
    w = position(p, _PLAN[-3], _PLAN[-2])
    wall(p, 0, 1.18, -0.021, w + 0.149, H - 0.137, 0.329, STONE)
    p.local()


def _lights(p: Part) -> None:
    panes = divide(_WALL[2], _WALL[3], 4)
    ribbon(p, panes, _INK, stool=0.613, brow=0.357, columns=4, divider=0.095, seed=46)
    course(p, panes, 0.199, 0.341, 0.321, CUT, offset=-0.203)
    course(p, panes, 0.425, 0.069, 0.361, _BLUE, offset=-0.215)
    course(p, panes, H - 0.186, 0.071, 0.603, CREAM, offset=-0.316)
    for x, z in (panes[0], panes[-1]):
        p.slab((x, 1.185, z - 0.096), (0.187, H - 0.082, 0.411), STONE, "Card", SILL)
    # A long access balcony over the shadowed north facade.
    walkway = divide(_PLAN[-4], _PLAN[-3], 5)
    veranda(p, walkway, _INK, 0.78, posts=3, seed=23)
    for x, z in (walkway[0], walkway[-1]):
        p.slab((x, 1.188, z - 0.362), (0.188, H - 0.095, 0.906), STONE, "Card", SILL)
    course(p, walkway, 0.135, 0.047, 0.214, _CLAY, offset=-0.031)


def _shed(p: Part) -> None:
    # A row of north lights on the dark upper deck, each with a folded side cheek.
    for i in range(4):
        x = -2.821 + 1.479 * i
        poly = [(x, 0.167, -1.919), (x + 1.446, 0.167, -1.919), (x + 1.446, 0.664, 0.329), (x, 0.664, 0.329)]
        p.panel(poly, (0, -0.101, 0), _INK, "Kraft", CORE, CHARCOAL)
        for side in (0, 1.445):
            u = x + side
            p.panel(
                [(u, 0.126, -1.923), (u, 0.624, 0.328), (u, 0.116, 0.328)], (0.034, 0, 0), CREAM, "Card", SILL
            )
            p.beam((u, 0.188, -1.923), (u, 0.686, 0.328), 0.047, CUT)
        for j in range(3):
            u = x + 0.084 + 0.478 * j
            p.beam((u, 0.164, -1.896), (u, 0.673, 0.339), 0.025, _BLUE)
        wall(p, x + 0.722, 0.349, 0.228, 1.434, 0.503, 0.129, SEA, "Frost", CORE)
        for k in range(3):
            wall(p, x + 0.714 * k, 0.372, 0.346, 0.053, 0.56, 0.061, CREAM)
        p.slab((x + 0.718, 0.676, 0.321), (1.471, 0.084, 0.195), CUT, "Card", SILL)


def _cap(book: Book, upper: Part, count: int) -> None:
    p = book.part("PrintshopRoof", (0, TOP + H * count, 0), parent=upper)
    roof(p, _PLAN, _BLACK)
    p.flat(
        [(-3.493, -2.856), (3.858, -2.856), (4.312, -2.419), (4.312, 1.088), (-3.493, 1.088)],
        0.133,
        0.066,
        _BLACK,
        "Kraft",
        CORE,
    )
    _shed(p)
    vent(p, (4.47, 0.093, 1.596), 1.466, 1.701, 0.814, _INK, yaw=-90)
    trellis(p, (-3.194, 2.036), (3.297, 2.036), 15, depth=1.229, height=0.661)
    p.slab((-4.731, 0.467, 0.541), (1.69, 0.783, 3.596), STONE, "Corrugated", CORE)
    p.slab((-4.731, 0.886, 0.541), (1.811, 0.113, 3.697), CUT, "Card", SILL)
    wall(p, -4.731, 0.472, -1.271, 1.417, 0.495, 0.053, _INK)
    for i in range(4):
        wall(p, -4.731, 0.327 + 0.103 * i, -1.337, 1.401, 0.036, 0.082, STONE)
    for x in (-5.235, -4.998, -4.761, -4.524, -4.287):
        p.beam((x, 0.956, -1.219), (x, 0.956, 2.276), 0.028, MASONRY, "Kraft")


def _upper(book: Book, s: Survey, upper: Part) -> None:
    n = s.floors - 1
    floor = floors(book, upper, "TypesetterGallery", n)
    well(book, upper, floor, _PLAN, (-4.812, 0.531), _INK, n, run=2.236)
    _spine(floor)
    _lights(floor)
    _pleats(floor)
    _cap(book, upper, n)
    # Two continuous rim strips suspend a row of narrow glass leaves.
    p = book.part("PrintingPorch", parent=upper)
    for j in range(8):
        x = (j - 3.5) * 0.593
        y = TOP + 0.138 + 0.028 * cos(j * tau / 7)
        p.panel(
            [
                (x - 0.264, TOP + 0.291, -2.949),
                (x + 0.264, TOP + 0.291, -2.949),
                (x + 0.264, y, -4.549),
                (x - 0.264, y, -4.549),
            ],
            (0, -0.052, 0),
            SEA,
            "Frost",
            CORE,
        )
        p.beam((x - 0.29, TOP + 0.259, -2.918), (x - 0.29, y - 0.027, -4.576), 0.078, _INK)
    for sign in (-1, 1):
        x = sign * 1.789
        p.rod((x, TOP + 0.733, -2.981), (x, TOP + 0.124, -4.467), 0.027, _INK, n=6)
    p.slab((2.36, TOP + 0.208, -3.747), (0.082, 0.093, 1.629), _INK)
    p.slab((0, TOP + 0.077, -4.5), (4.823, 0.089, 0.14), CREAM, "Card", SILL)


def _star(x: float, y: float, radius: float) -> list[tuple[float, float]]:
    def at(k: int) -> tuple[float, float]:
        angle = k * tau / 10
        r = radius * (0.458 if k % 2 else 1)
        return x + r * sin(angle), y + r * cos(angle)

    return [at(k) for k in range(10)]


def _wheel(p: Part) -> None:
    # True voids between the six bent spokes, with a narrow gilt line on the flywheel.
    p.local((0, 0, -0.037), (-90, 0, 0))
    p.ring((0, 0, 0), 0.539, 0.077, 0.116, _RED, "Kraft", 34, edge=CORE)
    p.ring((0, 0.012, 0), 0.523, 0.029, 0.014, GOLD, "Gold", 34)
    p.local()
    for j in range(6):
        a = (j + 0.317) * tau / 6
        p.stroke(
            [
                (0.063 * cos(a), 0.063 * sin(a), 0.007),
                (0.294 * cos(a + 0.188), 0.294 * sin(a + 0.188), 0.007),
                (0.491 * cos(a), 0.491 * sin(a), 0.007),
            ],
            0.071,
            _RED,
        )
    p.oval((0, 0, -0.063), 0.151, 0.151, 0.173, _INK, "Card", 14, SILL)
    p.oval((0, 0, -0.093), 0.103, 0.103, 0.092, GOLD, "Gold", 10, CORE)
    p.oval((0, 0, -0.129), 0.049, 0.049, 0.049, _BLACK, "Kraft", 6)
    p.oval((0.425, -0.219, -0.061), 0.079, 0.079, 0.117, _RED, "Kraft", 8)
    p.rod((0.425, -0.219, -0.054), (0.425, -0.219, -0.176), 0.047, GOLD, "Gold", 8)
    p.rod((0.425, -0.219, -0.161), (0.425, -0.219, -0.352), 0.067, CHESTNUT, "Card", 9, 0.091)
    p.oval((0.425, -0.219, -0.366), 0.072, 0.072, 0.027, STRAW, "Kraft", 9)


def _press(book: Book, p: Part) -> None:
    y = FLOOR + DESK
    x, z = 2.766, 1.363
    table(book, p, (x, z), 2.956, 1.163, _INK)
    p.local((x, y, z))
    p.slab((-0.035, 0.092, 0), (2.605, 0.183, 0.828), _INK, "Corrugated", SILL)
    p.slab((-0.061, 0.194, 0), (2.737, 0.066, 0.917), _BLACK, "Kraft", CORE)
    # Raised platen and a print hanging out of the rollers.
    for side in (-1, 1):
        p.cut(
            [
                (-1.201, 0.201),
                (-0.963, 1.044),
                (-0.767, 1.186),
                (-0.462, 1.063),
                (-0.277, 0.437),
                (0.961, 0.437),
                (1.076, 0.207),
            ],
            0.26 * side - 0.071,
            0.139,
            _BLUE,
            "Card",
            CORE,
        )
    for dx in (-0.337, 0.972):
        p.slab((dx, 0.733, 0.033), (0.166, 1.028, 0.701), _INK, "Card", SILL)
        p.slab((dx, 0.708, -0.346), (0.079, 0.778, 0.079), GOLD, "Gold")
        p.oval((dx, 1.041, -0.409), 0.131, 0.131, 0.087, CORE, "Kraft", 8)
        p.oval((dx, 1.041, -0.423), 0.063, 0.063, 0.041, _BLACK, "Card", 6)
    p.slab((0.317, 1.261, 0.016), (1.686, 0.176, 0.771), _INK, "Card", CORE)
    for h, c, r in ((0.518, _CLAY, 0.137), (0.831, _BLACK, 0.173), (1.103, _RED, 0.091)):
        p.rod((-0.271, h, -0.141), (0.917, h, -0.141), r, c, "Kraft", 14)
        for x0 in (-0.163, 0.801):
            p.rod((x0, h, -0.141), (x0 + 0.029, h, -0.141), r + 0.004, GOLD, "Gold", 14)
    p.slab((0.328, 0.391, -0.346), (1.118, 0.029, 0.877), STONE, "Stationery", CORE)
    p.cut(
        [(-0.221, 0.413), (0.877, 0.413), (0.887, 0.077), (0.799, -0.239), (0.219, -0.267), (-0.197, -0.212)],
        -0.802,
        0.022,
        CUT,
        "Book",
        SILL,
    )
    p.cut(_star(0.319, 0.091, 0.263), -0.821, 0.022, _RED, "Kraft", CORE)
    for j in range(4):
        wall(p, -0.106 + j * 0.064, -0.109, -0.813, 0.034, 0.044, 0.021, (_RED, _INK, _CLAY, STRAW)[j])
    p.rod((-0.864, 0.818, -0.674), (-0.864, 0.818, 0.433), 0.115, _BLACK, "Kraft", 8)
    p.rod((-0.806, 1.045, 0.081), (-0.241, 1.049, 0.081), 0.103, _RED, "Kraft", 12)
    p.local()
    _wheel(book.part("Exhibit", (x - 0.864, y + 0.818, z - 0.659)))
    book.block((x, y, z), 2.612, 1.125, 1.317)
    book.block((x - 0.86, FLOOR, z - 0.831), 1.094, 0.43, DESK + 1.358)


def _case(book: Book, p: Part, x: float, z: float, yaw: float) -> None:
    p.local((x, FLOOR, z), (0, yaw, 0))
    p.slab((0, 0.549, 0.062), (2.321, 1.088, 0.581), CHESTNUT, "Corrugated", STRAW)
    for j in range(4):
        for k in range(5):
            u = (k - 2) * 0.437
            v = 0.188 + 0.234 * j
            off = -0.372 if (j + k * 4) % 7 == 0 else -0.241
            wall(p, u, v, off, 0.402, 0.204, 0.276, CINNAMON, "Kraft", CORE, STRAW)
            wall(p, u, v, off - 0.012, 0.229, 0.084, 0.023, STONE, "Stationery")
            p.oval((u, v - 0.041, off - 0.063), 0.048, 0.038, 0.068, GOLD, "Gold", 6)
    p.slab((0, 1.118, 0.013), (2.441, 0.116, 0.814), STRAW, "Card", CORE)
    for k in range(3):
        q = -0.814 + k * 0.321
        p.rod((q, 1.166, 0), (q, 1.426, 0), 0.134, (_RED, _BLUE, _BLACK)[k], "Kraft", 10)
        p.disc((q, 1.441, 0), 0.134, 0.047, GOLD, "Gold", 10)
    p.local()
    book.block((x, FLOOR, z), 2.438, 0.824, 1.447, yaw)


def _proofs(book: Book, p: Part) -> None:
    level = gallery(book, p, -3.819, 1.274, 2.677, 2.337, _INK, yaw=-90)
    x, z = -4.67, 1.261
    p.local((x, level, z), (0, -90, 0))
    for q in (-1.115, 1.115):
        p.slab((q, 0.856, 0.011), (0.078, 1.712, 0.097), CHESTNUT, "Kraft", CORE)
        p.slab((q, 0.061, 0.061), (0.116, 0.119, 0.321), _RED, "Card", SILL)
    for h in (0.911, 1.667):
        p.beam((-1.14, h, 0), (1.14, h, 0), 0.041, _BLACK, "Kraft")
    for k in range(6):
        u = (k % 3 - 1) * 0.686
        h = 0.911 + (k // 3) * 0.756
        ink = (_BLUE, _RED, CINNAMON)[(k + 1) % 3]
        wall(p, u, h - 0.291, -0.029, 0.594, 0.613, 0.033, CUT, "Book", CORE)
        p.cut(_star(u, h - 0.287, 0.231), -0.046, 0.023, ink, "Stationery", CORE)
        for side in (-1, 1):
            dx = u + 0.189 * side
            wall(p, dx, h - 0.023, -0.061, 0.038, 0.149, 0.093, STRAW, "Kraft")
            p.oval((dx, h - 0.011, -0.071), 0.022, 0.022, 0.027, _INK, "Kraft", 6)
    p.local()
    book.block((x, level, z), 0.223, 2.362, 1.717)


def _studio(book: Book, cover: Part) -> None:
    _press(book, book.part("BenchPress"))
    p = book.part("DryingRack")
    _proofs(book, p)
    _case(book, p, 5.191, 0.538, -90)
    p = book.part("CuttingTable")
    x, y, z = -2.857, FLOOR + DESK, -1.28
    table(book, p, (x, z), 2.812, 1.097, _INK)
    for ux in (-3.572, -2.067):
        chair(book, p, (ux, z - 0.827), _RED)
    stack(p, (-3.927, y, -1.097), 4, 2, yaw=12)
    p.slab((x + 0.107, y + 0.022, z), (1.204, 0.035, 0.884), _BLUE, "Kraft", SILL)
    for k in range(9):
        u = x - 0.423 + 0.13 * k
        p.slab((u, y + 0.042, z), (0.009, 0.006, 0.794), SEA, "Stationery")
    for k in range(6):
        p.slab((x + 0.121, y + 0.044, z - 0.348 + 0.137 * k), (1.124, 0.006, 0.008), SEA, "Stationery")
    p.local((x + 0.134, y + 0.056, z - 0.074), (0, 13, 0))
    p.slab((0, 0, 0), (0.528, 0.012, 0.613), CREAM, "Book", CORE)
    p.flat(_star(0.019, -0.048, 0.207), 0.021, 0.012, _RED, "Stationery")
    p.local()
    for j in range(3):
        u = -1.926 + 0.119 * j
        p.rod((u, y + 0.051, z - 0.261), (u, y + 0.051, z + 0.291), 0.037, (_RED, _INK, _CLAY)[j], "Kraft", 6)
        p.rod((u, y + 0.051, z + 0.289), (u, y + 0.051, z + 0.344), 0.038, STONE, "Card", 6, 0)
    planter(book, p, (4.584, -2.036), 4)
    _inkprint(book, cover)


def _inkprint(book: Book, cover: Part) -> None:
    p = plate(book, cover, _INK)
    for j, ink in enumerate((_BLUE, _CLAY, _RED)):
        u = (j - 1) * 2.184
        p.local((u, 0.04, -0.062), (0, 0, 8 - 7 * j))
        p.cut(
            [(-0.892, 1.213), (0.879, 1.213), (0.879, -0.932), (0.529, -1.209), (-0.892, -1.209)],
            0,
            0.033,
            CUT,
            "Book",
            SILL,
        )
        p.cut([(0.879, -0.932), (0.529, -1.209), (0.529, -0.931)], -0.016, 0.029, STRAW, "Origami", SILL)
        # Registration error diminishes from left to right, until the final star is sharp.
        p.cut(_star((j - 2) * 0.085, 0.169, 0.687), -0.018, 0.026, SEA if j < 2 else GOLD, "Stationery")
        p.cut(_star(0.016, 0.073, 0.662), -0.033, 0.022, ink, "Kraft", CORE)
        for k in range(4):
            wall(p, -0.649 + k * 0.196, -0.927, -0.019, 0.128, 0.132, 0.021, (_BLUE, _RED, GOLD, _BLACK)[k])
        for dx in (-0.69, 0.69):
            p.oval((dx, 1.024, -0.026), 0.064, 0.064, 0.037, _INK, "Punched", 7)
    p.local()


def humanities(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth * 0.5
    base = [
        (-5.893, -2.788),
        (-3.461, -d),
        (3.991, -d),
        (5.938, -2.377),
        (5.938, 2.77),
        (4.978, d),
        (-3.61, d),
        (-5.893, 2.96),
    ]
    cover = binding(book, s, base, _RED, _PAPER)
    portals(book, s, cover, _RED, width=4.077)
    p = book.part("StudioColonnade")
    outside(
        book,
        p,
        [
            (-1.226, d - 0.12),
            (-3.521, d - 0.12),
            (-5.751, 2.761),
            (-5.751, 0.973),
            (-5.751, -0.947),
            (-5.751, -1.911),
            (-3.827, -2.933),
            (-3.461, -d + 0.104),
            (-1.225, -d + 0.104),
        ],
        _INK,
        sill=0.639,
    )
    outside(
        book,
        p,
        [
            (1.233, -d + 0.112),
            (3.867, -d + 0.112),
            (5.789, -2.28),
            (5.789, -0.528),
            (5.789, 1.142),
            (5.789, 2.676),
            (4.843, d - 0.112),
            (2.996, d - 0.112),
            (1.224, d - 0.112),
        ],
        _INK,
        sill=0.718,
    )
    piers(book, p, [(-5.496, -2.587), (-3.951, -2.88)], size=0.207)
    _upper(book, s, counterfold(book, s, cover, base, _RED))
    _studio(book, cover)
    book.save()
