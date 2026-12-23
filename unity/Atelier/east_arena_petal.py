"""Fluted sunflowers with open lattice undersides, folded white fins and double returns."""

from __future__ import annotations

import itertools

from craft import CORE, CREAM, CUT, GOLD, Book, Part, Vector, Y, tint
from east_arena_frame import (
    BONE,
    CELADON,
    INDIGO,
    JEWEL,
    LEMON,
    MINT,
    PETROL,
    RIM,
    SILK,
    STEEL,
    STONE,
    Hall,
)


def _ribbon(p: Part, hall: Hall, y: float, width: float, depth: float, c: str, inset: float = 0) -> None:
    p.band(
        hall.contour(y, 1, inset),
        hall.contour(y, 1, inset + width),
        -Y * depth,
        c,
        "Corrugated" if depth > 0.09 else "Card",
        STONE,
        SILK,
    )


def _skin(p: Part, hall: Hall) -> None:
    """Fold the glazing back from the crest of each fluted rib."""
    steps = (0, 0.371, 0.801, 1)
    rise = hall.crown - RIM - 0.219
    glaze = [hall.contour(RIM + 0.052 + rise * t, t**1.83, 0.061 + t * 0.238) for t in steps]
    for j, (bottom, top) in enumerate(itertools.pairwise(glaze)):
        for i, (a, b, c, d) in enumerate(zip(bottom, bottom[1:], top[1:], top)):
            normal = (b - a).cross(Y).normalized()
            # A north face is lit through the court. Reverse the exterior normal where needed.
            if normal.dot(a) < 0:
                normal = -normal
            tint_index = (i * 3 + i // 4 + j // 2) % 6
            dye = ("35647b", "42788b", "427c90", "345b79", "2e5f73", "467e89")[tint_index]
            if j == 2:
                dye = tint(dye, 0.137, INDIGO)
            p.panel((a, b, c, d), -normal * 0.043, dye, "Window", PETROL, tint(dye, 0.27, CELADON))
            p.beam(a + normal * 0.027, b + normal * 0.027, 0.046, STEEL, "Card", 0.091, normal)
            if i % 3 != 1:
                q, r = a.lerp(b, 0.521), d.lerp(c, 0.521)
                p.beam(q + normal * 0.013, r + normal * 0.013, 0.026, BONE, "Card", 0.061, normal)
            if i % 5 == 1 or (j == 2 and i % 2 == 0):
                # Printed reflection slashes stop short of the next visible upright.
                p.face(
                    (
                        a.lerp(b, 0.08) + normal * 0.004,
                        a.lerp(b, 0.282) + normal * 0.004,
                        d.lerp(c, 0.749) + normal * 0.004,
                        d.lerp(c, 0.583) + normal * 0.004,
                    ),
                    tint(dye, 0.181, MINT),
                    "Window",
                )
    p.band(
        hall.contour(RIM + 0.125, 0, -0.126),
        hall.contour(RIM + 0.125, 0, 0.208),
        -Y * 0.121,
        SILK,
        "Corrugated",
        STONE,
        BONE,
    )
    p.band(
        hall.contour(RIM + 0.148, 0, -0.091),
        hall.contour(RIM + 0.148, 0, -0.017),
        -Y * 0.032,
        JEWEL,
        "Kraft",
        STEEL,
    )


def _fin(p: Part, hall: Hall, i: int) -> None:
    """A white double crease casts a slot shadow over each daylight panel."""
    u = i * 0.5
    rise = hall.crown - RIM - 0.213
    transverse = (hall.at(u + 0.05) - hall.at(u - 0.05)).normalized()
    normal = transverse.cross(Y).normalized()
    if normal.dot(hall.at(u)) < 0:
        normal = -normal
    primary = i % 2 == 0
    left, right, front, tail = [], [], [], []
    for t in (0, 0.371, 0.62, 0.801, 1):
        base = hall.at(u, RIM + 0.056 + rise * t, t**1.83, 0.059 + t * 0.238)
        depth = (0.154 + 0.261 * t) if primary else (0.108 + 0.203 * t)
        w = (0.047 + 0.055 * t) if primary else (0.029 + 0.035 * t)
        lip = base + normal * depth
        left.append(base - transverse * w)
        right.append(base + transverse * w)
        front.append(lip - transverse * w * 0.511)
        tail.append(lip + transverse * w * 0.511)
    p.band(left, front, transverse * 0.023, SILK, "Card", STONE, BONE)
    p.band(right, tail, -transverse * 0.023, BONE, "Card", SILK, STONE)
    p.band(front, tail, -normal * 0.043, SILK, "Card", STONE, BONE)
    if primary:
        p.beam((front[0] + tail[0]) * 0.5, (front[1] + tail[1]) * 0.5, 0.022, MINT, "Card", 0.034, normal)
        p.beam(left[-1], front[-1] + Y * 0.157, 0.113, CREAM, "Card", 0.131, normal)
        p.beam(right[-1], tail[-1] + Y * 0.157, 0.119, SILK, "Card", 0.071, normal)


def _fascia(p: Part, hall: Hall) -> None:
    top = hall.crown
    _ribbon(p, hall, top - 0.102, 0.618, 0.167, BONE, 0.125)
    _ribbon(p, hall, top - 0.073, 0.211, 0.069, JEWEL, 0.066)
    _ribbon(p, hall, top, 0.612, 0.091, SILK)
    _ribbon(p, hall, top + 0.019, 0.111, 0.038, STONE, 0.049)
    # The short outward-facing V folds are visible both from the track and from above.
    for i in range(hall.count * 2):
        u = i * 0.5
        a, b = hall.at(u, top + 0.044, 1, 0.021), hall.at(u + 0.5, top + 0.044, 1, 0.021)
        c = hall.at(u + 0.25, top - 0.132, 1, -0.048)
        d = hall.at(u + 0.25, top - 0.168, 1, 0.196)
        p.panel([a, c, b], (d - c) * 0.47, SILK if i % 2 else BONE, "Origami", STONE, CUT)
        if not i % 2:
            p.beam(d, c, 0.071, SILK, "Card", 0.054, Y)


def _grid(p: Part, hall: Hall) -> None:
    """Return braces from a steel tension ring to each white compression rib."""
    top = hall.crown
    _ribbon(p, hall, top - 0.379, 0.166, 0.153, STEEL, 1.061)
    _ribbon(p, hall, top - 0.514, 0.19, 0.063, BONE, 1.031)
    for i in range(hall.count):
        outer = hall.at(i, top - 0.19, 1, 0.411)
        mid = hall.at(i, top - 0.459, 1, 1.147)
        left = hall.at(i - 0.48, top - 0.136, 1, 0.582)
        right = hall.at(i + 0.48, top - 0.136, 1, 0.582)
        p.beam(outer, mid, 0.124, SILK, "Card", 0.142, Y)
        p.beam(left, mid, 0.064, STEEL)
        p.beam(right, mid, 0.064, STEEL)
        if not i % 2:
            # Under the overhang use folded three-cell LED lozenges, aimed toward the court.
            a, b = hall.at(i - 0.24, top - 0.469, 1, 1.179), hall.at(i + 0.24, top - 0.469, 1, 1.179)
            p.beam(a, b, 0.426, INDIGO, "Card", 0.148, Y)
            for j in range(3):
                q = a.lerp(b, (j + 0.5) / 3)
                p.disc(q - Y * 0.071, 0.091, 0.082, LEMON, "Lamplight", 6, edge=GOLD)
                p.disc(q - Y * 0.151, 0.067, 0.013, SILK, "Lamplight", 6)


def _lantern(p: Part, hall: Hall) -> None:
    """The training hall has a shallow hipped lantern, not a second folding membrane."""
    top = hall.crown
    outside = hall.contour(top - 0.049, 1, 0.384)
    inside = [Vector((v.x * 0.373, top + 0.433, v.z * 0.348)) for v in outside]
    crest = [Vector((v.x * 0.799, top + 0.54, v.z * 0.813)) for v in inside]
    p.band(outside, inside, -Y * 0.123, BONE, "Corrugated", CORE, SILK)
    p.band(inside, crest, -Y * 0.105, STEEL, "Card", CORE, JEWEL)
    p.panel(crest[:-1], -Y * 0.069, MINT, "Frost", BONE)
    for i, (u, v) in enumerate(zip(outside[:-1], inside[:-1])):
        ridge = u.lerp(v, 0.67) + Y * 0.14
        q = outside[i + 1].lerp(inside[i + 1], 0.67) + Y * 0.013
        # Hinged seams and bi-directional roof purlins are separate folded strips.
        p.beam(u + Y * 0.082, v + Y * 0.06, 0.083, SILK, "Card", 0.112, Y)
        p.beam(u - Y * 0.132, v - Y * 0.113, 0.089, STEEL, "Card", 0.124, Y)
        if not i % 2:
            p.panel((u + Y * 0.037, ridge, q, outside[i + 1] + Y * 0.026), -Y * 0.021, SILK, "Origami", STONE)
            p.beam(v + Y * 0.079, crest[i] + Y * 0.029, 0.053, SILK, "Card", 0.051, Y)
            p.beam(u - Y * 0.117, inside[i + 1] - Y * 0.213, 0.034, STONE, "Card", 0.081, Y)
    for j in range(-2, 3):
        z = j * 0.431
        p.beam((-1.502, top + 0.559, z), (1.502, top + 0.559, z), 0.043, SILK, "Card", 0.081, Y)
        p.beam((z, top + 0.548, -1.401), (z, top + 0.548, 1.401), 0.033, BONE, "Card", 0.073, Y)
    for j in (-1, 1):
        a, b = (-4.151, top - 0.241, j * 2.081), (4.151, top - 0.241, j * 2.081)
        p.beam(a, b, 0.123, INDIGO, "Card", 0.127, Y)
        for x in range(-3, 4, 2):
            p.slab((x, top - 0.36, j * 2.081), (0.742, 0.125, 0.249), BONE, "Card", CORE)
            p.slab((x, top - 0.424, j * 2.081), (0.66, 0.025, 0.191), LEMON, "Lamplight")


def sunflower(book: Book, hall: Hall) -> tuple[Part, Part]:
    pivot = book.part(hall.name + "Hinge", hall.base + hall.pivot)
    shell = book.part(hall.name + "Petals", -hall.pivot, parent=pivot)
    _skin(shell, hall)
    fins = book.part(hall.name + "Fluting", parent=shell)
    for i in range(hall.count * 2):
        _fin(fins, hall, i)
    _fascia(fins, hall)
    lattice = book.part(hall.name + "Lattice", parent=shell)
    _grid(lattice, hall)
    if not hall.main:
        _lantern(book.part(hall.name + "Lantern", parent=shell), hall)
    return pivot, shell
