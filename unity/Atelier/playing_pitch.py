"""First football field and the narrow bank of three practice courts to its east."""

from __future__ import annotations

from math import cos, sin, tau

from craft import Book, Part, X, Y
from lettering import capitals
from playing_stock import (
    BASE,
    BLUE,
    CHALK,
    CLAY,
    CORN,
    DUSK,
    EARTH,
    IRON,
    IVORY,
    MIST,
    PINE,
    RED,
    SAND,
    SHORE,
    M,
    ball,
    board,
    box,
    corners,
    curve,
    filament,
    flag,
    ink,
    lamp,
    railing,
)

TURF = 0.148
MID = -4.063
GOAL_Z = 5.938
HOOP_X = 7.831


def _lines(p: Part) -> None:
    p.local((MID, 0, 0))
    for i in range(12):
        z = -6.9 + (i + 0.5) * 1.15
        ink(p, 0, z, TURF, 11.98, 1.15, "72ac59" if i % 2 else "80b95b")
        for k in range(6):
            x = (k * 2.437 + i * 1.347) % 11.28 - 5.71
            p.face(
                [
                    (x, TURF + 0.003, z + 0.11),
                    (x + 0.041, TURF + 0.003, z + 0.237),
                    (x + 0.103, TURF + 0.003, z + 0.21),
                ],
                "98bf67" if i % 2 else "92c86e",
            )
    box(p, 0, 0, 0.158, 10.34, GOAL_Z * 2, 0.055)
    ink(p, 0, 0, 0.158, 10.23, 0.054, CHALK)
    curve(p, (0, 0.163, 0), 1.516, 0.063, n=44)
    p.disc((0, 0.172, 0), 0.112, 0.017, CHALK, n=14)
    for s in (-1, 1):
        z = s * (GOAL_Z - 0.054)
        for w, d in ((5.93, 1.931), (3.886, 0.82)):
            ink(p, 0, z - s * (d - 0.026), 0.159, w, 0.052, CHALK)
            for k in (-1, 1):
                ink(p, k * (w - 0.052) * 0.5, z - s * (d - 0.052) * 0.5, 0.159, 0.052, d - 0.052, CHALK)
        # Penalty spot and arc outside the box.
        centre = s * 4.65
        p.disc((0, 0.168, centre), 0.078, 0.014, CHALK, n=14)
        a = 90 if s < 0 else 270
        curve(p, (0, 0.166, centre), 1.193, 0.061, start=a - 53, end=a + 53, n=16)
        for k in (-1, 1):
            angle = 0 if k < 0 else 90
            if s > 0:
                angle += 270 if k < 0 else 90
            curve(p, (5.116 * k, 0.165, z), 0.324, 0.049, start=angle, end=angle + 90, n=9)
            flag(p, (5.24 * k, TURF, z + s * 0.094), 1.073, -k, CORN if s * k > 0 else CLAY)
    p.local()


def _goal(book: Book) -> None:
    half = 1.576
    height = 1.896
    q = book.part("NorthGoal", (MID, TURF, GOAL_Z))
    # Side panels, rolled back corners and an actual gap under the crossbar.
    for s in (-1, 1):
        x = half * s
        q.rod((x, 0, 0), (x, height, 0), 0.048, CHALK, n=7)
        q.stroke([(x, height, 0), (x, height - 0.181, 0.419), (x, 0.035, 0.858), (x, 0.035, 0)], 0.048, IVORY)
        q.slab((x, 0.104, 0), (0.102, 0.208, 0.106), DUSK)
        q.beam((x, 0.23, 0.031), (x, 0.031, 0.231), 0.037, SHORE)
        for j in range(1, 5):
            a = j / 5
            filament(q, (x, 0.04, 0.836 * a), (x, height - 0.181 * a, 0.413 * a), 0.012, IVORY)
        for j in range(1, 9):
            t = j / 9
            filament(
                q,
                (x, 0.04 + t * (height - 0.21), 0.01),
                (x, 0.04 + t * (height - 0.21), 0.857 - 0.439 * t),
                0.011,
                CHALK,
                X,
            )
    q.rod((-half, height, 0), (half, height, 0), 0.046, CHALK, n=7)
    q.stroke([(-half, 0.039, 0.857), (half, 0.039, 0.857)], 0.051, IVORY)
    for i in range(1, 18):
        x = half * (i / 9 - 1.0)
        filament(q, (x, height, 0), (x, height - 0.181, 0.419), 0.011, IVORY)
        filament(q, (x, height - 0.181, 0.419), (x, 0.036, 0.858), 0.012, IVORY)
    for j in range(1, 10):
        t = j / 9
        v = 0.036 + (height - 0.217) * t
        z = 0.868 - 0.44 * t
        filament(q, (-half, v, z), (half, v, z), 0.014, CHALK, Y)
    book.link(q, "SouthGoal", (MID, TURF, -GOAL_Z), (0, 180, 0))
    for s in (-1, 1):
        book.block((MID, TURF, s * (GOAL_Z + 0.673)), 3.185, 0.462, height - 0.174, role="Rail")
        book.block((MID, TURF + height - 0.066, s * GOAL_Z), 3.21, 0.114, 0.118, role="Rail")
        for k in (-1, 1):
            book.block((MID + k * half, TURF, s * (GOAL_Z + 0.336)), 0.1, 0.847, height, role="Rail")


def _hoops(book: Book, p: Part) -> None:
    # Interior standards serve both adjacent half-ends.
    rim = book.part("ReturnHoop", (HOOP_X, 0.146, 6.7))
    h = 2.117
    rim.beam((0, h - 0.547, 0), (0, h + 0.11, -0.31), 0.083, PINE)
    for s in (-1, 1):
        rim.beam((0, h - 0.39, 0.051), (s * 0.364, h + 0.113, -0.303), 0.039, DUSK)
    rim.slab((0, h + 0.217, -0.323), (1.013, 0.619, 0.038), MIST, "Frost", IRON)
    for y in (h - 0.088, h + 0.523):
        rim.slab((0, y, -0.343), (1.091, 0.049, 0.063), CHALK)
    for side in (-1, 1):
        rim.slab((side * 0.515, h + 0.217, -0.345), (0.051, 0.592, 0.064), CHALK)
    rim.stroke(
        [
            (-0.197, h + 0.023, -0.371),
            (-0.197, h + 0.311, -0.371),
            (0.197, h + 0.311, -0.371),
            (0.197, h + 0.023, -0.371),
        ],
        0.026,
        RED,
    )
    rim.slab((0, h, -0.423), (0.169, 0.043, 0.146), RED)
    rim.ring((0, h, -0.609), 0.184, 0.029, 0.033, RED, n=18)
    for i in range(10):
        a = i * tau / 10
        for k in (-1, 1):
            b = a + k * 0.817
            filament(
                rim,
                (0.17 * cos(a), h - 0.021, -0.609 + 0.17 * sin(a)),
                (0.097 * cos(b), h - 0.251, -0.609 + 0.097 * sin(b)),
                0.012,
                CHALK,
            )
    rim.ring((0, h - 0.247, -0.609), 0.099, 0.013, 0.012, IVORY, n=14)
    for j, z in enumerate((-6.70, -2.235, 2.235, 6.70)):
        p.slab((HOOP_X, 1.13, z), (0.123, 2.04, 0.136), SHORE, "Card", PINE)
        p.slab((HOOP_X, 0.343, z), (0.371, 0.42, 0.214), DUSK, "Kraft", IRON)
        p.slab((HOOP_X, 0.651, z), (0.163, 0.211, 0.173), CORN)
        book.block((HOOP_X, 0.131, z), 0.368, 0.243, 2.271)
        if j < 3:
            book.link(rim, f"RimSouth{j}", (HOOP_X, 0.146, z), (0, 180, 0))
        if j in (1, 2):
            book.link(rim, f"RimNorth{j}", (HOOP_X, 0.146, z))
    for j, z in enumerate((-4.47, 0, 4.47)):
        p.local((HOOP_X, 0, z))
        w, d = 3.769, 3.973
        color = BLUE if j == 1 else SHORE
        p.flat(corners(0, 0, 4.386, 4.291, 0.166), 0.147, 0.018, color, "Card", PINE)
        box(p, 0, 0, 0.156, w, d, 0.037)
        ink(p, 0, 0, 0.156, w - 0.074, 0.031, IVORY)
        curve(p, (0, 0.163, 0), 0.479, 0.037, n=22)
        for s in (-1, 1):
            z1 = s * (d / 2 - 0.409)
            ink(p, 0, s * 1.51, 0.154, 1.117, 0.871, CLAY)
            box(p, 0, s * 1.51, 0.161, 1.117, 0.871, 0.039)
            a = 90 if s < 0 else 270
            curve(p, (0, 0.16, z1), 1.347, 0.041, start=a - 103, end=a + 103, n=22)
            curve(p, (0, 0.166, 1.13 * s), 0.497, 0.043, start=a - 90, end=a + 90, n=11)
        p.local()


def _bench(book: Book, p: Part, x: float, z: float) -> None:
    # Individual folded plywood seats and the curved weather strip over them.
    for i in range(5):
        a = z + (i - 2) * 0.511
        y = TURF + M["chair"]
        p.slab((x, y - 0.048, a), (0.462, 0.085, 0.447), CLAY if i % 2 else CORN, "Card", EARTH)
        p.beam((x - 0.196, y - 0.011, a), (x - 0.284, y + 0.397, a), 0.079, CLAY if i % 2 else CORN, depth=0.441)
    p.slab((x, 0.339, z), (0.157, 0.354, 2.331), DUSK)
    for side in (-1, 1):
        a = z + side * 1.373
        path = [(x - 0.378, 0.15, a), (x - 0.378, 1.637, a), (x - 0.141, 1.941, a), (x + 0.433, 2.03, a)]
        p.stroke(path, 0.054, PINE)
    for j in range(5):
        z1 = z - 1.409 + j * 0.563
        curve = [(x - 0.389, 0.411, z1), (x - 0.389, 1.629, z1), (x - 0.134, 1.946, z1), (x + 0.451, 2.037, z1)]
        p.band(
            curve,
            [(u, v, a + 0.559) for u, v, a in curve],
            (0.017, -0.031, 0),
            MIST if j % 2 else SHORE,
            "Card",
            PINE,
        )
    book.block((x - 0.066, 0.126, z), 0.691, 2.78, 1.771, role="Bench")


def first_pitch() -> None:
    book = Book("FirstPitch")
    base = book.part("GreenPaper")
    board(base, 0, 0, 20.963, 14.917, BASE, "608e64", rad=0.244)
    base.flat(corners(3.674, 0, 3.464, 14.69, 0.061), 0.14, 0.02, SAND, "Kraft", IVORY)
    for i in range(1, 15):
        ink(base, 3.654, -7.332 + i * 0.978, 0.146, 3.41, 0.017, "c39765")
    for x in (2.901, 4.403):
        ink(base, x, 0, 0.151, 0.033, 14.533, IVORY)
    for i in range(24):
        ink(base, 3.591, -6.92 + 0.589 * i, 0.154, 0.053, 0.183, IVORY)
    book.block((0, 0, 0), 20.866, 14.811, 0.148, role="Deck")
    _lines(book.part("Touchline"))
    _goal(book)
    _hoops(book, book.part("ThreeCourts"))
    p = book.part("EastShelter")
    _bench(book, p, 2.459, 3.71)
    _bench(book, p, 2.459, -3.71)
    q = book.part("OutOfPlay")
    # Side gaps admit visitors from the skating rink and the north-south avenue.
    for sign in (-1, 1):
        x = sign * 10.326
        for end in (-1, 1):
            z = 7.214 * end
            railing(book, q, (x, 0.126, 1.391 * end), (x, 0.126, z), 1.114, wire=False)
            h = 1.83 if sign < 0 else 1.17
            final_x = 1.937 if sign < 0 else 5.57
            railing(book, q, (x - sign * 0.09, 0.124, z), (final_x, 0.124, z), h, wire=sign < 0, space=2.251)
            lamp(book, q, sign * 9.979, 6.741 * end, 0.127, sign)
    ball(q, (MID + 0.44, TURF + 0.169, -1.031), 0.169, leather=True)
    ball(q, (HOOP_X - 1.183, 0.293, 4.113), 0.151, color="ea7b31")
    for s in (-1, 1):
        # An inset tab with a football medallion at each boulevard end.
        badge = book.part("Sideline" + str(s), (4.923, 0.146, 6.312 * s), (0, 90 + 90 * s, 0))
        badge.slab((0, 0.567, 0), (0.097, 1.134, 0.088), DUSK)
        badge.oval((0, 1.39, -0.071), 0.397, 0.397, 0.128, PINE, edge=CORN)
        badge.oval((0, 1.39, -0.084), 0.341, 0.341, 0.021, CHALK)
        capitals(badge, "1", (0, 1.39, -0.111), 0.423, DUSK)
        book.block((4.923, 0.129, s * 6.312), 0.431, 0.126, 1.73)
    book.save()
