"""Read the western sports grounds from a steeper folded plan and true upright equipment."""

from __future__ import annotations

from math import cos, sin, tau

from craft import GOLD, Part, Vector, Y, arc
from east_album_stock import (
    BUFF,
    CERULEAN,
    COBALT,
    CYAN,
    DENIM,
    HONEY,
    LIGHT_BLUE,
    MINT,
    TOAST,
    TURQUOISE,
    arc_strip,
    columns,
    lintel,
    mount,
    pin,
    side_windows,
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
    LIGHT,
    MANGO,
    NAVY,
    ORE,
    PAPER,
    PEARL,
    RED,
    SNOW,
    SOY,
    SPRUCE,
    card,
    line,
)

_SIDES = (-1, 1)
_TURF = "459461"
_RUBBER = "c33e31"
_GRASS = "96c449"


def _life_ring(p: Part) -> None:
    arc_strip(p, 0, 0.322, 0.037, 0.319, 0.319, 0.131, PAPER, n=24, thick=0.123)
    for j in range(4):
        a = 90 * j + 17
        arc_strip(p, 0, 0.322, 0.009, 0.33, 0.33, 0.153, RED, n=4, a=a, b=a + 49, thick=0.169, edge=BRICK)
    for j in range(2):
        y = 0.048 + j * 0.072
        line(
            p,
            [(-0.379, y + 0.016), (-0.197, y + 0.058), (-0.027, y), (0.138, y + 0.053), (0.293, y + 0.01)],
            -0.051 - j * 0.017,
            0.047,
            (DENIM, CYAN)[j],
            0.043,
        )


def swimming(p: Part) -> None:
    """Ten folded ridges, a high truss gallery, a small cutaway pool with eight lanes."""
    mount(p, 3.033, -0.821, 1.514, hue=ICE, rim=LIGHT_BLUE)
    h = 0.434
    top = 3 * h
    wall(p, -0.998, 0, 0.171, 0.875, top, 1.126, dye=IVORY)
    wall(p, 0.993, 0, 0.171, 0.851, top, 1.126, dye=PAPER)
    wall(p, 0, 0, 0.96, 1.173, top, 0.338, dye=BUFF)
    for s in _SIDES:
        side_windows(p, s * 1.422, 0.217, 0.174, 1.123, 0.271, s, n=3)
        for j in range(2):
            side_windows(p, s * 1.422, 0.661 + j * h, 0.174, 1.123, 0.314, s, n=3)
        windows(p, 0.991 * s, 0.227, 0.154, 0.737, 0.292, 3, dye=NAVY, transom=True)
    for j in range(2):
        y = h * (j + 1.5)
        windows(p, 0, y, 0.146, 2.793, 0.364, 10, k=j, dye=LIGHT_BLUE, frame=ICE, post=0.042, transom=True)
        for u in columns(0, 2.685, 5):
            p.beam((u - 0.238, y - 0.161, 0.098), (u, y + 0.166, 0.091), 0.021, PEARL)
            p.beam((u, y + 0.166, 0.091), (u + 0.238, y - 0.161, 0.098), 0.021, PEARL)
    for u in columns(0, 3.06, 6):
        wall(p, u, 0, 0.044, 0.053, top, 0.17, dye=PEARL)
    for j in range(3):
        lintel(p, 0, h * (j + 1), 0.061, 2.938, 0.251, 0.05, edge=IVORY)
    lintel(p, 0, top + 0.017, -0.049, 2.969, 1.444, 0.089, top=DENIM, edge=DEEP)
    for j in range(20):
        a = (-1.489 + 0.149 * j, top + 0.069 + 0.097 * (j % 2), -0.072)
        b = (a[0] + 0.149, top + 0.069 + 0.097 * ((j + 1) % 2), -0.072)
        start, end = Vector(a), Vector(b)
        dz = Vector((0, 0, 1.492))
        p.panel(
            [start, end, end + dz, start + dz], -Y * 0.062, CYAN if j % 2 else DENIM, "Origami", LIGHT_BLUE
        )
        p.beam(a, b, 0.034, PEARL)
        if j % 2:
            p.beam(start, start + dz, 0.031, ICE, normal=Y)
        for t in (0.441, 0.93):
            p.beam(start + dz * t + Y * 0.021, end + dz * t + Y * 0.021, 0.02, LIGHT_BLUE)
    windows(p, 0, 0.23, 0.937, 1.041, 0.293, 4, dye=JADE)
    p.slab((0, 0.034, -0.132), (1.361, 0.067, 1.163), CERULEAN, "Book", DENIM)
    for j in range(9):
        u = -0.601 + j * 0.15
        p.slab((u, 0.083, -0.13), (0.024, 0.027, 1.155), SNOW if j % 2 else MANGO, "Card")
        p.slab((u, 0.095, -0.576), (0.026, 0.033, 0.255), RED, "Card")
    for x in columns(0, 1.202, 8):
        lintel(p, x, 0.109, -0.737, 0.115, 0.113, 0.096, edge=DENIM)
    p.local((-1.001, 0, -0.664), scale=(1.049,) * 3)
    _life_ring(p)
    p.local()


def _goal(p: Part, x: float, z: float, y: float, w: float, h: float, side: int) -> None:
    for s in _SIDES:
        u = x + s * w / 2
        p.beam((u, y, z), (u, y + h, z), w * 0.047, SNOW)
        p.beam((u, y + h, z), (u, y, z + side * h * 0.636), w * 0.041, IVORY)
    p.beam((x - w / 2, y + h, z), (x + w / 2, y + h, z), w * 0.056, SNOW)
    for u in columns(x, w * 0.886, 3):
        p.beam((u, y + h, z), (u, y, z + side * h * 0.636), w * 0.023, PAPER)


def _watch(p: Part) -> None:
    p.oval((0, 0.302, 0.063), 0.301, 0.301, 0.137, DEEP, "Book", 16, edge=EARTH)
    p.oval((0, 0.302, 0.027), 0.235, 0.235, 0.111, PAPER, "Card", 16, edge=ORE)
    pin(p, 0, 0.304, -0.027, 0.047, RED)
    for j in range(8):
        a = tau * j / 8
        p.beam(
            (0.169 * cos(a), 0.302 + 0.169 * sin(a), 0.003),
            (0.218 * cos(a), 0.302 + 0.218 * sin(a), 0.003),
            0.024,
            EARTH,
        )
    line(p, [(-0.138, 0.341), (0, 0.303), (0.104, 0.443)], -0.03, 0.039, RED, 0.052)
    card(p, 0, 0.609, 0.073, 0.09, 0.113, 0.081, EARTH, ORE)
    card(p, 0, 0.664, 0.033, 0.204, 0.066, 0.164, MANGO, ORE)


def field_two(p: Part) -> None:
    """Six vermilion lanes, a blue apron, alternating turf and paired sand pits at the south bend."""
    straight = 0.793
    p.local((0, -0.018, 0))
    mount(p, 1.447, -1.961, -1.562, hue=CERULEAN, rim=DENIM, x=-0.033)
    p.local()
    for u in columns(-0.039, 1.204, 5):
        lintel(p, u, 0.021, -1.881, 0.164, 0.106, 0.045, top=ICE, edge=LIGHT_BLUE)

    def track(r: float, y: float) -> list[Vector]:
        return arc((0, y, straight), r, 19, 0, 180) + arc((0, y, -straight), r, 19, 180, 360)

    for j, (r, c) in enumerate(((1.073, DENIM), (1.041, CYAN), (0.944, _RUBBER))):
        p.panel(track(r, 0.029 * j), -Y * 0.107, c, "Kraft", BUFF if j == 0 else c)
    for j in range(6):
        r = 0.501 + j * 0.0721
        a, b = track(r, 0.069), track(r + 0.073, 0.069)
        p.band(a + a[:1], b + b[:1], (0, -0.034, 0), RED if j % 2 else _RUBBER, "Card", BRICK)
    for j in range(7):
        r = 0.495 + j * 0.0721
        a, b = track(r, 0.084), track(r + 0.012, 0.084)
        p.band(a + a[:1], b + b[:1], (0, -0.032, 0), PAPER, "Card", PAPER)
    for j in range(13):
        p.slab((0, 0.088, (j - 6) * 0.123), (0.969, 0.053, 0.123), _TURF if j % 2 else _GRASS, "Kraft", SOY)
    p.ring((0, 0.125, 0), 0.163, 0.022, 0.028, SNOW, n=16)
    p.beam((-0.493, 0.129, 0), (0.493, 0.129, 0), 0.018, SNOW, "Card", normal=Y)
    for s in _SIDES:
        z = 0.777 * s
        p.slab((0.477 * s, 0.132, 0), (0.019, 0.029, 1.611), PAPER, "Card")
        p.slab((0, 0.131, z), (0.981, 0.029, 0.027), PAPER, "Card")
        p.slab((0.711 * s, 0.091, -0.751), (0.429, 0.024, 0.023), PAPER, "Card")
        p.stroke(
            [
                (-0.279, 0.127, z),
                (-0.279, 0.127, z - 0.218 * s),
                (0.279, 0.127, z - 0.218 * s),
                (0.279, 0.127, z),
            ],
            0.024,
            PAPER,
            "Card",
            normal=Y,
        )
        _goal(p, 0, z, 0.14, 0.326, 0.129, s)
        p.flat(
            [(0.024 * s, -0.902), (0.386 * s, -0.902), (0.333 * s, -1.084), (0.153 * s, -1.234)],
            0.103,
            0.043,
            HONEY,
            "Card",
            PAPER,
        )
        for u in (-0.494, 0.087, 0.646):
            lintel(p, s * 1.019, 0.132, u - 0.169, 0.092, 0.346, 0.083, edge=JADE)
        for i in range(5):
            wall(p, 1.061 * s, 0.004, -0.712 + i * 0.358, 0.026, 0.187, 0.028, dye=JADE)
        p.beam((1.061 * s, 0.19, -0.712), (1.061 * s, 0.19, 0.754), 0.023, JADE)
    p.local((0.717, 0.032, -1.448), scale=(0.727,) * 3)
    _watch(p)
    p.local()


def _lamp(p: Part, x: float, z: float, h: float) -> None:
    p.rod((x, 0, z), (x, h, z), 0.028, DEEP, n=6, top=0.021)
    card(p, x, h, z - 0.047, 0.234, 0.143, 0.093, DEEP, EARTH)
    for y in (h - 0.029, h + 0.034):
        for u in columns(x, 0.216, 3):
            card(p, u, y, z - 0.076, 0.051, 0.042, 0.041, LIGHT, ORE, "Lamplight")


def _court(p: Part, x: float, z: float, w: float, d: float, floor: str, key: str, *, full: bool) -> None:
    a, b = w / 2, d / 2
    gauge = 0.022 if full else 0.013
    p.slab((x, 0.023, z), (w, 0.052, d), floor, "Book", TURQUOISE)
    p.stroke(
        [(x + u, 0.058, z + v) for u, v in ((-a, -b), (a, -b), (a, b), (-a, b), (-a, -b))],
        gauge,
        SNOW,
        "Card",
        0.021,
        Y,
    )
    p.beam((x - a, 0.057, z), (x + a, 0.057, z), gauge, PAPER, "Card", normal=Y)
    p.ring((x, 0.068, z), w * 0.136, gauge, 0.026, PAPER, n=14)
    for s in _SIDES:
        end = z + s * b
        area = end - 0.321 * b * s
        p.slab((x, 0.058, end - 0.167 * b * s), (w * 0.377, 0.022, b * 0.331), key, "Card")
        if full:
            p.ring((x, 0.083, area), 0.177 * w, gauge, 0.034, PAPER, n=14)
            angle = 0 if s < 0 else 180
            p.ring(
                (x, 0.077, end - s * 0.036),
                w * 0.44,
                gauge,
                0.029,
                PAPER,
                n=14,
                start=angle,
                end=angle + 180,
                ratio=0.914,
            )
        p.stroke(
            [
                (x - w * 0.194, 0.078, end),
                (x - w * 0.194, 0.078, area),
                (x + w * 0.194, 0.078, area),
                (x + w * 0.194, 0.078, end),
            ],
            gauge,
            PAPER,
            "Card",
            0.023,
            Y,
        )
        h = 0.377 if full else 0.218
        p.beam((x, 0.052, end + 0.073 * s), (x, h, end - s * 0.019), 0.041 if full else 0.023, NAVY)
        span = 0.251 if full else 0.13
        card(p, x, h, end - 0.027, span, span * 0.636, 0.06, SNOW, ORE)
        card(p, x, h, end - 0.043, span * 0.562, span * 0.379, 0.023, BRICK, TOAST)
        if full:
            card(p, x, h, end - 0.058, span * 0.362, span * 0.244, 0.032, PEARL, ORE)
            p.ring((x, h - 0.039, end - 0.083 * s), 0.063, 0.024, 0.028, RED, n=9)


def _rail(p: Part, a: float, b: float, z: float, h: float, n: int) -> None:
    for j in range(n + 1):
        x = a + (b - a) * j / n
        p.beam((x, 0.019, z), (x, h, z), 0.023, JADE)
    for y in (h * 0.514, h):
        p.beam((a, y, z), (b, y, z), 0.018, JADE)


def _basketball(p: Part) -> None:
    p.oval((0, 0.256, 0.073), 0.247, 0.247, 0.14, FLAME, "Card", 16, edge=BRICK)
    arc_strip(p, 0, 0.256, 0.038, 0.247, 0.247, 0.026, EARTH, n=16, edge=BRICK)
    arc_strip(p, -0.19, 0.281, 0.019, 0.132, 0.173, 0.023, EARTH, a=-77, b=62, n=9)
    arc_strip(p, 0.193, 0.261, 0.027, 0.133, 0.158, 0.023, EARTH, a=110, b=251, n=9)
    line(p, [(-0.049, 0.043), (0.046, 0.478)], 0.023, 0.021, EARTH, 0.076)
    line(p, [(-0.227, 0.307), (0.204, 0.219)], -0.008, 0.024, EARTH, 0.099)


def south_sports(p: Part) -> None:
    """Two current full courts, four diagonal lights, vent boxes and a rolled orange ball."""
    mount(p, 3.052, -1.534, 1.189, hue="5db19f", rim=MINT)
    for s in _SIDES:
        _court(p, s * 0.799, 0.127, 0.968, 1.681, COBALT if s < 0 else JADE, FLAME, full=True)
        for k in _SIDES:
            _lamp(p, s * 1.389, k * 0.886, 0.653)
            _rail(p, s * 0.239, s * 1.421, k * 1.055, 0.231, 5)
        for x in (0.568 * s, 1.127 * s):
            wall(p, x, 0, -1.143, 0.223, 0.186, 0.129, dye=PEARL)
            card(p, x, 0.096, -1.171, 0.159, 0.119, 0.079, NAVY, ORE)
            for j in range(2):
                card(p, x, 0.069 + j * 0.054, -1.19, 0.157, 0.015, 0.028, CYAN, ORE)
            lintel(p, x, 0.196, -1.201, 0.241, 0.211, 0.034)
        wall(p, s * 0.217, 0, -1.183, 0.039, 0.316, 0.065, dye=EARTH)
    card(p, 0, 0.347, -1.195, 0.536, 0.081, 0.086, FLAME, EARTH)
    p.local((-0.79, 0, -1.493), scale=(1.066,) * 3)
    _basketball(p)
    p.local()


def north_sports(p: Part) -> None:
    """One enclosed green pitch, five red-and-blue courts, two ranks of three volleyball nets."""
    mount(p, 3.133, -0.955, 0.913, hue=TURQUOISE, rim=JADE)
    for j, x in enumerate((-0.736, -0.322, 0.267, 0.697, 1.129)):
        _court(p, x, 0.366, 0.382, 0.746, COBALT if j < 2 else LIGHT_BLUE, RED, full=False)
    for s in _SIDES:
        for j in range(3):
            x = (0.507 + 0.387 * j) * s
            p.slab((x, 0.031, -0.477), (0.344, 0.063, 0.523), DENIM if j % 2 else CERULEAN, "Book", JADE)
            p.slab((x, 0.069, -0.476), (0.326, 0.023, 0.211), RED if s > 0 else FLAME, "Card")
            for k in _SIDES:
                p.beam(
                    (x + 0.147 * k, 0.083, -0.721),
                    (x + 0.147 * k, 0.083, -0.217),
                    0.012,
                    PAPER,
                    "Card",
                    normal=Y,
                )
                wall(p, x + 0.159 * k, 0.045, -0.476, 0.021, 0.139, 0.024, dye=NAVY)
            card(p, x, 0.162, -0.48, 0.349, 0.033, 0.034, PEARL, EARTH)
        _rail(p, 0.207 * s, s * 1.432, -0.821, 0.12, 5)
        _rail(p, 0.177 * s, s * 1.397, 0.825, 0.213, 5)
        _lamp(p, s * 1.464, -0.609, 0.501)
        wall(p, 0.176 * s, 0, -0.834, 0.028, 0.279, 0.041, dye=EARTH)
    card(p, 0, 0.298, -0.846, 0.432, 0.066, 0.058, JADE, ORE)
    x = -1.217
    for j in range(7):
        p.slab((x, 0.041, 0.073 + 0.109 * j), (0.457, 0.077, 0.109), _TURF if j % 2 else _GRASS, "Kraft", SOY)
    p.ring((x, 0.097, 0.397), 0.101, 0.016, 0.032, PAPER, n=12)
    for s in _SIDES:
        z = 0.397 + 0.354 * s
        _goal(p, x, z, 0.087, 0.186, 0.107, s)
        p.beam((x - 0.213, 0.092, z), (x + 0.213, 0.092, z), 0.018, PAPER)
        p.beam((x + 0.183 * s, 0.094, 0.061), (x + 0.183 * s, 0.094, 0.749), 0.016, PAPER)
        p.beam((x + 0.236 * s, 0.213, 0.041), (x + 0.236 * s, 0.213, 0.788), 0.029, JADE)
        for v in (0.044, 0.334, 0.603, 0.787):
            wall(p, x + 0.236 * s, 0.036, v, 0.019, 0.196, 0.023, dye=SPRUCE)
    p.beam((x - 0.236, 0.096, 0.396), (x + 0.236, 0.096, 0.396), 0.02, PAPER)
    p.beam((0, 0, -0.793), (0, 0.596, -0.793), 0.031, NAVY)
    p.cut(
        [(-0.059, 0.594), (0.344, 0.663), (0.249, 0.536), (0.356, 0.463), (-0.059, 0.391)],
        -0.846,
        0.079,
        RED,
        "Origami",
        BRICK,
    )
    pin(p, 0, 0.533, -0.869, 0.043, GOLD)
