"""Cut-paper ceilings which turn into illustrated backdrops when a hall unfolds."""

from __future__ import annotations

from math import cos, sin

from craft import CORE, CREAM, CUT, GOLD, PALE, RED, SUN, Book, Part
from east_binding import BIND, BLUE, CHARCOAL, CINNAMON, SEA, STRAW, TIDAL
from joinery import wall
from lettering import mail_plane


def plate(book: Book, cover: Part, color: str, *, x: float = 0, width: float = 7.636) -> Part:
    p = book.part("CeilingPrint", (x, BIND - 0.055, 0.177), (-90, 0, 0), parent=cover)
    a = width / 2
    wall(p, 0, 0, -0.018, width + 0.126, 3.713, 0.031, STRAW, "Kraft", CORE)
    wall(p, 0, 0, -0.034, width, 3.591, 0.024, CREAM, "Book")
    p.cut(
        [
            (-a + 0.153, -1.476),
            (-a + 0.333, -1.648),
            (a - 0.336, -1.648),
            (a - 0.149, -1.479),
            (a - 0.149, 1.479),
            (a - 0.333, 1.648),
            (-a + 0.333, 1.648),
            (-a + 0.149, 1.476),
        ],
        -0.043,
        0.014,
        color,
        "Book",
        CORE,
    )
    for s in (-1, 1):
        for t in (-1, 1):
            p.oval((s * (a - 0.138), t * 1.642, -0.067), 0.054, 0.054, 0.038, GOLD, "Gold", 8)
    return p


def river_sketch(book: Book, cover: Part) -> None:
    p = plate(book, cover, SEA)
    p.oval((-1.637, 0.57, -0.057), 0.812, 0.812, 0.023, "ffc050", "Gold", 21)
    for i in range(3):
        x = -2.705 + i * 2.133
        y = 1.067 + 0.17 * sin(i * 4)
        for j in range(3):
            p.oval(
                (x + 0.244 * j, y + 0.093 * (j % 2), -0.062 - 0.005 * j),
                0.272,
                0.116 + 0.079 * (j % 2),
                0.026,
                PALE,
                "Book",
                13,
            )
    for k in range(3):
        line = [(i * 0.18 - 3.42, 0.041 + 0.147 * sin(i * 0.478 + k * 3) - k * 0.473) for i in range(39)]
        p.cut(
            [(-3.42, -1.546), *line, (3.42, -1.546)],
            -0.067 - 0.012 * k,
            0.016,
            ("6cbaac", TIDAL, BLUE)[k],
            "Torn",
            CUT,
        )
    for j, (x, y, scale) in enumerate(
        ((-2.18, -0.582, 0.83), (-0.755, -0.821, 0.533), (1.836, -0.578, 0.98))
    ):
        for tri, shade in [
            (((-0.691, 0), (0.662, 0), (0.433, -0.218), (-0.414, -0.218)), PALE),
            (((-0.441, 0.067), (-0.033, 0.067), (-0.033, 0.827)), CREAM),
            (((0.019, 0.068), (0.399, 0.068), (0.019, 0.497)), RED if j != 1 else STRAW),
        ]:
            p.cut([(x + u * scale, y + v * scale) for u, v in tri], -0.108, 0.019, shade, "Origami", CORE)
    for i in range(11):
        t = i / 11
        x = -0.836 + t * 2.963
        y = 0.57 - 0.206 * sin(t * 5)
        p.beam((x, y, -0.103), (x + 0.127, y - 0.05 * cos(t * 5), -0.103), 0.025, RED, "Book")
    mail_plane(p, (2.476, 1.028, -0.126), 0.824, CREAM)


def night_book(book: Book, cover: Part) -> None:
    p = plate(book, cover, "344a71")
    p.oval((1.961, 0.488, -0.059), 0.811, 0.811, 0.023, GOLD, "Gold", 25)
    p.oval((2.243, 0.695, -0.065), 0.723, 0.717, 0.018, "344a71", "Book", 25)
    for k in range(21):
        x = -3.211 + k * 0.31
        y = 0.789 + 0.657 * sin(k * 2.301)
        if (x - 2) ** 2 + (y - 0.53) ** 2 < 0.87:
            continue
        p.oval((x, y, -0.074), 0.037, 0.037, 0.018, PALE, "Lamplight", 5)
        if k % 3 == 1:
            p.beam((x, y - 0.117, -0.077), (x, y + 0.117, -0.077), 0.019, CREAM)
            p.beam((x - 0.084, y, -0.077), (x + 0.084, y, -0.077), 0.019, CREAM)
    for i in range(11):
        x = -3.074 + i * 0.607
        y = -0.415 + 0.263 * cos(i * 2.46)
        wall(p, x, y - 0.458, -0.069, 0.574, 0.917, 0.026, CHARCOAL, "Book", CORE)
        for k in range(3):
            for j in range(2):
                shade = (STRAW, BLUE, SEA, SUN)[(i * 7 + j * 7 + k) % 4]
                wall(
                    p,
                    x + 0.236 * (j - 0.5),
                    y - 0.14 - k * 0.216,
                    -0.083,
                    0.169,
                    0.144,
                    0.023,
                    shade,
                    "Lamplight" if shade == SUN else "Book",
                    CORE,
                )
    for side in (-1, 1):
        for j in range(4):
            c = (CINNAMON, CORE, PALE, CREAM)[j]
            line = [(side * i * 0.373, -1.384 + j * 0.096 + 0.312 * sin(i * 0.291)) for i in range(10)]
            p.cut(
                [*line, (side * 3.361, -1.508 + j * 0.05), (0, -1.508)],
                -0.088 - 0.009 * j,
                0.017,
                c,
                "Book",
                STRAW,
            )
