"""Twenty hollow leaves with matching chord endpoints and two sixteen-link drives."""

from __future__ import annotations

from math import acos, cos, degrees, radians, sin, sqrt

from craft import CORE, CUT, GOLD, Book, Part, Vector, Y, Z
from east_arena_frame import (
    BLADE,
    BONE,
    CHORD,
    INDIGO,
    JEWEL,
    LINK,
    MINT,
    SILK,
    STATIONS,
    STEEL,
    Hall,
)

FOLDED = 78
BRACES = 16
PLEATS = 20
BEARING = 0.379


def _half(index: int) -> float:
    return CHORD * sqrt(1 - ((index - PLEATS // 2) / STATIONS) ** 2)


def _leaf(p: Part, i: int) -> None:
    """Taper each skin to the scored edge. Every reinforcement stays in its own moving cell."""
    a, b = _half(i), _half(i + 1)
    c = "95d4d2" if i % 2 else "61b9c2"

    def span(x: float) -> float:
        return a + (b - a) * x / BLADE

    # The sandwich comes to a real knife edge. Adjacent sheets share that edge at every angle.
    profile = (
        (0, 0),
        (0.123, 0.019),
        (BLADE - 0.123, 0.019),
        (BLADE, 0),
        (BLADE - 0.123, -0.021),
        (0.123, -0.021),
    )
    for n, ((x, y), (u, v)) in enumerate(zip(profile, (*profile[1:], profile[0]))):
        surface = (STEEL if i % 2 else JEWEL, c, SILK, MINT, BONE, CUT)[n]
        p.face([(x, y, -span(x)), (x, y, span(x)), (u, v, span(u)), (u, v, -span(u))], surface, "Card")
    end = [(x, y, -span(x)) for x, y in profile]
    p.face(end, CORE, "Card")
    p.face([(x, y, -z) for x, y, z in reversed(end)], CORE, "Card")
    left, right = 0.157, BLADE - 0.157
    p.flat(
        [
            (left, -span(left) + 0.144),
            (right, -span(right) + 0.144),
            (right, span(right) - 0.144),
            (left, span(left) - 0.144),
        ],
        0.027,
        0.011,
        "c6e6da" if i % 2 else "a5dcd6",
        "Frost",
        BONE,
    )

    def strip(s: float, top: bool, width: float, offset: float = 0) -> None:
        near, far = 0.295, 0.083
        if top == bool(i % 2):
            near, far = far, near
        u, v = near, BLADE - far
        y = 0.031 if top else -0.034
        p.beam(
            (u, y, s * span(u) + offset),
            (v, y, s * span(v) + offset),
            width,
            SILK if top else (CORE if offset else BONE),
            "Card",
            0.028,
            Y,
        )

    for side in (-1, 1):
        strip(side, True, 0.067, -side * 0.123)
        strip(side, False, 0.061, -side * 0.123)
        x = BLADE * 0.5
        z = side * (span(x) - 0.614)
        p.flat([(x - 0.15, z), (x + 0.15, z), (x, z - side * 0.33)], 0.034, 0.021, BONE, "Origami", CORE)
        p.disc((x, 0.044, side * (span(x) - 0.327)), 0.048, 0.027, GOLD, "Gold", 8, edge=CORE)
    for j in range(-3, 4):
        strip(j * 0.233, True, 0.041)
        strip(j * 0.233, False, 0.047)
    x = BLADE * 0.5
    p.beam((x, -0.052, -span(x) + 0.19), (x, -0.052, span(x) - 0.19), 0.069, STEEL, "Card", 0.052, Y)
    for j in range(-3, 3):
        t = j * 0.233
        one, two = (0.288, BLADE - 0.288) if j % 2 else (BLADE - 0.288, 0.288)
        p.beam(
            (one, -0.033, t * span(one)),
            (two, -0.033, (t + 0.233) * span(two)),
            0.026,
            BONE,
            "Card",
            0.024,
            Y,
        )
    # The 78 degree state is the narrowest possible cell for both signs of the tilt.
    angle = radians(FOLDED if not i % 2 else -FOLDED)
    projected = [x * cos(angle) - y * sin(angle) for x, _, y in p.vertices]
    if min(projected) < -0.00001 or max(projected) > BLADE * cos(angle) + 0.00001:
        raise ValueError(f"A batten on leaf {i} crosses its neighbour")


def _arm(book: Book, parent: Part, origin: Vector, side: int, pitch: float) -> None:
    p = book.part(f"Outrigger{side}", origin, parent=parent)
    rise = sqrt(LINK**2 - pitch**2)
    beta = degrees(acos(pitch / LINK))
    p.rod((0.014 * side, -0.731, 0), (1.16 * side, -0.731, 0), 0.049, INDIGO, "Card", 8)
    for k in range(BRACES):
        theta = side * (beta if k % 2 else -beta)
        q = book.part(f"Link{side}_{k}", (side * k * pitch, -rise * (k % 2), 0), (0, 0, theta), parent=p)
        # Both strips are drilled on the same axes, with the paper hinge pin between them.
        for z in (-0.069, 0.069):
            q.beam((0, 0, z), (side * LINK, 0, z), 0.068, SILK if k % 2 else BONE, "Card", 0.047, Z)
            q.beam(
                (side * 0.103, 0, z * 1.422),
                (side * (LINK - 0.103), 0, z * 1.422),
                0.021,
                STEEL,
                "Card",
                0.021,
                Z,
            )
        q.rod((0, 0, -0.117), (0, 0, 0.117), 0.047, GOLD, "Gold", 7)
        if k == BRACES - 1:
            q.rod((side * LINK, 0, -0.127), (side * LINK, 0, 0.127), 0.053, JEWEL, "Card", 7)


def _bridge(book: Book, parent: Part, origin: Vector, hall: Hall) -> None:
    p = book.part("RidgeBridge", origin, parent=parent)
    # An open triangular truss carries the two linked carriages beneath their lowest elbow.
    for side in (-1, 1):
        z = 0.196 * side
        p.beam((-7.293, -0.739, z), (7.293, -0.739, z), 0.106, STEEL)
        for j in range(16):
            x = (j - 8) * 0.877
            p.beam((x, -0.739, z), (x + 0.4385, -1.178, 0), 0.045, BONE)
            p.beam((x + 0.4385, -1.178, 0), (x + 0.877, -0.739, z), 0.045, BONE)
        p.beam((0, -0.747, z), (0, -0.055, 0), 0.081, INDIGO)
        p.rod((0, -0.012, z), (0, -0.012, 0), 0.064, GOLD, "Gold", 8)
    p.beam((-7.122, -1.179, 0), (7.122, -1.179, 0), 0.094, SILK)
    for side in (-1, 1):
        p.beam((side * 7.049, -1.167, 0), (side * 7.111, -0.442, 0), 0.146, BONE)
        # Split the bearing around the two link tracks. The outer links have a free slot.
        start = 6 if side == 1 else 186
        q = (0, -0.178, 0)
        p.ring(
            q,
            hall.eave_x - 0.223,
            0.219,
            0.214,
            BONE,
            "Corrugated",
            30,
            start,
            start + 168,
            (hall.eave_z - 0.223) / (hall.eave_x - 0.223),
            CORE,
        )
        p.ring(
            (0, -0.151, 0),
            hall.eave_x - 0.281,
            0.104,
            0.044,
            STEEL,
            "Card",
            30,
            start,
            start + 168,
            (hall.eave_z - 0.281) / (hall.eave_x - 0.281),
            CORE,
        )
        p.slab((0, -0.116, side * 7.747), (0.242, 0.088, 0.224), JEWEL, "Card", CORE)
        p.rod((-0.114, -0.056, side * 7.738), (0.119, -0.056, side * 7.738), 0.044, GOLD, "Gold", 8)


def concertina(book: Book, pivot: Part, hall: Hall) -> None:
    origin = Vector((0, hall.crown + BEARING, 0)) - hall.pivot
    membrane = book.part("Concertina", origin, parent=pivot)
    dx, dy = BLADE * cos(radians(FOLDED)), BLADE * sin(radians(FOLDED))
    for i in range(PLEATS):
        at = ((i - PLEATS // 2) * dx, dy * (i % 2), 0)
        frame = (0, 0, -FOLDED if i % 2 else FOLDED)
        _leaf(book.part(f"Pleat{i}", at, frame, parent=membrane), i)
    for side in (-1, 1):
        _arm(book, pivot, origin, side, dx * PLEATS * 0.5 / BRACES)
    _bridge(book, pivot, origin, hall)
