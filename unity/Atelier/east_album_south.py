"""Xiasha south campus. Eight different porticoes, stair profiles and roofs."""

from __future__ import annotations

from collections.abc import Callable
from math import pi, sin

from craft import GOLD, Part, Y
from east_album_keepsakes import fan, globe, orange, palette, perforator, pinwheel, receiver, tape
from east_album_stock import (
    BUFF,
    CYAN,
    DENIM,
    HONEY,
    LIGHT_BLUE,
    MINT,
    NIGHT,
    ROOF,
    TOAST,
    TURQUOISE,
    VIOLET,
    arc_strip,
    columns,
    lintel,
    mount,
    pane,
    pin,
    porch,
    roof,
    round_end,
    side_windows,
    skylight,
    wall,
    windows,
)
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    FLAME,
    ICE,
    IVORY,
    JADE,
    LAGOON,
    MANGO,
    NAVY,
    OCEAN,
    ORE,
    PAPER,
    PEARL,
    RED,
    SAGE,
    SOY,
    SPRUCE,
    WINE,
    card,
)

GROUND, PITCH = 0.526, 0.478
TOP = GROUND + PITCH * 4
SIDES = (-1, 1)


def _souvenir(p: Part, x: float, write: Callable[[Part], None], scale: float = 1.0) -> None:
    p.local((x, 0.007, -0.699), (0, 0, 0), (scale, scale, scale))
    write(p)
    p.local()


def _returns(
    p: Part, x: float, z: float, d: float, sign: int, *, levels: int = 5, pitch: float = PITCH
) -> None:
    for j in range(levels):
        y = GROUND * 0.5 if not j else GROUND + pitch * (j - 0.5)
        side_windows(p, x, y, z, d, 0.351 if j == 0 else 0.219, sign, n=2)
    for end in (z + 0.021, z + d - 0.021):
        wall(p, x + sign * 0.009, 0, end - 0.035, 0.076, GROUND + pitch * (levels - 1), 0.069)


def languages(p: Part) -> None:
    """An ivory scroll between three lancets and a half-round stair overlooking the arcade."""
    mount(p, 2.688, -0.824, 1.307)
    wall(p, 0, 0, 0.033, 2.419, TOP, 1.179)
    _returns(p, -1.21, 0.033, 1.179, -1)
    wall(p, -0.886, GROUND, -0.143, 0.654, TOP - GROUND, 1.218, dye=PAPER)
    for j in range(4):
        y = GROUND + (j + 0.5) * PITCH
        for u in (-1.099, -0.937, -0.775):
            pane(p, u, y, -0.176, 0.098, 0.367, NIGHT, glint=j % 3 == 1)
        windows(p, 0.093, y, 0.033, 1.171, 0.346, 3, k=j, dye=DENIM, transom=True)
    roof(p, 0, TOP, 0.003, 2.45, 1.22)
    lintel(p, -0.239, TOP + 0.076, 0.503, 1.778, 0.069, top=IVORY)
    skylight(p, -0.854, TOP + 0.069, 0.69, 0.52, 0.421, 3, pitch=0.072, dye=CYAN)
    wall(p, -0.545, 0, -0.213, 0.222, TOP + 0.148, 0.37, dye=PEARL)
    card(p, -0.544, 1.323, -0.229, 0.069, 1.996, 0.041, HONEY, ORE)
    lintel(p, -0.54, TOP + 0.167, -0.257, 0.304, 0.452)
    round_end(p, 0.898, GROUND, 0.026, 0.369, 0.423, 4, PITCH, dye=TURQUOISE, n=8, cap=NIGHT, bars=PEARL)
    p.disc((0.896, TOP + 0.07, 0.032), 0.371, 0.027, CYAN, "Book", 16, depth=0.331, edge=PEARL)
    for u in (-0.881, 0.881):
        windows(p, u, 0.258, -0.031, 0.61, 0.381, 2, dye=JADE)
    porch(p, 0.049, 0, 0.039, 0.781, 0.488, shade=TURQUOISE)
    lintel(p, 0, GROUND + PITCH, -0.431, 2.568, 0.492, 0.061, edge=IVORY)
    _souvenir(p, -0.831, tape, 1.021)


def international(p: Part) -> None:
    """Two offset roof plates, four letterbox windows and a shallow arched entry."""
    mount(p, 2.67, -0.824, 1.309)
    wall(p, 0.314, 0, 0.032, 1.842, TOP, 1.201)
    wall(p, -0.862, 0, -0.181, 0.686, TOP - 0.101, 1.123, dye=HONEY)
    _returns(p, -1.205, -0.181, 1.123, -1)
    for j in range(4):
        y = GROUND + (j + 0.5) * PITCH
        pane(p, -0.861, y - 0.039, -0.214, 0.409, 0.161, NIGHT, glint=j == 1)
        lintel(p, -0.861, y - 0.147, -0.241, 0.512, 0.113, 0.039)
        windows(p, 0.401, y, 0.032, 1.539, 0.278, 4, k=j, dye=OCEAN, transom=True)
        lintel(p, 0.366, y - 0.196, -0.112, 1.795, 0.201, edge=PEARL)
        wall(p, -0.493, y - 0.199, -0.149, 0.113, 0.414, 0.171, dye=NIGHT)
    for x, z, w, d, y, h in (
        (-0.872, -0.181, 0.681, 1.137, TOP - 0.099, ROOF),
        (0.329, 0.021, 1.819, 1.213, TOP, DEEP),
    ):
        roof(p, x, y, z, w, d, dye=h)
    lintel(p, 0.317, TOP + 0.099, 0.602, 1.877, 0.094, 0.092)
    lintel(p, -0.091, TOP + 0.132, 0.799, 0.571, 0.291, 0.117, top=MINT, edge=PEARL)
    for u in (-0.809, 0.871):
        windows(p, u, 0.253, -0.196 if u < 0 else 0.031, 0.613, 0.377, 2, dye=LIGHT_BLUE)
    porch(p, 0.081, 0, 0.04, 0.719, 0.456, posts=False, canopy=False)
    for s in SIDES:
        wall(p, s * 0.427 + 0.076, 0, -0.373, 0.052, 0.499, 0.063)
        pin(p, s * 0.427 + 0.076, 0.442, -0.409, 0.063)
    arc_strip(p, 0.077, 0.41, -0.398, 0.486, 0.236, 0.078, DENIM, a=0, b=180, n=12, thick=0.363)
    arc_strip(p, 0.077, 0.41, -0.415, 0.489, 0.243, 0.024, GOLD, a=0, b=180, n=12, thick=0.04)
    _souvenir(p, 0.924, globe, 0.905)


def design(p: Part) -> None:
    """Two runs of north lights, an oval low-hall lantern and an accordion of swatches."""
    mount(p, 2.694, -0.824, 1.32)
    wall(p, 0, 0, 0.039, 2.457, TOP, 1.192)
    _returns(p, 1.23, 0.039, 1.192, 1)
    hues = (RED, FLAME, MANGO, SAGE, LAGOON, DENIM, VIOLET)
    for j in range(3):
        y = GROUND + (j + 1.5) * PITCH
        windows(p, 0, y, 0.04, 2.314, 0.379, 6, k=j, dye=NAVY, frame=IVORY, post=0.049)
        for s in SIDES:
            wall(p, s * 0.393, y - PITCH * 0.5, -0.099, 0.087, PITCH, 0.149, dye=PEARL)
        if j != 1:
            for k, u in enumerate(columns(0.778, 0.769, 7)):
                wall(p, u, y - 0.223, -0.118, 0.103, 0.194, 0.161, dye=hues[(k + j) % 7])
    roof(p, 0, TOP, 0.037, 2.471, 1.204, dye=DEEP)
    for j in range(2):
        skylight(
            p,
            0,
            TOP + 0.066,
            0.076 + 0.576 * j,
            2.424,
            0.473,
            8,
            pitch=0.271,
            dye=DENIM if j else CYAN,
            frame=PEARL,
        )
    wall(p, -0.783, 0, -0.277, 0.884, GROUND + PITCH, 0.461)
    windows(p, -0.789, 0.767, -0.277, 0.802, 0.284, 3, dye=OCEAN)
    windows(p, 0.614, 0.748, 0.035, 1.111, 0.333, 3, dye=NIGHT)
    lintel(p, 0, GROUND + PITCH, -0.451, 2.532, 0.592, edge=PEARL)
    for j, (r, c) in enumerate(((0.451, ORE), (0.388, PAPER), (0.324, LAGOON))):
        p.disc((-0.767, 1.063 + j * 0.024, -0.198), r, 0.038, c, "Card", 16, depth=r * 0.481, edge=ORE)
    for u in (-0.87, 0.87):
        windows(p, u, 0.251, -0.279 if u < 0 else 0.031, 0.657, 0.363, 2, dye=TURQUOISE)
    porch(p, 0.093, 0, -0.009, 0.758, 0.461, canopy=False)
    for j, u in enumerate(columns(0.09, 1.141, 7)):
        h, k = 0.45 + 0.138 * (j % 2), 0.588 - 0.138 * (j % 2)
        ends = [
            (u - 0.0815, h, -0.444),
            (u + 0.0815, k, -0.444),
            (u + 0.0815, k + 0.086, -0.015),
            (u - 0.0815, h + 0.086, -0.015),
        ]
        p.panel(ends, -Y * 0.096, hues[j], "Origami", hues[j])
        p.beam(ends[0], ends[1], 0.017, PAPER)
    _souvenir(p, -0.813, palette, 1.046)


def oriental(p: Part) -> None:
    """A low, recessed reading court and a moon window suspended between two timber sleeves."""
    mount(p, 2.637, -0.817, 1.218, rim=ORE)
    pitch = 0.536
    top = GROUND + 2 * pitch
    wall(p, 0, 0, 0.538, 2.237, top, 0.588, dye=EARTH)
    roof(p, 0, top + 0.011, 0.513, 1.237, 0.608, dye=JADE)
    for s in SIDES:
        x = 0.926 * s
        wall(p, x, 0, -0.124, 0.551, top, 1.256, dye=IVORY)
        _returns(p, x + s * 0.271, -0.124, 1.251, s, levels=3, pitch=pitch)
        roof(p, x, top, -0.122, 0.551, 1.255, dye=DEEP, rim=BUFF)
        for j in range(3):
            windows(
                p,
                x,
                pitch * (j + 0.5),
                -0.125,
                0.443,
                0.377,
                2,
                dye=JADE if j == 0 else NAVY,
                frame=EARTH,
                post=0.031,
                transom=True,
            )
        for u in (-0.245, 0.245):
            wall(p, x + u, 0, -0.198, 0.057, top + 0.021, 0.109, dye=EARTH)
    windows(p, 0, 1.126, 0.532, 1.414, 0.907, 5, dye=JADE, frame=EARTH)
    for u in columns(0, 1.232, 11):
        h = 1.586 if abs(u) > 0.353 else 0.363
        wall(p, u, top - h, -0.018, 0.043, h, 0.082, dye=BUFF, edge=EARTH)
        lintel(p, u, top + 0.053, -0.133, 0.051, 0.714, 0.063, top=HONEY, edge=EARTH)
    for j in range(3):
        lintel(p, 0, top + 0.063, 0.041 + 0.19 * j, 1.332, 0.043, 0.044, top=HONEY, edge=EARTH)
    arc_strip(p, 0, 0.984, -0.084, 0.389, 0.391, 0.063, BRICK, edge=EARTH, n=24, thick=0.118)
    arc_strip(p, 0, 0.984, -0.099, 0.386, 0.389, 0.022, GOLD, n=24)
    for j in range(4):
        for s in SIDES:
            card(p, s * 0.49, 0.739 + 0.146 * j, -0.056, 0.241, 0.032, 0.111, HONEY, EARTH)
    porch(p, 0, 0, 0.046, 0.792, 0.516, shade=EARTH)
    for s in SIDES:
        x = s * 0.473
        y = 0.386
        p.oval((x, y, -0.388), 0.087, 0.115, 0.082, RED, "Origami", 8, edge=WINE)
        for k in SIDES:
            card(p, x, y + k * 0.091, -0.391, 0.127, 0.025, 0.085, GOLD, ORE)
        card(p, x, y - 0.151, -0.361, 0.022, 0.094, 0.056, MANGO, ORE)
    _souvenir(p, 0.964, fan, 0.935)


def computing(p: Part) -> None:
    """Pixel bays turn around the chamfer. A narrow recess climbs into the roof lattice."""
    mount(p, 2.652, -0.82, 1.316)
    front = [
        (-1.222, 0.214),
        (-1.004, -0.033),
        (-0.338, -0.033),
        (-0.338, 0.23),
        (0.303, 0.23),
        (0.303, -0.029),
        (1.211, -0.029),
        (1.211, 1.206),
        (-1.222, 1.206),
    ]
    p.flat(front, TOP - 0.012, TOP - 0.012, ROOF, "Card", IVORY, TOAST)
    _returns(p, -1.222, 0.216, 0.975, -1)
    for j in range(5):
        y = GROUND * 0.5 if j == 0 else GROUND + PITCH * (j - 0.5)
        for x, w, n in ((-0.669, 0.598, 2), (0.757, 0.823, 3)):
            for i, u in enumerate(columns(x, w, n)):
                pane(
                    p,
                    u,
                    y,
                    -0.062,
                    w / n - 0.051,
                    0.328 if j == 0 else 0.274,
                    (DENIM, DEEP, NIGHT, ROOF)[(j * 5 + i + (x < 0)) % 4],
                    glint=(i + j) % 5 == 0,
                )
            lintel(p, x, y - 0.178, -0.126, w + 0.083, 0.124, 0.056)
        p.local((-1.11, y, 0.089), (0, 49, 0))
        pane(p, 0, 0, -0.036, 0.238, 0.297, NAVY, glint=j == 1)
        lintel(p, 0, -0.175, -0.096, 0.338, 0.112, 0.051)
        p.local()
        if j:
            windows(p, -0.018, y, 0.223, 0.597, 0.399, 2, dye=NIGHT, frame=BUFF)
            card(p, -0.023, y - 0.193, -0.054, 0.676, 0.069, 0.311, TOAST, ORE)
    for u in (-0.347, 0.313):
        wall(p, u, 0, -0.099, 0.068, TOP, 0.354, dye=HONEY)
    p.flat(front, TOP + 0.071, 0.083, ROOF, "Card", PAPER, EARTH)
    for u in columns(0, 2.107, 8):
        lintel(p, u, TOP + 0.178, 0.273, 0.068, 0.768, 0.064, top=PAPER, edge=HONEY)
    for z in (0.302, 0.652, 0.974):
        lintel(p, 0, TOP + 0.121, z, 2.129, 0.077, 0.109, top=TURQUOISE, edge=IVORY)
    porch(p, 0, 0, 0.093, 0.613, 0.435, shade=NAVY)
    for j, u in enumerate(columns(0, 0.691, 5)):
        lintel(p, u, 0.469, -0.327, 0.066, 0.409, 0.053, top=MINT if j % 2 else GOLD, edge=BUFF)
    for j in range(3):
        for k in range(3):
            if k == j or (j, k) == (2, 0):
                card(p, -0.904 + 0.079 * k, 2.129 + 0.068 * j, -0.091, 0.053, 0.046, 0.048, CYAN, DEEP)
    _souvenir(p, 0.841, perforator)


def electronics(p: Part) -> None:
    """A drum over a glazed vestibule and the smaller bridge linking it to the lab."""
    mount(p, 2.726, -0.83, 1.263)
    wall(p, 0.773, 0, 0.017, 0.908, TOP, 1.114, dye=PAPER)
    wall(p, -0.405, 0, 0.419, 1.503, TOP, 0.708, dye=BUFF)
    wall(p, -0.787, 0, -0.191, 0.916, GROUND, 1.092)
    _returns(p, 1.227, 0.017, 1.114, 1)
    windows(p, -0.803, 0.261, -0.19, 0.769, 0.367, 3, dye=JADE)
    for j in range(5):
        y = GROUND * 0.496 if j == 0 else GROUND + (j - 0.5) * PITCH
        windows(p, 0.806, y, 0.017, 0.721, 0.269, 2, k=j, dye=NAVY, post=0.027)
        lintel(p, 0.793, y + 0.162, -0.041, 0.808, 0.106, 0.035)
        if j:
            windows(p, 0.056, y, 0.304, 0.649, 0.39, 2, k=j, dye=JADE, frame=BUFF, post=0.035)
            if j < 4:
                wall(p, 0.023, y - 0.216, -0.147, 0.718, 0.351, 0.458, dye=TURQUOISE)
                windows(p, 0.022, y - 0.021, -0.146, 0.689, 0.292, 3, dye=CYAN, frame=PEARL)
            lintel(p, 0.035, y - 0.197, -0.236, 0.739, 0.646, 0.064, top=PEARL)
    roof(p, 0.752, TOP, 0.018, 0.946, 1.121, dye=NIGHT)
    roof(p, -0.383, TOP, 0.436, 1.419, 0.683, dye=NIGHT)
    for u in columns(0.611, 1.103, 3):
        lintel(p, u, TOP + 0.101, 0.604, 0.27, 0.41, 0.087)
    round_end(p, -0.759, GROUND, -0.086, 0.458, 0.449, 4, PITCH, dye=DENIM, n=10, bars=ICE)
    p.disc((-0.759, TOP + 0.053, -0.061), 0.53, 0.116, DEEP, "Card", 24, depth=0.511, edge=HONEY)
    p.ring((-0.759, TOP + 0.086, -0.061), 0.539, 0.039, 0.051, PEARL, n=24)
    p.ring((-0.759, TOP + 0.083, -0.061), 0.27, 0.043, 0.041, CYAN, n=16)
    pin(p, -0.772, TOP + 0.115, -0.124, 0.06)
    for u in (0.317, 0.403):
        wall(p, u, 0, -0.092, 0.046, TOP + 0.047, 0.161, dye=HONEY)
    porch(p, 0.039, 0, -0.063, 0.623, 0.438, canopy=False)
    sinus = [(u, 0.471 + 0.063 * sin((u + 0.511) * pi * 3.62), -0.447) for u in columns(0.039, 1.067, 17)]
    p.band(sinus, [(x, y + 0.101, 0.064) for x, y, z in sinus], (0, -0.053, 0), TURQUOISE, "Card", GOLD)
    p.stroke(sinus, 0.035, PAPER)
    _souvenir(p, -0.864, receiver, 1.021)


def food(p: Part) -> None:
    """A low glazed bridge leaves daylight between two individual, ridge-lit wings."""
    mount(p, 2.717, -0.827, 1.277)
    for s in SIDES:
        x = 0.806 * s
        wall(p, x, 0, -0.083, 0.835, TOP, 1.281, dye=IVORY)
        _returns(p, x + s * 0.418, -0.086, 1.283, s)
        for j in range(5):
            y = GROUND * 0.5 if j == 0 else GROUND + (j - 0.5) * PITCH
            windows(p, x, y, -0.082, 0.697, 0.353 if j else 0.392, 2, k=j, dye=NAVY, transom=True)
        for end in SIDES:
            wall(p, x + end * 0.367, 0, -0.18, 0.053, TOP, 0.201, dye=PEARL)
        roof(p, x, TOP, -0.076, 0.842, 1.288, dye=DEEP)
        for edge in SIDES:
            a, b = x + edge * 0.311, x
            p.panel(
                [
                    (a, TOP + 0.068, 0.118),
                    (b, TOP + 0.237, 0.118),
                    (b, TOP + 0.237, 0.947),
                    (a, TOP + 0.068, 0.947),
                ],
                (0, -0.038, 0),
                TURQUOISE if edge < 0 else CYAN,
                "Book",
                PEARL,
            )
            for u in columns(0.53, 0.986, 5):
                p.beam((a, TOP + 0.069, u), (b, TOP + 0.237, u), 0.027, PAPER)
        lintel(p, x, TOP + 0.244, 0.081, 0.047, 0.897, 0.041)
    wall(p, 0, GROUND, 0.047, 0.819, PITCH * 3, 0.628, dye=EARTH)
    for j in range(3):
        y = GROUND + (j + 0.5) * PITCH
        windows(p, 0, y, 0.043, 0.76, 0.352, 3, dye=DENIM, frame=BUFF, glow=True, k=j)
    roof(p, 0, TOP - PITCH, 0.038, 0.808, 0.669, dye=JADE)
    for u in columns(0, 0.746, 6):
        lintel(p, u, TOP - PITCH + 0.106, -0.041, 0.058, 0.72, 0.058)
    porch(p, 0, 0, 0.034, 0.685, 0.457, canopy=False)
    for j, u in enumerate(columns(0, 0.961, 9)):
        c = RED if j % 2 == 0 else PAPER
        p.panel(
            [
                (u - 0.053, 0.452, -0.402),
                (u + 0.053, 0.452, -0.402),
                (u + 0.053, 0.592, 0.087),
                (u - 0.053, 0.592, 0.087),
            ],
            (0, -0.062, 0),
            c,
            "Origami",
            c,
        )
        p.oval((u, 0.397, -0.412), 0.053, 0.062, 0.057, c, "Card", 8)
    _souvenir(p, 0.839, orange, 1.014)


def environment(p: Part) -> None:
    """South laboratory facade. A wing of emerald fins folds toward the solar roof."""
    mount(p, 2.722, -0.818, 1.345)
    wall(p, 0.378, 0, 0.065, 1.757, TOP, 1.163, dye=IVORY)
    wall(p, -0.815, 0, -0.185, 0.884, TOP, 1.427, dye=PAPER)
    _returns(p, -1.256, -0.179, 1.413, -1)
    windows(p, 0.737, 0.266, 0.057, 0.923, 0.346, 3, dye=JADE)
    windows(p, -0.97, 0.267, -0.187, 0.478, 0.363, 2, dye=LIGHT_BLUE)
    for j in range(4):
        y = GROUND + (j + 0.5) * PITCH
        windows(p, 0.458, y, 0.061, 1.486, 0.278, 4, dye=NAVY, k=j)
        lintel(p, 0.446, y + 0.166, -0.161, 1.612, 0.252, 0.052, top=JADE, edge=SPRUCE)
        card(p, 0.451, y + 0.201, -0.139, 1.569, 0.027, 0.141, SAGE, JADE)
        pane(p, -0.818, y, -0.201, 0.789, 0.431, DEEP, glint=j % 2 == 1)
        for k, u in enumerate(columns(-0.805, 0.839, 6)):
            p.local((u, y, -0.268), (0, 26, 0))
            card(p, 0, 0, -0.087, 0.077, 0.417, 0.194, MINT if k % 2 == 0 else SAGE, JADE)
            p.local()
    roof(p, -0.812, TOP, -0.189, 0.898, 1.431, dye=JADE)
    roof(p, 0.45, TOP, 0.06, 1.606, 1.177, dye=DEEP)
    for u in columns(0.447, 1.602, 3):
        skylight(p, u, TOP + 0.078, 0.297, 0.472, 0.734, 2, pitch=0.241, dye=DENIM, frame=ICE)
    wall(p, -0.865, TOP + 0.054, 0.197, 0.047, 0.37, 0.054, dye=EARTH)
    p.cut(
        [
            (-1.14, TOP + 0.406),
            (-0.764, TOP + 0.312),
            (-0.512, TOP + 0.395),
            (-0.523, TOP + 0.208),
            (-0.784, TOP + 0.278),
            (-1.14, TOP + 0.297),
        ],
        0.142,
        0.064,
        FLAME,
        "Origami",
        ORE,
    )
    pin(p, -0.863, TOP + 0.303, 0.101, 0.052)
    porch(p, -0.26, 0, -0.091, 0.789, 0.489, shade=JADE)
    for u in columns(-0.256, 0.924, 5):
        lintel(p, u, 0.532, -0.442, 0.077, 0.365, 0.032, top=SAGE, edge=SOY)
    _souvenir(p, 0.862, pinwheel, 1.014)
