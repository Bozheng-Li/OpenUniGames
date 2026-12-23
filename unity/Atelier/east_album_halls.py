"""Small acoustic, media and print buildings on both sides of the lake."""

from __future__ import annotations

from itertools import pairwise
from math import cos, sin

from craft import Part, Vector, Y
from east_album_stock import (
    BUFF,
    CYAN,
    DENIM,
    HONEY,
    LIGHT_BLUE,
    NIGHT,
    ROOF,
    TURQUOISE,
    bows,
    columns,
    curve,
    lintel,
    mount,
    pane,
    porch,
    roof,
    side_windows,
    skylight,
    wall,
    windows,
)
from east_album_study import headphones, printing, projector
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    ICE,
    IVORY,
    JADE,
    NAVY,
    OCEAN,
    ORE,
    PAPER,
    PEARL,
    SNOW,
    card,
)


def _cap(p: Part, plan: list[tuple[float, float]], y: float, dye: str = ROOF) -> None:
    p.flat(plan, y + 0.053, 0.077, PEARL, "Card", PAPER, ORE)
    p.flat([(x * 0.961, z * 0.951 + 0.017) for x, z in plan], y + 0.072, 0.027, dye, "Book", BUFF)


def digital(p: Part) -> None:
    """The arc of the media lab is crowned with curled white page ends."""
    mount(p, 2.835, -0.849, 1.347)
    h = 0.504
    roof_y = 5 * h
    curve_end = curve(0.396, 0.482, 0.86, 0.697, 270, 360, 6)
    edge = [(x, -0.215) for x in (-0.741, -0.453, -0.166, 0.109)] + curve_end
    plan = [*curve_end, (1.256, 1.2), (-1.208, 1.2), (-1.208, -0.215)]
    wall(p, -0.938, 0, -0.213, 0.502, roof_y, 1.421, dye=PAPER)
    wall(p, 0.12, 0, 0.634, 2.154, roof_y, 0.556, dye=BUFF)
    bows(p, edge, 0, h, 5, dye=DENIM, frame=SNOW, rim=PAPER)
    for j in range(5):
        y = (j + 0.5) * h
        side_windows(p, 1.212, y, 0.577, 0.622, 0.346, 1, n=2)
        pane(p, -0.978, y, -0.248, 0.469, 0.371, NIGHT if j else LIGHT_BLUE)
    for i, x in enumerate(columns(-0.971, 0.594, 6)):
        wall(p, x, 0, -0.308, 0.057, roof_y + 0.052, 0.23, dye=IVORY if i % 2 else SNOW)
    _cap(p, plan, roof_y)
    skylight(p, -0.528, roof_y + 0.081, 0.182, 1.091, 0.745, 5, dye=DENIM, pitch=0.196)
    for z in (0.416, 0.657):
        lintel(p, -0.528, roof_y + 0.086 + 0.26 * (z - 0.139), z, 1.116, 0.038, 0.026)
    wall(p, -0.928, roof_y + 0.078, 0.713, 0.326, 0.229, 0.419, dye=HONEY)
    top = Vector((0.435, roof_y + 0.264, 0.469))
    p.disc((0.431, roof_y + 0.111, 0.475), 0.631, 0.075, CYAN, "Book", 24, depth=0.531, edge=PEARL)
    for j in range(13):
        a = -1.512 + 0.248 * j
        tip = Vector((0.436 + 0.861 * cos(a), roof_y + 0.088, 0.48 + 0.689 * sin(a)))
        side = Vector((-sin(a), 0, cos(a))) * 0.081
        base = top.lerp(tip, 0.314)
        p.panel(
            [base - side * 0.2, base + side * 0.2, tip + side, tip - side], -Y * 0.041, PAPER, "Origami", ORE
        )
    porch(p, -0.187, 0, -0.236, 0.672, 0.466, canopy=False)
    for s in (-1, 1):
        spine = Vector((-0.187, 0.452, -0.637))
        shoulder = spine + Vector((s * 0.239, 0.108, 0.005))
        tip = spine + Vector((s * 0.479, 0.061, 0.041))
        for k, (a, b) in enumerate(((spine, shoulder), (shoulder, tip))):
            p.panel(
                [a, b, b + Vector((0, 0.067, 0.472)), a + Vector((0, 0.067, 0.472))],
                (0, -0.041, 0),
                SNOW if not k else ICE,
                "Origami",
                TURQUOISE,
            )
            p.beam(a, b, 0.027, PEARL)
    p.local((0.881, 0, -0.701))
    headphones(p)
    p.local()


def humanities(p: Part) -> None:
    """The continuous newspaper-like window bands stop at the pleated east wall."""
    mount(p, 2.846, -0.867, 1.301)
    h = 0.453
    top = h * 5
    wall(p, -0.193, 0, 0.001, 2.194, top, 1.146, dye=PAPER)
    wall(p, 0.989, 0, 0.078, 0.511, top, 1.079, dye=BUFF)
    for j in range(5):
        y = (j + 0.5) * h
        windows(
            p,
            -0.11,
            y,
            -0.001,
            1.772,
            0.282 if j else 0.335,
            6,
            k=j,
            dye=NAVY,
            post=0.023,
            frame=HONEY,
            transom=True,
        )
        lintel(p, -0.119, y - 0.182, -0.129, 1.889, 0.234, 0.068, edge=IVORY)
        card(p, -0.112, y + 0.181, -0.069, 1.87, 0.053, 0.094, EARTH, ORE)
        pane(p, -1.146, y, -0.078, 0.243, 0.364, DEEP, glint=j % 2 == 1)
        lintel(p, -1.155, y - 0.187, -0.117, 0.319, 0.133, 0.045, edge=PEARL)
        windows(p, 1.027, y, 0.071, 0.382, 0.331, 2, dye=JADE)
    for x in (-1.285, -0.969, 0.807):
        wall(p, x, 0, -0.133, 0.055, top, 0.203, dye=PAPER)
    for i in range(7):
        z = 0.066 + 0.153 * i
        path = [(1.212, z), (1.326, z + 0.076), (1.212, z + 0.153)]
        for j, ((x, u), (y, v)) in enumerate(pairwise(path)):
            p.panel(
                [(x, 0, u), (x, top + 0.069, u), (y, top + 0.069, v), (y, 0, v)],
                (-0.083, 0, 0),
                PEARL if j == 0 else BUFF,
                "Card",
                ORE,
            )
    for k in range(1, 5):
        p.slab((1.297, k * h, 0.591), (0.099, 0.036, 1.102), HONEY, "Card", BUFF)
    roof(p, -0.136, top, -0.02, 2.319, 1.179)
    roof(p, 1.068, top + 0.018, 0.043, 0.381, 1.092, dye=EARTH)
    skylight(p, -0.048, top + 0.071, 0.106, 1.503, 0.73, 5, dye=DENIM, pitch=0.311, frame=HONEY)
    for j in range(8):
        u = -0.619 + 0.171 * j
        lintel(p, u, top + 0.171, 0.915, 0.077, 0.246, 0.139, edge=BUFF)
    for x in (-1.074, 0.982):
        wall(p, x, top + 0.054, 0.341, 0.327, 0.26, 0.528, dye=BUFF)
        lintel(p, x, top + 0.319, 0.318, 0.387, 0.571, 0.044, edge=IVORY)
    porch(p, -0.191, 0, -0.016, 0.632, 0.436, shade=BRICK)
    for x in columns(-0.186, 0.897, 6):
        lintel(p, x, 0.476, -0.402, 0.048, 0.516, 0.039, edge=PAPER)
    p.local((0.926, 0, -0.708), scale=(1.066,) * 3)
    printing(p)
    p.local()


def conference(p: Part) -> None:
    """A two-storey fan hall with a high lens at the centre of a copper-ribbed roof."""
    mount(p, 2.919, -1.014, 1.434, rim=BUFF)
    h = 0.568
    top = 2 * h
    arc_front = curve(-0.396, 0.482, 0.938, 0.793, 90, 270, 12)
    path = arc_front + [(x, -0.311) for x in (-0.09, 0.231, 0.544, 0.868)]
    path.extend(((1.164, -0.172), (1.281, 0.077)))
    rear = [(1.28, 1.197), (0.894, 1.271), (-0.074, 1.272)]
    plan = path + rear
    bows(p, path, 0, h, 2, dye=DENIM, frame=PEARL, rim=PAPER, bars=0.048)
    wall(p, 1.038, 0, 0.031, 0.452, top, 1.153, dye=PAPER)
    for i, u in enumerate(columns(0.601, 1.138, 9)):
        p.slab((1.284, h, u), (0.107, top, 0.062), BUFF if i % 2 else IVORY, "Card")
    for j in range(2):
        p.slab((1.358, h * (j + 0.56), 0.541), (0.048, 0.256, 0.653), DEEP, "Book")
        for k in range(3):
            p.slab((1.396, h * (j + 0.444) + k * 0.062, 0.538), (0.033, 0.019, 0.624), PEARL, "Book")
    _cap(p, plan, top)
    apex = Vector((-0.334, top + 0.301, 0.452))
    rim = [Vector((x, top + 0.121, z)) for x, z in plan]
    for i, (a, b) in enumerate(pairwise(rim + rim[:1])):
        inner = apex.lerp(a, 0.137)
        outer = apex.lerp(b, 0.137)
        p.panel([a, b, outer, inner], (0, -0.061, 0), ROOF if i % 3 else OCEAN, "Kraft", ORE)
        p.beam(a, inner, 0.031, HONEY, normal=Y)
    for i, (r, dye) in enumerate(((0.407, PEARL), (0.354, CYAN))):
        p.disc((-0.335, top + 0.331 + i * 0.028, 0.453), r, 0.079, dye, "Book", 18, depth=r * 0.859, edge=ORE)
    for j in (-1, 0, 1):
        z = j * 0.126
        lintel(p, -0.335, top + 0.371, 0.453 + z, 0.629 - abs(z) * 0.55, 0.025, 0.025)
    wall(p, 0.963, top + 0.181, 0.784, 0.327, 0.162, 0.313, dye=IVORY)
    for j in range(4):
        lintel(p, 0.961, top + 0.352, 0.791 + j * 0.089, 0.343, 0.041, 0.054)
    porch(p, 0.063, 0, -0.365, 0.708, 0.543, canopy=False)
    for i in range(3):
        t = i * 0.071
        p.disc(
            (0.039, 0.039 + i * 0.045, -0.584),
            0.703 - t,
            0.063,
            PEARL,
            "Card",
            20,
            depth=0.393 - t,
            edge=BUFF,
        )
    eve = curve(0.073, -0.343, 0.784, 0.505, 180, 360, 10)
    p.flat(eve, 0.608, 0.069, CYAN, "Book", BRICK)
    for x, z in eve:
        p.beam((0.073, 0.639, -0.343), (x, 0.634, z), 0.023, PEARL, normal=Y)
    p.local((-0.888, 0, -0.851), scale=(0.974,) * 3)
    projector(p)
    p.local()
