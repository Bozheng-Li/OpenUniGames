"""Five separate skyline miniatures, cut for legibility at roughly fifty pixels per metre."""

from __future__ import annotations

from math import cos, pi, sin

from craft import Part, Vector, X, Y, Z
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    GILT,
    ICE,
    INK,
    IVORY,
    JADE,
    LAGOON,
    LEMON,
    LIGHT,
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
    bays,
    binding,
    card,
    line,
)
from lettering import capitals


def crescent(p: Part) -> None:
    """Fourteen piers follow an actual shallow curved curtain wall with an open top crown."""
    binding(p, 4.353, PECAN)
    n = 13

    def rib(index: float, y: float, dz: float = 0) -> Vector:
        t = 2 * index / n - 1
        return Vector((2.123 * t, y, -0.141 * t * t + dz))

    def top(i: float) -> float:
        return 3.85 - 0.386 * (1 - (2 * i / n - 1) ** 2)

    for i in range(n):
        # Leave the west passage and the high braced crown hollow all the way through.
        bottom = 1.246 if i in (3, 4) else 0.097
        left, right = rib(i, bottom), rib(i + 1, bottom)
        a, b = rib(i, top(i) - 0.261), rib(i + 1, top(i + 1) - 0.261)
        p.panel((left, right, b, a), Z * 0.184, DEEP if i != 6 else INK, "Card", EARTH, NAVY)
        for k in range(7):
            height = 0.208 + k * 0.383
            if height < bottom:
                continue
            start, end = rib(i + 0.061, height, -0.019), rib(i + 0.94, height, -0.019)
            dye = (NAVY, DEEP, OCEAN, "215a6b")[(k // 2 + i * 5) % 4] if i != 6 else LAGOON
            p.panel((start, end, end + Y * 0.297, start + Y * 0.297), Z * 0.031, dye, "Book", DEEP)
            if (k + i) % 4 == 1:
                p.panel(
                    (
                        start + Y * 0.273 - Z * 0.006,
                        start.lerp(end, 0.313) + Y * 0.273 - Z * 0.006,
                        end + Y * 0.087 - Z * 0.006,
                        end + Y * 0.019 - Z * 0.006,
                    ),
                    Z * 0.009,
                    SKY,
                    "Card",
                )
            if i != 6:
                p.beam(
                    start - Z * 0.021 - Y * 0.031, end - Z * 0.021 - Y * 0.031, 0.067, IVORY, "Card", 0.093
                )
            else:
                p.beam(start - Y * 0.019 - Z * 0.014, end - Y * 0.019 - Z * 0.014, 0.019, SKY)
        u, v = rib(i, top(i) - 0.085, -0.018), rib(i + 1, top(i + 1) - 0.085, -0.018)
        p.panel((u, v, v + Y * 0.085, u + Y * 0.085), Z * 0.211, PEARL, "Corrugated", ORE)
        p.beam(a - Z * 0.037, b - Z * 0.037, 0.042, PEACH, "Card", 0.071)
        p.beam(u - Z * 0.024, v - Z * 0.024, 0.032, GILT, "Gold")
        p.beam(a + Z * 0.041, v + Z * 0.041, 0.031, ORE, "Kraft")
        p.beam(b + Z * 0.073, u + Z * 0.073, 0.031, IVORY, "Card")
        if i in (0, 1, 11, 12):
            p.panel((a, b, v, u), Z * 0.083, NAVY, "Book", INK)
    for i in range(n + 1):
        foot = 1.246 if i == 4 else 0.079
        start = rib(i, foot, -0.061)
        end = rib(i, top(i) - 0.088, -0.061)
        w = 0.101 if i in (0, 3, 5, n) else 0.05
        p.beam(start, end, w, PEACH if i in (3, 5) else PAPER, "Card", 0.111)
        if i in (0, 3, 5, n):
            p.beam(start + X * 0.047 - Z * 0.057, end + X * 0.047 - Z * 0.057, 0.022, SNOW)
    card(p, -0.824, 1.237, -0.087, 0.707, 0.109, 0.228, PEACH, ORE)
    for side in (-1, 1):
        x = side * 2.144
        card(p, x, 1.736, -0.131, 0.126, 3.248, 0.254, PEACH, ORE)
        card(p, x + side * 0.031, 1.683, -0.091, 0.108, 3.142, 0.144, ORE, PECAN)


def teaching(p: Part) -> None:
    binding(p, 2.147, RED)
    card(p, 0.047, 1.473, -0.012, 1.941, 1.926, 0.173, IVORY, ORE)
    for k in range(4):
        y = 0.792 + k * 0.416
        bays(p, 0.07, y, -0.076, 1.923, 0.314, 7, seed=k * 3)
        card(p, 0.069, y + 0.154, -0.091, 1.991, 0.056, 0.126, PEARL, ORE)
    for x in (-0.916, -0.047, 0.991):
        card(p, x, 1.268, -0.112, 0.084, 2.345, 0.189, IVORY, ORE)
        card(p, x, 0.149, -0.132, 0.141, 0.119, 0.209, PECAN, ORE)
    card(p, 0.046, 2.501, -0.124, 2.123, 0.146, 0.286, BRICK, EARTH)
    card(p, 0.046, 2.588, -0.151, 2.168, 0.056, 0.323, PEARL, ORE)
    card(p, -0.553, 2.705, -0.064, 0.459, 0.189, 0.199, ORE, PECAN)
    card(p, -0.553, 2.803, -0.092, 0.553, 0.044, 0.248, PAPER, ORE)
    for n in range(4):
        card(p, -0.696 + n * 0.095, 2.697, -0.077, 0.042, 0.116, 0.057, DEEP)
    # The B marker and the scored external stair pick up the chapter's west door.
    card(p, 0.011, 2.031, -0.137, 0.408, 0.764, 0.116, RED, EARTH)
    capitals(p, "B", (0.011, 2.099, -0.163), 0.344, SNOW)
    card(p, 0.011, 1.793, -0.154, 0.272, 0.033, 0.034, LEMON)
    for i in range(7):
        h = (i + 1) * 0.087
        card(p, -0.338 + 0.126 * i, h * 0.5 + 0.021, -0.194, 0.139, h, 0.144, PAPER if i % 2 else PEACH, ORE)
    line(p, [(-0.399, 0.179), (0.426, 0.751)], -0.207, 0.038, NAVY)
    for i in (0, 2, 4, 6):
        card(p, -0.358 + i * 0.13, 0.157 + i * 0.087, -0.204, 0.021, 0.181, 0.031, JADE)


def innovation(p: Part) -> None:
    """Set back the east stair against the toothed canopy of the research building."""
    binding(p, 2.141, OCEAN)
    card(p, 0, 0.423, -0.013, 2.119, 0.702, 0.162, PEACH, ORE)
    bays(p, 0, 0.428, -0.079, 1.973, 0.449, 9, seed=3)
    card(p, 0.056, 0.459, -0.098, 0.336, 0.614, 0.112, PAPER, ORE)
    card(p, 0.056, 0.387, -0.11, 0.185, 0.444, 0.041, NAVY, INK)
    card(p, 0, 0.791, -0.132, 2.16, 0.119, 0.302, ORE, PECAN)
    card(p, -0.063, 1.764, 0.002, 1.939, 1.932, 0.131, DEEP, INK)
    for i in range(6):
        y = 0.901 + i * 0.317
        card(p, -0.126, y + 0.115, -0.049, 1.819, 0.236, 0.081, NAVY if i % 2 else OCEAN, DEEP)
        for j in range(4):
            card(p, -0.887 + 0.291 * j, y + 0.098, -0.07, 0.031, 0.182, 0.039, SKY, LAGOON)
        card(p, -0.389, y, -0.152, 1.379, 0.069, 0.298, PEARL, ORE)
        # Cut the zigzag nose twice, with the darker return recessed behind the white face.
        for j in range(3):
            x = 0.274 + j * 0.23
            points = [(x + 0.184, y - 0.003), (x, y + 0.156), (x + 0.184, y + 0.318)]
            line(p, [(a + 0.041, b - 0.024) for a, b in points], -0.138, 0.084, ORE, 0.067)
            line(p, points, -0.179, 0.081, SNOW, 0.047)
    card(p, 0.979, 1.745, -0.024, 0.093, 1.882, 0.161, PEACH, ORE)
    card(p, -0.018, 2.751, -0.164, 2.094, 0.086, 0.326, PAPER, PECAN)
    card(p, -0.038, 2.826, -0.057, 1.991, 0.068, 0.138, DEEP)
    for j in range(7):
        card(p, -0.917 + j * 0.293, 2.833, -0.108, 0.049, 0.157, 0.067, PEACH, ORE)
    card(p, -0.081, 2.936, -0.128, 1.978, 0.059, 0.252, SNOW, ORE)


def library(p: Part) -> None:
    """Glowing reading rooms, the tall cylinder and a dusting of paper snow."""
    binding(p, 2.367, NAVY)
    card(p, -0.041, 1.341, 0.021, 2.126, 2.517, 0.156, NAVY, INK)
    for j in range(5):
        y = 0.346 + j * 0.474
        bays(p, -0.125, y, -0.069, 1.886, 0.353, 7, seed=3 * j + 4, glow=True)
        card(p, -0.119, y + 0.201, -0.098, 1.949, 0.067, 0.188, PEARL, ORE)
    for i in range(4):
        x = -1.072 + i * 0.587
        card(p, x, 1.401, -0.123, 0.077, 2.593, 0.209, PAPER, ORE)
    card(p, -0.104, 2.691, -0.121, 2.151, 0.206, 0.263, NAVY, INK)
    card(p, -0.136, 2.751, -0.142, 2.232, 0.084, 0.314, SNOW, IVORY)
    card(p, -0.074, 2.843, 0.012, 1.312, 0.139, 0.121, JADE, OCEAN)
    card(p, -0.074, 2.914, -0.012, 1.408, 0.06, 0.192, SNOW)

    # The shallow semicylinder has its own depth profile and slim fluted glass strips.
    def point(t: float, h: float) -> Vector:
        return Vector((0.835 - 0.318 * cos(t), h, -0.013 - 0.144 * sin(t)))

    for i in range(7):
        a, b = i * pi / 7, (i + 1) * pi / 7
        bottom = 0.089
        p.panel(
            [point(a, bottom), point(b, bottom), point(b, 2.689), point(a, 2.689)],
            Z * 0.141,
            OCEAN if i % 2 else NAVY,
            "Book",
            DEEP,
        )
        for k in range(5):
            y = 0.191 + k * 0.469
            p.panel(
                [
                    point(a, y) - Z * 0.018,
                    point(b, y) - Z * 0.018,
                    point(b, y + 0.316) - Z * 0.018,
                    point(a, y + 0.316) - Z * 0.018,
                ],
                Z * 0.021,
                LIGHT if (i + 2 * k) % 4 == 0 else LAGOON,
                "Book",
                DEEP,
            )
        p.beam(point(a, 0.092) - Z * 0.032, point(a, 2.699) - Z * 0.032, 0.037, IVORY)
    p.disc((0.835, 2.761, 0), 0.379, 0.11, SNOW, "Card", 16, 0.203, ORE)
    # Warm entrance and a brass star on the tower.
    card(p, -0.171, 0.469, -0.136, 0.397, 0.699, 0.102, DEEP, PECAN)
    for side in (-1, 1):
        card(p, -0.171 + side * 0.079, 0.411, -0.15, 0.126, 0.467, 0.057, LIGHT, ORE, "Lamplight")
    p.oval((0.768, 2.37, -0.203), 0.21, 0.227, 0.041, DEEP, "Book", 16, edge=SKY)
    for j in range(6):
        a = j * pi / 3 + pi / 6
        centre = Vector((0.768, 2.37, -0.215))
        direction = Vector((cos(a), sin(a), 0))
        side = Vector((-sin(a), cos(a), 0))
        p.beam(centre, centre + direction * 0.193, 0.029, SNOW, "Card", 0.023)
        for sign in (-1, 1):
            p.beam(
                centre + direction * 0.093,
                centre + direction * 0.157 + side * (0.047 * sign),
                0.021,
                ICE,
                "Card",
                0.018,
            )
    for j in range(7):
        x = -0.945 + j * 0.209
        p.oval(
            (x, 2.736, -0.161),
            0.067 + (j % 3) * 0.029,
            0.067 + (j % 4) * 0.013,
            0.073,
            SNOW,
            "Card",
            10,
            edge=IVORY,
        )
