"""A hand-pleated sunshade and two separate folding café chairs."""

from __future__ import annotations

from math import pi, sin, sqrt, tau

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    INK,
    MINT,
    RED,
    SHADOW,
    Part,
    Vector,
    Y,
    Z,
    tint,
)
from south_foliage import polar
from south_street_stock import BLUE, CHAIR, DESK, WOOD, mat, silhouette, tube

SEAT_X = 0.912
RADIUS = 1.439
POPPY = ("f36138", "fff1c9", "e84331", "fff4d8")


def _flounce(rim: Vector, end: Vector, i: int) -> tuple[Vector, Vector, Vector]:
    x = i / 6
    t = rim.lerp(end, x) + Y * (0.041 * sin(pi * x))
    low = t - Y * (0.097 + 0.089 * sin(pi * x))
    return t, low + Y * 0.021, low


def _canopy(p: Part, far: bool) -> None:
    span = 12
    point = Y * 2.863
    for k in range(span):
        dye = POPPY[k % 4]
        a = tau * k / span
        b = tau * (k + 1) / span
        q = polar(a)
        r = polar(b)
        rim = q * RADIUS + Y * 2.219
        end = r * RADIUS + Y * 2.219
        mid = (rim + end) * 0.5 + Y * 0.041
        if far:
            crest = point.lerp(rim, 0.52) + Y * 0.139
            crest2 = point.lerp(end, 0.52) + Y * 0.139
            p.face([point, crest, crest2], dye, "Origami")
            p.face([crest, rim, end, crest2], dye, "Origami")
            p.face([rim, end, end - Y * 0.098, (rim + end) * 0.5 - Y * 0.152, rim - Y * 0.098], dye, "Origami")
            continue
        knee = point.lerp(rim, 0.566) + Y * 0.132
        knee2 = point.lerp(end, 0.566) + Y * 0.132
        valley = (knee + knee2) * 0.5 + Y * 0.061
        for j, (v, corner, edge, lip) in enumerate(((knee, valley, rim, mid), (valley, knee2, mid, end))):
            ink = dye if j else tint(dye, 0.115, SHADOW)
            p.face([point, v, corner], ink, "Origami")
            p.face([v, edge, lip, corner], tint(ink, 0.082), "Origami")
        for j in range(6):
            h, u, v = _flounce(rim, end, j)
            m, s, t = _flounce(rim, end, j + 1)
            p.face([h, m, s, u], dye, "Origami")
            p.face([u, s, t, v], WOOD[5] if k % 2 else CUT, "Origami")
        tube(p, point - Y * 0.024, knee - Y * 0.017, 0.023, WOOD[1], "Kraft")
        tube(p, knee - Y * 0.017, rim - Y * 0.011, 0.021, WOOD[2], "Kraft")
        tube(p, Y * 2.116, knee - Y * 0.026, 0.024, WOOD[2], "Kraft")
        p.rod(rim - Y * 0.063, rim + Y * 0.041, 0.026, GOLD, n=5, top=0.014)
    if far:
        silhouette(p, (0, 0, 0), (0, 2.943, 0), 0.063, WOOD[1], "Kraft")
        return
    p.rod((0, 0.049, 0), (0, 2.946, 0), 0.043, WOOD[2], "Kraft", n=9, top=0.028)
    p.rod((0, 2.791, 0), (0, 2.899, 0), 0.227, RED, "Origami", n=12, top=0.074)
    p.disc((0, 2.924, 0), 0.081, 0.043, GOLD, n=8)
    p.rod((0, 2.911, 0), (0, 2.993, 0), 0.063, WOOD[1], "Kraft", n=8, top=0.013)
    for y in (1.918, 2.067, 2.158, 2.819):
        p.disc((0, y, 0), 0.061, 0.048, GOLD, n=8, edge=WOOD[2])
    p.rod((0, 1.916, 0), (0, 2.088, 0), 0.054, BLUE[1], n=8)
    tube(p, (0, 2.043, 0), (0.138, 2.043, 0), 0.019, WOOD[0], "Kraft")
    p.rod((0.138, 2.048, 0), (0.138, 1.945, 0), 0.024, RED, n=6)


def _chair(p: Part, far: bool, side: int) -> None:
    p.local((side * SEAT_X, 0, 0), (0, 90 * side, 0))
    paint = BLUE[2] if side > 0 else "b34e35"
    strut = silhouette if far else tube
    for s in (-1, 1):
        x = s * 0.217
        strut(p, (x, 0.003, -0.233), (x, CHAIR + 0.503, 0.318), 0.039, paint)
        strut(p, (x, 0.007, 0.246), (x, CHAIR - 0.054, -0.192), 0.039, paint)
        if not far:
            strut(p, (x, 0.411, -0.222), (x, 0.411, 0.219), 0.041, paint)
            p.rod((x, 0.227, -0.011), (x + s * 0.042, 0.227, -0.011), 0.027, GOLD, n=7)
            p.rod((x, CHAIR - 0.058, 0.213), (x, CHAIR + 0.424, 0.313), 0.032, paint, n=6)
            for z in (-0.226, 0.243):
                p.disc((x, 0.037, z), 0.039, 0.037, BLUE[0], n=6)
        else:
            strut(p, (x, CHAIR - 0.058, 0.213), (x, CHAIR + 0.424, 0.313), 0.048, paint)
    if far:
        p.slab((0, CHAIR - 0.031, 0), (0.512, 0.062, 0.466), WOOD[4], "Kraft")
        p.face([(-0.263, 0.727, 0.252), (0.263, 0.727, 0.252), (0.263, 0.977, 0.317), (-0.263, 0.977, 0.317)], paint)
    else:
        for k in range(5):
            z = (k - 2) * 0.092
            p.slab((0, CHAIR - 0.026, z), (0.514, 0.052, 0.081), WOOD[4 + k % 2], "Kraft", WOOD[1])
            for s in (-1, 1):
                mat(p, s * 0.209, CHAIR + 0.003, z, 0.019, 0.018, WOOD[1], "Kraft")
        for j in range(3):
            y = CHAIR + 0.252 + j * 0.097
            z = 0.24 + 0.019 * j
            p.panel(
                [(-0.252, y, z), (0.252, y, z), (0.252, y + 0.081, z + 0.015), (-0.252, y + 0.081, z + 0.015)],
                (0, 0, 0.033),
                paint,
                "Card",
                BLUE[0],
            )
            for s in (-1, 1):
                p.oval((s * 0.218, y + 0.043, z - 0.006), 0.014, 0.014, 0.024, GOLD, n=6)
        for z in (-0.152, 0.169):
            tube(p, (-0.213, 0.114, z), (0.213, 0.114, z), 0.028, BLUE[1])
    p.local()


def _table(p: Part, far: bool) -> None:
    r = 0.572
    if far:
        p.disc((0, DESK, 0), r, 0.073, WOOD[4], "Kraft", n=12, edge=WOOD[1])
        p.rod((0, 0.042, 0), (0, DESK - 0.061, 0), 0.156, BLUE[1], n=6, top=0.098)
        p.disc((0, 0.058, 0), 0.319, 0.058, BLUE[1], n=8)
        p.slab((0.267, DESK + 0.035, -0.178), (0.241, 0.069, 0.291), CREAM, "Card", CORE)
        p.rod((-0.274, DESK, -0.099), (-0.274, DESK + 0.174, -0.099), 0.065, MINT, n=6, top=0.081)
        return
    p.rod((0, 0.052, 0), (0, DESK - 0.057, 0), 0.142, BLUE[1], n=10, top=0.086)
    p.disc((0, 0.037, 0), 0.338, 0.037, BLUE[0], n=14)
    p.disc((0, 0.074, 0), 0.247, 0.047, BLUE[2], n=12)
    p.disc((0, DESK - 0.049, 0), 0.539, 0.042, WOOD[1], "Kraft", n=22)
    for i in range(8):
        d = polar(i * pi / 4)
        p.beam(Y * 0.621, d * 0.422 + Y * (DESK - 0.086), 0.042, BLUE[0])
        tube(p, Y * 0.229, d * 0.289 + Y * 0.034, 0.037, BLUE[2])
    for i in range(-4, 5):
        u = (i - 0.462) * 0.121
        v = (i + 0.462) * 0.121
        a, b = sqrt(r * r - u * u), sqrt(r * r - v * v)
        p.flat([(-a, u), (a, u), (b, v), (-b, v)], DESK, 0.054, WOOD[i % 3 + 3], "Kraft", WOOD[1])
    p.ring((0, DESK + 0.001, 0), r + 0.013, 0.021, 0.078, WOOD[3], "Kraft", n=28, edge=WOOD[1])
    p.ring((0, DESK + 0.009, 0), 0.087, 0.031, 0.013, BLUE[1], n=12, edge=BLUE[0])


def _picnic(p: Part) -> None:
    p.local((0.268, DESK + 0.006, -0.177), (0, -66, 0))
    p.slab((0, 0.008, 0), (0.341, 0.016, 0.233), BLUE[1], "Card", INK)
    for s in (-1, 1):
        for thickness, base, delta, shade in ((0.032, 0.047, 0.016, CORE), (0.012, 0.058, 0.031, CREAM)):
            p.panel(
                [
                    (0, base, -0.105),
                    (s * 0.161, base + delta, -0.105),
                    (s * 0.161, base + delta, 0.105),
                    (0, base, 0.105),
                ],
                (0, -thickness, 0),
                shade,
                "Card",
                CUT,
            )
        for j in range(7):
            width = 0.109 if j not in (0, 6) else 0.073
            x = s * 0.02
            z = -0.079 + 0.023 * j
            q = Vector((x, 0.064, z))
            edge = q + Vector((width * s, width * 0.193, 0))
            p.face([q, edge, edge + Z * 0.006, q + Z * 0.006], BLUE[1] if j else RED)
    mat(p, -0.061, 0.092, 0.094, 0.029, 0.11, "e74e43")
    p.local((-0.274, DESK + 0.012, -0.099))
    p.disc((0, 0.011, 0), 0.115, 0.021, CREAM, n=14, edge=CORE)
    p.rod((0, 0.012, 0), (0, 0.161, 0), 0.064, MINT, n=10, top=0.084)
    p.disc((0, 0.17, 0), 0.086, 0.017, CREAM, n=12)
    p.disc((0, 0.173, 0), 0.073, 0.004, "a45432", n=12)
    p.rod((-0.015, 0.115, 0), (0.031, 0.266, 0.014), 0.009, RED, n=5)
    p.oval((0.049, 0.178, -0.037), 0.052, 0.052, 0.017, GOLD, n=11, edge="ee7b27")
    for a, b in (
        ((-0.064, 0.051, 0), (-0.118, 0.07, 0)),
        ((-0.118, 0.07, 0), (-0.129, 0.126, 0)),
        ((-0.129, 0.126, 0), (-0.063, 0.131, 0)),
    ):
        tube(p, a, b, 0.017, MINT)
    p.local()


def parasol(near: Part, far: Part) -> None:
    for sheet, reduced in ((near, False), (far, True)):
        _table(sheet, reduced)
        _canopy(sheet, reduced)
        for side in (-1, 1):
            _chair(sheet, reduced, side)
    _picnic(near)
