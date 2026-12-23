"""Edge stock, planted ribbons and folded hardware for the west sports insert."""

from __future__ import annotations

import json
from math import atan2, ceil, pi, sqrt
from pathlib import Path

from craft import GOLD, NAVY, RED, Book, P, Part, Vector, Y, Z, arc, tint

HERE = Path(__file__).resolve().parent
M = json.loads((HERE.parent / "Assets" / "Resources" / "Measurements.json").read_text())
STUDY = HERE.parents[2] / "Studies" / "South" / "Playing"

BLUE = "286892"
SHORE = "387f83"
DUSK = "23465a"
TEA = "397564"
IVORY = "fff4db"
CLAY = "d85c37"
SAND = "dcad75"
CHALK = "fffdf4"
PINE = "1a5455"
CORN = "ffc44b"
MIST = "96cfca"
TILE = "eaced0"
IRON = "4c6a76"
EARTH = "945641"
BASE = 0.126


def corners(x: float, z: float, w: float, d: float, r: float) -> list[tuple[float, float]]:
    left, b = x - w / 2, z - d / 2
    h, t = x + w / 2, z + d / 2
    return [
        (left + r, b),
        (h - r, b),
        (h, b + r),
        (h, t - r),
        (h - r, t),
        (left + r, t),
        (left, t - r),
        (left, b + r),
    ]


def board(
    p: Part,
    x: float,
    z: float,
    width: float,
    depth: float,
    top: float,
    color: str,
    *,
    rad: float = 0.13,
    low: float = -0.026,
) -> None:
    """An exposed tinted lamination and a paper core under the printed top."""
    p.flat(corners(x, z, width, depth, rad), top - 0.053, top - 0.053 - low, EARTH, "Kraft", SAND)
    p.flat(corners(x, z, width - 0.026, depth - 0.026, rad), top - 0.026, 0.031, IVORY, "Kraft", IVORY)
    p.flat(corners(x, z, width - 0.067, depth - 0.067, rad), top, 0.033, color, "Card", tint(color, 0.13, DUSK))


def ink(p: Part, x: float, z: float, y: float, w: float, d: float, color: str) -> None:
    """Single printed face, with edges following the X and Z axes."""
    a, b = w * 0.5, d * 0.5
    p.face([(x - a, y, z - b), (x - a, y, z + b), (x + a, y, z + b), (x + a, y, z - b)], color)


def stripe(p: Part, start: P, end: P, width: float, c: str) -> None:
    a, b = Vector(start), Vector(end)
    n = Y.cross(b - a).normalized() * (0.5 * width)
    p.face([a - n, b - n, b + n, a + n], c)


def box(p: Part, x: float, z: float, y: float, w: float, d: float, t: float, c: str = CHALK) -> None:
    for s in (-1, 1):
        ink(p, x + s * (w - t) * 0.5, z, y, t, d, c)
        ink(p, x, z + s * (d - t) * 0.5, y, w - 2 * t, t, c)


def curve(
    p: Part, at: P, r: float, t: float, color: str = CHALK, *, start: float = 0, end: float = 360, n: int = 36
) -> None:
    outer = arc(at, r, n, start, end)
    inner = arc(at, r - t, n, start, end)
    for i in range(n):
        p.face([outer[i], inner[i], inner[i + 1], outer[i + 1]], color)


def filament(p: Part, start: P, end: P, width: float, c: str, normal: Vector = Z) -> None:
    """Cross two narrow paper strips for twisted netting viewed from either face."""
    a, b = Vector(start), Vector(end)
    direction = (b - a).normalized()
    tangent = direction.cross(normal).normalized() * width * 0.5
    if tangent.length < 0.0001:
        tangent = direction.cross(Y).normalized() * width * 0.5
    cross = tangent.cross(direction) * 0.84
    p.face([a - tangent, a + tangent, b + tangent, b - tangent], c)
    p.face([a - cross, a + cross, b + cross, b - cross], c)


def railing(
    book: Book,
    p: Part,
    start: P,
    end: P,
    h: float,
    color: str = TEA,
    *,
    wire: bool = False,
    space: float = 1.74,
    lower: bool = False,
) -> None:
    a, b = map(Vector, (start, end))
    vector = b - a
    distance = vector.length
    count = max(1, ceil(distance / space))
    middle = (a + b) * 0.5
    book.block(middle, distance + 0.052, 0.084, h, -atan2(vector.z, vector.x) * 180 / pi, role="Rail")
    for j in range(count + 1):
        t = a.lerp(b, j / count)
        p.beam(t, t + Y * (h + 0.03), 0.068, color)
        p.slab(t + Y * 0.087, (0.112, 0.174, 0.112), DUSK, "Kraft", IRON)
        p.slab(t + Y * (h + 0.063), (0.076, 0.058, 0.076), CORN)
    for dy in (h, 0.223):
        p.beam(a + Y * dy, b + Y * dy, 0.049, color)
    if wire:
        for i in range(1, round((h - 0.23) / 0.21)):
            y = 0.223 + i * 0.21
            filament(p, a + Y * y, b + Y * y, 0.012, SHORE, Y)
        for k in range(count):
            for j in range(1, 7):
                t = a.lerp(b, (k + j / 7) / count)
                filament(p, t + Y * 0.226, t + Y * h, 0.012, SHORE)
    else:
        p.beam(a + Y * h * 0.66, b + Y * h * 0.66, 0.037, IRON)
        if lower:
            p.beam(a + Y * 0.108, b + Y * 0.108, 0.143, color)


def ball(p: Part, at: P, radius: float, *, leather: bool = False, color: str = GOLD) -> None:
    """Truncate each tip of an icosahedron to produce a stitched 12+20 shell."""
    g = (1 + sqrt(5)) * 0.5
    v = [Vector(x) for a in (-1, 1) for b in (-g, g) for x in ((0, a, b), (b, 0, a), (a, b, 0))]
    adj = [[j for j in range(12) if 0 < (v[i] - v[j]).length < 2.1] for i in range(12)]

    def point(i, j):
        return Vector(at) + (2 * v[i] + v[j]).normalized() * radius

    def patch(nodes, pigment):
        normal = (nodes[1] - nodes[0]).cross(nodes[2] - nodes[1])
        if normal.dot(nodes[0] - Vector(at)) < 0:
            nodes.reverse()
        p.face(nodes, pigment, "Origami")

    for i, near in enumerate(adj):
        axis = v[i].normalized()
        u = axis.cross(Y).normalized()
        v2 = axis.cross(u)
        around = sorted(near, key=lambda j: atan2(v[j].dot(v2), v[j].dot(u)))
        patch([point(i, j) for j in around], NAVY if leather else tint(color, 0.09, EARTH))
        for j, k in zip(around, around[1:] + around[:1]):
            if j > i and k > i:
                patch(
                    [point(a, b) for a, b in ((i, j), (j, i), (j, k), (k, j), (k, i), (i, k))],
                    CHALK if leather else color,
                )


def flag(p: Part, at: P, height: float, side: int, color: str = RED) -> None:
    x, y, z = at
    p.rod(at, (x, y + height, z), 0.026, DUSK, n=6)
    p.disc((x, y + height + 0.023, z), 0.04, 0.047, CORN, n=7)
    a = Vector((x, y + height - 0.054, z))
    b = a + Vector((side * 0.213, 0.042, 0.077))
    c = b + Vector((side * 0.213, -0.094, -0.039))
    p.face([a, b, b - Y * 0.146, a - Y * 0.221], color, "Origami")
    p.face([b, c, b - Y * 0.146], tint(color, 0.163), "Origami")
    p.face([a - Y * 0.221, b - Y * 0.146, b - Y * 0.177, a - Y * 0.251], CHALK, "Origami")


def lamp(book: Book, p: Part, x: float, z: float, y: float, side: int) -> None:
    p.local((x, y, z), (0, side * 90, 0))
    height = M["lamp"] + 0.73
    p.slab((0, 0.137, 0), (0.253, 0.274, 0.243), IRON, "Kraft", DUSK)
    p.rod((0, 0.241, 0), (0, height, 0), 0.083, SHORE, n=8, top=0.047)
    p.stroke([(-0.34, height - 0.03, 0), (0, height - 0.56, 0), (0.34, height - 0.03, 0)], 0.039, DUSK)
    p.slab((0, height, 0), (0.931, 0.093, 0.118), DUSK)
    for j in (-1, 0, 1):
        a = j * 0.298
        p.slab((a, height + 0.156, 0), (0.263, 0.241, 0.136), IRON, "Card", DUSK)
        p.cut(
            [
                (a - 0.101, height + 0.054),
                (a + 0.101, height + 0.054),
                (a + 0.101, height + 0.251),
                (a - 0.101, height + 0.251),
            ],
            -0.088,
            0.026,
            IVORY,
            "Card",
            GOLD,
        )
        p.beam((a - 0.123, height + 0.268, -0.131), (a + 0.123, height + 0.268, -0.131), 0.024, DUSK, depth=0.126)
    p.local()
    book.block((x, y, z), 0.252, 0.24, height, role="Trunk")
