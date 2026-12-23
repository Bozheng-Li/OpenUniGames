"""A cork timetable with a hinged loose page and a reverse campus path diagram."""

from __future__ import annotations

from math import cos, sin, tau

from craft import CORE, CREAM, CUT, GOLD, INK, MINT, RED, Part, Vector, Z
from south_street_stock import BLUE, INKS, PAPER, TAB, WOOD, eye, rect, tube


def hanging_page(p: Part) -> None:
    """Rest against the board at zero degrees. Positive X lifts the free lower edge."""
    edge = 0.282

    def sheet(x: float, distance: float) -> Vector:
        curl = max(0, distance - 0.423)
        z = -curl * curl * (1.02 + x * 1.711)
        return Vector((x, -distance, z))

    for x0, x1 in zip((-0.282, -0.213, 0.079, 0.211), (-0.213, 0.079, 0.211, 0.282), strict=True):
        for a, b in ((0, 0.431), (0.431, 0.558), (0.558, 0.639), (0.639, 0.728)):
            p.face(
                [sheet(x0, a), sheet(x0, b), sheet(x1, b), sheet(x1, a)],
                "fff4d8" if x1 != 0.282 else "f6e3c3",
                "Origami",
            )
    p.face([sheet(0.211, 0.639), sheet(0.282, 0.728), sheet(0.266, 0.687) - Z * 0.028], CORE, "Origami")
    rect(p, 0, -0.082, -0.003, 0.492, 0.082, INKS[0], "Origami")
    for i in range(4):
        rect(p, -0.178 + i * 0.052, -0.082, -0.006, 0.034, 0.048, CREAM, "Origami")
    rect(p, 0.103, -0.081, -0.006, 0.211, 0.015, GOLD, "Origami")
    eye(p, (0.004, -0.265, -0.003), 0.103, 0.103, BLUE[3], n=20, stock="Origami")
    eye(p, (0.004, -0.265, -0.006), 0.087, 0.087, CREAM, n=16, stock="Origami")
    for j in range(8):
        a = j * tau / 8
        q = Vector((0.004, -0.265, -0.009))
        d = Vector((cos(a), sin(a), 0))
        stripe = d.cross(Z) * 0.004
        p.face([q + d * 0.018 - stripe, q + d * 0.07, q + d * 0.018 + stripe], BLUE[1], "Origami")
    p.face(
        [(-0.078, -0.223, -0.012), (0.071, -0.182, -0.012), (0.013, -0.301, -0.012), (-0.007, -0.253, -0.012)],
        INKS[0],
        "Origami",
    )
    for side in (-1, 1):
        for i in range(6):
            rect(p, side * 0.181, -0.191 - 0.031 * i, -0.003, 0.093 + 0.017 * (i % 3), 0.012, BLUE[1], "Origami")
    for i in range(6):
        start = 0.396 + i * 0.046
        for a, b in ((-0.223, -0.018), (0.027, edge - 0.051 - (i % 3) * 0.047)):
            p.face(
                [
                    sheet(a, start) - Z * 0.014,
                    sheet(b, start) - Z * 0.014,
                    sheet(b, start + 0.013) - Z * 0.014,
                    sheet(a, start + 0.013) - Z * 0.014,
                ],
                INKS[0] if not i else BLUE[1],
                "Origami",
            )
    for j in range(8):
        x = (j - 3.5) * 0.064
        p.face(
            [
                sheet(x - 0.026, 0.703) - Z * 0.005,
                sheet(x + 0.026, 0.703) - Z * 0.005,
                sheet(x + 0.026, 0.786) - Z * 0.005,
                sheet(x - 0.026, 0.782 - 0.033 * (j % 3)) - Z * 0.005,
            ],
            CORE if j % 3 else CUT,
            "Origami",
        )


def _flyer(p: Part, x: float, y: float, z: float, w: float, h: float, ink: str, k: int) -> None:
    p.slab((x, y, z), (w, h, 0.009), PAPER[k % 4 + 1], "Origami")
    rect(p, x, y + h * 0.316, z - 0.009, w * 0.828, h * 0.172, ink, "Origami")
    rect(p, x - w * 0.106, y + h * 0.317, z - 0.012, w * 0.447, h * 0.042, CREAM, "Origami")
    for i in range(6):
        rect(
            p,
            x,
            y + h * (0.144 - 0.097 * i),
            z - 0.009,
            w * (0.613 + 0.145 * sin(i + k)),
            h * 0.038,
            ink if not i else INKS[1],
            "Origami",
        )
    eye(p, (x, y + 0.424 * h, z - 0.014), 0.016, 0.016, RED if k % 2 else BLUE[0], n=8)
    eye(p, (x - 0.004, y + 0.424 * h + 0.004, z - 0.016), 0.006, 0.006, CREAM, n=6)


def _week(p: Part, far: bool) -> None:
    x0 = 0.566
    y0 = 1.493
    p.slab((x0, y0, -0.104), (1.179, 0.991, 0.014), PAPER[4], "Card", CORE)
    rect(p, x0, 1.905, -0.115, 1.082, 0.103, BLUE[1])
    if far:
        for i in range(7):
            x = x0 - 0.458 + i * 0.153
            for j in range(5):
                if (j + 3 * i) % 7 not in (0, 3, 4):
                    rect(
                        p,
                        x,
                        1.75 - j * 0.147,
                        -0.122,
                        0.139,
                        0.126,
                        (GOLD, "e16a4b", BLUE[4], MINT, "e29277")[((i + 2) * 3 + j * j) % 5],
                    )
        return
    for i in range(7):
        x = x0 - 0.458 + i * 0.153
        rect(p, x, 1.906, -0.12, 0.082, 0.037, CREAM)
        if i == 3:
            eye(p, (x, 1.905, -0.124), 0.051, 0.051, RED, n=10)
            eye(p, (x, 1.905, -0.128), 0.03, 0.03, CUT, n=9)
        for j in range(5):
            y = 1.75 - j * 0.147
            dye = (GOLD, "e16a4b", BLUE[4], MINT, "e29277")[((i + 2) * 3 + j * j) % 5]
            marked = (j + 3 * i) % 7 not in (0, 3, 4)
            rect(p, x, y, -0.114, 0.139, 0.126, dye if marked else PAPER[1])
            if marked:
                for k in range(2):
                    rect(p, x, y + 0.019 - k * 0.037, -0.117, 0.096 - 0.017 * k, 0.012, INKS[1])
    for sign in (-1, 1):
        p.oval((x0 + sign * 0.524, 1.989, -0.15), 0.017, 0.017, 0.046, RED, n=7)
    p.slab((x0, 0.953, -0.148), (1.22, 0.033, 0.115), WOOD[3], "Kraft")
    for i in range(3):
        p.rod(
            (0.307 + i * 0.154, 0.978, -0.172), (0.431 + i * 0.154, 0.978, -0.172), 0.012, (CREAM, RED, GOLD)[i], n=6
        )


def _face(p: Part, far: bool) -> None:
    p.slab((0, 1.495, 0), (2.659, 1.283, 0.182), WOOD[3], "Kraft", WOOD[2])
    _week(p, far)
    if far:
        rect(p, -0.514, 1.579, -0.119, 0.594, 0.807, CREAM)
        rect(p, -0.514, 1.876, -0.123, 0.493, 0.094, INKS[0])
        rect(p, -1.065, 1.591, -0.119, 0.343, 0.689, PAPER[1])
        rect(p, -1.065, 1.793, -0.123, 0.285, 0.066, BLUE[1])
        eye(p, (-0.514, 1.671, -0.124), 0.081, 0.081, BLUE[2], n=7)
        for y in (1.302, 1.373, 1.444):
            rect(p, -0.514, y, -0.123, 0.411, 0.027, INKS[1])
        rect(p, 0, 1.545, 0.12, 2.337, 0.851, "b0cc87")
        eye(p, (0.421, 1.546, 0.128), 0.484, 0.297, BLUE[4], n=9)
        return
    _flyer(p, -0.512, 1.556, -0.117, 0.639, 0.849, BLUE[2], 0)
    for j in range(2):
        p.local((-1.084, 1.299 + j * 0.499, -0.113), (0, 0, 7 if j else -6))
        _flyer(p, 0, 0, -0.002, 0.33, 0.424, INKS[2 + j * 2], j + 1)
        p.local()
    for j in range(3):
        x = -0.821 + 0.251 * j
        y = 1.016 + 0.036 * cos(j * 2.189)
        rect(p, x, y, -0.126, 0.226, 0.122, (MINT, GOLD, PAPER[2])[j], "Origami")
        for k in range(2):
            rect(p, x, y + 0.016 - k * 0.042, -0.129, 0.169 - 0.03 * k, 0.016, INKS[1], "Origami")
        eye(p, (x, y + 0.048, -0.133), 0.011, 0.011, RED, n=6)
    for sign in (-1, 1):
        x = TAB[0] + sign * 0.176
        p.rod((x, TAB[1], -0.102), (x, TAB[1], -0.211), 0.016, INK, n=6)
        p.rod((x, TAB[1], -0.207), (x, TAB[1], -0.236), 0.022, RED, n=8, top=0.036)
        eye(p, (x - 0.006, TAB[1] + 0.008, -0.238), 0.012, 0.011, CREAM, n=6)
    p.slab((0, 1.491, -0.114), (0.054, 1.143, 0.063), WOOD[2], "Kraft")
    p.local((0, 1.548, 0.104), (0, 180, 0))
    p.slab((0, 0, 0), (2.443, 0.957, 0.018), PAPER[1], "Kraft", WOOD[2])
    rect(p, 0, 0, -0.016, 2.339, 0.856, "b0cc87")
    eye(p, (-0.428, 0.012, -0.024), 0.479, 0.296, BLUE[4], n=19)
    for j in range(6):
        x = 0.062 + j * 0.169
        rect(p, x, -0.217, -0.024, 0.117, 0.186, WOOD[2 + j % 3])
        rect(p, x, 0.173, -0.024, 0.132, 0.193, BLUE[1 + j % 2])
    for d in (-1, 1):
        tube(p, (-1.171, 0.32 * d, -0.021), (1.128, 0.32 * d, -0.021), 0.047, PAPER[4])
        tube(p, (1.107, 0.32 * d, -0.021), (1.107, 0, -0.021), 0.038, PAPER[4])
    tube(p, (-1.005, -0.313, -0.026), (-0.044, 0.338, -0.026), 0.042, PAPER[3])
    eye(p, (0.164, 0.005, -0.052), 0.069, 0.069, RED, n=12)
    eye(p, (0.164, 0.005, -0.056), 0.028, 0.028, CREAM, n=10)
    p.local()


def _ridge(p: Part, far: bool) -> None:
    for sign in (-1, 1):
        x = sign * 1.343
        p.slab((x, 1.123, 0), (0.129, 2.246, 0.176), BLUE[1], "Kraft", BLUE[0])
        p.slab((0, 1.499 + sign * 0.613, 0), (2.743, 0.104, 0.253), WOOD[3], "Kraft", WOOD[1])
        p.slab((x, 0.116, 0), (0.206, 0.232, 0.392), BLUE[1], "Kraft", BLUE[0])
        if not far:
            p.slab((x, 0.056, 0), (0.264, 0.112, 0.477), WOOD[4], "Kraft", WOOD[1])
            p.slab((x, 0.723, 0), (0.152, 0.044, 0.193), WOOD[4], "Kraft")
            p.beam((x, 0.561, 0), (x - sign * 0.344, 0.865, 0), 0.065, BLUE[1], "Kraft")
            p.beam((x, 1.987, 0), (x, 2.199, sign * 0.303), 0.069, BLUE[0], "Kraft")
            for y in (0.887, 2.111):
                p.oval((x, y, -0.151), 0.031, 0.031, 0.032, GOLD, n=8)
        roof = [(-1.489, 2.314, 0), (1.489, 2.314, 0), (1.489, 2.231, 0.386 * sign), (-1.489, 2.231, 0.386 * sign)]
        if far:
            p.face(roof, BLUE[2])
        else:
            p.panel(roof, (0, -0.052, 0), BLUE[2], "Card", BLUE[1])
            p.slab((0, 2.193, 0.384 * sign), (3.016, 0.048, 0.043), BLUE[0])
            for i in range(-7, 8):
                tube(p, (i * 0.205, 2.317, 0), (i * 0.205, 2.241, 0.389 * sign), 0.024, BLUE[4])
    p.slab((0, 2.337, 0), (3.038, 0.083, 0.129), BLUE[1], "Card", BLUE[0])
    p.oval((0, 2.267, -0.431), 0.214, 0.214, 0.093, BLUE[0], n=12 if far else 24)
    eye(p, (0, 2.267, -0.434), 0.179, 0.179, CREAM, n=14 if far else 24)
    if far:
        p.face([(-0.064, 2.348, -0.439), (0, 2.272, -0.439), (0.112, 2.351, -0.439), (0, 2.224, -0.439)], INK)
        return
    for j in range(12):
        a = j * tau / 12
        eye(p, (0.153 * cos(a), 2.267 + 0.153 * sin(a), -0.438), 0.009, 0.009, BLUE[0], n=5)
    for a, b in ((0.084, 0.077), (-0.034, 0.065)):
        tube(p, (0, 2.267, -0.441), (a, 2.267 + b, -0.441), 0.018, INK)
    eye(p, (0, 2.267, -0.454), 0.016, 0.016, RED, n=8)
    p.slab((0, 2.257, -0.245), (0.209, 0.063, 0.223), BLUE[1])


def notice(near: Part, far: Part) -> None:
    for sheet, reduced in ((near, False), (far, True)):
        _ridge(sheet, reduced)
        _face(sheet, reduced)
