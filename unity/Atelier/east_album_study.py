"""The tiny room exhibits that sit along the East teaching fold."""

from __future__ import annotations

from math import cos, radians, sin, tau

from craft import GOLD, Part, Vector, Z, tint
from east_album_stock import (
    BUFF,
    CYAN,
    DENIM,
    NIGHT,
    TURQUOISE,
    arc_strip,
    pin,
)
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    FLAME,
    ICE,
    INK,
    IVORY,
    JADE,
    LEMON,
    LIGHT,
    MANGO,
    NAVY,
    ORE,
    PAPER,
    PEARL,
    RED,
    SAGE,
    SNOW,
    SOY,
    SPRUCE,
    WINE,
    card,
    flare,
    line,
)


def plane(p: Part) -> None:
    """White wings over a blue keel, a red leading edge and two back folds."""
    tip = (0.471, 0.589, -0.084)
    low = (-0.177, 0.017, -0.099)
    root = (-0.163, 0.224, -0.023)
    upper = (-0.424, 0.35, 0.112)
    outward = (0.021, 0.082, -0.205)
    for a, b, dye in (
        (upper, root, SNOW),
        (root, low, TURQUOISE),
        (low, outward, DENIM),
        (root, outward, PAPER),
    ):
        p.panel([tip, a, b], Z * 0.044, dye, "Origami", EARTH)
    p.beam(upper, tip, 0.036, RED)
    p.beam(outward, tip, 0.029, BRICK)
    p.panel([upper, (-0.279, 0.363, 0.052), (-0.282, 0.298, 0.056)], -Z * 0.029, RED, "Origami", WINE)
    p.oval((-0.117, 0.228, -0.103), 0.05, 0.05, 0.051, GOLD, "Gold", 8)


def lamp(p: Part) -> None:
    """A lamp casts a yellow wedge on a paper exercise book."""
    for j, dye in enumerate((BRICK, SNOW, DENIM, PAPER)):
        card(p, 0.051, 0.034 + 0.049 * j, 0.074 + j * 0.013, 0.523 - j * 0.011, 0.044, 0.178, dye, EARTH)
    card(p, 0.219, 0.229, 0.052, 0.442, 0.069, 0.146, NAVY, EARTH)
    line(p, [(0.228, 0.237), (0.332, 0.528), (0.004, 0.819), (-0.107, 0.729)], 0.066, 0.067, NIGHT, 0.084)
    pin(p, 0.34, 0.528, 0.033, 0.069, MANGO)
    p.cut(
        [(-0.447, 0.218), (0.064, 0.213), (-0.119, 0.587), (-0.279, 0.555)],
        0.021,
        0.079,
        LIGHT,
        "Lamplight",
        MANGO,
    )
    p.oval((-0.206, 0.544, -0.021), 0.104, 0.103, 0.105, LEMON, "Lamplight", 12, edge=MANGO)
    p.cut(
        [(-0.422, 0.654), (-0.007, 0.451), (0.012, 0.692), (-0.176, 0.792)], -0.072, 0.131, RED, "Card", WINE
    )
    line(p, [(-0.432, 0.654), (0.016, 0.451)], -0.079, 0.037, GOLD, 0.117, "Gold")
    pin(p, -0.092, 0.746, -0.088, 0.042)
    flare(p, -0.336, 0.414, -0.093, 0.085)


def streets(p: Part) -> None:
    """Four folded street blocks rise out of the miniature civic model."""
    card(p, 0, 0.043, 0, 0.79, 0.086, 0.236, SAGE, SPRUCE)
    card(p, 0, 0.318, 0.081, 0.061, 0.592, 0.057, BRICK, EARTH)
    for j, (x, h) in enumerate(((-0.263, 0.146), (0.221, 0.213), (0.344, 0.109))):
        card(p, x, 0.072 + h / 2, 0.036, 0.151, h, 0.136, PAPER, ORE)
        p.cut(
            [(x - 0.094, 0.072 + h), (x + 0.094, 0.072 + h), (x, 0.156 + h)],
            0.016,
            0.15,
            RED if j < 2 else DENIM,
            "Origami",
            EARTH,
        )
        card(p, x, 0.102 + h * 0.5, -0.002, 0.052, 0.057, 0.057, NIGHT, ORE)
    for j, tone in enumerate((MANGO, RED, JADE, CYAN)):
        a = radians(90 * j + 14)
        u = Vector((cos(a), sin(a), 0))
        v = Vector((-sin(a), cos(a), 0))
        base = Vector((0, 0.568, -0.082))
        tip = base + u * 0.312 + v * 0.204 + Z * 0.076
        return_fold = base + u * 0.276 - v * 0.048 + Z * 0.109
        p.panel([base, tip, return_fold], Z * 0.035, tone, "Origami", EARTH)
        p.panel(
            [base, return_fold, base + u * 0.108 - v * 0.168 - Z * 0.072],
            Z * 0.031,
            tint(tone, 0.264),
            "Origami",
            EARTH,
        )
        p.beam(base, tip, 0.019, PEARL)
    pin(p, 0, 0.568, -0.148, 0.063, GOLD)


def planner(p: Part) -> None:
    """A lecturer's eight-colour wheel, red stop and independent trestle."""
    card(p, 0, 0.041, 0.042, 0.618, 0.081, 0.213, BRICK, EARTH)
    line(p, [(-0.26, 0.054), (0, 0.485), (0.26, 0.054)], 0.096, 0.061, NAVY, 0.069)
    p.oval((0, 0.442, 0.013), 0.346, 0.346, 0.088, DEEP, "Book", 20, edge=EARTH)
    p.oval((0, 0.442, -0.012), 0.317, 0.317, 0.059, GOLD, "Card", 24, edge=ORE)
    for j, c in enumerate((RED, FLAME, MANGO, SOY, TURQUOISE, DENIM, PEARL, WINE)):
        a = j * tau / 8 + 0.032
        dots = [(0, 0.442), *((0.29 * cos(t), 0.442 + 0.29 * sin(t)) for t in (a, a + 0.363, a + 0.721))]
        p.cut(dots, -0.042, 0.072, c, "Origami", ORE)
    p.cut([(-0.089, 0.837), (0.086, 0.837), (0, 0.664)], -0.089, 0.104, RED, "Card", ORE)
    pin(p, 0, 0.442, -0.092, 0.074)


def scales(p: Part) -> None:
    """A cut brass scale with two independent paper bowls and a pointed finial."""
    card(p, 0, 0.043, 0.033, 0.447, 0.081, 0.192, BRICK, WINE)
    card(p, 0, 0.112, 0.016, 0.283, 0.061, 0.194, GOLD, EARTH)
    card(p, 0, 0.452, 0.057, 0.064, 0.696, 0.072, EARTH, ORE)
    card(p, 0, 0.449, 0.022, 0.034, 0.662, 0.077, GOLD, EARTH, "Gold")
    line(p, [(-0.362, 0.664), (0, 0.723), (0.362, 0.664)], -0.042, 0.079, EARTH, 0.073)
    line(p, [(-0.367, 0.683), (0, 0.742), (0.367, 0.683)], -0.055, 0.048, GOLD, 0.067, "Gold")
    pin(p, 0, 0.751, -0.098, 0.078, GOLD)
    pin(p, 0, 0.751, -0.113, 0.034, RED)
    for s in (-1, 1):
        x = s * 0.328
        line(p, [(x - 0.136, 0.342), (x, 0.661), (x + 0.136, 0.342)], -0.016, 0.028, NIGHT, 0.039)
        p.cut(
            [
                (x - 0.179, 0.351),
                (x + 0.179, 0.351),
                (x + 0.134, 0.278),
                (x + 0.051, 0.225),
                (x - 0.051, 0.225),
                (x - 0.134, 0.278),
            ],
            -0.042,
            0.101,
            MANGO,
            "Card",
            EARTH,
        )
        card(p, x, 0.347, -0.071, 0.386, 0.039, 0.137, GOLD, EARTH)
        pin(p, x, 0.671, -0.073, 0.038)


def headphones(p: Part) -> None:
    """An open headband and a pair of padded ear cups from the audio room."""
    arc_strip(p, 0, 0.364, 0.055, 0.407, 0.424, 0.091, DEEP, a=-8, b=188, n=16, thick=0.133, edge=EARTH)
    arc_strip(p, 0, 0.364, 0.022, 0.395, 0.419, 0.042, CYAN, a=10, b=170, n=14, thick=0.062)
    for s in (-1, 1):
        x = s * 0.305
        for j, (w, h, c) in enumerate(((0.138, 0.229, INK), (0.113, 0.201, FLAME), (0.069, 0.153, GOLD))):
            p.oval((x + s * j * 0.032, 0.231, 0.045 - j * 0.051), w, h, 0.119, c, "Book", 12, edge=EARTH)
    p.oval((-0.041, 0.205, -0.039), 0.078, 0.056, 0.072, RED, "Card", 9)
    line(p, [(0.022, 0.197), (0.022, 0.531), (0.171, 0.464)], -0.037, 0.047, RED, 0.047)


def printing(p: Part) -> None:
    """A spoked ink roller beside a stack of pulled proofs."""
    for j, c in enumerate((BRICK, PAPER, NAVY, IVORY)):
        card(p, 0.108, 0.043 + j * 0.069, 0.056 + 0.011 * j, 0.566 - j * 0.027, 0.074, 0.182, c, EARTH)
    p.cut([(-0.044, 0.276), (0.374, 0.216), (0.444, 0.619), (0.058, 0.71)], 0.071, 0.083, PAPER, "Book", ORE)
    for j, c in enumerate((BRICK, NAVY, TURQUOISE)):
        line(
            p,
            [(0.093 + 0.018 * j, 0.386 + 0.092 * j), (0.32 + 0.018 * j, 0.344 + 0.092 * j)],
            0.031,
            0.036,
            c,
            0.06,
        )
    arc_strip(p, -0.143, 0.337, -0.037, 0.319, 0.319, 0.076, EARTH, n=18, thick=0.136)
    arc_strip(p, -0.143, 0.337, -0.051, 0.321, 0.321, 0.029, GOLD, n=18)
    for j in range(6):
        t = j * tau / 6
        line(
            p,
            [(-0.143, 0.337), (-0.143 + 0.281 * cos(t), 0.337 + 0.281 * sin(t))],
            -0.017,
            0.043,
            BRICK,
            0.064,
        )
    pin(p, -0.143, 0.337, -0.069, 0.083)


def projector(p: Part) -> None:
    """A folded paper lens hood and twin six-spoke film reels."""
    card(p, -0.136, 0.057, 0.047, 0.392, 0.114, 0.148, BRICK, EARTH)
    card(p, -0.116, 0.267, 0.021, 0.621, 0.314, 0.182, NAVY, INK)
    card(p, -0.117, 0.266, -0.037, 0.525, 0.213, 0.099, DENIM, EARTH)
    for x in (-0.279, 0.096):
        p.oval((x, 0.583, 0.058), 0.19, 0.19, 0.114, INK, "Book", 16, edge=EARTH)
        arc_strip(p, x, 0.583, 0.011, 0.198, 0.198, 0.033, BUFF, n=16, thick=0.092)
        for j in range(6):
            t = tau * j / 6
            p.oval((x + 0.114 * cos(t), 0.583 + 0.114 * sin(t), 0.016), 0.039, 0.039, 0.054, PAPER, "Card", 7)
        pin(p, x, 0.583, 0.011, 0.039, GOLD)
    p.cut([(0.191, 0.308), (0.417, 0.432), (0.417, 0.124), (0.191, 0.212)], 0.011, 0.137, RED, "Card", EARTH)
    card(p, 0.431, 0.28, -0.021, 0.042, 0.362, 0.203, PAPER, ORE)
    for u in (-0.251, -0.149, -0.047):
        card(p, u, 0.268, -0.058, 0.044, 0.147, 0.056, ICE, DEEP)
