"""Small western department buildings. The southwest fan and the courtyard block differ in plan."""

from __future__ import annotations

from itertools import pairwise
from math import atan2, degrees, hypot

from craft import GOLD, Part, Y
from east_album_stock import (
    BUFF,
    DENIM,
    HONEY,
    MINT,
    NIGHT,
    TOAST,
    TURQUOISE,
    arc_strip,
    columns,
    lintel,
    mount,
    pane,
    pin,
    porch,
    wall,
    windows,
)
from east_post_stock import (
    BRICK,
    EARTH,
    FLAME,
    ICE,
    IVORY,
    JADE,
    MANGO,
    NAVY,
    OCEAN,
    ORE,
    PAPER,
    PEACH,
    PEARL,
    RED,
    SAGE,
    WINE,
    card,
)

_FAN = [
    (-1.347, -0.098),
    (-0.964, -0.184),
    (-0.272, -0.027),
    (0.26, -0.027),
    (1.067, 0.191),
    (1.302, 0.333),
    (1.352, 1.037),
    (1.153, 1.238),
    (-0.941, 1.238),
    (-1.237, 1.069),
]
_GALLERY = [
    (-1.395, -0.143),
    (-0.77, -0.143),
    (-0.614, 0.017),
    (-0.614, 0.428),
    (0.917, 0.428),
    (0.917, 0.101),
    (1.337, 0.101),
    (1.337, 1.146),
    (1.216, 1.266),
    (-1.321, 1.266),
    (-1.395, 1.141),
]
_TILE = "df9868"
_LEVEL = 0.478
_HEIGHT = 5 * _LEVEL


def _project(p: Part, a: tuple[float, float], b: tuple[float, float]) -> float:
    ux, uz = b[0] - a[0], b[1] - a[1]
    p.local(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), (0, -degrees(atan2(uz, ux)), 0))
    return hypot(ux, uz)


def _abacus(p: Part) -> None:
    """A tally with seven spindle rods and two decks of solid turned beads."""
    card(p, 0, 0.319, 0.056, 0.886, 0.632, 0.13, EARTH, WINE)
    card(p, 0, 0.319, 0.013, 0.785, 0.519, 0.081, NIGHT, EARTH)
    for i, u in enumerate(columns(0, 0.769, 7)):
        card(p, u, 0.319, -0.024, 0.018, 0.529, 0.076, PAPER, ORE)
        for j in range(4):
            y = 0.109 + 0.071 * j + (0.029 if i % 3 == j else 0)
            if j == 3:
                y = 0.447 + 0.071 * (i % 2)
            c = MANGO if j == 3 else RED if i % 3 == 1 else PEACH
            p.oval((u, y, -0.056 - j * 0.013), 0.049, 0.031, 0.077, c, "Card", 8, edge=EARTH)
    card(p, 0, 0.376, -0.083, 0.843, 0.051, 0.134, GOLD, ORE)
    for s in (-1, 1):
        card(p, s * 0.426, 0.319, -0.021, 0.066, 0.661, 0.251, BRICK, EARTH)
        pin(p, s * 0.427, 0.387, -0.039, 0.026)


def economy(p: Part) -> None:
    """Asymmetrical chords of a fan, ivory fins, double returns and eight north lights."""
    mount(p, 2.93, -0.886, 1.354, hue=PAPER, rim=BUFF)
    p.flat(_FAN, _HEIGHT, _HEIGHT, _TILE, "Card", BUFF, EARTH)
    for k, (a, b) in enumerate(pairwise(_FAN[:7])):
        width = _project(p, a, b)
        for j in range(5):
            y = (j + 0.5) * _LEVEL
            if k == 0:
                for i in range(2):
                    card(
                        p,
                        0,
                        y + 0.11 * (1 - 2 * i),
                        -0.032,
                        width * 0.983,
                        0.214,
                        0.047,
                        (IVORY, BUFF, HONEY)[(j + i) % 3],
                        ORE,
                    )
            elif k in (1, 3):
                windows(
                    p,
                    0,
                    y,
                    -0.001,
                    width - 0.039,
                    0.332,
                    3,
                    k=j,
                    dye=NAVY,
                    frame=PEARL,
                    post=0.034,
                    transom=True,
                )
                if j:
                    for u in columns(0, width * 0.998, 4):
                        p.panel(
                            [
                                (u - 0.012, y - 0.171, -0.031),
                                (u + 0.012, y + 0.171, -0.031),
                                (u + 0.05, y + 0.181, -0.142),
                                (u + 0.036, y - 0.149, -0.142),
                            ],
                            (0.027, 0, 0),
                            PAPER,
                            "Origami",
                            HONEY,
                        )
            elif k == 2:
                if j:
                    windows(p, 0, y, -0.002, width - 0.046, 0.319, 2, k=j, dye=JADE, frame=HONEY, glow=True)
                else:
                    porch(p, 0, 0, -0.034, width * 0.991, 0.461, shade=DENIM)
            else:
                windows(p, 0, y, -0.026, width - 0.046, 0.359, 1 if k == 4 else 2, dye=OCEAN, k=j, sill=False)
            if k > 0 and j:
                lintel(p, 0, j * _LEVEL - 0.022, -0.13, width + 0.04, 0.171, 0.044, top=PAPER, edge=PEARL)
                lintel(p, 0, j * _LEVEL + 0.047, -0.108, width + 0.031, 0.146, 0.032, top=PAPER, edge=BUFF)
        if k == 0:
            card(p, 0, _HEIGHT - 0.251, -0.082, width + 0.017, 0.106, 0.121, TURQUOISE, ORE)
        if k in (1, 2, 3, 4):
            wall(p, -width / 2, 0, -0.094, 0.051, _HEIGHT, 0.127, dye=PAPER)
        p.local()
    p.flat(
        [(x * 1.034, z * 1.067 - 0.039) for x, z in _FAN], _HEIGHT + 0.052, 0.096, PAPER, "Card", PEARL, BUFF
    )
    p.flat(_FAN, _HEIGHT + 0.094, 0.054, TOAST, "Kraft", JADE)
    for j, x in enumerate(columns(0, 1.99, 8)):
        y, z = _HEIGHT + 0.107, 0.113 + j * 0.049
        a, b, c = x - 0.122, x + 0.069, x + 0.121
        p.cut([(a, y), (b, y + 0.184), (c, y)], z + 0.009, 0.529, IVORY, "Card", ORE)
        p.panel(
            [(a, y + 0.019, z), (b, y + 0.201, z), (b, y + 0.201, z + 0.546), (a, y + 0.019, z + 0.546)],
            -Y * 0.027,
            TURQUOISE,
            "Book",
            PEARL,
        )
        for t in (0, 0.274, 0.536):
            p.beam((a, y + 0.03, z + t), (b, y + 0.219, z + t), 0.018, ICE)
    p.local((-0.804, 0, -0.717), rot=(0, 0, 4), scale=(0.986,) * 3)
    _abacus(p)
    p.local()


def _arcade(p: Part, x: float, z: float, w: float, n: int) -> None:
    for u in columns(x, w, n):
        r = w / n * 0.469
        arc_strip(p, u, 0.291, z, r + 0.033, 0.168, 0.062, PEARL, a=0, b=180, n=8, thick=0.144)
        arc_strip(p, u, 0.291, z - 0.009, r - 0.016, 0.12, 0.016, JADE, a=0, b=180, n=8, thick=0.048)
    for i in range(n + 1):
        u = x - w / 2 + i * w / n
        wall(p, u, 0, z + 0.02, 0.062, 0.309, 0.109, dye=PAPER)
        lintel(p, u, 0.039, z - 0.023, 0.081, 0.139, 0.061, edge=BRICK)
    lintel(p, x, 0.476, z - 0.017, w + 0.086, 0.207, 0.071, edge=_TILE)


def _district(p: Part) -> None:
    """The table-top town from the management case room."""
    card(p, 0, 0.036, -0.059, 0.913, 0.076, 0.26, JADE, EARTH)
    for j, (x, h, c) in enumerate(
        ((-0.291, 0.319, MANGO), (-0.104, 0.493, FLAME), (0.073, 0.381, PAPER), (0.269, 0.241, SAGE))
    ):
        wall(p, x, 0.064, 0.022, 0.172, h, 0.201, dye=c)
        p.cut(
            [(x - 0.113, h + 0.061), (x + 0.116, h + 0.061), (x, h + 0.169)],
            -0.018,
            0.182,
            RED if j % 2 == 0 else NAVY,
            "Origami",
            EARTH,
        )
        for k in range(1 + int(h > 0.351)):
            card(p, x, 0.179 + 0.164 * k, -0.02, 0.064, 0.093, 0.083, NAVY, ORE)


def business(p: Part) -> None:
    """A deep asymmetrical court. Two raised porters' roofs flank the sky gallery."""
    mount(p, 3.017, -0.861, 1.359, rim=BUFF)
    p.flat(_GALLERY, _HEIGHT, _HEIGHT, JADE, "Card", _TILE, EARTH)
    for k, (a, b) in enumerate(pairwise(_GALLERY[:8])):
        w = _project(p, a, b)
        for j in range(5):
            y = (j + 0.5) * _LEVEL
            windows(
                p,
                0,
                y,
                -0.012,
                w - 0.034,
                0.329,
                5 if k == 3 else 2 if w > 0.473 else 1,
                k=j,
                dye=OCEAN if k % 2 else NIGHT,
                frame=IVORY,
                post=0.048,
                sill=False,
            )
            lintel(p, 0, y - 0.196, -0.092, w + 0.019, 0.109, 0.072, edge=IVORY)
        if k in (0, 2, 3, 5):
            for s in (-1, 1):
                wall(
                    p,
                    s * (w / 2 - 0.016),
                    0,
                    -0.101,
                    0.056,
                    _HEIGHT - 0.01,
                    0.134,
                    dye=BUFF if k == 5 else PEARL,
                )
        p.local()
    _arcade(p, -1.082, -0.319, 0.581, 1)
    _arcade(p, 0.157, -0.101, 1.472, 4)
    for j in (2, 4):
        y = _LEVEL * j
        outline = [
            (-0.628, 0.036),
            (-0.101, -0.071),
            (0.299, -0.071),
            (0.93, 0.041),
            (0.93, 0.441),
            (-0.628, 0.441),
        ]
        p.flat(outline, y, 0.072, PAPER, "Card", IVORY)
        p.stroke([(x, y + 0.172, z) for x, z in outline[:4]], 0.029, JADE)
        for x in columns(0.151, 1.628, 10):
            z = max(0, abs(x - 0.1) - 0.193) * 0.18 - 0.071
            wall(p, x, y, z, 0.022, 0.173, 0.031, dye=HONEY)
    p.flat(
        [(x * 1.039, z * 1.057 - 0.026) for x, z in _GALLERY], _HEIGHT + 0.072, 0.097, BRICK, "Card", BRICK
    )
    p.flat(_GALLERY, _HEIGHT + 0.111, 0.051, TURQUOISE, "Book", IVORY)
    for s in (-1, 1):
        x = 0.963 * s
        wall(p, x, _HEIGHT + 0.101, 0.348, 0.481, 0.243, 0.651, dye=PAPER)
        pane(p, x, _HEIGHT + 0.228, 0.294, 0.337, 0.17, DENIM, glint=True)
        for face in (-1, 1):
            a, b = x + 0.309 * face, x
            y = _HEIGHT + 0.359
            p.panel(
                [(a, y, 0.212), (b, y + 0.164, 0.212), (b, y + 0.164, 1.107), (a, y, 1.107)],
                (0, -0.068, 0),
                FLAME if face < 0 else BRICK,
                "Origami",
                EARTH,
            )
            p.beam((a, y + 0.012, 0.205), (b, y + 0.178, 0.205), 0.038, PAPER)
    for x in columns(0, 1.499, 5):
        wall(p, x, _HEIGHT + 0.069, 0.411, 0.048, 0.267, 0.072, dye=PEARL)
    lintel(p, 0, _HEIGHT + 0.363, 0.369, 1.515, 0.514, 0.072, top=MINT, edge=PEARL)
    for u in columns(0, 1.486, 9):
        lintel(p, u, _HEIGHT + 0.414, 0.334, 0.061, 0.642, 0.056, edge=HONEY)
    p.local((0.846, 0, -0.655), scale=(0.973,) * 3)
    _district(p)
    p.local()
