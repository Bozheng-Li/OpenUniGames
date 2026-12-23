"""West edge pair: raised hard court and the skate ribbon beside the first track."""

from __future__ import annotations

from math import cos, sin, tau

from craft import Book, Part, Vector, X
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
    NAVY,
    PINE,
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
    stripe,
)

DECK = 0.62


def _stairs(book: Book, p: Part, s: int) -> None:
    for i in range(4):
        z = s * (7.028 - 0.304 * i)
        y = (i + 1) * M["step"]
        p.slab((0, y * 0.5, z), (2.416, y, 0.304), SAND, "Kraft", EARTH)
        p.slab((0, y + 0.006, z), (2.422, 0.017, 0.286), IVORY, "Card", CHALK)
        ink(p, 0, z + s * 0.097, y + 0.02, 2.387, 0.041, SHORE)
        book.block((0, 0, z), 2.416, 0.304, y, role="Threshold")
    for k in (-1, 1):
        x = k * 1.167
        for i in (0, 1, 3):
            y = (i + 1) * M["step"]
            z = s * (7.063 - 0.304 * i)
            p.rod((x, y, z), (x, y + 0.897, z), 0.032, IRON, n=7)
        p.rod((x, 1.011, 7.157 * s), (x, 1.544, 6.108 * s), 0.046, SHORE, n=7)
        book.block((x, 0, 6.641 * s), 0.103, 1.117, 1.54, role="Rail")


def _tennis_net(book: Book) -> None:
    p = book.part("WovenNet", (0, DECK, 0))
    for s in (-1, 1):
        x = s * 1.439
        p.rod((x, 0, 0), (x, 0.97, 0), 0.049, PINE, n=7)
        p.disc((x, 0.967, 0), 0.057, 0.073, CORN, n=9)
        p.disc((x, 0.074, 0), 0.113, 0.093, DUSK, n=8)
        p.beam((x, 0.673, 0), (x + s * 0.087, 0.777, 0), 0.031, CLAY)

    def sag(x: float) -> float:
        return 0.821 + 0.093 * (x / 1.43) ** 2

    for j in range(1, 27):
        x = (j / 13.5 - 1) * 1.43
        filament(p, (x, 0.097, 0), (x, sag(x), 0), 0.011, DUSK)
    for i in range(8):
        for k in range(6):
            a = (k - 3) * 1.43 / 3
            b = a + 1.43 / 3
            filament(
                p,
                (a, 0.096 + (sag(a) - 0.09) * i / 8, 0.004),
                (b, 0.096 + (sag(b) - 0.09) * i / 8, 0.004),
                0.014,
                PINE,
            )
    top = [(-1.449 + j * 0.161, sag(-1.449 + j * 0.161), 0) for j in range(19)]
    p.band(top, [(x, y - 0.059, 0) for x, y, z in top], (0, 0, 0.031), CHALK, edge=IVORY)
    p.slab((0, 0.411, -0.009), (0.043, 0.82, 0.038), CHALK)
    book.block((0, DECK, 0), 2.981, 0.113, 0.97, role="Rail")


def _racket(p: Part) -> None:
    # Oval frame with graphite throat, open triangular fork and taped grip.
    outer = [Vector((0.237 * cos(a * tau / 24), 0.287 * sin(a * tau / 24), 0)) for a in range(25)]
    p.band(
        outer,
        [Vector((0.207 * cos(a * tau / 24), 0.257 * sin(a * tau / 24), 0)) for a in range(25)],
        (0, 0, 0.032),
        CLAY,
        edge=CORN,
    )
    for s in (-1, 1):
        p.beam((s * 0.123, -0.237, 0.012), (s * 0.013, -0.434, 0.012), 0.036, DUSK)
    p.rod((0, -0.4, 0.014), (0, -0.711, 0.014), 0.037, DUSK, n=7)
    for j in range(5):
        p.rod((0, -0.476 - j * 0.05, 0.014), (0, -0.499 - j * 0.05, 0.014), 0.039, IVORY, n=7)
    for i in range(-4, 5):
        u = i * 0.2
        v = (1 - u * u) ** 0.5
        filament(p, (-0.21 * v, 0.259 * u, 0.012), (0.21 * v, 0.259 * u, 0.012), 0.009, IVORY)
        filament(p, (0.21 * u, -0.259 * v, 0.015), (0.21 * u, 0.259 * v, 0.015), 0.009, IVORY)


def sky_tennis() -> None:
    book = Book("SkyTennis")
    p = book.part("RaisedCourt")
    board(p, 0, 0, 4.436, 11.928, DECK, SHORE, rad=0.166)
    book.block((0, 0, 0), 4.42, 11.928, DECK, role="Deck")
    for s in (-1, 1):
        _stairs(book, p, s)
        # Open-web carrier printed over the side of the platform.
        for i in range(7):
            z = -5.731 + i * 1.642
            x = s * 2.221
            p.slab((s * 2.212, 0.299, z + 0.802), (0.031, 0.397, 1.546), DUSK)
            for j in range(2):
                a = z + 0.07 + j * 0.744
                p.stroke([(x, 0.162, a), (x, 0.45, a + 0.356), (x, 0.162, a + 0.706)], 0.047, MIST, normal=X)
        railing(book, p, (s * 2.107, DECK, -5.76), (s * 2.107, DECK, 5.76), 1.912, BLUE, wire=True, space=2.13)
        for k in (-1, 1):
            railing(book, p, (s * 2.04, DECK, k * 5.772), (s * 1.214, DECK, k * 5.772), 1.296, SHORE)
        lamp(book, p, s * 1.897, 5.147 * s, DECK, s)
    lines = book.part("SkyLines")
    lines.flat(corners(0, 0, 3.457, 9.287, 0.117), DECK + 0.009, 0.014, "397baa", edge=DUSK)
    box(lines, 0, 0, DECK + 0.022, 3.31, 9.16, 0.039)
    for s in (-1, 1):
        ink(lines, s * 1.251, 0, DECK + 0.022, 0.039, 9.082, CHALK)
        ink(lines, 0, s * 2.368, DECK + 0.022, 2.463, 0.039, CHALK)
        ink(lines, 0, s * 4.484, DECK + 0.022, 0.036, 0.111, CHALK)
    ink(lines, 0, 0, DECK + 0.022, 0.037, 4.697, CHALK)
    _tennis_net(book)
    rack = book.part("StringBed", (-1.817, DECK + 0.72, -4.915), (11, 67, -18))
    _racket(rack)
    p = book.part("TennisBucket")
    p.rod((-1.451, DECK, -4.963), (-1.451, DECK + 0.366, -4.963), 0.141, CLAY, n=9, top=0.188)
    p.ring((-1.451, DECK + 0.383, -4.963), 0.197, 0.033, 0.051, IVORY, n=9)
    for j in range(3):
        a = tau * j / 3
        ball(p, (-1.451 + 0.104 * cos(a), DECK + 0.385, -4.963 + 0.104 * sin(a)), 0.086, color="def457")
    ball(p, (-1.45, DECK + 0.496, -4.963), 0.083, color="dfed68")
    ball(p, (0.83, DECK + 0.092, 3.681), 0.083, color="d5ee6c")
    book.block((-1.674, DECK, -4.921), 0.699, 0.511, 1.041)
    q = book.part("UmpireBoard", (1.63, DECK, -5.517))
    q.slab((0, 0.832, 0), (0.088, 1.664, 0.091), DUSK)
    q.slab((0, 1.699, 0), (0.787, 0.79, 0.085), PINE, "Kraft", PINE)
    q.slab((0, 2.069, -0.044), (0.787, 0.025, 0.021), CORN)
    capitals(q, "SKY", (0, 1.899, -0.061), 0.193, IVORY)
    for k, s in enumerate((-1, 1)):
        q.slab((s * 0.178, 1.537, -0.057), (0.319, 0.333, 0.037), CORN if k else IVORY)
        capitals(q, "3" if k else "6", (s * 0.178, 1.537, -0.085), 0.219, DUSK)
        for i in (-1, 1):
            q.slab((s * 0.178 + i * 0.067, 1.704, -0.08), (0.027, 0.097, 0.026), DUSK)
    book.block((1.63, DECK, -5.517), 0.787, 0.114, 2.102)
    flag(q, (0, 2.023, 0), 0.803, -1, CLAY)
    book.save()


def _oval(p: Part, r: float, width: float, y: float, color: str) -> None:
    for s in (-1, 1):
        start = 0 if s > 0 else 180
        curve(p, (0, y, s * 3.397), r, width, color, start=start, end=180 + start, n=26)
        ink(p, s * (r - width * 0.5), 0, y, width, 6.794, color)


def _roller(p: Part) -> None:
    # A slotted leather boot suspended beside the practice rail.
    side = [
        (-0.376, 0.083),
        (-0.371, 0.58),
        (-0.14, 0.61),
        (-0.076, 0.324),
        (0.243, 0.23),
        (0.352, 0.178),
        (0.377, 0.091),
        (0.25, 0.052),
        (-0.314, 0.052),
    ]
    p.cut(side, -0.117, 0.234, CLAY, edge=CORN)
    p.slab((-0.27, 0.552, 0), (0.241, 0.067, 0.248), DUSK)
    for i in range(3):
        p.beam(
            (-0.159 + i * 0.081, 0.406 - i * 0.069, -0.137),
            (-0.077 + i * 0.085, 0.397 - i * 0.069, -0.137),
            0.031,
            IVORY,
        )
    p.slab((0, 0.024, 0), (0.681, 0.056, 0.123), DUSK)
    for i in range(4):
        x = (i - 1.5) * 0.169
        p.oval((x, -0.064, -0.061), 0.079, 0.079, 0.121, PINE, n=13, edge=IRON)
        p.oval((x, -0.064, -0.072), 0.044, 0.044, 0.014, CORN, n=10)
        p.oval((x, -0.064, -0.083), 0.013, 0.013, 0.013, CHALK, n=7)


def skate_court() -> None:
    book = Book("SkateCourt")
    p = book.part("SkatingOval")
    board(p, 0, 0, 4.448, 12.943, BASE, "6cbabe", rad=0.341)
    book.block((0, 0, 0), 4.362, 12.861, BASE, role="Deck")
    _oval(p, 1.856, 1.093, 0.139, "e58a56")
    _oval(p, 1.568, 0.749, 0.147, "e9754c")
    for r in (0.789, 1.319, 1.861):
        _oval(p, r, 0.037, 0.154, CHALK)
    for s in (-1, 1):
        for z in (-2.66, -0.54, 1.611):
            for j in range(3):
                x = s * 1.589
                a = s * z + s * j * 0.166
                for k in (-1, 1):
                    stripe(p, (x + k * 0.141, 0.161, a - 0.101 * s), (x, 0.161, a), 0.044, CHALK)
        for j in range(3):
            a = s * (3.477 + 0.144 * j)
            ink(p, s * 1.421, a, 0.161, 0.736, 0.046, IVORY)
    for j in range(6):
        z = -2.94 + j * 1.112
        x = 0.643 if j % 2 else 0.377
        p.disc((x, 0.153, z), 0.147, 0.033, DUSK, n=9)
        p.rod((x, 0.152, z), (x, 0.368, z), 0.114, CLAY, n=9, top=0.029)
        p.rod((x, 0.243, z), (x, 0.292, z), 0.083, CHALK, n=9, top=0.064)
    p = book.part("LowPracticeRail")
    for z in (-0.761, 0.761):
        p.slab((-0.45, 0.179, z), (0.311, 0.1, 0.199), NAVY)
        p.beam((-0.45, 0.121, z), (-0.45, 0.684, z), 0.077, DUSK)
    p.rod((-0.45, 0.693, -1.136), (-0.45, 0.693, 1.136), 0.051, IVORY, n=7)
    book.block((-0.45, 0.13, 0), 0.228, 2.264, 0.634, role="Rail")
    for s in (-1, 1):
        for k in (-1, 1):
            railing(book, p, (s * 2.103, 0.13, k * 1.073), (s * 2.103, 0.13, k * 5.917), 0.847, BLUE, lower=True)
            p.beam((s * 2.099, 0.964, 5.94 * k), (s * 1.79, 0.964, 6.259 * k), 0.059, BLUE)
            railing(book, p, (s * 1.79, 0.13, k * 6.259), (s * 1.17, 0.13, k * 6.259), 0.846, BLUE)
    ramp = book.part("LearnToGlide", (-0.599, BASE, 0))
    for s in (-1, 1):
        points = [
            (-0.347, 0.011, s * 1.521),
            (0.352, 0.011, s * 1.521),
            (0.352, 0.341, s * 3.087),
            (-0.347, 0.341, s * 3.087),
        ]
        ramp.panel(points, (0, -0.022, 0), CORN, "Kraft", SAND)
        for k in (-1, 1):
            x = 0.329 * k
            ramp.panel(
                [(x, 0.011, s * 1.53), (x, 0.341, s * 3.087), (x, 0, s * 3.087)],
                (-k * 0.031, 0, 0),
                SAND,
                "Card",
                DUSK,
            )
        ramp.slab((0, 0.161, s * 3.217), (0.696, 0.319, 0.274), CLAY)
        book.block((-0.599, BASE + 0.009, s * 2.304), 0.71, 1.566, 0.329, 0 if s > 0 else 180, "Ramp", rise=0.333)
        book.block((-0.599, BASE, s * 3.217), 0.71, 0.27, 0.321, role="Deck")
    q = book.part("RentalRack", (-1.673, BASE, -5.581))
    q.slab((0, 0.469, 0), (0.096, 0.942, 0.263), DUSK)
    q.slab((0, 0.716, 0), (0.856, 0.089, 0.367), IVORY, "Kraft", EARTH)
    q.slab((0, 1.103, 0.113), (0.877, 0.887, 0.071), SHORE, "Card", DUSK)
    _roller(book.part("InlineBoot", (-1.671, BASE + 0.907, -5.593)))
    book.block((-1.673, BASE, -5.581), 0.867, 0.397, 1.584)
    book.save()
