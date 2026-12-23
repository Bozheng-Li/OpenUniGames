"""Street-facing trim fastened to the moving lintels, in the sign's local frame."""

from __future__ import annotations

from math import cos, pi, sin

from craft import CORE, CREAM, CUT, GOLD, LEAF, MINT, PALE, TEAL, Part
from joinery import SILL, wall

COPPER = "be7c45"
OAK = "934a31"
INDIGO = "214565"
AQUA = "67a298"
GLASS = "b2d9d8"


def _arcade(p: Part) -> None:
    # A shallow return continues the line of the arcade. Two pull cords echo the listening booth.
    p.slab((0.235, 0.319, 0.226), (4.023, 0.091, 0.598), CREAM, "Corrugated", SILL)
    p.slab((0.235, 0.337, -0.073), (4.081, 0.083, 0.041), "265d61")
    for j in range(7):
        x = -1.575 + j * 0.579
        p.beam((x, 0.403, -0.08), (x, 0.416, 0.544), 0.048, CUT)
    for x in (-1.659, 1.719):
        p.rod((x, -0.314, 0.104), (x, 0.32, 0.104), 0.021, COPPER, "Gold", 6)
        p.rod((x, -0.469, 0.104), (x, -0.291, 0.104), 0.161, TEAL, "Card", 10, 0.056)
        p.disc((x, -0.461, 0.104), 0.122, 0.091, "fdd58c", "Lamplight", 10)
        p.disc((x, -0.461, 0.104), 0.179, 0.041, GOLD, "Gold", 10)


def _departures(p: Part) -> None:
    colors = ("d46949", GOLD, CREAM, TEAL, GLASS, CREAM, "da7344")
    ribs = [(-2.201 + j * 0.3144, 0.103 + 0.648 * sin(j * pi / 14)) for j in range(15)]
    p.band([(x, y, -0.148) for x, y in ribs], [(x, y, 0.568) for x, y in ribs], (0, -0.061, 0), GLASS, "Frost", CORE)
    p.stroke([(x, y, -0.153) for x, y in ribs], 0.078, INDIGO)
    for j in range(8):
        x, y = ribs[2 * j]
        p.beam((x, y, -0.164), (x, y, 0.578), 0.058, CUT)
        if j == 7:
            continue
        a, b = ribs[2 * j + 1]
        p.cut(
            [(a - 0.173, b - 0.037), (a + 0.173, b - 0.037), (a, b - 0.259)], -0.141, 0.035, colors[j], "Origami", SILL
        )
    for side in (-1, 1):
        x = side * 2.103
        p.beam((x, 0.131, 0.536), (x, -0.419, -0.005), 0.092, GOLD, "Gold")
        p.slab((x, 0.041, 0.257), (0.279, 0.113, 0.569), INDIGO, "Corrugated", CORE)


def _accordions(p: Part) -> None:
    colors = ("e7754e", "fac458", "86aa6d", TEAL, INDIGO, "906286")
    for j, paint in enumerate(colors):
        x = (j - 2.5) * 0.642
        crest = 0.718 - 0.051 * abs(j - 2.5)
        base = 0.286
        for side in (-1, 1):
            x0 = x + 0.321 * side
            p.panel(
                [(x0, base, -0.169), (x, crest, -0.169), (x, crest, 0.683), (x0, base, 0.683)],
                (0, -0.034, 0),
                paint if side < 0 else PALE,
                "Origami",
                CORE,
            )
            p.beam((x0, base, -0.176), (x, crest, -0.176), 0.047, CREAM)
        p.cut([(x - 0.287, 0.294), (x, crest - 0.024), (x + 0.287, 0.294)], -0.153, 0.048, paint, "Origami", SILL)
    for side in (-1, 1):
        x = 1.71 * side
        p.slab((x, 0.233, 0.19), (0.348, 0.101, 0.606), OAK, "Kraft", SILL)
        for j, col in enumerate(colors):
            wall(p, x, 0.077 - j * 0.161, 0.023, 0.26, 0.122, 0.036, col, "Card", CORE)
        p.beam((x, 0.243, 0.109), (x, -0.783, 0.109), 0.094, OAK, "Kraft")


def _cedar(p: Part) -> None:
    for x in (-2.209, -1.811, -1.413, -1.015, -0.617, -0.219, 0.179, 0.577, 0.975, 1.373, 1.771, 2.169):
        p.beam((x, 0.364, -0.184), (x, 0.568, 0.671), 0.097, "745338", "Kraft")
    for z in (0.017, 0.577):
        p.slab((0, 0.273 + z * 0.236, z), (4.856, 0.122, 0.162), OAK, "Corrugated", CORE)
    p.panel(
        [(-2.372, 0.425, -0.183), (2.372, 0.425, -0.183), (2.372, 0.628, 0.667), (-2.372, 0.628, 0.667)],
        (0, -0.048, 0),
        "4a585a",
        "Kraft",
        CORE,
    )
    for side in (-1, 1):
        x = side * 1.926
        p.rod((x, -0.108, 0.161), (x, 0.258, 0.161), 0.019, OAK, n=6)
        for lo, hi, a, b in (
            (-0.151, -0.056, 0.164, 0.093),
            (-0.523, -0.151, 0.164, 0.164),
            (-0.617, -0.523, 0.092, 0.164),
        ):
            p.rod((x, lo, 0.161), (x, hi, 0.161), a, "d55634", "Washi", 10, b)
        for j in range(5):
            p.disc((x, -0.179 - 0.081 * j, 0.161), 0.166, 0.014, "f2a84e", "Kraft", 10)
        for y in (-0.61, -0.034):
            p.disc((x, y, 0.161), 0.117, 0.041, OAK, "Kraft", 10)
        p.rod((x, -0.817, 0.161), (x, -0.637, 0.161), 0.062, GOLD, "Gold", 8, 0.021)
        p.beam((side * 2.178, 0.441, -0.131), (side * 2.538, 0.599, -0.131), 0.111, OAK, "Kraft")


def _reader(p: Part) -> None:
    for j in range(12):
        x = (j - 5.5) * 0.329
        h = 0.314 + 0.173 * ((j + 2) % 3 != 0) + 0.151 * (j in (2, 5, 8))
        p.slab((x, h, 0.227), (0.31, 0.101, 0.866), (INDIGO, TEAL, GLASS)[j % 3], "Card", SILL)
        p.slab((x, h, -0.228), (0.174, 0.055, 0.057), "f9c356", "Lamplight")
        if h > 0.4:
            p.beam((x, 0.287, 0.021), (x, h, 0.021), 0.044, INDIGO)
    for side in (-1, 1):
        x = side * 1.923
        wall(p, x, -0.132, -0.061, 0.267, 1.336, 0.198, INDIGO, "Corrugated", CORE)
        p.slab((x, 0.236, 0.269), (0.384, 0.143, 0.813), PALE, "Card", CORE)
        for j in range(5):
            wall(p, x, 0.016 - 0.164 * j, -0.087, 0.128, 0.097, 0.031, (AQUA, GOLD, CUT)[j % 3], "Lamplight", SILL)


def _antenna(p: Part) -> None:
    path = [((j - 12) * 0.157, 0.591 + 0.234 * sin(pi * j / 8)) for j in range(25)]
    p.band(
        [(x, y, -0.103) for x, y in path], [(x, y, 0.642) for x, y in path], (0, -0.059, 0), AQUA, "Corrugated", SILL
    )
    p.stroke([(x, y, -0.118) for x, y in path], 0.064, "eedbbd")
    for j in range(7):
        x, y = path[j * 4]
        p.rod((x, y, -0.107), (x, y, 0.615), 0.041, INDIGO, "Card", 6)
        p.beam((x, 0.239, -0.107), (x, y, -0.107), 0.039, INDIGO)
        p.oval((x, y, -0.153), 0.054, 0.054, 0.063, GOLD, "Gold", 8)
        if j != 6:
            p.beam((x, y, -0.106), (x + 0.628, 0.239, -0.106), 0.037, COPPER)
    p.slab((0, 0.224, 0.074), (3.881, 0.111, 0.327), "265d61", "Kraft", CORE)
    for side in (-1, 1):
        p.beam((side * 1.829, 0.24, 0.038), (side * 1.829, -0.308, 0.566), 0.071, AQUA)


def _citrus(p: Part) -> None:
    for j in range(11):
        x = (j - 5) * 0.371
        hue = "cb5941" if j % 2 == 0 else "f4d594"
        p.panel(
            [
                (x - 0.185, 0.505, -0.17),
                (x + 0.185, 0.505, -0.17),
                (x + 0.185, 0.843, 0.508),
                (x - 0.185, 0.843, 0.508),
            ],
            (0, -0.041, 0),
            hue,
            "Washi",
            SILL,
        )
        hem = [(x + 0.185 * cos(pi * k / 7), 0.463 - 0.156 * sin(pi * k / 7)) for k in range(8)]
        p.cut([(x - 0.185, 0.512), (x + 0.185, 0.512), *hem], -0.162, 0.045, hue, "Washi", CORE)
    for side in (-1, 1):
        x = side * 1.91
        p.beam((x, -0.091, 0.513), (x, 0.48, -0.135), 0.056, OAK)
        p.slab((x, -0.082, 0.466), (0.293, 0.113, 0.263), "e7b568", "Kraft", SILL)
        p.rod((x, -0.458, 0.126), (x, 0.689, 0.126), 0.023, OAK, n=6)
        p.oval((x, -0.49, -0.026), 0.197, 0.196, 0.096, "f69834", "Origami", 12, CORE)
        p.blade(
            (x, -0.334, -0.036),
            (x + side * 0.264, -0.141, -0.032),
            (0.077, -0.079 * side, 0.016),
            (0, 0, -0.043),
            LEAF,
            "Leaf",
            True,
        )


def _arbor(p: Part) -> None:
    for row in range(2):
        for j in range(6):
            x = (j - 2.5) * 0.688 + 0.197 * row
            h = 0.39 + 0.173 * row
            color = (LEAF, AQUA, MINT, "8fa743")[(j + row) % 4]
            p.blade(
                (x - 0.342, h - 0.083, 0.638),
                (x + 0.373, h + 0.172, -0.239),
                (0.273, 0.024, 0.197),
                (0, 0.138, 0),
                color,
                "Leaf",
                True,
            )
    for x in (-1.95, -1.237, -0.524, 0.189, 0.902, 1.615, 2.328):
        p.beam((x, 0.305, -0.143), (x, 0.453, 0.688), 0.078, "8c5d36", "Kraft")
    p.slab((0.153, 0.257, -0.019), (4.46, 0.135, 0.134), "265d61", "Kraft", SILL)
    for side in (-1, 1):
        x = 1.879 * side
        p.stroke(
            [
                (x, 0.249, 0.068),
                (x, -0.138, 0.068),
                (x - 0.121 * side, -0.412, 0.05),
                (x + 0.071 * side, -0.876, 0.06),
            ],
            0.027,
            "436552",
        )
        for j in range(7):
            y = 0.177 - 0.154 * j
            sense = (1 if j % 2 else -1) * side
            tip = (x + 0.284 * sense, y - 0.251, -0.108)
            p.blade(
                (x, y, 0.052),
                tip,
                (0.089, 0.077 * sense, 0.08),
                (0, 0.009, -0.066),
                (MINT, LEAF, "809b38")[j % 3],
                "Leaf",
                True,
            )


def bind_trim(p: Part, school: str, lintel: float, front: float) -> None:
    """All hanging details move with the front wall when the cover is opened."""
    parts = {
        "ForeignLanguages": _arcade,
        "International": _departures,
        "Design": _accordions,
        "Oriental": _cedar,
        "Computing": _reader,
        "Electronics": _antenna,
        "Food": _citrus,
        "Environment": _arbor,
    }
    p.local((0, lintel, front))
    parts[school](p)
    p.local()
