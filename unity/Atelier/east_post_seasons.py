"""Spring blossom, a flower clock, summer heliotropes and autumn's folded fans."""

from __future__ import annotations

import itertools
from math import cos, sin, tau

from craft import CORE, GOLD, Part, Vector, Z, tint
from east_post_stock import (
    BLOOM,
    BRICK,
    EARTH,
    GILT,
    JADE,
    LEMON,
    LIGHT,
    MANGO,
    OCEAN,
    ORE,
    PEACH,
    PEARL,
    PECAN,
    PETAL,
    RED,
    ROSE,
    SAGE,
    SNOW,
    SOY,
    SPRUCE,
    WINE,
    binding,
    card,
    leaf,
    line,
)


def _bud(p: Part, x: float, y: float, z: float, r: float, color: str) -> None:
    for k in range(5):
        t = 0.316 + tau * k / 5
        a, b = cos(t), sin(t)
        outline = [
            (x + r * (a * u - b * v), y + r * (b * u + a * v))
            for u, v in (
                (0.039, 0),
                (0.389, -0.369),
                (0.764, -0.407),
                (1, -0.151),
                (0.84, 0),
                (0.97, 0.189),
                (0.623, 0.396),
                (0.282, 0.217),
            )
        ]
        p.cut(outline, z, 0.026, color if k % 2 else tint(color, 0.252, SNOW), "Origami", ROSE, BLOOM)
    p.oval((x, y, z - 0.016), r * 0.267, r * 0.267, 0.023, RED, "Card", 10)
    p.oval((x, y, z - 0.022), r * 0.137, r * 0.137, 0.012, LIGHT, "Gold", 7)


def blossom(p: Part) -> None:
    binding(p, 0.718, JADE)
    p.cut(
        [
            (-0.18, 0.08),
            (-0.047, 1.439),
            (-0.189, 1.921),
            (-0.123, 2.365),
            (0.031, 2.33),
            (0.072, 1.862),
            (0.132, 1.546),
            (0.066, 0.365),
            (0.139, 0.08),
        ],
        -0.03,
        0.124,
        PECAN,
        "Kraft",
        EARTH,
    )
    line(p, [(-0.084, 0.239), (0.026, 1.491), (-0.113, 1.939)], -0.043, 0.024, PEACH)
    twigs = [
        ((0.038, 1.159), (-0.367, 1.891), (-0.595, 2.317)),
        ((0.008, 1.352), (0.318, 1.89), (0.463, 2.582)),
        ((-0.037, 1.667), (-0.341, 2.239), (-0.177, 2.831)),
        ((-0.042, 1.917), (0.197, 2.411), (0.11, 2.673)),
    ]
    for a, b, c in twigs:
        line(p, [a, b, c], -0.029, 0.089, EARTH, 0.07)
        line(p, [a, b, c], -0.047, 0.024, PEACH)
    for i, (x, y, r) in enumerate(
        (
            (-0.521, 2.232, 0.338),
            (0.384, 2.287, 0.422),
            (-0.406, 2.631, 0.381),
            (0.101, 2.793, 0.388),
            (-0.03, 2.257, 0.447),
            (0.593, 2.494, 0.283),
        )
    ):
        p.oval((x, y, 0.003), r * 0.951, r * 0.819, 0.103, ROSE, "Kraft", 10, edge=BRICK)
        _bud(p, x, y, -0.041 - i * 0.011, r, BLOOM if i % 2 else PETAL)
    _bud(p, -0.161, 2.422, -0.115, 0.242, SNOW)
    _bud(p, 0.368, 2.606, -0.123, 0.151, PETAL)
    for x, y, t in ((-0.287, 1.898, 2.389), (0.163, 2.132, 0.449), (-0.268, 2.729, 2.281)):
        leaf(p, x, y, -0.077, t, 0.323, 0.146, SAGE, SPRUCE)
    for i in range(3):
        t = 0.39 + i * 1.797
        p.oval(
            (0.084 + 0.568 * cos(t), 1.728 + 0.137 * sin(t), -0.071), 0.049, 0.087, 0.023, PETAL, "Origami", 8
        )


def _fan(p: Part, x: float, y: float, z: float, t: float, r: float, dye: str) -> None:
    base = Vector((x, y, z))

    def tip(a: float, scale: float, shift: float = 0) -> Vector:
        angle = t + a
        return base + Vector((cos(angle) * scale * r, sin(angle) * scale * r, shift))

    ridges = [
        tip(-0.991 + j * 0.198, (0.681 if j == 5 else 0.959 if j % 2 else 1), -0.031 * (j % 2))
        for j in range(11)
    ]
    for j, (a, b) in enumerate(itertools.pairwise(ridges)):
        p.panel((base, a, b), Z * 0.017, dye if j % 2 else tint(dye, 0.187, LIGHT), "Origami", GILT, MANGO)
    for j in (1, 3, 7, 9):
        p.beam(base - Z * 0.007, ridges[j] - Z * 0.006, 0.011, ORE, "Kraft")


def ginkgo(p: Part) -> None:
    binding(p, 0.703, ORE)
    p.cut(
        [
            (-0.191, 0.082),
            (-0.047, 1.383),
            (-0.083, 2.108),
            (-0.022, 2.713),
            (0.046, 2.316),
            (0.097, 1.816),
            (0.083, 0.417),
            (0.191, 0.082),
        ],
        -0.024,
        0.12,
        EARTH,
        "Kraft",
        PECAN,
    )
    line(p, [(-0.096, 0.087), (-0.017, 1.484), (0.016, 2.501)], -0.048, 0.031, PEACH)
    for i, (x, y, r, t) in enumerate(
        (
            (0.06, 2.412, 0.633, 1.53),
            (-0.139, 2.333, 0.557, 2.129),
            (0.201, 2.192, 0.634, 0.97),
            (-0.339, 1.988, 0.531, 2.422),
            (0.398, 1.891, 0.528, 0.824),
            (-0.286, 1.627, 0.566, 2.772),
            (0.296, 1.557, 0.571, 0.501),
            (-0.132, 1.848, 0.546, 1.887),
            (0.044, 1.525, 0.596, 1.191),
        )
    ):
        z = -0.028 - i * 0.009
        line(p, [(0, y - 0.347), (x, y)], z + 0.019, 0.071, PECAN)
        _fan(p, x, y, z, t, r, (MANGO, GILT, LEMON, "ea763a", "ffba2b")[i % 5])
    _fan(p, -0.339, 1.047, -0.086, 2.225, 0.291, LEMON)
    _fan(p, 0.296, 0.714, -0.11, 0.497, 0.272, GILT)


def clock(p: Part) -> None:
    binding(p, 1.189, JADE)
    y = 0.663
    for r, z, c in (
        (0.576, 0.017, SPRUCE),
        (0.551, -0.026, SAGE),
        (0.467, -0.061, ORE),
        (0.418, -0.083, PEARL),
        (0.371, -0.097, OCEAN),
    ):
        p.oval((0, y, z), r, r, 0.069, c, "Card", 32, edge=CORE)
    for i in range(12):
        t = i * tau / 12
        x, u = cos(t), sin(t)
        p.oval((x * 0.312, y + u * 0.312, -0.108), 0.036, 0.036, 0.022, LIGHT if i % 3 else SNOW, "Gold", 8)
        _bud(p, x * 0.503, y + u * 0.503, -0.079, 0.076 if i % 2 else 0.103, (PETAL, RED, LEMON)[i % 3])
    # 10:09 on the miniature face, with offset hands and a brass centre pin.
    for t, r, w, c in ((2.421, 0.201, 0.074, GOLD), (0.627, 0.294, 0.048, SNOW)):
        p.beam((0, y, -0.131), (cos(t) * r, y + sin(t) * r, -0.131), w, c, "Card", 0.023)
    p.oval((0, y, -0.149), 0.058, 0.058, 0.047, BRICK, "Card", 9, edge=GILT)


def _sun(p: Part, x: float, y: float, r: float, z: float, petals: int) -> None:
    p.oval((x, y, z + 0.012), r * 0.729, r * 0.729, 0.057, GILT, "Card", 14, edge=EARTH)
    centre = Vector((x, y, z))
    for i in range(petals):
        t = (i + 0.179) * tau / petals
        axis = Vector((cos(t), sin(t), 0)) * r
        offset = Vector((-axis.y, axis.x, 0)) * 0.191
        start = centre + axis * 0.337
        crest = centre + axis * 0.739 - Z * 0.039
        for sign in (-1, 1):
            edge = centre + axis * 0.737 + offset * sign
            p.panel(
                (start, edge, centre + axis, crest), Z * 0.012, LEMON if sign > 0 else MANGO, "Origami", GILT
            )
    p.oval((x, y, z - 0.061), r * 0.458, r * 0.458, 0.061, EARTH, "Card", 14, edge=ORE)
    p.oval((x, y, z - 0.068), r * 0.349, r * 0.349, 0.013, WINE, "Card", 12)
    for k in range(6):
        p.oval(
            (x + r * 0.222 * cos(k * tau / 6), y + r * 0.222 * sin(k * tau / 6), z - 0.076),
            0.013,
            0.013,
            0.014,
            PEACH,
            "Kraft",
            6,
        )


def sunflowers(p: Part) -> None:
    binding(p, 1.184, SPRUCE)
    for i, (x, y, r) in enumerate(((-0.396, 0.91, 0.274), (0.38, 1.111, 0.247), (-0.038, 1.316, 0.346))):
        line(p, [(x * 0.723, 0.091), (x, y)], 0.041, 0.069, SPRUCE, 0.051)
        for sign in (-1, 1):
            leaf(p, x * 0.852, 0.37 + i * 0.128, -0.038, 1.619 - sign * 1.024, 0.375, 0.171, SAGE, SOY)
        _sun(p, x, y, r, -0.024 - 0.026 * i, 11 if i < 2 else 14)
    for x in (-0.586, -0.308, 0.267, 0.558):
        p.cut(
            [(x - 0.046, 0.069), (x + 0.046, 0.069), (x + 0.046, 0.404), (x, 0.453), (x - 0.046, 0.404)],
            -0.116,
            0.068,
            PEARL,
            "Kraft",
            ORE,
        )
    for y in (0.151, 0.318):
        card(p, 0, y, -0.132, 1.262, 0.046, 0.041, PEACH, ORE)
