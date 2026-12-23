"""A wisteria moon gate and the completely different brick Centennial Arch."""

from __future__ import annotations

from itertools import pairwise
from math import cos, pi, radians, sin

from craft import GOLD, Part, Vector, Y, tint
from east_album_garden import blossom, lantern, lotus
from east_album_stock import (
    BUFF,
    CERULEAN,
    HONEY,
    TOAST,
    VIOLET,
    WATER,
    arc_strip,
    columns,
    lintel,
    mount,
    pin,
    wall,
)
from east_post_stock import (
    BRICK,
    EARTH,
    FLAME,
    IVORY,
    JADE,
    OCEAN,
    ORE,
    PAPER,
    PEARL,
    PETAL,
    ROSE,
    SAGE,
    SNOW,
    SPRUCE,
    card,
    leaf,
)

_SIDES = (-1, 1)


def _roof(p: Part, y: float, r: float, rise: float, tile: str) -> None:
    """Six upturned eaves with crested hips and contrasting folds beneath."""
    tip = Vector((0, y + rise, 0))
    for j in range(6):
        a, b = pi * j / 3, pi * (j + 1) / 3
        low = [Vector((r * cos(a), y + 0.164, r * sin(a))), Vector((r * cos(b), y + 0.164, r * sin(b)))]
        overhang = [
            low[0],
            low[0].lerp(low[1], 0.246) - Y * 0.106,
            low[0].lerp(low[1], 0.511) - Y * 0.142,
            low[0].lerp(low[1], 0.768) - Y * 0.101,
            low[1],
        ]
        under = [tip.lerp(v, 0.451) - Y * 0.128 for v in overhang]
        p.band(overhang, under, (0, -0.047, 0), tile, "Origami", EARTH, BRICK)
        for k, (u, v) in enumerate(pairwise(under)):
            p.panel([u, v, tip], -Y * 0.043, tint(tile, 0.126 * (k % 2)), "Origami", TOAST, EARTH)
        p.stroke(overhang, 0.026, GOLD, "Gold")
        p.stroke([overhang[0], under[0] + Y * 0.025, tip], 0.034, IVORY)
        p.rod(overhang[0], overhang[0] + Y * 0.067, 0.022, EARTH, n=6, top=0.012)


def _pavilion(p: Part, x: float, z: float, color: str, *, double: bool) -> None:
    p.local((x, 0.059, z))
    for j, (r, dye) in enumerate(((0.397, BUFF), (0.341, PAPER), (0.292, TOAST))):
        p.disc((0, 0.047 * j, 0), r, 0.064, dye, "Kraft", 6, edge=ORE)
    path = [Vector((0.28 * cos(t), 0.086, 0.28 * sin(t))) for t in (k * pi / 3 for k in range(6))]
    for j, pt in enumerate(path):
        p.rod(pt, pt + Y * 0.661, 0.036, BRICK, n=6, top=0.029)
        p.rod(pt + Y * 0.039, pt + Y * 0.109, 0.051, EARTH, n=6)
        nxt = path[(j + 1) % 6]
        p.beam(pt + Y * 0.562, nxt + Y * 0.562, 0.067, EARTH)
        if j != 4:
            p.beam(pt + Y * 0.203, nxt + Y * 0.203, 0.037, ORE)
    _roof(p, 0.709, 0.538, 0.424, color)
    if double:
        p.disc((0, 1.117, 0), 0.233, 0.207, BRICK, "Card", 6, edge=EARTH)
        _roof(p, 1.031, 0.394, 0.348, FLAME)
    peak = 1.367 if double else 1.119
    p.rod((0, peak, 0), (0, peak + 0.178, 0), 0.046, GOLD, "Gold", 7, top=0.008)
    p.disc((0, peak + 0.086, 0), 0.062, 0.041, EARTH, "Kraft", 7)
    p.local()


def _moon_gate(p: Part) -> None:
    """A real cut-through circle with two pierced lattice windows, based on archive image 3662."""
    y, z = 0.437, -0.761
    arch = [(0.383 * cos(t), y + 0.389 * sin(t)) for t in (radians(-63 + 306 * k / 27) for k in range(28))]
    p.cut(
        [
            (-0.461, 0.014),
            (-0.461, 1.041),
            (0.461, 1.041),
            (0.461, 0.014),
            (0.166, 0.014),
            *arch,
            (-0.166, 0.014),
        ],
        z,
        0.127,
        PAPER,
        "Card",
        EARTH,
    )
    arc_strip(p, 0, y, z - 0.039, 0.423, 0.429, 0.059, BRICK, a=-63, b=243, n=27, edge=EARTH)
    arc_strip(p, 0, y, z - 0.052, 0.431, 0.437, 0.018, HONEY, a=-63, b=243, n=27)
    for s in _SIDES:
        x = s * 0.582
        for at, h in ((0.116, 0.188), (0.896, 0.319)):
            card(p, x, at, z + 0.017, 0.247, h, 0.123, PAPER, BUFF)
        wall(p, 0.717 * s, 0.022, z - 0.023, 0.071, 1.023, 0.123, dye=PAPER)
        for sign in _SIDES:
            wall(p, x + 0.089 * sign, 0.194, z - 0.014, 0.032, 0.571, 0.129, dye=BRICK)
        for j in range(4):
            level = 0.216 + j * 0.174
            card(p, x, level, z - 0.019, 0.189, 0.029, 0.076, BRICK, EARTH)
            if j < 3:
                card(
                    p,
                    x + s * (0.039 if j % 2 else -0.039),
                    level + 0.076,
                    z - 0.023,
                    0.028,
                    0.18,
                    0.089,
                    EARTH,
                    ORE,
                )
    lintel(p, 0, 1.036, z - 0.031, 1.587, 0.196, 0.077, top=HONEY, edge=IVORY)
    for j, x in enumerate(columns(0, 1.638, 9)):
        leaf(p, x, 1.074, z - 0.056, 0.181 if j % 2 else pi - 0.241, 0.222, 0.119, SAGE, JADE)
        for k in range(3 + (j % 3)):
            u = x + 0.031 * (-1 if k % 2 else 1)
            r = 0.059 - k * 0.006
            p.oval(
                (u, 1.064 - k * 0.061, z - 0.116 + 0.018 * (k % 2)),
                r,
                r * 1.07,
                0.059,
                ("ab79b5", "8060ac", "d09ed9")[(k + j) % 3],
                "Origami",
                7,
                edge=VIOLET,
            )


def chulan(p: Part) -> None:
    mount(p, 3.141, -0.949, 1.152, hue=PAPER, rim=BUFF)
    for j, (r, dye) in enumerate(((0.814, BUFF), (0.752, PEARL), (0.694, CERULEAN), (0.613, WATER))):
        p.disc((0, 0.047 + 0.032 * j, 0.411), r, 0.063, dye, "Card", 22, depth=r * 0.731, edge=ORE)
    for x, z in ((-0.413, 0.323), (0.278, 0.464), (0.04, 0.79)):
        lotus(p, x, z, 0.16, 0.842)
    _pavilion(p, -1.041, 0.381, "d46d37", double=True)
    _pavilion(p, 1.032, 0.498, OCEAN, double=False)
    for j in range(4):
        lintel(p, 0, 0.054, -0.895 + 0.165 * j, 0.746, 0.146, 0.073, top=HONEY, edge=BUFF)
    _moon_gate(p)
    for s in _SIDES:
        lantern(p, 0.883 * s, -0.446, 0.031, 0.557)
        for j in range(3):
            x, z = s * (1.019 + j * 0.108), -0.663 + 0.179 * j
            p.disc((x, 0.094, z), 0.144, 0.096, JADE, "Origami", 9, edge=SPRUCE)
            blossom(p, x, 0.163, z, 0.113, ROSE if j % 2 else PETAL)


def _cornice(p: Part, x: float, y: float, z: float, w: float, d: float) -> None:
    for j, (tone, h) in enumerate(((HONEY, 0.041), (PEARL, 0.046), (IVORY, 0.034))):
        lintel(p, x, y + j * 0.042, z - j * 0.021, w + j * 0.042, d + 0.041 * j, h, top=PEARL, edge=tone)


def east_gate(p: Part) -> None:
    """The brick gateway in archive 2894. Both the door barrel and bright upper archivolt are built."""
    mount(p, 3.243, -0.667, 0.701, hue=PAPER, rim=BUFF)
    spring, radius = 0.753, 0.341
    inner = [(radius * cos(t), spring + radius * sin(t)) for t in (j * pi / 20 for j in range(21))]
    p.cut(
        [(-1.263, spring), (-1.263, 1.904), (1.263, 1.904), (1.263, spring), *inner],
        -0.194,
        0.391,
        BRICK,
        "Corrugated",
        EARTH,
        TOAST,
    )
    for s in _SIDES:
        wall(p, 0.801 * s, 0, -0.193, 0.921, spring, 0.389, dye=BRICK, edge=EARTH)
        wall(p, 0.909 * s, 0, -0.331, 0.769, 1.266, 0.661, dye="ae432f", edge=EARTH)
        wall(p, 1.198 * s, 0.087, -0.369, 0.147, 1.172, 0.721, dye="b84934", edge=EARTH)
        wall(p, 0.579 * s, 0.088, -0.356, 0.127, 1.147, 0.709, dye="c85938", edge=EARTH)
        for k in range(10):
            for j in range(2):
                x = s * (0.747 + j * 0.157 + 0.061 * (k % 2))
                card(
                    p,
                    x,
                    0.181 + k * 0.103,
                    -0.348,
                    0.137,
                    0.064,
                    0.042,
                    ("b14a37", "bf5538", "9f3b30", "c7633b")[(k * 7 + j) % 4],
                    EARTH,
                )
        lintel(p, 0.898 * s, 0.063, -0.404, 0.833, 0.791, 0.116, top=HONEY, edge=BUFF)
        for u in columns(0.906 * s, 0.782, 7):
            wall(p, u, 1.139, -0.399, 0.067, 0.091, 0.146, dye=PEARL)
        _cornice(p, 0.916 * s, 1.244, -0.397, 0.786, 0.792)
        wall(p, s * 0.368, 0.043, -0.237, 0.067, 0.719, 0.473, dye=EARTH, edge=TOAST)
        card(p, s * 0.426, 0.391, -0.263, 0.041, 0.739, 0.037, TOAST, BRICK)
        for x in (1.382, 1.528):
            p.rod((x * s, 0, 0.042), (x * s, 0.243, 0.043), 0.036, BUFF, n=7)
            p.disc((x * s, 0.246, 0.04), 0.047, 0.047, IVORY, "Card", 7, edge=HONEY)
    for j in range(16):
        a = j * 180 / 16
        arc_strip(
            p,
            0,
            spring,
            -0.269,
            0.451,
            0.451,
            0.116,
            ("8c342a", "9e432c", "a84f34")[j % 3],
            a=a,
            b=a + 11.09375,
            n=2,
            thick=0.518,
            edge=EARTH,
        )
    arc_strip(p, 0, spring, -0.281, 0.357, 0.357, 0.023, ORE, a=0, b=180, n=20, thick=0.562, edge=EARTH)
    arc_strip(p, 0, 1.094, -0.269, 0.738, 0.441, 0.087, PEARL, a=22, b=158, n=24, thick=0.48, edge=BUFF)
    arc_strip(p, 0, 1.094, -0.297, 0.726, 0.451, 0.029, SNOW, a=22, b=158, n=24, edge=HONEY)
    arc_strip(p, 0, 1.091, -0.283, 0.652, 0.356, 0.029, HONEY, a=22, b=158, n=22)
    p.cut(
        [(-0.099, 1.603), (0.099, 1.603), (0.076, 1.425), (0, 1.373), (-0.076, 1.425)],
        -0.327,
        0.176,
        IVORY,
        "Card",
        EARTH,
    )
    pin(p, 0, 1.508, -0.356, 0.047, GOLD)
    for j in range(22):
        x = -1.177 + (j % 11) * 0.231
        card(
            p,
            x,
            1.659 + (j // 11) * 0.133,
            -0.212,
            0.181,
            0.067,
            0.076,
            ("ae452e", "cf6244", "b84b36", "b45132")[j % 4],
            EARTH,
        )
    _cornice(p, 0, 1.889, -0.263, 2.597, 0.551)
    for z in (-0.517, -0.232, 0.059, 0.352):
        lintel(p, 0, 0.017, z, 0.639, 0.233, 0.025, top=IVORY, edge=BUFF)
    lantern(p, 1.449, -0.419, 0.017, 0.791)
