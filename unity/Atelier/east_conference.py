"""The low conference wing: a radial auditorium, a rostrum and an old film projector."""

from __future__ import annotations

import itertools
from math import cos, sin, tau

from craft import CORE, CREAM, CUT, GOLD, RED, SUN, Book, Part, Vector, Y, arc
from east_binding import (
    CHESTNUT,
    CINNAMON,
    DESK,
    FLOOR,
    JADE,
    MASONRY,
    SEA,
    SEAT,
    STONE,
    STRAW,
    TOP,
    H,
    Survey,
    binding,
    curve,
    outside,
    portals,
    position,
)
from east_endpapers import plate
from east_fronts import course, narrow_lights, ribbon, roof, section, vent
from east_interiors import chair, gallery, planter, table
from joinery import SILL, wall

_PLUM = "782c3e"
_GARNET = "9a3644"
_TEAL = "235766"
_FOREST = "123e48"
_BONE = "f4e7cc"
_METAL = "495a67"
_STEEL = "283848"
_BRASS = "d7a15a"
_AQUA = "75b1b3"
_ROUND = curve(-1.173, 0, 3.811, 3.157, 90, 270, 14)
_FRONT = [_ROUND[-1], (0.933, -3.157), (2.624, -3.157), (4.269, -2.518)]
_BACK = [(5.012, 1.974), (4.432, 3.139), (2.688, 3.139), (1.117, 3.139), _ROUND[0]]
_RETURN = [_FRONT[-1], (5.012, -1.807), (5.012, 0.233), _BACK[0]]
_PLAN = [*_ROUND, *_FRONT[1:], *_RETURN[1:], *_BACK[1:-1]]


def _crown(p: Part) -> None:
    """A shallow fan of folded copper ribs, pitched toward a milky oval lantern."""
    outer = arc((-1.173, 0.184, 0), 3.566, 14, 90, 270, 2.903)
    inner = arc((-1.173, 0.626, 0), 0.914, 14, 90, 270, 0.786)
    p.band(outer, inner, (0, -0.089, 0), _METAL, "Kraft", SILL, CREAM)
    for j, (a, b) in enumerate(zip(outer, inner)):
        p.beam(a + Y * 0.026, b + Y * 0.026, 0.052, _BRASS if j % 2 == 0 else STONE, "Card")
    for j in range(3):
        part = j * 0.234 + 0.203
        p.stroke([u.lerp(v, part) + Y * 0.008 for u, v in zip(outer, inner)], 0.023, _STEEL)
    east = [
        (1.16, 0.211, -2.888),
        (2.563, 0.164, -2.876),
        (3.528, 0.16, -2.475),
        (3.528, 0.16, 2.883),
        (2.561, 0.163, 2.905),
        (1.148, 0.246, 2.905),
    ]
    fan = [outer[0], *(Vector(v) for v in reversed(east)), outer[-1]]
    core = arc((-1.173, 0.626, 0), 1.314, len(fan) - 1, 90, -90, 0.786)
    p.band(fan, core, (0, -0.086, 0), _METAL, "Kraft", CORE)
    for a, b in zip(fan, core):
        p.beam(a + Y * 0.027, b + Y * 0.027, 0.056, _BRASS)
    p.disc((-0.971, 0.656, 0), 1.159, 0.128, _STEEL, "Kraft", 24, 0.833, SILL)
    p.disc((-0.969, 0.697, 0), 1.068, 0.061, SEA, "Frost", 24, 0.746, CORE)
    for j in range(-2, 3):
        x = -0.969 + j * 0.361
        z = 0.748 * (1 - (0.361 * j / 1.068) ** 2) ** 0.5
        p.beam((x, 0.731, -z), (x, 0.731, z), 0.042, CUT)
    p.ring((-0.972, 0.747, 0), 1.098, 0.098, 0.101, CREAM, "Card", 24, ratio=0.717, edge=SILL)
    vent(p, (4.125, 0.101, 1.387), 1.064, 1.829, 0.597, _TEAL, yaw=-90)
    for k in range(2):
        z = -1.513 + 0.973 * k
        p.slab((4.125, 0.301, z), (1.017, 0.412, 0.872), STONE, "Corrugated", SILL)
        p.disc((4.125, 0.533, z), 0.378, 0.069, _STEEL, "Card", 14, edge=CORE)
        for j in range(5):
            angle = tau * j / 5
            p.beam(
                (4.125, 0.561, z),
                (4.125 + 0.289 * cos(angle), 0.561, z + 0.289 * sin(angle)),
                0.048,
                STONE,
                "Kraft",
                0.037,
                Y,
            )
        p.disc((4.125, 0.598, z), 0.092, 0.052, _BRASS, "Gold", 8)


def _facade(p: Part) -> None:
    # The blank acoustic wall at the eastern return breaks the otherwise continuous window band.
    for k, (a, b) in enumerate(itertools.pairwise(_RETURN)):
        w = position(p, a, b)
        wall(p, 0, 1.179, 0.017, w + 0.033, 2.363, 0.196, _STEEL, "Card", CORE)
        for j in range(5):
            x = w * ((j + 0.5) / 5 - 0.5)
            wall(p, x, 1.176, -0.092, w * 0.145, 2.336, 0.187, STONE, "Card", SILL)
            for i in range(3):
                wall(p, x, 0.517 + i * 0.598, -0.105, w * 0.144, 0.019, 0.028, MASONRY, "Kraft")
        if k == 1:
            for h in (0.476, 1.752):
                wall(p, 0, h, -0.121, 1.28, 0.324, 0.126, _TEAL, "Punched", CORE)
                for j in (-1, 0, 1):
                    wall(p, 0, h + 0.097 * j, -0.151, 1.172, 0.036, 0.044, CUT)
    p.local()
    ribbon(p, _ROUND, _TEAL, columns=1, divider=0.086, stool=0.699, brow=0.508, setback=0.201, seed=42)
    ribbon(p, _FRONT, _FOREST, stool=0.311, columns=3, divider=0.118, brow=0.376)
    course(p, [*_ROUND, *_FRONT[1:]], 0.106, 0.255, 0.281, CREAM, offset=-0.221)
    course(p, [*_ROUND, *_FRONT[1:]], 0.27, 0.046, 0.313, _TEAL, offset=-0.211)
    course(p, [*_ROUND, *_FRONT[1:]], H - 0.313, 0.181, 0.469, CUT, offset=-0.282)
    course(p, [*_ROUND, *_FRONT[1:]], H - 0.231, 0.045, 0.524, _BRASS, offset=-0.316)
    for j, (x, z) in enumerate(_ROUND[::2]):
        p.local((x, 0, z), (0, 180 - 180 * j / 7, 0))
        wall(p, 0, 1.213, -0.215, 0.116, 2.208, 0.446, CREAM, "Card", CORE)
        wall(p, 0, 1.311, -0.228, 0.063, 1.689, 0.037, _BRASS, "Kraft")
    p.local()
    narrow_lights(p, _BACK[:3], _TEAL, slots=2, height=1.217)
    ribbon(p, _BACK[2:], _FOREST, columns=3, divider=0.217, brow=0.413, stool=0.431)
    for k in range(3):
        course(p, _BACK[2:], 0.778 + 0.546 * k, 0.063, 0.317, CREAM, offset=-0.232)


def _dropoff(p: Part) -> None:
    outer = arc((0, 0.126, -2.789), 3.647, 16, 182, 358, 2.133)
    inner = arc((0, 0.304, -2.789), 2.523, 16, 182, 358, 0.288)
    p.band(outer, inner, (0, -0.083, 0), SEA, "Frost", CORE)
    for k, (a, b) in enumerate(zip(outer, inner)):
        p.beam(a, b, 0.081, CUT if k % 2 else STONE)
        if k % 4 == 0:
            p.beam(a - Y * 0.043, b - Y * 0.043, 0.067, _TEAL)
    p.stroke([a - Y * 0.064 for a in outer], 0.123, CREAM)
    p.stroke([a - Y * 0.159 for a in outer], 0.053, _PLUM, "Card")
    p.stroke([a - Y * 0.102 for a in inner], 0.143, _TEAL)
    # Struts rise from either edge. No vertical prop stands in the public path.
    for k in (3, 13):
        p.rod(outer[k], inner[k] + Y * 0.613, 0.041, _TEAL, n=7)


def _auditorium(book: Book, cover: Part) -> None:
    p = book.part("BalconyRibbon", (0, TOP, 0), parent=cover)
    section(p, _PLAN, _TEAL)
    _facade(p)
    cap = book.part("FanRoof", (0, TOP + H, 0), parent=cover)
    roof(cap, _PLAN, _STEEL, gutter=0.204)
    _crown(cap)
    _dropoff(book.part("RadialCanopy", (0, TOP, 0), parent=cover))


def _folding_seat(p: Part) -> None:
    # Each back and pan has a pressed rim, a padded centre and a brass hinge.
    for side in (-1, 1):
        x = side * 0.246
        p.slab((x, 0.249, -0.087), (0.065, 0.441, 0.178), _STEEL, "Card", CORE)
        p.slab((x, 0.041, -0.064), (0.126, 0.072, 0.449), _METAL, "Kraft", SILL)
        p.slab((x, 0.51, -0.036), (0.074, 0.362, 0.132), CHESTNUT, "Kraft")
        p.slab((x, 0.689, -0.035), (0.091, 0.061, 0.411), STRAW, "Kraft", CORE)
        p.rod((x, 0.401, -0.117), (side * 0.318, 0.401, -0.117), 0.059, _BRASS, "Gold", 8)
    seat = [(-0.241, -0.165), (0.241, -0.165), (0.241, 0.17), (0.172, 0.236), (-0.172, 0.236), (-0.241, 0.17)]
    p.flat(seat, SEAT - 0.039, 0.078, _PLUM, "Corrugated", CORE)
    p.flat(seat, SEAT, 0.054, _GARNET, "Card", _PLUM)
    p.local((0, SEAT - 0.081, -0.191), (-9, 0, 0))
    p.cut(
        [(-0.25, -0.032), (0.25, -0.032), (0.276, 0.557), (0.211, 0.633), (-0.211, 0.633), (-0.276, 0.557)],
        -0.053,
        0.123,
        _PLUM,
        "Kraft",
        CORE,
    )
    p.cut(
        [(-0.218, 0.058), (0.218, 0.058), (0.227, 0.53), (0.177, 0.579), (-0.177, 0.579), (-0.227, 0.53)],
        0.068,
        0.069,
        _GARNET,
        "Card",
        CORE,
    )
    wall(p, 0, 0.541, -0.072, 0.192, 0.078, 0.033, _BRASS, "Gold", CORE)
    for u in (-0.064, 0.064):
        p.oval((u, 0.543, -0.084), 0.016, 0.016, 0.021, _PLUM, "Kraft", 7)
    p.local()


def _seating(book: Book) -> None:
    positions = [
        (-3.249, -1.104, 12),
        (-2.537, -1.049, 2),
        (-1.813, -1.097, -9),
        (-2.954, -1.894, 11),
        (-2.277, -1.859, -1),
        (-1.586, -1.921, -11),
    ]
    x, z, yaw = positions[0]
    master = book.part("Velvet01", (x, FLOOR, z), (0, yaw, 0))
    _folding_seat(master)
    for i, (x, z, yaw) in enumerate(positions):
        if i:
            book.link(master, f"Velvet{i + 1:02d}", (x, FLOOR, z), (0, yaw, 0))
        book.block((x, FLOOR, z), 0.594, 0.576, SEAT + 0.556, yaw, "Seat")


def _rostrum(book: Book) -> None:
    p = book.part("Lectern")
    level = gallery(book, p, -2.39, 1.566, 2.18, 1.137, _PLUM, rear_rail=False)
    x, z = -2.851, 1.419
    p.local((x, level, z))
    p.slab((0, 0.064, 0), (0.696, 0.128, 0.517), CHESTNUT, "Kraft", CORE)
    p.cut(
        [(-0.191, 0.073), (0.191, 0.073), (0.338, 0.889), (-0.338, 0.889)],
        -0.173,
        0.332,
        CINNAMON,
        "Card",
        CORE,
        CHESTNUT,
    )
    for j in range(5):
        a = (j - 2) * 0.084
        p.beam((a, 0.153, -0.184), (1.614 * a, 0.818, -0.184), 0.021, _BRASS, "Kraft")
    p.oval((0, 0.662, -0.232), 0.136, 0.136, 0.051, _PLUM, "Kraft", 14, CORE)
    for k in range(3):
        u = (k - 1) * 0.053
        p.beam((u, 0.619, -0.249), (u, 0.719 - abs(u) * 0.47, -0.249), 0.021, GOLD, "Gold")
    p.panel(
        [(-0.407, 1.039, -0.273), (0.407, 1.039, -0.273), (0.407, 0.927, 0.271), (-0.407, 0.927, 0.271)],
        (0, -0.101, 0),
        STRAW,
        "Kraft",
        SILL,
    )
    p.panel(
        [(-0.211, 1.031, -0.172), (0.211, 1.031, -0.172), (0.211, 0.955, 0.186), (-0.211, 0.955, 0.186)],
        (0, -0.016, 0),
        CUT,
        "Book",
        CORE,
    )
    for side in (-1, 1):
        a = 0.294 * side
        p.stroke([(a, 1.04, -0.186), (a, 1.287, -0.144), (a * 0.646, 1.429, 0.067)], 0.034, _STEEL)
        p.rod((a * 0.646, 1.429, 0.067), (a * 0.543, 1.463, 0.157), 0.052, _STEEL, "Card", 8)
        p.rod((a * 0.639, 1.43, 0.067), (a * 0.615, 1.439, 0.089), 0.056, RED, "Book", 8)
    p.local()
    book.block((x, level, z), 0.811, 0.555, 1.117)
    # Acoustic fins flank a pull-down rear screen.
    p.local((-2.39, level, 2.103))
    wall(p, 0, 0.244, -0.018, 2.14, 0.547, 0.099, _PLUM, "Kraft", SILL)
    wall(p, 0, 1.197, -0.013, 1.981, 1.304, 0.084, _STEEL, "Card", CORE)
    wall(p, 0, 1.163, -0.032, 1.832, 1.109, 0.072, _BONE, "Stationery")
    wall(p, 0, 1.092, -0.054, 1.761, 0.597, 0.041, SEA, "Book", SILL)
    p.oval((0.349, 1.298, -0.069), 0.205, 0.205, 0.048, SUN, "Gold", 16)
    p.cut(
        [
            (-0.866, 0.778),
            (-0.866, 0.977),
            (-0.563, 1.235),
            (-0.289, 0.937),
            (-0.079, 1.116),
            (0.189, 0.896),
            (0.587, 1.099),
            (0.861, 1.168),
            (0.861, 0.778),
        ],
        -0.083,
        0.052,
        _TEAL,
        "Book",
        CORE,
    )
    for j in range(3):
        wall(p, 0.546, 0.871 + j * 0.134, -0.09, 0.496 - 0.098 * j, 0.029, 0.029, _AQUA)
    p.rod((-1.033, 1.856, -0.034), (1.033, 1.856, -0.034), 0.071, _METAL, n=8)
    p.rod((-0.969, 0.539, -0.029), (0.969, 0.539, -0.029), 0.041, _METAL, n=8)
    for side in (-1, 1):
        for j in range(3):
            x0 = side * (0.979 + 0.046 * j)
            wall(p, x0, 0.921, -0.063 - 0.039 * (j % 2), 0.057, 1.842, 0.102, _GARNET, "Kraft", _PLUM)
        wall(p, 1.023 * side, 0.689, -0.123, 0.163, 0.064, 0.123, GOLD, "Gold")
    p.local()
    book.block((-2.39, level, 2.103), 2.222, 0.186, 1.934)


def _film(p: Part, dye: str) -> None:
    """Twelve connected brass arcs leave six true openings around the hub."""
    p.local((0, 0, -0.061), (-90, 0, 0))
    p.ring((0, 0, 0), 0.368, 0.062, 0.076, dye, "Kraft", 30, edge=CORE)
    p.ring((0, 0.018, 0), 0.331, 0.022, 0.041, CUT, "Card", 30, edge=SILL)
    p.ring((0, -0.066, 0), 0.353, 0.084, 0.057, _STEEL, "Kraft", 30)
    p.local()
    for j in range(6):
        angle = tau * j / 6 + 0.117
        for sign in (-1, 1):
            a = angle + 0.176 * sign
            p.beam(
                (0.056 * cos(angle), 0.056 * sin(angle), -0.031),
                (0.328 * cos(a), 0.328 * sin(a), -0.031),
                0.047,
                dye,
                "Kraft",
                0.072,
            )
        p.oval((0.335 * cos(angle), 0.335 * sin(angle), -0.081), 0.019, 0.019, 0.049, _STEEL, "Kraft", 7)
    p.oval((0, 0, -0.083), 0.137, 0.137, 0.144, dye, "Card", 12, CORE)
    p.oval((0, 0, -0.109), 0.078, 0.078, 0.083, _PLUM, "Kraft", 11)
    p.oval((0, 0, -0.157), 0.041, 0.041, 0.081, CUT, "Card", 6)


def _projector(book: Book) -> None:
    p = book.part("Projectionist")
    x, y, z = 2.453, FLOOR + DESK, 1.065
    table(book, p, (x, z), 2.233, 1.016, _TEAL)
    p.local((x, y, z))
    p.slab((0.051, 0.081, 0), (1.717, 0.162, 0.676), _STEEL, "Corrugated", CORE)
    p.cut(
        [
            (-0.523, 0.089),
            (0.742, 0.089),
            (0.775, 0.771),
            (0.616, 0.924),
            (-0.543, 0.924),
            (-0.687, 0.784),
            (-0.673, 0.293),
        ],
        -0.231,
        0.517,
        _TEAL,
        "Card",
        SILL,
        _STEEL,
    )
    wall(p, 0.342, 0.516, -0.263, 0.673, 0.593, 0.075, _FOREST, "Kraft", CORE)
    for k in range(7):
        wall(p, 0.107 + k * 0.077, 0.521, -0.274, 0.038, 0.474, 0.034, STONE)
    wall(p, -0.344, 0.478, -0.278, 0.457, 0.338, 0.074, _STEEL)
    for k in range(3):
        p.oval(
            (-0.489 + k * 0.144, 0.417, -0.294),
            0.046,
            0.046,
            0.035,
            (RED, JADE, GOLD)[k],
            "Lamplight",
            8,
            CORE,
        )
    p.oval((-0.377, 0.576, -0.309), 0.066, 0.066, 0.045, MASONRY, "Kraft", 8, CORE)
    for i, (u, r) in enumerate(((-0.664, 0.201), (-0.844, 0.239), (-0.927, 0.224), (-1.015, 0.25))):
        p.rod(
            (u, 0.651, 0),
            (u - (0.19 if i == 0 else 0.09), 0.651, 0),
            r,
            (_STEEL, _BRASS, _STEEL, _FOREST)[i],
            "Kraft",
            13,
        )
    p.rod((-1.107, 0.651, 0), (-1.122, 0.651, 0), 0.181, SUN, "Lamplight", 13)
    # The film travels from the first reel past the drive sprockets into the receiving reel.
    p.stroke(
        [
            (-0.799, 1.249, -0.301),
            (-0.589, 0.768, -0.301),
            (-0.311, 0.756, -0.301),
            (-0.041, 1.085, -0.301),
            (0.213, 1.046, -0.301),
            (0.485, 1.644, -0.301),
        ],
        0.031,
        _PLUM,
    )
    for u, v in ((-0.565, 0.774), (-0.311, 0.766), (0.184, 1.028)):
        p.oval((u, v, -0.323), 0.07, 0.07, 0.196, _BRASS, "Gold", 9)
        p.oval((u, v, -0.339), 0.033, 0.033, 0.038, _STEEL, "Kraft", 8)
    for k in (-1, 1):
        dx = 0.452 * k
        p.beam((dx * 0.437, 0.801, 0.006), (dx, 1.309, 0.006), 0.148, _METAL)
        p.rod((dx, 1.31, -0.387), (dx, 1.31, 0.121), 0.065, _STEEL, "Card", 8)
        _film(
            book.part("Exhibit" if k < 0 else "ReturnSpool", (x + dx, y + 1.31, z - 0.319)),
            STRAW if k < 0 else _BRASS,
        )
    p.local()
    book.block((x, y, z), 1.917, 0.806, 1.667)
    # A pair of labelled film tins and a spliced outtake sit at an editing desk.
    x, z = 2.741, -1.211
    table(book, p, (x, z), 2.073, 0.968, _STEEL)
    chair(book, p, (x + 0.126, z - 0.841), _PLUM, yaw=7)
    for j in range(3):
        u = x + 0.344 + 0.033 * j
        v = y + j * 0.121
        p.disc((u, v + 0.111, z), 0.343, 0.111, _STEEL, "Kraft", 16, edge=CORE)
        p.disc((u, v + 0.119, z), 0.316, 0.056, _METAL, "Card", 16)
        p.slab((u, v + 0.127, z), (0.432, 0.018, 0.213), STONE, "Stationery")
        p.slab((u, v + 0.14, z), (0.352, 0.021, 0.034), _PLUM, "Stationery")
    p.local((x - 0.437, y + 0.027, z), (0, 23, 0))
    p.slab((0, -0.005, 0), (0.86, 0.035, 0.398), _STEEL, "Kraft", CORE)
    for j in range(3):
        p.slab((0.26 * (j - 1), 0.018, 0), (0.22, 0.016, 0.243), _AQUA, "Frost")
    for k in range(10):
        for side in (-1, 1):
            p.slab((0.081 * (k - 4.5), 0.016, 0.15 * side), (0.043, 0.016, 0.029), _BONE, "Stationery")
    p.local()
    planter(book, p, (4.311, 0.518), 9)


def _screen(book: Book, cover: Part) -> None:
    # A single frame of the campus, bounded by the film's sprocket perforations.
    p = plate(book, cover, _STEEL, width=7.217)
    wall(p, 0, 0.018, -0.055, 5.818, 2.311, 0.028, SEA, "Book", CORE)
    for i in range(24):
        for side in (-1, 1):
            wall(p, (i - 11.5) * 0.257, 1.362 * side, -0.066, 0.147, 0.172, 0.037, CREAM, "Punched")
    p.oval((1.613, 0.463, -0.074), 0.509, 0.509, 0.039, GOLD, "Gold", 25)
    for j in range(4):
        u, v = -0.804 + j * 0.804, 0.658 - 0.314 * sin(j * 1.3)
        p.stroke(
            [(u - 0.138, v, -0.083), (u, v - 0.057, -0.083), (u + 0.153, v + 0.041, -0.083)], 0.024, CREAM
        )
    p.cut(
        [
            (-2.801, -0.929),
            (-2.801, -0.147),
            (-1.901, 0.324),
            (-1.149, -0.128),
            (-0.142, 0.119),
            (0.697, -0.279),
            (1.485, 0.016),
            (2.156, -0.274),
            (2.801, 0.227),
            (2.801, -0.929),
        ],
        -0.082,
        0.042,
        _TEAL,
        "Book",
        CORE,
    )
    wall(p, 0, -0.684, -0.092, 5.664, 0.763, 0.041, _AQUA, "Book", CORE)
    for i in range(9):
        x = -0.468 + 0.177 * (i % 4)
        h = -0.501 - 0.057 * i
        p.beam((x, h, -0.109), (x + 0.668 + 0.16 * sin(i), h, -0.109), 0.027, CUT, "Book")
    for sign in (-1, 1):
        x = sign * 1.262
        p.beam((x, -0.609, -0.119), (x, 0.729, -0.119), 0.071, CREAM)
        for j in range(3):
            offset = 0.874 + 0.19 * j
            p.beam((x - offset, -0.179, -0.114), (x, 0.447 + 0.117 * j, -0.114), 0.025, _BONE)
            p.beam((x + offset, -0.179, -0.114), (x, 0.447 + 0.117 * j, -0.114), 0.025, _BONE)
    p.beam((-2.82, -0.217, -0.137), (2.814, -0.217, -0.137), 0.107, _FOREST)
    p.beam((-2.82, -0.132, -0.139), (2.814, -0.132, -0.139), 0.068, CREAM)


def conference(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth * 0.5
    plan = [
        *_ROUND[:-1],
        (-1.622, -d),
        (2.722, -d),
        (4.269, -2.518),
        *_RETURN[1:],
        (4.432, 3.139),
        (2.672, d),
        (-1.494, d),
    ]
    cover = binding(book, s, plan, _PLUM, "efd6ae")
    portals(book, s, cover, _PLUM, fan=0.59, width=4.784)
    p = book.part("Foyer")
    inside = curve(-1.173, 0, 3.728, 3.071, 96, 263, 11)
    outside(book, p, [(-1.249, d - 0.116), *inside, (-1.232, -d + 0.096)], _FOREST, sill=0.783)
    outside(
        book,
        p,
        [
            (1.244, -d + 0.106),
            (2.642, -d + 0.106),
            (4.173, -2.405),
            (4.866, -1.708),
            (4.866, -0.056),
            (4.866, 1.947),
            (4.296, 3.033),
            (2.437, d - 0.124),
            (1.247, d - 0.124),
        ],
        _TEAL,
        sill=0.594,
    )
    _auditorium(book, cover)
    _seating(book)
    _rostrum(book)
    _projector(book)
    _screen(book, cover)
    book.save()
