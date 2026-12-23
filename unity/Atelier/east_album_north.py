"""The clinic, student union theatre and two dwellings on the north bank."""

from __future__ import annotations

from itertools import pairwise
from math import cos, pi, sin, tau

from craft import GOLD, Part, Vector, Y, Z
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
    arc_strip,
    bows,
    columns,
    curve,
    lintel,
    mount,
    pane,
    pin,
    porch,
    roof,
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
    INK,
    IVORY,
    JADE,
    MANGO,
    NAVY,
    OCEAN,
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
    line,
)

_MILK = "f2faef"
_CLOVE = "a84f37"
_SIDES = (-1, 1)


def _pulse(p: Part, x: float, y: float, z: float) -> None:
    heart = []
    for k in range(24):
        a = k * tau / 24
        heart.append(
            (
                x + 0.208 * sin(a) ** 3,
                y + 0.014 * (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a)),
            )
        )
    p.cut(heart, z, 0.061, RED, "Origami", EARTH)
    wave = [(-0.166, 0), (-0.074, 0), (-0.021, 0.09), (0.047, -0.092), (0.086, 0), (0.168, 0)]
    line(p, [(x + u, y + v) for u, v in wave], z - 0.03, 0.023, PEARL, 0.049)


def _stethoscope(p: Part) -> None:
    arc_strip(p, -0.131, 0.48, 0.066, 0.193, 0.226, 0.052, DEEP, a=180, b=360, n=12, edge=INK)
    for s in _SIDES:
        x = -0.131 + 0.169 * s
        line(p, [(x, 0.463), (x, 0.681), (x - 0.062 * s, 0.728)], 0.051, 0.047, ICE, 0.066)
        pin(p, x - 0.072 * s, 0.723, 0.054, 0.051, DEEP)
    arc_strip(p, 0.086, 0.248, 0.058, 0.247, 0.244, 0.057, NAVY, a=172, b=372, n=12, edge=DENIM)
    line(p, [(0.301, 0.237), (0.311, 0.447)], 0.037, 0.057, NAVY, 0.062)
    for j, (r, c) in enumerate(((0.147, DEEP), (0.109, ICE), (0.069, CYAN))):
        p.oval((0.311, 0.471, 0.012 - j * 0.026), r, r, 0.093, c, "Book", 14, edge=ORE)


def clinic(p: Part) -> None:
    """Four clinic floors, the round dispensary and its low garden roof."""
    mount(p, 2.923, -0.816, 1.278, hue=_MILK, rim=MINT)
    h = 0.501
    top = 4 * h
    east = curve(0.924, 0.311, 0.408, 0.389, 270, 360, 5)
    facade = [(u, -0.078) for u in (-0.272, 0.028, 0.332, 0.634)] + east
    bows(p, facade, 0, h, 4, dye=JADE, frame=_MILK, rim=SNOW, bars=0.043)
    wall(p, 0.397, 0, 0.348, 1.806, top, 0.79, dye=_MILK, edge=MINT)
    for j in range(4):
        side_windows(p, 1.31, h * (j + 0.53), 0.332, 0.77, 0.297, 1, n=3, dye=JADE, frame=_MILK)
        lintel(p, 0.298, h * (j + 1) - 0.094, -0.134, 1.187, 0.193, 0.038, top=MINT, edge=MINT)
    wall(p, -0.465, 0, -0.191, 0.483, top + 0.07, 1.298, dye=_MILK, edge=MINT)
    windows(p, -0.461, 0.985, -0.198, 0.351, 1.423, 3, dye=TURQUOISE, frame=ICE, post=0.024)
    for j in range(1, 4):
        card(p, -0.462, j * h, -0.267, 0.439, 0.056, 0.093, SNOW, BUFF)
    _pulse(p, -0.468, 1.872, -0.264)
    for j in range(2):
        lintel(p, -0.47, top + 0.092 + 0.032 * j, -0.244, 0.555 - j * 0.017, 1.342, 0.042, edge=MINT)
    plan = [facade[0], *east, (1.331, 1.132), (-0.274, 1.132)]
    p.flat(plan, top + 0.067, 0.071, PEARL, "Card", SNOW)
    p.flat([(x * 0.913, z * 0.918 + 0.058) for x, z in plan], top + 0.089, 0.028, LIGHT_BLUE, "Book", ICE)
    wall(p, 0.348, top + 0.079, 0.439, 0.628, 0.172, 0.493, dye=_MILK)
    lintel(p, 0.349, top + 0.253, 0.383, 0.677, 0.571, 0.056, edge=ICE)
    skylight(p, -0.419, top + 0.151, 0.111, 0.427, 0.731, 3, pitch=0.092, dye=TURQUOISE)
    bay = [
        (-1.394, 1.02),
        (-1.394, 0.187),
        *curve(-1.059, 0.142, 0.336, 0.417, 180, 270, 4),
        (-0.859, -0.275),
        (-0.682, -0.275),
    ]
    bows(p, bay, 0, 0.555, 1, dye=TURQUOISE, rim=SNOW, frame=PEARL)
    apron = [*bay, (-0.67, 1.021)]
    p.flat(apron, 0.611, 0.092, _MILK, "Card", MINT)
    for x, z in bay[:4]:
        wall(p, x, 0.61, z, 0.031, 0.221, 0.036, dye=JADE)
    p.stroke([(x, 0.818, z) for x, z in bay[:4]], 0.034, JADE)
    for i in range(5):
        p.oval(
            (-1.187, 0.734 + 0.051 * (i % 2), -0.073 + 0.19 * i),
            0.089,
            0.131,
            0.104,
            SOY if i % 2 else JADE,
            "Origami",
            7,
        )
    porch(p, 0.023, 0, -0.161, 0.644, 0.481, shade=JADE)
    p.local((0.869, 0, -0.681), scale=(1.049,) * 3)
    _stethoscope(p)
    p.local()


def _score(p: Part) -> None:
    """A miniature score stand, a burgundy pair of notes and a separate baton."""
    card(p, 0, 0.051, 0.088, 0.531, 0.092, 0.134, BRICK, EARTH)
    card(p, 0, 0.081, 0.109, 0.056, 0.162, 0.098, GOLD, EARTH)
    for s in _SIDES:
        p.panel(
            [(0, 0.136, -0.039), (s * 0.395, 0.215, 0.095), (s * 0.395, 0.733, 0.095), (0, 0.641, -0.039)],
            (0, 0, 0.109),
            PEARL,
            "Book",
            EARTH,
        )
        for j in range(4):
            y = 0.287 + j * 0.089
            p.beam((0, y, -0.048), (0.384 * s, y + 0.074, 0.076), 0.013, BUFF)
    line(p, [(-0.15, 0.357), (-0.15, 0.588), (0.119, 0.657), (0.119, 0.411)], -0.077, 0.047, WINE, 0.049)
    for x, y in ((-0.209, 0.351), (0.064, 0.416)):
        p.oval((x, y, -0.094), 0.09, 0.069, 0.114, WINE, "Card", 10, edge=EARTH)
    line(p, [(0.111, 0.112), (0.494, 0.828)], -0.077, 0.043, EARTH, 0.048)
    line(p, [(0.111, 0.112), (0.206, 0.28)], -0.088, 0.069, GOLD, 0.077)


def activities(p: Part) -> None:
    """Four upright classroom bays and a two-storey recital hall under a folded copper fan."""
    mount(p, 2.752, -0.815, 1.331)
    h = 0.598
    top = 4 * h
    wall(p, -0.536, 0, -0.038, 1.422, top, 1.179, dye=PAPER)
    wall(p, -0.716, 0, -0.158, 0.358, top + 0.061, 0.421, dye=IVORY)
    for j in range(4):
        y = (j + 0.5) * h
        side_windows(p, 0.191, y, 0.013, 1.127, 0.443, 1, dye=NAVY)
        windows(p, -0.191, y, -0.038, 0.644, 0.427, 3, k=j, dye=NAVY, frame=PAPER, glow=True)
        windows(p, -1.081, y, -0.038, 0.227, 0.447, 1, k=j, dye=DENIM, transom=True)
        for u in columns(-0.719, 0.289, 3):
            for k in _SIDES:
                card(p, u, y + 0.071 * k, -0.181, 0.046, 0.081, 0.033, TURQUOISE, ORE)
    roof(p, -0.533, top, -0.045, 1.452, 1.196)
    skylight(p, -0.64, top + 0.064, 0.298, 0.881, 0.571, 4, pitch=0.242, dye=CYAN)
    wall(p, -0.074, top + 0.056, 0.676, 0.289, 0.221, 0.327, dye=BUFF)
    bay = curve(0.119, 0.635, 1.121, 0.889, 270, 360, 7)
    bays = [*bay, (1.238, 1.092)]
    bows(p, bays, 0, h, 2, dye=DENIM, frame=PAPER, lit=True, bars=0.049)
    spec = [(0.094, 1.132), (0.094, 0.643), *bays]
    p.flat(spec, 2 * h + 0.067, 0.122, BRICK, "Card", IVORY)
    rim = [Vector((x, 2 * h + 0.134, z)) for x, z in [*bays, (0.142, 1.137)]]
    apex = Vector((0.053, 1.799, 0.471))
    for j, (u, v) in enumerate(pairwise(rim)):
        p.panel([u, v, apex], -Y * 0.061, (BRICK, FLAME, "b74632")[j % 3], "Origami", EARTH)
        p.beam(u, apex, 0.033, PAPER, normal=Y)
    for x, z in bay:
        wall(p, x, 1.013, z - 0.026, 0.037, 0.143, 0.066, dye=PEARL)
    for h0 in (0.618, 1.077):
        p.stroke([(x, h0, z - 0.033) for x, z in bay], 0.063, WINE)
    for j, (r, c) in enumerate(((0.139, WINE), (0.091, GOLD), (0.058, RED))):
        p.oval((0.277, 0.92, -0.29 - j * 0.031), r, r, 0.097, c, "Card", 12, edge=EARTH)
    porch(p, -0.293, 0, -0.126, 0.756, 0.555, shade=WINE)
    p.local((0.764, 0, -0.733), scale=(1.017,) * 3)
    _score(p)
    p.local()


_FLOOR = 0.252
_DECK = 0.287
_ROOFLINE = _DECK + _FLOOR * 6


def _gable(p: Part, x: float, z: float, w: float, d: float, *, cross: bool = False) -> None:
    pitch = 0.177
    if cross:
        p.local((x, _ROOFLINE, z + d * 0.5), (0, 90, 0))
        w, d = d, w
    else:
        p.local((x, _ROOFLINE, z + d * 0.5))
    p.cut([(-w / 2, 0), (w / 2, 0), (0, pitch)], -d / 2, d, PAPER, "Card", HONEY)
    q = d / 2 + 0.038
    for s in _SIDES:
        span = (w * 0.5 + 0.047) * s
        p.panel(
            [(0, pitch + 0.042, -q), (span, 0.026, -q), (span, 0.026, q), (0, pitch + 0.042, q)],
            -Y * 0.049,
            BRICK if s < 0 else "d5663c",
            "Corrugated",
            EARTH,
        )
        for u in columns(0, d + 0.039, 5):
            p.beam((0, pitch + 0.05, u), (span, 0.031, u), 0.021, TOAST, normal=Y)
    p.beam((0, pitch + 0.049, -q - 0.012), (0, pitch + 0.049, q + 0.012), 0.041, HONEY)
    p.local()


def _balconies(p: Part, x: float, z: float, w: float, n: int, seed: int) -> None:
    """Six tiers on an open bicycle level. Strips of laundry break up the repeated bays."""
    for j in range(6):
        y = _DECK + _FLOOR * (j + 0.5)
        windows(p, x, y, z, w - 0.058, 0.182, n, k=j + seed, dye=NAVY, glow=True, sill=False, post=0.027)
        lintel(p, x, y - 0.084, z - 0.081, w + 0.038, 0.147, 0.059, edge=SNOW)
        for i, u in enumerate(columns(x, w - 0.088, n)):
            if (j * 13 + i * 3 + seed) % 7 not in {2, 5}:
                continue
            card(
                p,
                u,
                y - 0.027,
                z - 0.088,
                0.086,
                0.092,
                0.033,
                (RED, MINT, MANGO, ICE)[(j + i + seed) % 4],
                ORE,
            )
    for u in columns(x, w, n + 1):
        wall(p, u, 0, z + 0.007, 0.047, _DECK, 0.063, dye=PEARL)
    for s in _SIDES:
        wall(p, x + s * (w * 0.5 - 0.014), _DECK, z - 0.059, 0.047, _FLOOR * 6, 0.083, dye=PAPER)
    lintel(p, x, _DECK, z - 0.076, w + 0.072, 0.211, 0.058, edge=BUFF)


def _path(p: Part, width: float, far: float) -> None:
    for i, x in enumerate(columns(0, width, 5)):
        p.slab(
            (x, 0.016, far * 0.5 - 0.333),
            (width / 5 - 0.022, 0.029, far + 0.58),
            IVORY if i % 2 else BUFF,
            "Card",
        )
    for s in _SIDES:
        for j in range(2):
            x, z = s * (0.428 - j * 0.091), -0.381 + 0.576 * j
            p.rod((x, 0, z), (x, 0.36, z), 0.039, EARTH, n=6)
            p.oval((x, 0.412, z - 0.081), 0.133, 0.202, 0.12, JADE if j else SOY, "Origami", 8, edge=SPRUCE)
            p.oval((x + s * 0.071, 0.342, z - 0.097), 0.109, 0.117, 0.116, SAGE, "Origami", 7, edge=SPRUCE)


def jinsha(p: Part) -> None:
    """A red gabled residence turns its four end corridors towards the long court."""
    mount(p, 3.076, -0.897, 1.672, hue=IVORY, rim=BUFF)
    _path(p, 1.416, 1.147)
    wall(p, 0, _DECK, 0.873, 1.291, _FLOOR * 6, 0.589, dye=BUFF)
    _balconies(p, 0, 0.874, 1.291, 5, 0)
    _gable(p, 0, 0.873, 1.293, 0.59, cross=True)
    porch(p, 0, 0, 0.948, 0.359, 0.269, shade=BRICK)
    for s in _SIDES:
        for z in (-0.437, 0.612):
            x = 1.106 * s
            d = 0.841
            wall(p, x, _DECK, z, 0.566, _FLOOR * 6, d, dye=IVORY)
            for j in range(6):
                y = _DECK + _FLOOR * (j + 0.5)
                pane(p, x, y, z - 0.037, 0.226, 0.168, NAVY if j % 2 else OCEAN, glint=j == 4)
                side_windows(p, x + s * 0.277, y, z, d, 0.159, s, n=3)
                side_windows(p, x - s * 0.278, y, z, d, 0.161, -s, n=3)
            for k in _SIDES:
                wall(p, x + k * 0.206, 0, z + 0.046, 0.051, _DECK, 0.088, dye=PEARL)
            lintel(p, x, _DECK, z - 0.035, 0.618, d + 0.071, 0.047, edge=HONEY)
            _gable(p, x, z, 0.566, d)
    wall(p, 0.008, 0, -0.619, 0.602, 0.152, 0.118, dye=WINE)
    lintel(p, 0.008, 0.166, -0.642, 0.686, 0.154, 0.037, edge=HONEY)
    wall(p, -0.919, 0, -0.697, 0.043, 0.583, 0.046, dye=EARTH)
    for j, tone in enumerate((RED, FLAME, MANGO, JADE)):
        a = (43 + 90 * j) * pi / 180
        u, v = cos(a), sin(a)
        foot = Vector((-0.919, 0.525, -0.738))
        p.panel(
            [
                foot,
                foot + Vector((u * 0.287, v * 0.287, 0.056)),
                foot + Vector(((u - v) * 0.158, (u + v) * 0.158, 0.083)),
            ],
            Z * 0.041,
            tone,
            "Origami",
            EARTH,
        )
    pin(p, -0.921, 0.527, -0.783, 0.059, GOLD)


def qianjiang(p: Part) -> None:
    """Staggered white balcony frames and paired brick dormitories behind the key wall."""
    mount(p, 3.077, -0.889, 1.643, hue=PAPER, rim=_CLOVE)
    _path(p, 1.116, 1.216)
    for s in _SIDES:
        for j, (x, z, w, n) in enumerate(((s * 0.567, 0.815, 0.886, 3), (s * 0.965, -0.292, 0.889, 3))):
            d = 0.709
            wall(p, x, _DECK, z, w, _FLOOR * 6, d, dye=_MILK, edge=_CLOVE)
            _balconies(p, x, z, w, n, 8 + j + s)
            for k in range(6):
                y = _DECK + _FLOOR * (k + 0.5)
                for sign in _SIDES:
                    u = x + sign * w * 0.5
                    p.slab((u + sign * 0.015, y, z + d * 0.5), (0.057, 0.243, d), BRICK, "Card", BRICK)
                    p.slab((u + sign * 0.049, y, z + d * 0.5), (0.053, 0.098, d * 0.579), NIGHT, "Book")
                    p.slab(
                        (u + sign * 0.036, y - 0.081, z + d * 0.5), (0.067, 0.023, d * 0.633), BUFF, "Card"
                    )
            roof(p, x, _ROOFLINE, z, w, d, dye=ROOF, rim=_MILK, projection=0.027)
            skylight(p, x, _ROOFLINE + 0.063, z + 0.094, w * 0.663, d - 0.179, 3, pitch=0.079, dye=LIGHT_BLUE)
    wall(p, 0, 0, 0.761, 0.306, _ROOFLINE + 0.105, 0.791, dye=IVORY)
    for j in range(6):
        pane(p, 0, _DECK + _FLOOR * (j + 0.5), 0.731, 0.198, 0.17, DENIM, glint=j % 2 == 1)
    roof(p, 0, _ROOFLINE + 0.108, 0.752, 0.31, 0.773, dye=DENIM, rim=MINT, projection=0.038)
    wall(p, 0, 0, -0.716, 0.796, 0.234, 0.191, dye=_CLOVE)
    lintel(p, 0, 0.251, -0.741, 0.874, 0.227, 0.039, edge=HONEY)
    lintel(p, 0, 0.033, -0.757, 0.877, 0.226, 0.048, edge=BUFF)
    for s in _SIDES:
        pin(p, s * 0.337, 0.131, -0.743, 0.021, GOLD)
    # A real hollow bow and two cut teeth make the courtyard key legible.
    arc_strip(p, 0.697, 0.506, -0.761, 0.217, 0.217, 0.084, GOLD, n=16, thick=0.102, edge=EARTH)
    line(p, [(0.583, 0.379), (0.233, 0.039)], -0.756, 0.093, GOLD, 0.107, "Gold")
    for j in range(2):
        x, y = 0.256 + 0.106 * j, 0.057 + 0.106 * j
        line(p, [(x, y), (x - 0.128, y + 0.131)], -0.766, 0.071, MANGO, 0.102, "Gold")
