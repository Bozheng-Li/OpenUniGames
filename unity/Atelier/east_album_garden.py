"""The willow footbridge and the old tree-ring square at bookmark scale."""

from __future__ import annotations

from itertools import pairwise
from math import cos, pi, radians, sin, tau

from craft import GOLD, Part, Vector, Y, Z, tint
from east_album_stock import (
    BUFF,
    CYAN,
    DENIM,
    HONEY,
    MINT,
    NIGHT,
    TOAST,
    TURQUOISE,
    WATER,
    lintel,
    mount,
    pin,
    wall,
)
from east_album_study import plane
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    ICE,
    IVORY,
    JADE,
    LIGHT,
    MANGO,
    NAVY,
    ORE,
    PAPER,
    PEACH,
    PEARL,
    PETAL,
    RED,
    ROSE,
    SAGE,
    SNOW,
    SOY,
    SPRUCE,
    card,
    leaf,
)

_SIDES = (-1, 1)


def lantern(p: Part, x: float, z: float, y: float, h: float) -> None:
    """A folded lamp cap and a hanging red ribbon."""
    wall(p, x, y, z, 0.032, h, 0.05, dye=NIGHT, edge=EARTH)
    wall(p, x, y, z - 0.017, 0.073, 0.106, 0.081, dye=NAVY)
    wall(p, x, y + h - 0.106, z - 0.031, 0.092, 0.15, 0.112, dye=LIGHT, edge=GOLD)
    for at in (y + h - 0.123, y + h + 0.059):
        lintel(p, x, at, z - 0.049, 0.137, 0.141, 0.037, edge=DEEP)
    p.cut(
        [(x - 0.081, y + h + 0.069), (x + 0.081, y + h + 0.069), (x, y + h + 0.154)],
        z - 0.057,
        0.143,
        NIGHT,
        "Card",
        EARTH,
    )
    pin(p, x, y + h + 0.144, z - 0.001, 0.027)
    card(p, x + 0.042, y + h - 0.211, z - 0.026, 0.051, 0.138, 0.079, RED, EARTH)


def _bench(p: Part, x: float, y: float, z: float, w: float) -> None:
    for s in _SIDES:
        wall(p, x + s * w * 0.344, y, z, 0.029, 0.206, 0.034, dye=JADE)
    for i in range(2):
        card(p, x, y + 0.147 + 0.049 * i, z - 0.041, w, 0.042, 0.064, TOAST if i else BRICK, EARTH)
        lintel(p, x, y + 0.096, z - 0.13 + 0.061 * i, w, 0.046, 0.033, top=ORE, edge=EARTH)


def blossom(p: Part, x: float, y: float, z: float, r: float, dye: str) -> None:
    for j in range(5):
        a = tau * j / 5 + 0.381
        p.oval(
            (x + 0.52 * r * cos(a), y + 0.51 * r * sin(a), z - 0.004 * j),
            r * 0.513,
            r * 0.507,
            r * 0.621,
            dye,
            "Origami",
            6,
            edge=ROSE if dye == PETAL else ORE,
        )
    p.oval((x, y, z - 0.032), 0.322 * r, 0.304 * r, r * 0.799, GOLD, "Gold", 7, edge=EARTH)


def lotus(p: Part, x: float, z: float, y: float, scale: float = 1) -> None:
    p.local((x, y, z), scale=(scale,) * 3)
    p.disc((0, 0.037, 0), 0.127, 0.032, JADE, "Card", 9, depth=0.09, edge=SPRUCE)
    for j, a in enumerate((23, 64, 93, 121, 159)):
        tone = (ROSE, PETAL, SNOW, PETAL, ROSE)[j]
        v = Vector((0.117 * cos(radians(a)), 0.138 * sin(radians(a)), 0))
        root = Vector((0, 0.031, -0.039 - j * 0.007))
        half = Vector((-v.y, v.x, 0)) * 0.292
        mid = root + v * 0.521
        p.panel([root, mid + half, root + v, mid - half], Z * 0.037, tone, "Origami", ROSE)
    p.local()


def _willow(p: Part, x: float, z: float, scale: float, seed: int) -> None:
    """Fold long tapered pairs over curved twigs. Different crowns have different gaps."""
    p.local((x, 0, z), scale=(scale,) * 3)
    trunk = [Vector(v) for v in ((0, 0, 0), (0.023, 0.335, 0.019), (-0.039, 0.672, 0.013), (0.02, 0.948, 0))]
    for j, (a, b) in enumerate(pairwise(trunk)):
        p.rod(a, b, 0.062 - 0.013 * j, EARTH, n=7, top=0.052 - 0.013 * j)
    for k in range(7):
        a = tau * k / 7 + 0.231 * seed
        u = Vector((cos(a), 0, sin(a)))
        along = Vector((-sin(a), 0, cos(a)))
        shoulder = trunk[2] + u * 0.133 + Y * 0.191
        tip = Vector((0, 0.913 + 0.128 * cos(2.74 * seed + 3.117 * k), 0)) + u * (
            0.326 + 0.034 * sin(k * 5.16)
        )
        tail = tip + u * 0.041 - Y * (0.487 + 0.107 * sin(4.7 * k + seed))
        p.stroke([trunk[1], shoulder, tip], 0.032, TOAST)
        fold = (SPRUCE, SOY, JADE, SAGE)[(k + seed) % 4]
        wing = along * 0.119
        middle = (tip + shoulder) * 0.5 + Y * 0.094
        for s in _SIDES:
            edge = middle + wing * s - Y * 0.055
            upper = tint(fold, 0.173 if s > 0 else 0, SAGE)
            p.panel([shoulder, edge, middle], -Y * 0.024, upper, "Origami", SPRUCE)
            p.panel([middle, edge, tip], -Y * 0.024, upper, "Origami", SPRUCE)
            mid = tip + u * 0.089 - Y * 0.191
            side = mid + s * along * 0.068 - u * 0.036
            p.panel([tip, mid, side], -u * 0.021, fold, "Origami", SPRUCE)
            p.panel([mid, side, tail], -u * 0.021, tint(fold, 0.096, MINT), "Origami", SPRUCE)
        p.beam(tip + along * 0.046, tail + along * 0.027, 0.017, SAGE)
        second = tip + along * 0.079 - u * 0.047
        thin = tail + along * 0.126 - u * 0.106 - Y * 0.059
        knot = second.lerp(thin, 0.394) + u * 0.066
        for s in _SIDES:
            side = knot + along * s * 0.052 - u * 0.026
            p.panel([second, knot, side], -u * 0.019, tint(fold, 0.374, JADE), "Origami", SPRUCE)
            p.panel([knot, side, thin], -u * 0.019, tint(fold, 0.349, JADE), "Origami", SPRUCE)
        leaf(
            p,
            middle.x,
            middle.y,
            middle.z - 0.083,
            0.447 + k * 1.318,
            0.219,
            0.142,
            tint(fold, 0.337, SAGE),
            JADE,
            0.033,
        )
    p.local()


def moon_bay(p: Part) -> None:
    """A willow bank behind a shallow rolled footbridge, the low west fan and lotus flowers."""
    bank = []
    for j in range(40):
        a = tau * j / 40
        x, z = cos(a), sin(a)
        bank.append(
            (
                1.376 * x * (1.41 - 0.41 * x * x),
                0.622 * z * (1.354 - 0.354 * z * z) + 0.076 * x - 0.048 * x * x,
            )
        )
    mount(p, 2.944, -0.932, 0.854, hue=MINT, rim=JADE)
    for k, (factor, c) in enumerate(((1, PAPER), (0.961, TURQUOISE), (0.903, WATER))):
        p.flat(
            [(x * factor, z * factor) for x, z in bank],
            0.029 + 0.039 * k,
            0.046,
            c,
            "Book",
            BUFF if not k else CYAN,
        )
    for j in range(8):
        x = (-0.817, -0.591, 0.419, 0.549, 0.842, 0.736, -0.858, 0.438)[j]
        z = -0.396 + 0.101 * j
        p.slab((x, 0.117, z), (0.213 + 0.046 * (j % 3), 0.018, 0.021), ICE, "Card")
    for j, (x, z, k) in enumerate(
        (
            (-1.04, 0.501, 1.017),
            (-0.403, 0.663, 1.156),
            (0.446, 0.657, 1.083),
            (1.037, 0.531, 0.974),
            (1.293, -0.178, 0.84),
        )
    ):
        _willow(p, x, z, k, j)
    for j, (r, c) in enumerate(((0.569, ORE), (0.537, PEARL), (0.482, PAPER))):
        p.disc((-0.834, 0.114 + j * 0.041, -0.643), r, 0.071, c, "Card", 22, depth=0.648 * r, edge=BUFF)
    p.ring((-0.838, 0.217, -0.647), 0.397, 0.021, 0.044, BUFF, n=18, ratio=0.647)
    for s in _SIDES:
        side = []
        for j in range(12):
            t = j / 11
            z = -0.784 + 1.578 * t
            x = 0.024 + 0.234 * s + 0.081 * sin(pi * t)
            y = 0.077 + 0.266 * sin(pi * t)
            side.append(Vector((x, y, z)))
            if j in (0, 3, 6, 8, 11):
                p.rod((x, y - 0.016, z), (x, y + 0.169, z), 0.021, BRICK, n=6)
                p.disc((x, y + 0.183, z), 0.031, 0.033, GOLD, "Gold", 7)
        p.stroke(side, 0.043, EARTH)
        p.stroke([v + Y * 0.141 for v in side], 0.026, HONEY)
    for j in range(11):
        start = j / 11
        end = (j + 0.96) / 11
        a, b = [
            Vector((0.024 + 0.081 * sin(pi * t), 0.086 + 0.266 * sin(pi * t), -0.784 + 1.578 * t))
            for t in (start, end)
        ]
        span = Vector((0.226, 0, 0))
        p.panel([a - span, a + span, b + span, b - span], -Y * 0.057, ORE if j % 2 else PEACH, "Kraft", EARTH)
    _bench(p, -0.866, 0.229, -0.657, 0.548)
    _bench(p, 0.723, 0.022, -0.659, 0.469)
    for x, z, k in (
        (-1.172, -0.094, 0.897),
        (-0.527, -0.084, 1.173),
        (0.783, -0.261, 1.224),
        (0.44, 0.237, 0.897),
    ):
        lotus(p, x, z, 0.128, k)
    for x, z, h in ((-1.309, 0.061, 0.627), (0.327, 0.431, 0.729), (1.213, -0.713, 0.581)):
        lantern(p, x, z, 0.052, h)


def _tree(p: Part, x: float, y: float, z: float, height: float, seed: int) -> None:
    p.local((x, y, z), scale=(height,) * 3)
    p.rod((0, 0, 0), (0, 0.773, 0), 0.071, EARTH, n=6, top=0.031)
    for i in range(5):
        a = tau * i / 5 + seed * 0.31
        u = Vector((cos(a), 0, sin(a)))
        left = Vector((-sin(a), 0, cos(a)))
        mid = Vector((0, 0.732 + 0.077 * sin(i * 2.67), 0)) + u * 0.203
        p.beam((0, 0.308, 0), mid, 0.051, TOAST)
        rim = [
            mid + 0.246 * (u * cos(t) + left * sin(t)) + Y * (0.031 * cos(3 * t + 0.358 * i))
            for t in (j * tau / 6 for j in range(6))
        ]
        for j, (a1, b1) in enumerate(pairwise(rim + rim[:1])):
            shade = (SPRUCE, JADE, SOY, SAGE)[(i + j + seed) % 4]
            p.panel([a1, b1, mid + Y * 0.221], -Y * 0.073, shade, "Origami", SPRUCE, shade)
    p.local()


def youth_square(p: Part) -> None:
    """Twenty-four radial pavers, four ring beds and three flights on a little revolving stand."""
    p.local((0, -0.021, 0))
    mount(p, 1.847, -1.505, -1.096, hue=IVORY, rim=TOAST, x=-0.031)
    p.local()
    for j, (r, c) in enumerate(((1.47, BRICK), (1.404, IVORY), (1.192, BRICK), (1.146, PEARL), (0.878, ORE))):
        p.disc((0, 0.041 * j, 0), r, 0.119 if not j else 0.068, c, "Kraft", 40, edge=BUFF)
    for j in range(24):
        angle = j * 15
        p.ring(
            (0, 0.181, 0),
            0.863,
            0.481,
            0.031,
            PEACH if j % 3 == 0 else PAPER,
            n=3,
            start=angle + 0.2,
            end=angle + 14.743,
            edge=BUFF,
        )
        p.ring(
            (0, 0.084, 0),
            1.401,
            0.194,
            0.059,
            HONEY if j % 2 else IVORY,
            n=3,
            start=angle + 0.243,
            end=angle + 14.731,
            edge=BUFF,
        )
    for j in range(4):
        a = 45 + 90 * j
        p.ring((0, 0.193, 0), 1.311, 0.369, 0.117, JADE, n=6, start=a - 19, end=a + 19, edge=EARTH)
        p.ring((0, 0.214, 0), 0.971, 0.063, 0.137, PAPER, n=6, start=a - 18.61, end=a + 18.61, edge=BUFF)
        for k in range(4):
            t = radians(a - 13 + 8.6 * k)
            x, z = 1.089 * cos(t), 1.079 * sin(t)
            blossom(p, x, 0.299, z, 0.077, (RED, PEARL, MANGO, PETAL)[k])
        t = radians(a)
        _tree(p, 1.21 * cos(t), 0.18, 1.217 * sin(t), 0.774 if j <= 1 else 0.509, j)
    for j, (r, c) in enumerate(((0.394, BRICK), (0.331, HONEY), (0.267, PEARL), (0.179, JADE))):
        p.disc((0, 0.221 + j * 0.044, 0), r, 0.074, c, "Card", 18, edge=BUFF)
    for i, c in enumerate((RED, DENIM, JADE)):
        a = tau * i / 3
        root = Vector((0.134 * cos(a), 0.344, 0.143 * sin(a)))
        crest = Vector((0.038, 0.902, -0.046))
        turn = Vector((-0.206 * sin(a), 0.64, 0.206 * cos(a)))
        p.panel([root, turn, crest], Z * 0.051, c, "Origami", ORE)
        p.beam(root, turn, 0.027, GOLD, "Gold")
    p.local((0.022, 0.748, -0.112), rot=(0, 0, 11), scale=(1.134,) * 3)
    plane(p)
    p.local()
    for s in _SIDES:
        x = s * 0.412
        tip = Vector((x + 0.119 * s, 0.631, -0.179))
        low = Vector((x - 0.19 * s, 0.492, -0.087))
        edge = Vector((x - 0.092 * s, 0.548, -0.249))
        p.panel([tip, low, edge], Z * 0.039, RED if s > 0 else DENIM, "Origami", ORE)
        p.panel([tip, edge, (x, 0.398, -0.209)], -Z * 0.024, PAPER, "Origami", BRICK)
        p.beam((0, 0.389, 0), low, 0.022, EARTH)
        _bench(p, 1.191 * s, 0.107, 0.043, 0.381)
        lantern(p, 0.369 * s, -1.172 * s, 0.103, 0.496 if s > 0 else 0.71)
