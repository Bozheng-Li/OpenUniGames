"""Raised miniature stocks. The front face of every independent root looks along negative Z."""

from __future__ import annotations

import itertools
from math import cos, sin, tau

from craft import GOLD, Part, Vector, Z, tint

INK, WINE, EARTH, PECAN = "193144", "6e3341", "834230", "ad603e"
SKY, LAGOON, JADE, ICE = "66cddd", "2389a0", "267b75", "bdebee"
DEEP, NAVY, OCEAN = "204260", "224c69", "256d87"
ORE, MANGO, PEACH, PEARL = "d99048", "ffab34", "ffc486", "fff5d9"
PAPER, SNOW, IVORY = "ffecc1", "fffdf3", "ffdfac"
BRICK, RED, FLAME = "bc523b", "de4037", "ed6a32"
GILT, LEMON, LIGHT = "f2a61b", "ffdf3b", "fff595"
ROSE, BLOOM, PETAL = "e8646a", "ff9199", "ffd4c7"
SPRUCE, SOY, SAGE = "246558", "6b993e", "97c875"


def card(
    p: Part,
    x: float,
    y: float,
    z: float,
    width: float,
    height: float,
    depth: float,
    dye: str,
    edge: str = ORE,
    stock: str = "Card",
    back: str = IVORY,
) -> None:
    a, b = width * 0.5, height * 0.5
    p.cut([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], z, depth, dye, stock, edge, back)


def line(
    p: Part,
    points: list[tuple[float, float]],
    z: float,
    width: float,
    dye: str,
    gauge: float = 0.019,
    stock: str = "Card",
) -> None:
    p.stroke([(x, y, z + gauge * 0.5) for x, y in points], width, dye, stock, gauge)


def leaf(
    p: Part,
    x: float,
    y: float,
    z: float,
    theta: float,
    length: float,
    width: float,
    color: str,
    reverse: str,
    fold: float = 0.022,
) -> None:
    """Crease a double-faced leaf into its own keel, with a cut edge visible at grazing angles."""
    q = Vector((x, y, z))
    along = Vector((cos(theta), sin(theta), 0)) * length
    across = Vector((-sin(theta), cos(theta), 0)) * width * 0.5
    mid = q + along * 0.551 - Z * fold
    for sign, c in ((-1, reverse), (1, color)):
        side = [q, q + along * 0.304 + sign * across * 0.766, q + along * 0.657 + sign * across, q + along]
        for a, b in itertools.pairwise(side):
            p.panel((a, b, mid), Z * 0.011, c, "Origami", c, reverse)


def flare(p: Part, x: float, y: float, z: float, radius: float, color: str = LIGHT) -> None:
    p.cut(
        [
            (
                x + cos(i * tau / 8) * radius * (0.27 if i % 2 else 0.806),
                y + sin(i * tau / 8) * radius * (0.237 if i % 2 else 1),
            )
            for i in range(8)
        ],
        z,
        0.021,
        color,
        "Lamplight",
        GILT,
    )


def binding(p: Part, width: float, color: str, y: float = 0.054) -> None:
    """The same little brass score marks the bottom axis on every detachable map landmark."""
    w = width * 0.5
    p.cut(
        [
            (-w + 0.042, 0),
            (w - 0.042, 0),
            (w, 0.022),
            (w, 2 * y - 0.014),
            (w - 0.036, 2 * y),
            (-w + 0.036, 2 * y),
            (-w, 2 * y - 0.014),
            (-w, 0.022),
        ],
        -0.091,
        0.172,
        color,
        "Corrugated",
        ORE,
        EARTH,
    )
    if w > 0.15:
        for side in (-1, 1):
            p.oval((side * (w - 0.077), y, -0.109), 0.029, 0.029, 0.026, GOLD, "Gold", 8, edge=ORE)


def bays(
    p: Part,
    x: float,
    y: float,
    z: float,
    width: float,
    height: float,
    n: int,
    *,
    seed: int = 1,
    glow: bool = False,
) -> None:
    """Five or six distinct window lights still read at the size of a postage stamp."""
    card(p, x, y, z, width, height, 0.061, DEEP, INK)
    pitch = width / n
    for j in range(n):
        u = x + (j + 0.5 - n / 2) * pitch
        lit = glow and (j * 17 + seed * 19) % 7 in (0, 1, 4, 6)
        c = (
            ("ffb31b", LIGHT, "ff8e23", "ffbe21")[(seed + j) % 4]
            if lit
            else (NAVY, "28657a", "2b7487", DEEP)[(seed + 2 * j) % 4]
        )
        card(p, u, y, z - 0.013, pitch - 0.031, height - 0.031, 0.021, c, INK, "Lamplight" if lit else "Book")
        if (j + seed) % 4 == 2:
            q = pitch * 0.5 - 0.019
            p.cut(
                [
                    (u - q, y + height * 0.386),
                    (u - 0.117 * pitch, y + height * 0.386),
                    (u + q, y - height * 0.121),
                    (u + q, y - height * 0.369),
                ],
                z - 0.018,
                0.008,
                tint(c, 0.243, SNOW),
                "Book",
            )
        if j:
            card(p, u - pitch * 0.5, y, z - 0.027, 0.032, height, 0.039, PEACH, ORE)
    card(p, x, y - height * 0.5, z - 0.042, width + 0.029, 0.043, 0.083, PAPER, ORE)
