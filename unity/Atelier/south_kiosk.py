"""Blue cotton shades, sliding hatch, folded journals and a small wooden newsstand."""

from __future__ import annotations

from math import cos, pi, sin

from craft import (
    CORE,
    CUT,
    GOLD,
    RED,
    Part,
    Vector,
    X,
    Y,
    Z,
)
from south_street_stock import BLUE, INKS, PAPER, WOOD, eye, mat, rect, tube


def _press(p: Part, dye: str, i: int, *, leaf: bool = False) -> None:
    """Typeset the cover on the 24 x 32 cm half sheet at its own print origin."""
    base = PAPER[1 + i % 4]
    p.slab((0, 0.151, 0), (0.233, 0.319, 0.018), base, "Card", PAPER[0])
    p.slab((-0.111, 0.151, -0.003), (0.017, 0.319, 0.023), dye)
    rect(p, 0.007, 0.265, -0.011, 0.193, 0.051, dye)
    rect(p, 0.008, 0.229, -0.011, 0.192, 0.008, dye)
    if i % 3:
        for k in range(4):
            rect(p, -0.065 + 0.024 * k, 0.266, -0.014, 0.019, 0.032, PAPER[4])
        rect(p, 0.069, 0.264, -0.014, 0.044, 0.008, PAPER[3])
    else:
        for k in range(2):
            rect(p, -0.032, 0.256 + k * 0.018, -0.014, 0.095 - 0.009 * k, 0.009, PAPER[3])
        eye(p, (0.066, 0.266, -0.017), 0.018, 0.018, GOLD, n=6)
    x = 0.034 if i % 2 else -0.038
    rect(p, x, 0.166, -0.013, 0.129, 0.096, BLUE[4] if i % 2 else "e88f55")
    eye(p, (x - 0.021, 0.185, -0.015), 0.019, 0.019, PAPER[4], n=9)
    p.face(
        [
            (x - 0.064, 0.121, -0.015),
            (x - 0.019, 0.164, -0.015),
            (x, 0.143, -0.015),
            (x + 0.032, 0.174, -0.015),
            (x + 0.064, 0.121, -0.015),
        ],
        BLUE[1] if i % 2 else INKS[0],
    )
    for k in range(6):
        rect(p, -x * 2.031, 0.207 - k * 0.015, -0.013, 0.037 + 0.007 * (k % 3), 0.006, INKS[1])
    for k in range(4):
        for j in (-1, 1):
            rect(
                p,
                0.005 + j * 0.048,
                0.093 - k * 0.016,
                -0.012,
                0.077 + 0.006 * ((i + j + k) % 3),
                0.006,
                INKS[3 if k else 1],
            )
    if leaf:
        p.face([(0.117, 0.051, -0.009), (0.073, -0.008, -0.009), (0.088, 0.032, -0.058)], CUT)
        p.face([(0.103, 0.091, -0.005), (0.117, 0.051, -0.009), (0.088, 0.032, -0.058)], PAPER[2])


def _counter(p: Part, far: bool) -> None:
    p.slab((0, 0.426, 0), (2.263, 0.822, 1.133), BLUE[1], "Kraft", BLUE[2])
    p.slab((0, 0.049, 0), (2.379, 0.098, 1.221), WOOD[1], "Kraft", WOOD[0])
    p.slab((0, 0.855, -0.031), (2.611, 0.081, 1.443), WOOD[4], "Kraft", WOOD[1])
    if far:
        p.panel(
            [(-1.111, 0.103, -0.823), (1.111, 0.103, -0.823), (1.111, 0.759, -0.633), (-1.111, 0.759, -0.633)],
            (0, 0, 0.182),
            WOOD[2],
            "Kraft",
            WOOD[0],
        )
        for i in range(8):
            x = 0.266 * (i - 3.5)
            for j in range(2):
                p.local((x, 0.317 + j * 0.284, -0.797 + j * 0.081), (15.9, 0, 0))
                rect(p, 0, 0, -0.006, 0.229, 0.241, PAPER[2 + i % 3])
                rect(p, 0, 0.069, -0.012, 0.187, 0.049, INKS[(i + 3 * j) % 5])
                rect(p, 0, -0.028, -0.012, 0.121, 0.078, BLUE[3] if i % 2 else WOOD[2])
        p.local()
        p.slab((-0.446, 0.946, -0.481), (0.641, 0.128, 0.287), PAPER[3], "Card", CORE)
        p.slab((0.548, 0.957, -0.464), (0.417, 0.131, 0.259), BLUE[1], "Kraft", WOOD[1])
        for s in (-1, 1):
            p.slab((s * 1.099, 0.09, -0.797), (0.108, 0.18, 0.133), BLUE[1])
        return
    for i in range(-6, 7):
        p.slab((i * 0.174, 0.451, 0.578), (0.161, 0.673, 0.027), BLUE[2 + i % 2], "Kraft", BLUE[1])
    for s in (-1, 1):
        for j in range(-2, 3):
            p.slab((1.142 * s, 0.448, j * 0.211), (0.034, 0.693, 0.196), BLUE[2 + j % 2], "Kraft", BLUE[1])
    for j in range(2):
        z = -0.803 + j * 0.118
        y = 0.157 + j * 0.286
        p.slab((0, y - 0.013, z + 0.077), (2.241, 0.051, 0.202), WOOD[3], "Kraft", WOOD[1])
        for i in range(8):
            x = (i - 3.5) * 0.266
            p.local((x, y, z), (12 + 3 * cos(i + j), 0, (-1) ** i * (1.5 + j)))
            _press(p, INKS[(i + j * 3) % 5], i * 5 + j, leaf=i % 3 == j)
            p.local()
        p.slab((0, y + 0.047, z - 0.016), (2.211, 0.052, 0.035), WOOD[4], "Kraft", WOOD[0])
        tube(p, (-1.089, y + 0.111, z - 0.015), (1.089, y + 0.111, z - 0.015), 0.018, BLUE[0])
    for s in (-1, 1):
        x = s * 1.102
        p.beam((x, 0.081, -0.851), (x, 0.824, -0.621), 0.061, WOOD[1], "Kraft")
        p.beam((x, 0.221, -0.832), (x, 0.091, -0.547), 0.047, WOOD[0], "Kraft")
        p.slab((x, 0.074, -0.792), (0.093, 0.148, 0.108), BLUE[1])
    p.slab((0, 0.866, -0.755), (2.538, 0.016, 0.018), CUT)
    for i in range(2):
        x = -0.623 + i * 0.364
        p.local((x, 0.913, -0.491), (0, (-1) ** i * 11, 0))
        for k in range(4 - i):
            p.slab((k * 0.004, 0.038 * k, 0), (0.314, 0.035, 0.286), PAPER[k], "Card", PAPER[1])
            p.slab((-0.143, 0.038 * k, 0.003), (0.029, 0.036, 0.288), INKS[i * 2])
        mat(p, 0.031, 0.135 - 0.038 * i, -0.041, 0.198, 0.081, INKS[2 * i])
        p.local()
    p.local((0.548, 0.896, -0.464), (0, -9, 0))
    p.slab((0, 0.066, 0), (0.398, 0.132, 0.276), WOOD[1], "Kraft", WOOD[0])
    p.slab((0, 0.11, 0.014), (0.417, 0.07, 0.249), BLUE[1])
    p.rod((0, 0.132, 0.018), (0, 0.193, 0.018), 0.09, GOLD, n=10, top=0.031)
    p.disc((0, 0.21, 0.018), 0.034, 0.027, WOOD[0], "Kraft", n=8)
    for k in range(3):
        rect(p, (k - 1) * 0.092, 0.054, -0.141, 0.068, 0.018, CUT)
    p.local()


def _case(p: Part, far: bool) -> None:
    p.slab((0, 1.558, 0.561), (2.242, 1.368, 0.094), WOOD[3], "Kraft", WOOD[1])
    for s in (-1, 1):
        for z in (-0.561, 0.561):
            p.slab((s * 1.153, 1.539, z), (0.119, 1.407, 0.126), WOOD[1], "Kraft", WOOD[0])
        for y in (1.104, 2.066):
            p.slab((s * 1.151, y, 0), (0.079, 0.066, 1.111), WOOD[2], "Kraft")
    if far:
        p.face([(-1.107, 1.087, 0.488), (1.107, 1.087, 0.488), (1.107, 2.067, 0.488), (-1.107, 2.067, 0.488)], BLUE[0])
        for j in range(2):
            p.slab((0, 1.099 + 0.447 * j, 0.395), (2.196, 0.042, 0.221), WOOD[4], "Kraft")
            for i in range(-3, 4):
                rect(p, i * 0.294, 1.301 + 0.447 * j, 0.311, 0.222, 0.316, INKS[(i + j) % 5])
                rect(p, i * 0.294, 1.397 + 0.447 * j, 0.308, 0.147, 0.054, PAPER[2])
        for s in (-1, 1):
            p.local((s * 1.213, 1.183, 0), (0, -90 * s, 0))
            for j in (-1, 0, 1):
                rect(p, j * 0.285, 0, -0.009, 0.23, 0.31, PAPER[2])
                rect(p, j * 0.285, 0.069, -0.014, 0.183, 0.079, INKS[(j + s) % 5])
            p.local()
        rect(p, 0, 1.51, 0.641, 2.081, 0.988, BLUE[2])
        for j in range(5):
            rect(p, 0, 1.167 + 0.189 * j, 0.646, 1.989, 0.053, BLUE[1])
        return
    for j in range(2):
        y = 1.019 + j * 0.479
        p.slab((0, y, 0.404), (2.211, 0.039, 0.247), WOOD[4], "Kraft", WOOD[1])
        p.slab((0, y + 0.218, 0.488), (2.207, 0.401, 0.029), BLUE[0])
        for i in range(-6, 7):
            h = 0.274 + 0.048 * sin(i * 0.19 + j * 1.53) + 0.045 * cos(i * 2.43)
            x = 0.159 * i
            ink = INKS[(j * 2 + i) % 5]
            p.slab((x, y + 0.024 + h * 0.5, 0.376), (0.131, h, 0.134), PAPER[0], "Card", ink)
            rect(p, x, y + h - 0.048, 0.306, 0.107, 0.061, PAPER[3])
            rect(p, x, y + h - 0.031, 0.303, 0.083, 0.014, ink)
            rect(p, x, y + 0.098, 0.304, 0.067, 0.007, PAPER[3])
    for s in (-1, 1):
        p.local((s * 1.179, 1.023, 0), (0, -90 * s, 0))
        p.slab((0, 0, 0), (0.987, 0.047, 0.151), WOOD[3], "Kraft")
        for j in (-1, 0, 1):
            p.local((s * 1.213, 1.053, j * 0.285), (0, -90 * s, 0))
            _press(p, INKS[(j + s) % 5], 2 * j + s)
        p.local()
    p.local((0, 0, 0.613), (0, 180, 0))
    p.slab((0, 1.535, 0), (2.179, 1.213, 0.016), BLUE[1], "Kraft", BLUE[0])
    for sign in (-1, 1):
        x = 0.534 * sign
        p.slab((x, 1.553, -0.026), (0.977, 1.094, 0.039), WOOD[3], "Kraft", WOOD[1])
        for j in range(8):
            y = 1.129 + j * 0.121
            p.panel(
                [
                    (x - 0.434, y, -0.097),
                    (x + 0.434, y, -0.097),
                    (x + 0.434, y + 0.091, -0.036),
                    (x - 0.434, y + 0.091, -0.036),
                ],
                (0, 0.023, 0.008),
                BLUE[3 - j % 2],
                "Kraft",
                BLUE[1],
            )
        p.slab((sign * 0.078, 1.466, -0.083), (0.041, 0.171, 0.052), WOOD[0], "Kraft")
    p.local()


def _cotton(p: Part, far: bool) -> None:
    for s in (-1, 1):
        if far:
            p.face(
                [
                    (s * 1.156, 2.211, -0.619),
                    (s * 0.401, 2.211, -0.619),
                    (s * 0.961, 1.546, -0.653),
                    (s * 0.789, 0.939, -0.658),
                    (s * 1.137, 0.939, -0.659),
                ],
                BLUE[2],
                "Origami",
            )
            continue
        for i in range(10):

            def knot(j: int, s: int = s) -> list[Vector]:
                u = j / 10
                fold = 0.039 * cos(j * pi)
                return [
                    Vector((s * (0.305 + 0.826 * u), 2.218, -0.621 + fold)),
                    Vector((s * (0.601 + 0.528 * u), 1.889 + 0.086 * sin(pi * u), -0.653 + fold)),
                    Vector((s * (0.977 + 0.136 * u), 1.478, -0.721 + fold * 0.39)),
                    Vector((s * (0.838 + 0.298 * u), 1.245, -0.661 + fold * 0.771)),
                    Vector((s * (0.753 + 0.401 * u), 1.024 + 0.063 * cos(u * 5.291), -0.623 + fold)),
                ]

            a, b = knot(i), knot(i + 1)
            for j in range(4):
                c = BLUE[3 - i % 2] if i else BLUE[4]
                p.face([a[j], b[j], b[j + 1], a[j + 1]], c, "Origami")
            p.face([a[-1], b[-1], b[-1] - Y * 0.023, a[-1] - Y * 0.023], CUT, "Origami")
        p.slab((s * 1.047, 1.483, -0.732), (0.181, 0.051, 0.092), GOLD, "Kraft", CORE)
        for d in (-1, 1):
            p.beam((s * 1.051, 1.492, -0.793), (s * 1.051 + d * 0.069, 1.374, -0.794), 0.023, CUT)
        p.oval((s * 1.048, 1.481, -0.812), 0.036, 0.031, 0.022, RED, n=7)


def _awning(p: Part, far: bool) -> None:
    p.slab((0, 2.154, 0), (2.549, 0.117, 1.467), WOOD[2], "Kraft", WOOD[0])
    for sign in (-1, 1):
        a = Vector((-1.378, 2.391, 0))
        b = Vector((1.378, 2.391, 0))
        c = Vector((1.378, 2.177, 0.893 * sign))
        d = Vector((-1.378, 2.177, 0.893 * sign))
        if far:
            p.face([a, b, c, d], BLUE[2])
        else:
            p.panel([a, b, c, d], (0, -0.036, 0), BLUE[2], "Card", BLUE[0])
            for i in range(13):
                x = (i - 6) * 0.223
                tube(p, (x, 2.404, 0), (x, 2.187, 0.892 * sign), 0.024, BLUE[4])
        for j in range(11):
            x = (j - 5) * 0.25
            dye = BLUE[2] if j % 2 else BLUE[3]
            points = [
                (x - 0.124, 2.171),
                (x + 0.124, 2.171),
                (x + 0.124, 2.064),
                (x + 0.05, 2.019),
                (x - 0.05, 2.019),
                (x - 0.124, 2.064),
            ]
            if far:
                rect(p, x, 2.107, sign * 0.882, 0.25, 0.164, dye, "Origami")
            else:
                p.cut(points, sign * 0.888 - 0.009, 0.018, dye, "Origami", BLUE[1])
                rect(p, x, 2.092, sign * 0.902, 0.248, 0.018, CUT, "Origami")
        p.slab((0, 2.185, sign * 0.887), (2.771, 0.065, 0.066), BLUE[1], "Card", BLUE[0])
        if not far:
            for j in range(2):
                y = 2.131 + j * 0.041
                p.slab((0, y, sign * 0.687), (2.51, 0.032, 0.043), WOOD[3], "Kraft")
        x = 1.369 * sign
        p.face([(x, 2.163, -0.897), (x, 2.163, 0.897), (x, 2.387, 0)], WOOD[4], "Kraft")
        if not far:
            for j in range(5):
                z = (j - 2) * 0.249
                tube(p, (x, 2.181, z), (x, 2.343 - abs(z) * 0.263, z), 0.025, BLUE[0])
    p.slab((0, 2.412, 0), (2.818, 0.071, 0.084), BLUE[0], "Card", BLUE[1])


def _emblem(p: Part, far: bool) -> None:
    p.slab((0, 2.469, -0.593), (1.227, 0.389, 0.083), WOOD[2], "Kraft", WOOD[1])
    p.slab((0, 2.468, -0.645), (1.178, 0.319, 0.047), BLUE[0], "Card", BLUE[2])
    for s in (-1, 1):
        q = Vector((0.022 * s, 2.365, -0.702))
        points = [q, q + X * s * 0.194 + Y * 0.046, q + X * s * 0.194 + Y * 0.214, q + Y * 0.174]
        p.face(points, CUT)
        if not far:
            tube(p, q - Y * 0.035, q + X * s * 0.227 + Y * 0.016, 0.018, RED)
            for i in range(3):
                a = q + X * s * 0.035 + Y * (0.044 + 0.046 * i) - Z * 0.003
                b = a + X * s * 0.119 + Y * 0.029
                p.face([a, b, b + Y * 0.013, a + Y * 0.013], BLUE[2])
            for i in range(4):
                x = s * (0.303 + i * 0.06)
                rect(p, x, 2.477, -0.671, 0.034, 0.089 + 0.046 * (i % 2), GOLD)
            p.slab((s * 0.423, 2.301, -0.593), (0.083, 0.198, 0.082), WOOD[0], "Kraft")
        else:
            rect(p, 0.392 * s, 2.476, -0.673, 0.191, 0.086, GOLD)


def kiosk(near: Part, far: Part) -> None:
    for sheet, reduced in ((near, False), (far, True)):
        _counter(sheet, reduced)
        _case(sheet, reduced)
        _cotton(sheet, reduced)
        _awning(sheet, reduced)
        _emblem(sheet, reduced)
