"""Small portraits of the black swan, a pale cygnet and the letter-carrying pigeon."""

from __future__ import annotations

from math import cos, sin, tau

from craft import GOLD, Part, Z
from east_post_stock import (
    BRICK,
    EARTH,
    FLAME,
    ICE,
    INK,
    IVORY,
    JADE,
    LAGOON,
    LEMON,
    LIGHT,
    MANGO,
    NAVY,
    OCEAN,
    ORE,
    PAPER,
    PEACH,
    PEARL,
    PECAN,
    PETAL,
    RED,
    ROSE,
    SAGE,
    SKY,
    SNOW,
    SPRUCE,
    binding,
    card,
    leaf,
    line,
)
from lettering import mail_plane


def _iris(p: Part, x: float, y: float, z: float, r: float) -> None:
    p.oval((x, y, z), r, r, 0.023, MANGO, "Card", 10)
    p.oval((x, y, z - 0.009), r * 0.81, r * 0.801, 0.018, INK, "Card", 10)
    p.oval((x - r * 0.16, y + r * 0.246, z - 0.014), r * 0.341, r * 0.314, 0.011, SNOW, "Card", 7)


def _swan(p: Part, dark: bool) -> None:
    body, tip, shade = (INK, NAVY, "444163") if dark else ("d9d1ca", SNOW, "b39483")
    x = 1.116 if dark else 0.121
    # The pale bird faces left. Mirror the cut at authoring time so its root stays unscaled.
    sign = 1 if dark else -1

    def u(t: float) -> float:
        return x + sign * t

    p.oval((u(-0.044), 0.568, -0.076), 0.453, 0.198, 0.101, body, "Origami", 16, edge=shade)
    p.cut(
        [
            (u(a), y)
            for a, y in ((-0.481, 0.537), (-0.601, 0.791), (-0.269, 0.644), (0.055, 0.542), (0.219, 0.464))
        ],
        -0.059,
        0.061,
        tip,
        "Origami",
        shade,
    )
    # Cut one flowing neck to avoid square saw joints between short paper strips.
    outline = [
        (0.179, 0.547),
        (0.252, 0.715),
        (0.155, 0.833),
        (0.138, 0.929),
        (0.172, 1.042),
        (0.245, 1.124),
        (0.354, 1.157),
        (0.378, 1.068),
        (0.297, 0.999),
        (0.276, 0.921),
        (0.298, 0.852),
        (0.383, 0.768),
        (0.401, 0.702),
        (0.326, 0.558),
    ]
    p.cut([(u(a), b) for a, b in outline], -0.094, 0.082, body, "Origami", shade)
    spine = [(u(0.321), 0.599), (u(0.372), 0.718), (u(0.262), 0.876), (u(0.282), 1.017), (u(0.361), 1.095)]
    line(p, spine, -0.108, 0.023, tip, 0.021)
    p.oval((u(0.381), 1.138, -0.106), 0.147, 0.129, 0.083, body, "Card", 16, edge=shade)
    p.cut(
        [(u(0.466), 1.168), (u(0.656), 1.081), (u(0.604), 1.039), (u(0.479), 1.084)],
        -0.127,
        0.039,
        RED if dark else MANGO,
        "Kraft",
        PEARL,
    )
    line(p, [(u(0.549), 1.116), (u(0.553), 1.064)], -0.137, 0.021, SNOW, 0.016)
    _iris(p, u(0.403), 1.157, -0.133, 0.043)
    for j in range(4):
        v = [
            (u(-0.385 + j * 0.115), 0.811 + j * 0.025),
            (u(0.116 + j * 0.037), 0.586 + j * 0.017),
            (u(-0.103 + j * 0.067), 0.513 + j * 0.043),
        ]
        p.cut(v, -0.099 - j * 0.013, 0.059, tip if j % 2 else shade, "Origami", body)
        line(p, v[:2], -0.109 - j * 0.013, 0.018, ICE if not dark else "788399", 0.013)
    line(
        p, [(u(-0.489), 0.432), (u(-0.371), 0.399), (u(0.182), 0.406), (u(0.395), 0.424)], -0.155, 0.028, SNOW
    )


def _pool(p: Part, dark: bool) -> None:
    binding(p, 3.821, JADE)
    for j, (base, z, colour) in enumerate(
        ((0.421, 0.026, ICE), (0.373, 0.003, LAGOON), (0.318, -0.047, SKY), (0.246, -0.083, JADE))
    ):
        x0 = 1.895 - 0.021 * j
        top = [
            (x0 * (2 * i / 30 - 1), base + 0.049 * sin(i * 0.869 + j * 2) + 0.019 * cos(i * 0.449))
            for i in range(31)
        ]
        p.cut([(-x0 + 0.17, 0.027), (x0 - 0.129, 0.027), *reversed(top)], z, 0.066, colour, "Card", OCEAN)
    for j in range(8):
        x = (j - 3.5) * 0.447
        card(p, x, 0.261 + (j % 3) * 0.031, -0.101, 0.233, 0.033, 0.037, ICE if j % 3 else LIGHT, JADE)
    _swan(p, dark)
    for j, (x, angle) in enumerate(((-1.678, 0.83), (-1.524, 1.586), (-1.282, 2.094))):
        if not dark:
            x = -x
            angle = tau * 0.5 - angle
        leaf(p, x, 0.306, -0.116, angle, 0.252 + 0.111 * (j % 2), 0.149, SAGE, SPRUCE)
    x = -1.291 if dark else 1.345
    p.oval((x, 0.389, -0.132), 0.256, 0.057, 0.073, JADE, "Card", 13, edge=SAGE)
    for k in range(3):
        leaf(p, x, 0.428, -0.128, 1.585 + (k - 1) * 0.802, 0.208, 0.112, PETAL, ROSE, 0.017)
    if not dark:
        # A second little folded boat points back to the dark swan on the facing leaf.
        p.local((2.074, 0, 0.019))
        p.cut(
            [(-1.582, 0.482), (-0.757, 0.492), (-0.892, 0.342), (-1.45, 0.363)],
            -0.061,
            0.109,
            MANGO,
            "Origami",
            EARTH,
        )
        p.cut([(-1.193, 0.509), (-1.189, 0.86), (-0.821, 0.58)], -0.067, 0.039, SNOW, "Origami", PEACH)
        p.cut([(-1.224, 0.501), (-1.234, 0.767), (-1.444, 0.539)], -0.076, 0.031, RED, "Origami", ORE)
        line(p, [(-1.219, 0.457), (-1.219, 0.869)], -0.098, 0.02, PECAN)
        p.local()


def ink_lake(p: Part) -> None:
    _pool(p, True)


def moon_bay(p: Part) -> None:
    _pool(p, False)


def pigeon(p: Part) -> None:
    binding(p, 1.067, BRICK)
    p.oval((-0.031, 0.156, -0.011), 0.567, 0.117, 0.106, PEARL, "Card", 16, edge=ORE)
    card(p, -0.119, 0.489, 0.051, 0.051, 0.621, 0.042, GOLD, PECAN)
    p.cut(
        [
            (-0.417, 0.696),
            (-0.668, 0.585),
            (-0.515, 0.954),
            (-0.363, 0.916),
            (-0.061, 1.186),
            (0.173, 1.141),
            (0.254, 0.971),
            (0.021, 0.871),
            (-0.193, 0.769),
        ],
        0.006,
        0.089,
        ICE,
        "Origami",
        ORE,
    )
    p.oval((-0.059, 0.956, -0.052), 0.352, 0.239, 0.117, PAPER, "Card", 16, edge=PEACH)
    p.cut(
        [(-0.131, 0.931), (-0.562, 1.079), (-0.641, 1.17), (-0.388, 1.491), (-0.201, 1.297), (-0.112, 1.171)],
        -0.068,
        0.037,
        PEARL,
        "Origami",
        PEACH,
    )
    for j in range(4):
        a = (-0.034, 0.948 + j * 0.023, -0.061 - j * 0.013)
        b = (-0.647 + j * 0.087, 1.177 + 0.107 * j, -0.071 - j * 0.013)
        c = (-0.35 + j * 0.037, 1.047 + 0.083 * j, -0.117 - j * 0.009)
        p.panel((a, b, c), Z * 0.041, SNOW if j % 2 else PEARL, "Origami", PEACH, IVORY)
        line(p, [(a[0] - 0.064, a[1] + 0.038), (b[0] + 0.033, b[1] - 0.021)], -0.133, 0.016, PEACH, 0.019)
        p.panel((b, c, (-0.323, 1.154 + j * 0.082, -0.068)), Z * 0.031, ICE if j % 2 else IVORY, "Card", ORE)
    p.oval((0.153, 1.17, -0.091), 0.204, 0.212, 0.096, SNOW, "Card", 18, edge=PEACH)
    p.cut([(0.281, 1.156), (0.361, 1.057), (0.477, 1.128), (0.311, 1.204)], -0.106, 0.049, FLAME, "Card", ORE)
    _iris(p, 0.221, 1.211, -0.127, 0.063)
    for x in (-0.163, -0.016):
        line(p, [(x, 0.787), (x + 0.019, 0.674), (x + 0.091, 0.646)], -0.101, 0.033, FLAME)
    p.cut(
        [(0.232, 0.683), (0.621, 0.743), (0.576, 1.099), (0.189, 1.044)], -0.118, 0.059, "eb9421", "Card", ORE
    )
    p.cut(
        [(0.266, 0.727), (0.572, 0.771), (0.541, 1.061), (0.236, 1.019)], -0.135, 0.027, LEMON, "Card", BRICK
    )
    mail_plane(p, (0.409, 0.892, -0.152), 0.152, RED)


def promenade(p: Part) -> None:
    """A narrow continuous bellyband gathers the five registers on the face of the letter."""
    ends = [(-7.36, 0.093), (-7.23, 0), (7.23, 0), (7.36, 0.093), (7.26, 0.176), (-7.26, 0.176)]
    p.cut(ends, 0.016, 0.099, PECAN, "Corrugated", ORE, PEARL)
    p.cut(
        [(-7.27, 0.083), (-7.209, 0.023), (7.172, 0.023), (7.27, 0.083), (7.184, 0.144), (-7.169, 0.144)],
        -0.029,
        0.079,
        PAPER,
        "Card",
        EARTH,
    )
    colours = (ROSE, JADE, MANGO, OCEAN)
    for i in range(48):
        x = (i - 23.5) * 0.296
        p.cut(
            [(x - 0.146, 0.031), (x + 0.033, 0.031), (x + 0.117, 0.132), (x - 0.062, 0.132)],
            -0.041,
            0.027,
            colours[i // 12] if i % 2 == 0 else PEARL,
            "Book",
        )
    for sign in (-1, 1):
        for j in range(4):
            x = sign * (7.078 - j * 0.193)
            t = (1.118 if sign < 0 else 2.061) + 0.226 * (j - 1)
            leaf(
                p,
                x,
                0.113,
                -0.034,
                t,
                0.339 + 0.132 * (j % 2),
                0.22,
                (ROSE if j % 2 else PETAL) if sign < 0 else ICE,
                JADE,
                0.029,
            )
        p.oval((sign * 7.112, 0.089, -0.067), 0.071, 0.071, 0.049, GOLD, "Gold", 9)
    p.cut(
        [(-0.579, 0.063), (-0.517, 0.019), (0.516, 0.019), (0.577, 0.063), (0.481, 0.221), (-0.482, 0.221)],
        -0.069,
        0.063,
        BRICK,
        "Kraft",
        EARTH,
    )
    for i in range(4):
        p.oval(((i - 1.5) * 0.204, 0.114, -0.116), 0.056, 0.056, 0.057, colours[i], "Card", 9, edge=IVORY)
