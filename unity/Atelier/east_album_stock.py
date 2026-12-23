"""Cut walls, folded edge stock and axial registration for the small campus studies."""

from __future__ import annotations

from itertools import pairwise
from math import cos, radians, sin

from craft import Part, Vector, Y, arc, tint
from east_post_stock import (
    DEEP,
    EARTH,
    GOLD,
    ICE,
    INK,
    IVORY,
    LIGHT,
    MANGO,
    OCEAN,
    ORE,
    PAPER,
    PEARL,
    binding,
    card,
)

BUFF, HONEY, TOAST, ROOF = "e9b075", "ffd494", "b16a48", "2e556a"
LIGHT_BLUE, CYAN, MINT, TURQUOISE = "518fa7", "48bfc5", "8dd3c4", "168e93"
NIGHT, DENIM, COBALT = "173c59", "23628c", "166aaa"
WATER, CERULEAN, VIOLET = "59d7df", "1998b0", "8263ab"


def fit_sheet(
    p: Part, rake: float, rise: float, depth: float, spine: str, *, max_width: float = 3.12
) -> None:
    """Compress the plan into a shallow cabinet projection. Bind on a common, level X hinge.

    The sightline is along negative Z and all stocks retain their real thickness.
    Rake and rise depend on the face being shown. Only a uniform last fit sets the size.
    """
    p.local()
    points = [(x + rake * z, y + rise * z, depth * z) for x, z, y in p.vertices]
    low, high = [tuple(map(fn, zip(*points, strict=True))) for fn in (min, max)]
    zoom = min(max_width / (high[0] - low[0]), 3.123 / (high[1] - low[1]))
    span = (high[0] - low[0]) * zoom
    mid_x = (low[0] + high[0]) * 0.5
    mid_z = (low[2] + high[2]) * 0.5
    gauge = 0.118
    p.vertices = [((x - mid_x) * zoom, (z - mid_z) * zoom, (y - low[1]) * zoom + gauge) for x, y, z in points]
    p.lookup.clear()
    # Register the folded near edge to the central crimp without filling the rear in.
    bottom = [v for v in p.vertices if v[2] <= gauge + 0.085]
    front_z = min(v[1] for v in bottom)
    lip = span * 0.418
    a, b = min(v[0] for v in bottom), max(v[0] for v in bottom)
    if front_z < -0.109:
        p.flat(
            [(a + 0.045, front_z + 0.021), (b - 0.045, front_z + 0.021), (lip, 0), (-lip, 0)],
            0.137,
            0.113,
            HONEY,
            "Card",
            spine,
            EARTH,
        )
    binding(p, span * 0.87, spine, 0.073)


def mount(
    p: Part, width: float, near: float, far: float, hue: str = PAPER, rim: str = HONEY, x: float = 0
) -> None:
    """Bevel the four pieces of each support. The upper side at Y = 0 holds the model."""
    a, b, q = x - width * 0.5, x + width * 0.5, 0.111
    p.flat(
        [
            (a + q, near),
            (b - q, near),
            (b, near + q),
            (b, far - q),
            (b - q, far),
            (a + q, far),
            (a, far - q),
            (a, near + q),
        ],
        0,
        0.099,
        hue,
        "Card",
        rim,
        EARTH,
    )


def columns(x: float, width: float, n: int) -> list[float]:
    """Centres of n adjacent bays filling the span."""
    return [x + width * ((j + 0.5) / n - 0.5) for j in range(n)]


def pane(
    p: Part,
    x: float,
    y: float,
    z: float,
    w: float,
    h: float,
    dye: str = OCEAN,
    *,
    glint: bool = False,
    stock: str = "Book",
) -> None:
    """Glazing inset, including a clipped reflection on occasional sunlit panes."""
    card(p, x, y, z, w, h, 0.044, dye, NIGHT, stock)
    if glint:
        u, v = w * 0.5, h * 0.5
        p.cut(
            [
                (x - 0.941 * u, y + 0.927 * v),
                (x - 0.012 * u, y + 0.927 * v),
                (x + 0.94 * u, y - 0.31 * v),
                (x + 0.94 * u, y - 0.932 * v),
                (x + 0.564 * u, y - 0.932 * v),
            ],
            z - 0.008,
            0.012,
            tint(dye, 0.364, ICE),
            "Book",
            dye,
        )


def windows(
    p: Part,
    x: float,
    y: float,
    z: float,
    w: float,
    h: float,
    n: int,
    *,
    k: int = 0,
    dye: str = OCEAN,
    frame: str = PEARL,
    post: float = 0.034,
    glow: bool = False,
    transom: bool = False,
    sill: bool = True,
) -> None:
    """Glazing in a shallow reveal, with upright paper mullions and a projecting sill."""
    card(p, x, y, z - 0.016, w, h, 0.027, INK, NIGHT)
    step = w / n
    for i, u in enumerate(columns(x, w, n)):
        lit = glow and ((i * 13 + k * 7) % 11 in {2, 6})
        tone = (LIGHT, MANGO)[k % 2] if lit else tint(dye, (0, 0.211, 0.137, 0)[(i * 7 + k) % 4], ICE)
        pane(
            p,
            u,
            y,
            z - 0.033,
            step - 0.017,
            h - 0.017,
            tone,
            glint=(k + i) % 4 == 1 and not lit,
            stock="Lamplight" if lit else "Book",
        )
        if i:
            card(p, u - step * 0.5, y, z - 0.054, post, h + 0.014, 0.074, frame, ORE)
    if transom:
        card(p, x, y + h * 0.223, z - 0.045, w, 0.026, 0.057, INK, NIGHT)
    if sill:
        card(p, x, y - h * 0.5 + 0.001, z - 0.079, w + 0.05, 0.045, 0.108, frame, BUFF)


def wall(
    p: Part,
    x: float,
    y: float,
    z: float,
    w: float,
    h: float,
    d: float,
    *,
    dye: str = IVORY,
    edge: str = BUFF,
    back: str = HONEY,
) -> None:
    """Wall footprint starts at (y, z) and extends toward the back."""
    card(p, x, y + h * 0.5, z, w, h, d, dye, edge, "Card", back)


def side_windows(
    p: Part,
    x: float,
    y: float,
    z: float,
    d: float,
    h: float,
    sign: int,
    *,
    n: int = 2,
    dye: str = OCEAN,
    frame: str = IVORY,
) -> None:
    for j, u in enumerate(columns(z + d * 0.5, d - 0.061, n)):
        p.slab((x + sign * 0.011, y, u), (0.038, h, (d - 0.061) / n - 0.052), dye if j % 2 else NIGHT, "Book")
    p.slab((x + sign * 0.026, y - h * 0.5, z + d * 0.5), (0.083, 0.048, d + 0.052), frame, "Card", HONEY)


def lintel(
    p: Part,
    x: float,
    y: float,
    z: float,
    w: float,
    d: float,
    h: float = 0.063,
    *,
    top: str = PEARL,
    edge: str = HONEY,
) -> None:
    p.slab((x, y, z + d * 0.5), (w, h, d), top, "Card", edge, ORE)


def roof(
    p: Part,
    x: float,
    y: float,
    z: float,
    w: float,
    d: float,
    *,
    dye: str = ROOF,
    rim: str = IVORY,
    projection: float = 0.052,
) -> None:
    q = projection
    lintel(p, x, y - 0.007, z - q, w + 2 * q, d + q * 2, 0.082, edge=rim)
    p.slab((x, y + 0.039, z + d * 0.5), (w - 0.054, 0.029, d - 0.033), dye, "Book", TOAST)


def skylight(
    p: Part,
    x: float,
    y: float,
    z: float,
    w: float,
    d: float,
    n: int,
    *,
    pitch: float = 0.138,
    dye: str = LIGHT_BLUE,
    frame: str = PAPER,
) -> None:
    a, b = x - w * 0.5, x + w * 0.5
    edge = [(a, y, z), (b, y, z), (b, y + pitch, z + d), (a, y + pitch, z + d)]
    p.panel(edge, (0, -0.048, 0), dye, "Book", frame)
    for q in (a, b):
        p.panel(
            [(q, y - 0.036, z), (q, y + pitch, z + d), (q, y - 0.036, z + d)],
            (0.019, 0, 0),
            frame,
            "Card",
            ORE,
        )
    for j in range(n + 1):
        u = a + j * w / n
        p.beam((u, y + 0.008, z), (u, y + pitch + 0.008, z + d), 0.029, frame, normal=Y)
    p.beam((a, y + pitch, z + d), (b, y + pitch, z + d), 0.043, frame)
    p.beam((a, y, z), (b, y, z), 0.029, frame)


def porch(
    p: Part,
    x: float,
    y: float,
    z: float,
    w: float,
    h: float,
    *,
    shade: str = TURQUOISE,
    posts: bool = True,
    canopy: bool = True,
) -> None:
    """A deep glazed entrance, two cut treads and an independent canopy."""
    wall(p, x, y, z - 0.091, w, h, 0.15, dye=INK)
    for s in (-1, 1):
        pane(
            p,
            x + s * 0.217 * w,
            y + h * 0.494,
            z - 0.116,
            0.401 * w,
            h * 0.781,
            NIGHT if s < 0 else OCEAN,
            glint=s == 1,
        )
        card(p, x + s * 0.062 * w, y + h * 0.433, z - 0.145, 0.02, 0.131, 0.034, GOLD, ORE, "Gold")
        if posts:
            wall(p, x + s * w * 0.515, y, z - 0.253, 0.043, h, 0.062, dye=PEARL)
    for j in range(2):
        lintel(
            p,
            x,
            y + 0.026 + j * 0.051,
            z - 0.381 + j * 0.115,
            w + 0.199 - j * 0.098,
            0.277 - j * 0.073,
            0.047,
            edge=BUFF,
        )
    if canopy:
        lintel(p, x, y + h, z - 0.333, w + 0.178, 0.36, 0.062, top=shade, edge=shade)
        card(p, x, y + h - 0.035, z - 0.352, w + 0.204, 0.022, 0.04, GOLD, ORE, "Gold")


def round_end(
    p: Part,
    x: float,
    y: float,
    z: float,
    rx: float,
    rz: float,
    floors: int,
    h: float,
    *,
    angles: tuple[float, float] = (180, 360),
    n: int = 8,
    dye: str = OCEAN,
    rim: str = PAPER,
    cap: str = ROOF,
    bars: str = IVORY,
) -> None:
    """Fan a glazed wall round a real axis, then wrap each floor with its own paper return."""
    a, b = angles
    path = arc((x, y, z), rx, n, a, b, rz)
    plan = [(u.x, u.z) for u in path]
    if b - a < 179:
        plan.append((x, z))
    p.flat(plan, y + floors * h - 0.005, floors * h, dye, "Book", dye, DEEP)
    for i, (s, t) in enumerate(pairwise(path)):
        u = Vector((0, floors * h, 0))
        out = Vector(((s.x + t.x) * 0.5 - x, 0, (s.z + t.z) * 0.5 - z)).normalized()
        p.panel(
            [v + out * 0.015 for v in (s, t, t + u, s + u)],
            -out * 0.021,
            (tint(dye, 0.225, ICE), dye, tint(dye, 0.129, DEEP))[i % 3],
            "Book",
            NIGHT,
        )
    for pt in path:
        lift = Vector((pt.x - x, 0, pt.z - z)).normalized() * 0.024
        p.beam(pt + lift, pt + lift + Y * (floors * h), 0.037, bars)
    for j in range(floors + 1):
        top = y + j * h + 0.035
        path = arc((x, top, z), rx + 0.049, n, a, b, rz + 0.049)
        lip = [(v.x, v.z) for v in path]
        if b - a < 179:
            lip.append((x, z))
        p.flat(lip, top, 0.068, rim, "Card", rim, BUFF)
        if 0 < j < floors:
            p.flat(lip, top - 0.068, 0.021, HONEY, "Card", BUFF, ORE)
    p.flat(plan, y + floors * h + 0.048, 0.014, cap, "Book", ORE)


def arc_strip(
    p: Part,
    x: float,
    y: float,
    z: float,
    rx: float,
    ry: float,
    w: float,
    dye: str,
    *,
    a: float = 0,
    b: float = 360,
    n: int = 24,
    thick: float = 0.042,
    edge: str = ORE,
) -> None:
    alpha = [radians(a + (b - a) * j / n) for j in range(n + 1)]
    p.band(
        [(x + rx * cos(t), y + ry * sin(t), z) for t in alpha],
        [(x + (rx - w) * cos(t), y + (ry - w) * sin(t), z) for t in alpha],
        (0, 0, thick),
        dye,
        "Card",
        edge,
    )


def pin(p: Part, x: float, y: float, z: float, r: float, c: str = GOLD) -> None:
    p.oval((x, y, z), r, r, 0.039, c, "Gold", 10, edge=EARTH)


def bows(
    p: Part,
    path: list[tuple[float, float]],
    y: float,
    height: float,
    levels: int,
    *,
    dye: str = OCEAN,
    frame: str = PEARL,
    rim: str = IVORY,
    lit: bool = False,
    bars: float = 0.035,
) -> None:
    """A continuous folded curtain wall. Its open polyline travels left to right along the street."""
    edges = [Vector((x, y, z)) for x, z in path]
    normals = [Vector((b.z - a.z, 0, a.x - b.x)).normalized() for a, b in pairwise(edges)]
    outward = [normals[0], *((a + b).normalized() for a, b in pairwise(normals)), normals[-1]]
    top = Y * (height * levels)
    for j, (a, b) in enumerate(pairwise(edges)):
        offset = normals[j] * 0.018
        color = (dye, tint(dye, 0.174, ICE), tint(dye, 0.163, DEEP))[j % 3]
        p.panel([a, b, b + top, a + top], -offset * 2.761, color, "Book", NIGHT)
        if lit:
            for k in range(levels):
                if (k * 7 + j * 11) % 13 not in {3, 9}:
                    continue
                v = Y * (k * height)
                p.panel(
                    [
                        a + v + offset,
                        b + v + offset,
                        b + v + Y * height + offset,
                        a + v + Y * height + offset,
                    ],
                    -offset * 2,
                    LIGHT if k % 2 else MANGO,
                    "Lamplight",
                    EARTH,
                )
    for pt, out in zip(edges, outward, strict=True):
        p.beam(pt + out * 0.032, pt + out * 0.032 + top, bars, frame)
    for k in range(levels + 1):
        lift = Y * (height * k + 0.043)
        outer = [pt + n * 0.077 + lift for pt, n in zip(edges, outward, strict=True)]
        inner = [pt - n * 0.072 + lift for pt, n in zip(edges, outward, strict=True)]
        for i, j in ((0, 1), (-1, -2)):
            tangent = (edges[i] - edges[j]).normalized() * 0.012
            outer[i] += tangent
            inner[i] += tangent
        p.band(outer, inner, (0, -0.087, 0), PEARL, "Card", rim, BUFF)
        if 0 < k < levels:
            p.band(
                [v - Y * 0.087 for v in outer],
                [v - Y * 0.087 for v in inner],
                (0, -0.029, 0),
                BUFF,
                "Card",
                HONEY,
                ORE,
            )


def curve(
    x: float,
    z: float,
    rx: float,
    rz: float,
    start: float,
    end: float,
    n: int,
) -> list[tuple[float, float]]:
    return [(v.x, v.z) for v in arc((x, 0, z), rx, n, start, end, rz)]
