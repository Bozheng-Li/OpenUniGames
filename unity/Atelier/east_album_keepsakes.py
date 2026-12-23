"""Small three-dimensional clues borrowed from the museum pieces inside the eight colleges."""

from __future__ import annotations

from itertools import pairwise
from math import cos, radians, sin, tau

from craft import GOLD, Part, Vector, Z
from east_album_stock import CYAN, DENIM, HONEY, MINT, NIGHT, TURQUOISE, VIOLET, arc_strip, pin
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    FLAME,
    GILT,
    INK,
    JADE,
    LAGOON,
    LEMON,
    LIGHT,
    MANGO,
    NAVY,
    OCEAN,
    ORE,
    PAPER,
    PEARL,
    RED,
    ROSE,
    SAGE,
    SNOW,
    SOY,
    SPRUCE,
    WINE,
    card,
    flare,
    leaf,
    line,
)


def tape(p: Part) -> None:
    """A language lab tape. The die-cut reels have stout paper teeth for small reproductions."""
    shape = [
        (-0.401, 0.054),
        (-0.358, 0),
        (0.358, 0),
        (0.401, 0.054),
        (0.401, 0.481),
        (0.355, 0.523),
        (-0.355, 0.523),
        (-0.401, 0.481),
    ]
    p.cut(shape, 0, 0.137, RED, "Card", EARTH, WINE)
    card(p, 0, 0.321, -0.021, 0.724, 0.309, 0.05, PAPER, ORE)
    card(p, 0, 0.327, -0.042, 0.514, 0.152, 0.041, NAVY, NIGHT)
    for s in (-1, 1):
        for i, (r, c) in enumerate(((0.118, NIGHT), (0.081, PEARL), (0.042, INK))):
            p.oval((s * 0.197, 0.327, -0.051 - i * 0.021), r, r, 0.034, c, "Book", 12, edge=EARTH)
    p.cut(
        [(-0.283, 0.024), (0.283, 0.024), (0.231, 0.149), (-0.231, 0.149)],
        -0.032,
        0.047,
        BRICK,
        "Card",
        EARTH,
    )
    for s in (-1, 1):
        pin(p, s * 0.137, 0.085, -0.057, 0.033)
    card(p, 0, 0.453, -0.037, 0.519, 0.024, 0.026, MANGO, ORE)


def globe(p: Part) -> None:
    """Sea, two raised land masses and an inclined brass meridian on a folded pedestal."""
    card(p, 0, 0.043, 0.009, 0.432, 0.086, 0.154, BRICK, EARTH)
    card(p, 0, 0.116, 0.038, 0.079, 0.17, 0.084, GOLD, ORE, "Gold")
    p.oval((0, 0.523, 0), 0.329, 0.329, 0.113, DENIM, "Book", 20, edge=DEEP)
    p.oval((-0.025, 0.547, -0.018), 0.296, 0.291, 0.048, CYAN, "Book", 18, edge=OCEAN)
    p.cut(
        [
            (-0.309, 0.611),
            (-0.232, 0.728),
            (-0.102, 0.785),
            (-0.013, 0.709),
            (-0.092, 0.639),
            (-0.064, 0.562),
            (-0.137, 0.47),
            (-0.232, 0.518),
        ],
        -0.042,
        0.031,
        SAGE,
        "Origami",
        SPRUCE,
    )
    p.cut(
        [
            (0.021, 0.611),
            (0.173, 0.642),
            (0.249, 0.581),
            (0.177, 0.468),
            (0.118, 0.303),
            (0.035, 0.377),
            (-0.037, 0.496),
        ],
        -0.055,
        0.055,
        SOY,
        "Origami",
        SPRUCE,
    )
    p.oval((0.171, 0.694, -0.052), 0.054, 0.038, 0.055, MINT, "Card", 6)
    arc_strip(p, 0, 0.523, 0.065, 0.416, 0.416, 0.048, GOLD, a=69, b=254, n=14)
    line(p, [(0.161, 0.954), (0.116, 0.83)], -0.028, 0.046, ORE)
    line(p, [(-0.112, 0.217), (-0.162, 0.086)], -0.028, 0.046, ORE)
    arc_strip(p, 0, 0.557, -0.071, 0.313, 0.118, 0.019, PAPER, a=187, b=346, n=10, thick=0.031)
    flare(p, 0.293, 0.798, -0.097, 0.121, LIGHT)


def palette(p: Part) -> None:
    """Scalloped wood palette with an inset thumb opening and a separate brush."""
    edge = [
        (-0.389, 0.279),
        (-0.301, 0.479),
        (-0.122, 0.594),
        (0.073, 0.618),
        (0.283, 0.571),
        (0.394, 0.424),
        (0.374, 0.319),
        (0.176, 0.318),
        (0.141, 0.214),
        (0.218, 0.144),
        (0.188, 0.069),
        (0.026, 0.009),
        (-0.155, 0.025),
        (-0.338, 0.111),
    ]
    p.cut(edge, 0, 0.129, HONEY, "Kraft", EARTH, PAPER)
    p.stroke([(u, v, -0.011) for u, v in edge + edge[:1]], 0.026, PAPER)
    for u, v, tone in (
        (-0.241, 0.228, TURQUOISE),
        (-0.204, 0.411, DENIM),
        (-0.049, 0.491, VIOLET),
        (0.154, 0.496, RED),
        (0.014, 0.161, LEMON),
    ):
        p.oval((u, v, -0.043), 0.079, 0.076, 0.061, tone, "Book", 9, edge=EARTH)
        p.oval((u - 0.021, v + 0.022, -0.052), 0.018, 0.014, 0.018, SNOW, "Card", 6)
    line(p, [(0.007, 0.017), (0.342, 0.539)], -0.102, 0.075, EARTH, 0.06)
    line(p, [(0.261, 0.418), (0.365, 0.573)], -0.117, 0.083, GOLD, 0.077, "Gold")
    p.cut(
        [(0.316, 0.55), (0.398, 0.539), (0.479, 0.609), (0.466, 0.804), (0.384, 0.693), (0.313, 0.651)],
        -0.106,
        0.085,
        RED,
        "Origami",
        WINE,
    )


def fan(p: Part) -> None:
    """Paint the leaves on alternate mountain and valley creases."""
    base = Vector((0, 0.063, 0))
    ends = [
        base + Vector((0.489 * cos(t), 0.56 * sin(t), -0.063 * (i % 2)))
        for i, t in enumerate(radians(21 + 138 * j / 12) for j in range(13))
    ]
    for i, (u, v) in enumerate(pairwise(ends)):
        p.panel([base, u, v], Z * 0.066, (RED, ROSE, FLAME, RED)[i % 4], "Origami", WINE)
        p.panel(
            [base.lerp(u, 0.806), base.lerp(v, 0.806), v, u],
            -Z * 0.021,
            GOLD if i % 2 else MANGO,
            "Card",
            ORE,
        )
        if i % 2 == 0:
            p.beam(base - Z * 0.042, u - Z * 0.041, 0.02, PAPER)
    p.beam(base - Z * 0.037, ends[-1] - Z * 0.033, 0.037, EARTH)
    pin(p, 0, 0.06, -0.091, 0.058)


def perforator(p: Part) -> None:
    """A strip of punched card inserted in the paper reader wheel."""
    p.oval((-0.106, 0.317, 0.061), 0.313, 0.313, 0.122, NIGHT, "Book", 16, edge=INK)
    arc_strip(p, -0.106, 0.317, 0.011, 0.32, 0.32, 0.059, CYAN, n=16)
    for i in range(6):
        a = tau * i / 6
        p.oval((-0.106 + 0.174 * cos(a), 0.317 + 0.174 * sin(a), 0.041), 0.06, 0.06, 0.04, MINT, "Book", 8)
    pin(p, -0.106, 0.317, -0.019, 0.073)
    p.cut(
        [(-0.097, 0.003), (0.333, 0.003), (0.401, 0.334), (0.034, 0.334)], -0.094, 0.083, PAPER, "Card", GILT
    )
    for j in range(3):
        for k in range(4):
            if (j, k) not in {(1, 0), (1, 2), (2, 3)}:
                card(
                    p,
                    0.001 + 0.087 * k + 0.023 * j,
                    0.081 + 0.087 * j,
                    -0.111,
                    0.045,
                    0.046,
                    0.036,
                    RED if k == 2 else DEEP,
                    ORE,
                )


def receiver(p: Part) -> None:
    """A scalloped radio, two antenna rods and its embossed tuning control."""
    line(p, [(-0.062, 0.421), (-0.391, 0.791)], 0.05, 0.034, EARTH, 0.04)
    line(p, [(0.081, 0.485), (0.362, 0.689)], 0.046, 0.035, EARTH, 0.04)
    pin(p, -0.39, 0.791, 0.032, 0.042, RED)
    pin(p, 0.362, 0.689, 0.027, 0.043, GOLD)
    p.cut(
        [
            (-0.39, 0.063),
            (-0.319, 0),
            (0.319, 0),
            (0.39, 0.063),
            (0.39, 0.46),
            (0.331, 0.522),
            (-0.331, 0.522),
            (-0.39, 0.46),
        ],
        0,
        0.159,
        MANGO,
        "Card",
        EARTH,
    )
    for j, (r, c) in enumerate(((0.193, PAPER), (0.154, DEEP), (0.105, LAGOON), (0.051, NIGHT))):
        p.oval((-0.136, 0.261, -0.03 - 0.023 * j), r, r, 0.047, c, "Book", 12, edge=EARTH)
    card(p, 0.201, 0.364, -0.039, 0.214, 0.115, 0.044, DEEP, ORE)
    card(p, 0.239, 0.361, -0.061, 0.031, 0.103, 0.037, RED, EARTH)
    for j in range(3):
        card(p, 0.212, 0.104 + j * 0.069, -0.023, 0.172, 0.028, 0.031, PAPER, ORE)


def orange(p: Part) -> None:
    """Cut citrus, including the pith, nine wedges and a folded leaf."""
    for j, (r, c) in enumerate(((0.357, FLAME), (0.309, PEARL))):
        p.oval((0, 0.36, -0.029 * j), r, r, 0.116, c, "Card", 20, edge=EARTH)
    for j in range(9):
        a = tau * j / 9
        wedge = [
            (r * cos(a + t), 0.36 + r * sin(a + t))
            for r, t in ((0.041, 0.349), (0.264, 0.056), (0.274, 0.348), (0.264, 0.639))
        ]
        p.cut(wedge, -0.064, 0.061, (MANGO, FLAME, "ff8719")[j % 3], "Origami", ORE)
    leaf(p, 0.01, 0.679, -0.017, radians(22), 0.388, 0.197, SOY, SPRUCE, 0.042)
    line(p, [(-0.063, 0.797), (0.026, 0.667)], -0.033, 0.04, EARTH)


def pinwheel(p: Part) -> None:
    """A green wind vane cut from one folded leaf for each lab."""
    card(p, 0, 0.234, 0.068, 0.057, 0.468, 0.064, EARTH, ORE)
    for j in range(4):
        a = radians(21 + 90 * j)
        axis = Vector((cos(a), sin(a), 0))
        sweep = Vector((-sin(a), cos(a), 0))
        root = Vector((0, 0.407, 0))
        apex = root + axis * 0.396
        tip = root + axis * 0.324 + sweep * 0.238
        p.panel([root, apex, tip], Z * 0.037, (SAGE, SOY, MINT, JADE)[j], "Origami", SPRUCE)
        p.panel(
            [root, tip, root + axis * 0.131 + sweep * 0.197 - Z * 0.079],
            Z * 0.044,
            (SOY, SPRUCE, TURQUOISE, JADE)[j],
            "Origami",
            SPRUCE,
        )
    pin(p, 0, 0.407, -0.082, 0.086, GOLD)
