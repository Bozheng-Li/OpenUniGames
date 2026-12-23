"""Digital east wing: punched stone end, bent ribbon glass and an analogue listening lab."""

from __future__ import annotations

from math import cos, sin, tau

from craft import CORE, CREAM, CUT, GOLD, PALE, RED, SUN, Book, Part, Y, arc
from east_binding import (
    BLUE,
    CHARCOAL,
    DESK,
    FLOOR,
    JADE,
    MASONRY,
    SEA,
    STONE,
    STRAW,
    TOP,
    H,
    Survey,
    binding,
    counterfold,
    curve,
    divide,
    outside,
    portals,
    position,
)
from east_endpapers import plate
from east_fronts import course, floors, narrow_lights, ribbon, roof, skylight, vent, well
from east_interiors import chair, gallery, planter, table
from joinery import SILL, glass, wall

_MARINE = "175065"
_NIGHT = "243852"
_LIGHT = "68cec7"
_FACADE = curve(1.328, 0.007, 4.146, 3.206, -90, 90, 14)
_FRONT = [(-5.521, -3.193), (-2.996, -3.193), (-2.996, -2.961), (-1.484, -3.09)]
_PLAN = [*_FRONT, *_FACADE, (-5.521, 3.211)]


def _stone(p: Part) -> None:
    # Six deep clefts in a continuous block of scored exterior paper.
    w = position(p, _FRONT[0], _FRONT[1])
    wall(p, 0, 1.169, 0.118, w, H - 0.134, 0.242, CHARCOAL, "Card", CORE)
    for k in range(7):
        x = -w * 0.5 + 0.093 + k * (w - 0.186) / 6
        wall(p, x, 1.17, -0.086, 0.236, H + 0.004, 0.301, STONE, "Card", SILL)
        for j in range(4):
            wall(p, x, 0.393 + j * 0.638, -0.095, 0.231, 0.014, 0.012, MASONRY, "Kraft")
    wall(p, 0, 0.119, 0.008, w, 0.076, 0.119, CREAM)
    wall(p, 0, H - 0.167, 0.023, w, 0.047, 0.112, CREAM)
    p.local()
    for k, (a, b) in enumerate(zip(divide(_PLAN[-1], _FRONT[0], 4), divide(_PLAN[-1], _FRONT[0], 4)[1:])):
        w = position(p, a, b)
        if k == 0:
            glass(p, w, 2.251, 0, 1.171, 0.123, 31, 3, clear=True, timber=_MARINE)
            continue
        wall(p, 0, 1.166, 0.166, w + 0.023, H - 0.14, 0.21, _NIGHT, "Card", CORE)
        for row in range(3):
            cell = (H - 0.143) / 3
            y = cell * row
            for j in range(4):
                x = (j - 1.5) * w / 4
                wall(p, x, y + 0.184, -0.071, w / 4, 0.368, 0.299, STONE)
                wall(p, x - w / 8 + 0.042, y + 0.576, -0.074, 0.147, 0.419, 0.302, CREAM)
                wall(p, x + w / 8 - 0.033, y + 0.576, -0.071, 0.092, 0.42, 0.321, STONE)
    p.local()


def _eaves(book: Book, s: Survey, cover: Part) -> None:
    y = TOP + H * (s.floors - 1)
    cap = book.part("LibraryReturn", (0, y, 0), parent=cover)
    roof(cap, _PLAN, BLUE)
    vent(cap, (-4.186, 0.091, 1.746), 1.828, 1.628, 0.884, _MARINE, yaw=180)
    skylight(cap, (-1.411, 0.015, 1.303), 2.82, 1.447, _MARINE, bays=4)
    for k in range(7):
        x = -4.923 + k * 0.639
        cap.panel(
            [(x, 0.15, -2.478), (x + 0.555, 0.15, -2.478), (x + 0.555, 0.588, -0.69), (x, 0.588, -0.69)],
            (0, -0.078, 0),
            _MARINE,
            "Card",
            CORE,
        )
        for j in range(4):
            z = -2.469 + 0.436 * j
            h = 0.159 + 0.107 * j
            cap.beam((x, h, z), (x + 0.555, h, z), 0.023, CUT)
        cap.beam((x, 0.542, -0.719), (x, 0.118, -0.721), 0.059, CHARCOAL)
    # An open, ribbed quadrant like the library's circular stair cap.
    outer = arc((1.328, 0.632, 0.007), 3.82, 14, -90, 90, 2.871)
    inner = arc((1.328, 0.663, 0.007), 2.399, 14, -90, 90, 1.448)
    cap.band(outer, inner, (0, -0.124, 0), CUT, "Corrugated", SILL, PALE)
    for k, (a, b) in enumerate(zip(outer, inner)):
        cap.beam(a + Y * 0.021, b + Y * 0.021, 0.057, _MARINE)
        if k % 2 == 0:
            cap.beam(a - Y * 0.547, a, 0.094, STONE)
    cap.disc((2.147, 0.119, 0.091), 1.102, 0.041, BLUE, "Card", 17, edge=CORE)
    cap.disc((2.147, 0.161, 0.091), 0.916, 0.061, SEA, "Frost", 17)
    canopy = book.part("PressedBookCanopy", parent=cover)
    # Three sewn leaves around the central spine. Their free edges rise gently.
    for i in range(3):
        for sign in (-1, 1):
            end = sign * (2.533 - 0.13 * i)
            dy = 0.072 * i
            a = [
                (0, TOP + 0.077 + dy, -2.977),
                (end * 0.58, TOP + 0.131 + dy, -2.977),
                (end, TOP + 0.249 + dy * 1.39, -2.977),
            ]
            b = [(x, yy, -4.854 + 0.164 * i + 0.038 * abs(x)) for x, yy, z in a]
            canopy.band(a, b, (0, -0.066, 0), (BLUE, PALE, CREAM)[i], "Book", CORE)
            canopy.stroke(b, 0.028, STRAW if i == 2 else _MARINE)
    for x in (-1.916, 1.916):
        canopy.beam((x, TOP + 0.339, -4.47), (x, TOP + 0.761, -3.013), 0.046, _MARINE)


def _upper(book: Book, s: Survey, cover: Part) -> None:
    p = floors(book, cover, "BroadcastRibbon", s.floors - 1)
    well(book, cover, p, _PLAN, (-4.194, 0.123), _MARINE, s.floors - 1)
    _stone(p)
    ribbon(
        p, [*_FRONT[2:], (-0.124, -3.113), _FACADE[0]], _MARINE, columns=3, seed=9, stool=0.346, brow=0.241
    )
    ribbon(p, _FACADE, _MARINE, columns=2, seed=43, stool=0.446, brow=0.174, divider=0.067, setback=0.063)
    course(p, _FACADE, 0.218, 0.399, 0.279, CREAM, offset=-0.158)
    course(p, _FACADE, 0.032, 0.068, 0.316, BLUE, offset=-0.171)
    for x, z in _FACADE[::4]:
        p.slab((x, H * 0.463, z), (0.15, H - 0.021, 0.153), STONE, "Card", CREAM)
    narrow_lights(p, divide(_FACADE[-1], _PLAN[-1], 4), _MARINE, slots=3)
    _eaves(book, s, cover)


def _headphones(p: Part, x: float, y: float, z: float) -> None:
    for side in (-1, 1):
        q = x + 0.167 * side
        p.oval((q, y + 0.094, z), 0.071, 0.097, 0.137, CHARCOAL, "Card", 9, CORE)
        p.oval((q, y + 0.093, z - 0.021), 0.052, 0.059, 0.037, _LIGHT, "Card", 9)
    head = [
        (x + 0.187 * cos(tau * j / 18), y + 0.134 + 0.217 * sin(tau * j / 18), z + 0.051) for j in range(10)
    ]
    p.stroke(head, 0.043, _NIGHT)
    p.stroke(
        [
            (x + 0.176, y + 0.064, z + 0.053),
            (x + 0.236, y + 0.008, z + 0.063),
            (x + 0.209, y + 0.021, z - 0.082),
            (x + 0.081, y + 0.043, z - 0.093),
        ],
        0.023,
        _MARINE,
    )


def _computer(p: Part) -> None:
    y = DESK
    p.slab((-0.213, y + 0.023, 0.217), (0.431, 0.043, 0.297), _MARINE, "Card", CHARCOAL)
    p.slab((-0.213, y + 0.229, 0.231), (0.093, 0.43, 0.114), STONE, "Card", SILL)
    wall(p, -0.213, y + 0.508, 0.072, 0.96, 0.627, 0.128, _NIGHT, "Card", STONE, _MARINE)
    wall(p, -0.213, y + 0.508, 0.054, 0.881, 0.522, 0.029, BLUE, "Window", CORE)
    for j in range(17):
        x = -0.594 + 0.048 * j
        h = 0.071 + 0.239 * sin(j * 1.644) ** 2
        wall(p, x, y + 0.529, 0.043, 0.023, h, 0.016, _LIGHT if j % 5 else GOLD, "Lamplight")
    p.slab((-0.196, y + 0.027, -0.187), (0.889, 0.049, 0.296), STONE, "Card", CORE)
    for j in range(4):
        for k in range(9):
            p.slab(
                (-0.56 + k * 0.089, y + 0.061, -0.281 + j * 0.066),
                (0.078, 0.018, 0.048),
                _MARINE if j < 3 else BLUE,
            )
    _headphones(p, 0.458, y, -0.181)


def _reel(p: Part, color: str) -> None:
    p.oval((0, 0, -0.018), 0.296, 0.296, 0.082, _NIGHT, "Kraft", 22, STRAW)
    p.oval((0, 0, -0.059), 0.261, 0.261, 0.059, color, "Gold", 22, CORE)
    p.oval((0, 0, -0.071), 0.189, 0.189, 0.021, CHARCOAL, "Kraft", 22, _NIGHT)
    for i in range(6):
        a = tau * i / 6
        p.beam((0, 0, -0.086), (0.226 * cos(a), 0.226 * sin(a), -0.086), 0.046, color)
    p.oval((0, 0, -0.123), 0.077, 0.077, 0.064, CREAM, "Card", 7, CORE)
    p.oval((0, 0, -0.147), 0.038, 0.038, 0.026, _NIGHT, "Card", 7)


def _player(book: Book, p: Part) -> None:
    x, z = 2.194, 1.337
    y = FLOOR + DESK
    table(book, p, (x, z), 1.953, 0.868, _MARINE)
    wall(p, x, y + 0.625, z - 0.157, 1.659, 1.229, 0.451, _MARINE, "Corrugated", SILL, CHARCOAL)
    wall(p, x, y + 0.627, z - 0.192, 1.567, 1.128, 0.069, STONE, "Card", CORE)
    wall(p, x, y + 0.73, z - 0.211, 1.437, 0.841, 0.031, BLUE, "Kraft", _NIGHT)
    for j in range(4):
        wall(
            p,
            x - 0.611 + j * 0.164,
            y + 0.199,
            z - 0.242,
            0.126,
            0.117,
            0.056,
            (RED, _MARINE, _MARINE, _NIGHT)[j],
            "Card",
            CORE,
        )
    for j in range(6):
        wall(p, x + 0.204 + j * 0.083, y + 0.192, z - 0.206, 0.046, 0.141, 0.032, CHARCOAL)
    for i in range(2):
        p.rod(
            (x - 0.43 + i * 0.86, y + 0.542, z - 0.237),
            (x - 0.43 + i * 0.86, y + 0.542, z - 0.316),
            0.036,
            GOLD,
            "Gold",
            7,
        )
    p.stroke(
        [
            (x - 0.577, y + 0.728, z - 0.244),
            (x - 0.382, y + 0.406, z - 0.244),
            (x + 0.382, y + 0.406, z - 0.244),
            (x + 0.577, y + 0.728, z - 0.244),
        ],
        0.032,
        _NIGHT,
    )
    _reel(book.part("Exhibit", (x - 0.354, y + 0.782, z - 0.252)), GOLD)
    _reel(book.part("ReturnSpool", (x + 0.354, y + 0.782, z - 0.252)), CUT)
    p.stroke(
        [
            (x - 0.537, y + 1.207, z + 0.083),
            (x - 0.537, y + 1.429, z + 0.083),
            (x + 0.537, y + 1.429, z + 0.083),
            (x + 0.537, y + 1.207, z + 0.083),
        ],
        0.067,
        CHARCOAL,
    )
    book.block((x, y, z), 1.689, 0.503, 1.366)


def _lab(book: Book, cover: Part) -> None:
    p = book.part("ListeningLab")
    _player(book, p)
    master = book.part("Headset01", (-3.774, FLOOR, -0.973))
    _computer(master)
    for j, (x, z, yaw) in enumerate(
        ((-3.774, -0.973, 0), (-2.124, -0.973, 0), (2.373, -1.523, 9), (4.092, 0.026, -80))
    ):
        table(book, p, (x, z), 1.579, 0.817, _MARINE, yaw=yaw)
        if j > 0:
            book.link(master, f"Headset{j + 1:02d}", (x, FLOOR, z), (0, yaw, 0))
        chair(book, p, (x - 0.666 * sin(yaw * tau / 360), z - 0.672 * cos(yaw * tau / 360)), _MARINE, yaw=yaw)
    level = gallery(book, p, -3.68, 1.793, 2.497, 1.436, _MARINE, yaw=-90)
    x, z = -4.227, 1.75
    p.local((x, level, z), (0, -90, 0))
    wall(p, 0, 0.883, 0, 2.198, 1.708, 0.262, CHARCOAL, "Punched", STONE)
    for j in range(6):
        y = 0.234 + j * 0.229
        wall(p, 0, y, -0.037, 2.097, 0.184, 0.047, _MARINE, "Card", CORE)
        for i in range(6):
            wall(p, -0.907 + i * 0.112, y, -0.061, 0.059, 0.092, 0.034, _NIGHT)
        for i in range(5):
            p.oval(
                (0.336 + i * 0.139, y, -0.071),
                0.038,
                0.038,
                0.048,
                (SUN, JADE, _LIGHT, RED)[(i + j) % 4],
                "Lamplight",
                7,
            )
    p.local()
    # A second data cabinet returns along the wall, clear of the stepped service aisle.
    book.block((x - 0.103, level, z), 0.339, 2.2, 1.673)
    planter(book, p, (-4.983, -2.396), 7)
    p = plate(book, cover, _NIGHT, width=7.139)
    for j in range(42):
        x = -3.081 + j * 0.15
        h = 0.069 + 0.92 * abs(sin(j * 0.531)) * (0.33 + 0.519 * abs(cos(j * 2.41)))
        wall(p, x, 0.013, -0.073, 0.089, h * 2, 0.046, (SEA, _LIGHT, GOLD, SUN)[(j // 4) % 4], "Book", CORE)
    for i in range(4):
        x = -2.981 + 1.961 * i
        p.beam((x, -1.129, -0.087), (x + 0.239, -1.129, -0.087), 0.041, CREAM, "Stationery")
    p.stroke(
        [
            (-0.421, -1.292, -0.096),
            (-0.421, -0.891, -0.096),
            (0.121, -1.085, -0.096),
            (-0.421, -1.292, -0.096),
        ],
        0.047,
        CREAM,
    )
    for j in range(3):
        wall(p, -2.41 + j * 0.355, 1.224, -0.067, 0.208, 0.112, 0.041, RED if not j else SEA)


def digital(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth / 2
    plan = [
        (-5.521, -3.193),
        (-2.996, -3.193),
        (-1.937, -d),
        (1.782, -d),
        *_FACADE[1:-1],
        (1.78, d),
        (-5.521, d),
    ]
    cover = binding(book, s, plan, _MARINE, "e9d9bb")
    portals(book, s, cover, _MARINE, width=3.862)
    p = book.part("WiredLobby")
    outside(
        book,
        p,
        [
            (-1.247, d - 0.134),
            (-3.338, d - 0.134),
            (-5.39, d - 0.134),
            (-5.39, 1.289),
            (-5.39, -0.782),
            (-5.39, -3.104),
            (-3.964, -3.104),
            (-2.995, -3.104),
            (-1.246, -d + 0.111),
        ],
        _MARINE,
        sill=0.493,
    )
    outside(book, p, [(1.243, -d + 0.111), *_FACADE[1:-1], (1.224, d - 0.111)], _MARINE, sill=0.437)
    _upper(book, s, counterfold(book, s, cover, plan, _MARINE))
    _lab(book, cover)
    book.save()
