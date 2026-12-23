"""The two gates, the courthouse pyramid and the two fluted halls at letter scale."""

from __future__ import annotations

import itertools
from math import cos, pi, sin, sqrt

from craft import GOLD, Part, Vector, Y, Z
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    FLAME,
    GILT,
    ICE,
    INK,
    IVORY,
    JADE,
    LAGOON,
    LIGHT,
    MANGO,
    NAVY,
    OCEAN,
    ORE,
    PAPER,
    PEACH,
    PEARL,
    PECAN,
    RED,
    SKY,
    SNOW,
    WINE,
    binding,
    card,
    flare,
    line,
)
from lettering import capitals, mail_plane


def halls(p: Part) -> None:
    binding(p, 2.438, JADE)
    for x, width, high, n in ((-0.477, 0.739, 2.201, 10), (0.758, 0.481, 1.636, 7)):
        foot = width * 0.748

        def point(t: float, y: float, size: float, x: float = x) -> Vector:
            return Vector((x - size * cos(t), y, 0.021 - 0.132 * sin(t)))

        for i in range(n):
            a, b = i * pi / n, (i + 1) * pi / n
            bottom = [point(a, 0.089, foot), point(b, 0.089, foot)]
            middle = [point(a, 0.681, foot), point(b, 0.681, foot)]
            top = [point(a, high, width), point(b, high, width)]
            p.panel(
                [bottom[0], bottom[1], middle[1], middle[0]], Z * 0.159, DEEP if i % 2 else JADE, "Book", INK
            )
            p.panel([middle[0], middle[1], top[1], top[0]], Z * 0.162, OCEAN if i % 2 else DEEP, "Book", NAVY)
            p.beam(middle[0] - Z * 0.036, middle[1] - Z * 0.036, 0.052, PAPER)
            p.beam(bottom[0] - Z * 0.021, middle[0] - Z * 0.021, 0.033, PEACH)
            p.beam(top[0] - Z * 0.033, top[1] - Z * 0.033, 0.056, SNOW)
            lower, upper = middle[0], top[0]
            p.stroke(
                (lower - Z * 0.047, lower.lerp(upper, 0.511) - Z * 0.078, upper - Z * 0.041), 0.044, SNOW
            )
        p.beam(point(pi, 0.671, foot), point(pi, high, width), 0.049, SNOW)
        card(p, x, 0.327, -0.154, 0.276, 0.479, 0.081, PEARL, ORE)
        card(p, x, 0.308, -0.169, 0.198, 0.41, 0.048, INK, ORE)
        # The high hall retains the concertina profile and the annex has a low central lantern.
        if x < 0:
            for i in range(12):
                h0, h1 = high + 0.096 * (i % 2), high + 0.096 * ((i + 1) % 2)
                a = Vector((x - width + i * width / 6, h0, -0.089))
                b = Vector((x - width + (i + 1) * width / 6, h1, -0.089))
                c = Vector((b.x, h1 + 0.088, 0.091))
                d = Vector((a.x, h0 + 0.088, 0.091))
                p.panel((a, b, c, d), -Y * 0.034, SKY if i % 2 else ICE, "Origami", ORE)
                p.beam(a, b, 0.037, PEARL)
        else:
            p.disc((x, high + 0.062, 0), width, 0.089, SNOW, "Corrugated", 16, 0.176, ORE)
            p.disc((x, high + 0.153, 0), width * 0.591, 0.094, SKY, "Card", 16, 0.124, DEEP)
            p.disc((x, high + 0.182, 0), width * 0.621, 0.045, SNOW, "Card", 16, 0.147, ORE)


def _prism(p: Part, x: float, y: float, z: float, w: float, h: float) -> None:
    a = Vector((x - w, y, z))
    b = Vector((x + w, y, z))
    c = Vector((x + 0.047, y + 0.018, z - 0.097))
    tip = Vector((x - 0.04, y + h, z))
    for j, (left, right, dye) in enumerate(((a, c, SKY), (c, b, LAGOON))):
        p.panel([left, right, tip], Z * 0.062, dye, "Book", OCEAN, DEEP)
        for i in range(1, 4):
            q, r = left.lerp(tip, i / 4), right.lerp(tip, i / 4)
            p.beam(q - Z * 0.017, r - Z * 0.017, 0.019, SNOW)
            p.beam(left.lerp(right, i / 4) - Z * 0.011, r - Z * 0.013, 0.016, NAVY)
            p.beam(right.lerp(left, i / 4) - Z * 0.009, q - Z * 0.009, 0.016, PEARL)
        p.beam(left - Z * 0.021, tip - Z * 0.021, 0.029, DEEP)
    p.beam(b - Z * 0.021, tip - Z * 0.021, 0.034, DEEP)


def pyramid(p: Part) -> None:
    binding(p, 1.261, EARTH)
    card(p, 0, 0.204, 0.011, 1.117, 0.232, 0.099, PEACH, ORE)
    p.disc((0, 0.357, -0.008), 0.673, 0.149, PEARL, "Card", 20, 0.126, ORE)
    _prism(p, 0.213, 0.357, 0.072, 0.413, 0.922)
    _prism(p, -0.274, 0.357, -0.007, 0.359, 0.729)
    p.disc((0, 0.408, -0.011), 0.707, 0.037, JADE, "Card", 20, 0.148, ICE)
    flare(p, 0.116, 1.179, -0.094, 0.078)


def east_gate(p: Part) -> None:
    """A through arch, ivory archivolts and tiny raised brick headers recall the east gate."""
    binding(p, 1.737, WINE)
    for side in (-1, 1):
        card(p, side * 0.566, 0.721, -0.008, 0.47, 1.286, 0.138, BRICK, EARTH)
        card(p, side * 0.547, 0.491, -0.071, 0.517, 0.803, 0.139, "af4635", EARTH)
        card(p, side * 0.558, 0.18, -0.114, 0.526, 0.104, 0.131, PEACH, PECAN)
        for n in range(6):
            x = side * (0.481 + 0.087 * (n % 3))
            card(p, x, 0.286 + n * 0.114, -0.086, 0.136, 0.031, 0.022, "e2704d", PECAN)
        card(p, side * 0.531, 0.925, -0.105, 0.569, 0.066, 0.166, IVORY, ORE)
        card(p, side * 0.34, 0.474, -0.098, 0.041, 0.742, 0.141, PECAN, EARTH)
    card(p, 0, 1.331, -0.011, 1.61, 0.351, 0.137, BRICK, EARTH)
    card(p, 0, 1.487, -0.029, 1.673, 0.078, 0.177, PAPER, ORE)
    card(p, 0, 1.529, -0.056, 1.694, 0.066, 0.166, SNOW, PEACH)
    arch = [Vector((0.349 * cos(i * pi / 18), 0.674 + 0.398 * sin(i * pi / 18), -0.088)) for i in range(19)]
    outer = [Vector((0.437 * cos(i * pi / 18), 0.674 + 0.481 * sin(i * pi / 18), -0.074)) for i in range(19)]
    p.band(arch, outer, Z * 0.153, EARTH, "Kraft", ORE)
    p.band(outer, [Vector((q.x, 1.263, -0.058)) for q in outer], Z * 0.094, BRICK, "Card", PECAN)
    p.stroke([q - Z * 0.03 for q in arch], 0.032, PEACH)
    line(
        p,
        [(-0.666, 0.945), (-0.426, 1.181), (0, 1.364), (0.426, 1.181), (0.666, 0.945)],
        -0.121,
        0.071,
        PEARL,
        0.054,
    )
    card(p, 0, 1.356, -0.134, 0.106, 0.113, 0.071, PAPER, EARTH)
    capitals(p, "POST", (0, 1.186, -0.131), 0.138, LIGHT)


def flight(p: Part) -> None:
    """Cupped white wings, stepped masonry pier and the vermilion seal of the last envelope."""
    binding(p, 1.796, BRICK)
    for side in (-1, 1):

        def point(t: float, top: bool, thickness: float = 0, side: int = side) -> Vector:
            x = side * (0.596 + 2.613 * t)
            z = -0.04 + 0.083 * t
            y = (
                1.681 + t * 0.902 + 0.052 * t * t
                if top
                else 0.923 + 0.315 * sqrt(min(1, t / 0.061)) + 1.072 * t
            )
            return Vector((x, y, z + thickness))

        steps = [0, 0.011, 0.025, 0.043] + [0.061 + i * 0.939 / 13 for i in range(14)]
        high = [point(t, True) for t in steps]
        low = [point(t, False) for t in steps]
        p.band(low, high, Z * 0.101, EARTH, "Corrugated", ORE, PAPER)
        for i, (u, v) in enumerate(itertools.pairwise(steps)):
            a, b = point(u, False, -0.019), point(v, False, -0.019)
            c, d = point(v, True, -0.019), point(u, True, -0.019)
            p.panel([a, b, c, d], Z * 0.025, (PEARL, SNOW, PAPER)[i % 3], "Card", ORE, IVORY)
            p.beam(a - Z * 0.017, d - Z * 0.017, 0.021, PEACH, "Card")
            p.beam(a - Z * 0.012, b - Z * 0.012, 0.059, EARTH, "Kraft")
            p.beam(d - Z * 0.021, c - Z * 0.021, 0.054, GOLD, "Gold")
            p.beam(a + Y * 0.039 - Z * 0.029, b + Y * 0.039 - Z * 0.029, 0.021, MANGO, "Card")
        p.beam(low[-1] - Z * 0.041, high[-1] - Z * 0.041, 0.061, BRICK, "Kraft")
        p.oval((side * 0.627, 1.117, -0.121), 0.083, 0.083, 0.081, BRICK, "Card", 10, edge=ORE)
        p.oval((side * 0.627, 1.117, -0.139), 0.041, 0.041, 0.037, GOLD, "Gold", 8)
    p.cut(
        [(-0.611, 0.106), (0.611, 0.106), (0.611, 1.692), (0, 1.524), (-0.611, 1.692)],
        -0.077,
        0.205,
        PEARL,
        "Corrugated",
        PECAN,
        PAPER,
    )
    line(p, [(-0.616, 1.682), (0, 1.517), (0.616, 1.682)], -0.107, 0.047, GOLD, 0.042, "Gold")
    for i in range(9):
        x = (i - 4) * 0.127
        card(p, x, 1.324 + 0.068 * abs(x), -0.101, 0.016, 0.356 + 0.211 * abs(x), 0.028, PEACH, ORE)
    card(p, 0, 0.728, -0.106, 1.168, 0.709, 0.072, IVORY, ORE)
    card(p, 0, 0.719, -0.123, 1.121, 0.574, 0.061, RED, BRICK)
    # One gold seal, cut envelope flaps and a cream paper plane echo the outer letter.
    p.cut([(-0.561, 0.991), (0, 0.567), (0.561, 0.991)], -0.148, 0.034, FLAME, "Origami", EARTH)
    p.oval((0, 0.748, -0.161), 0.276, 0.276, 0.029, "c82c2e", "Card", 24, edge=GILT)
    mail_plane(p, (0.011, 0.753, -0.188), 0.343, SNOW)
    for k in range(3):
        w = 1.749 - 0.161 * k
        card(p, 0, 0.102 + 0.108 * k, -0.161 + 0.022 * k, w, 0.113, 0.228, PEARL if k % 2 else PEACH, ORE)
        card(p, 0, 0.153 + 0.108 * k, -0.178 + 0.022 * k, w + 0.016, 0.028, 0.03, SNOW, ORE)
