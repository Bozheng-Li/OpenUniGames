"""B101 pilotis, bookmatched paving and three measured access flights."""

from __future__ import annotations

import json
from math import ceil
from pathlib import Path

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    PALE,
    RED,
    ROSE,
    TEAL,
    Book,
    P,
    Part,
    Vector,
    Y,
    turn,
)
from east_binding import CHARCOAL, RAIL, RISE, STONE, STRAW, TIDAL, H
from fixtures import bicycle, handrail
from garden import flower_bed
from joinery import PUTTY, SAND, SILL, column, wall

_SPEC = json.loads(
    (Path(__file__).resolve().parent.parent / "Assets" / "Resources" / "Measurements.json").read_text()
)
LECTURE = _SPEC["lecture"]
LANDING = _SPEC["landing"]
ANGLE = _SPEC["seminarAngle"]
CLEAR = LANDING - LECTURE
SPINE = Vector((0, LANDING, 3.996))
PAGE = Vector((0, LANDING, -3.109))
LEVELS = 4
EAVE = LANDING + H * LEVELS
BASE = 0.049
LIMESTONE, SANDSTONE, BUCKRAM = "e8d9bd", "c8a378", "38616c"
RUSSET, CELADON, WOOD = "b34429", "9dc3b3", "bd6436"
BOARD = "205650"

if LECTURE < 2.565 or CLEAR < 3.176 or not 0 < ANGLE <= 90:
    raise ValueError("Incompatible B101 clearance or fold angle")


def stair_back(width: float, run: float, rise: float):
    # The deck above the shaded arcade ends at the closed back of the stair.
    dy = rise / ceil(round(rise / RISE, 6))
    return (0, 0, run-.009), (width, rise-.411*dy, .018, 0)


def _flight(
    book: Book, name: str, foot: P, width: float, run: float, end: float, color: str, *, yaw: float = 0
) -> None:
    """Use one uninterrupted inclined proxy between the original first and last risers."""
    p = book.part(name, foot, (0, yaw, 0))
    rise = end - foot[1]
    n = ceil(round(rise / RISE, 6))
    dz, dy = run / n, rise / n
    a = width / 2
    # Full-height end cheeks close the underside, the tread carries two paper skins.
    p.panel(
        [(-a, 0, 0), (-a, rise - dy * 0.411, run), (-a, 0, run)],
        (width, 0, 0),
        SAND,
        "Corrugated",
        PUTTY,
        SAND,
    )
    for i in range(n):
        h, z = (i + 1) * dy, i * dz
        p.slab((0, h - dy * 0.502, z + 0.5 * dz), (width, dy * 1.008, dz + 0.004), PALE, "Card", SAND)
        p.slab((0, h - 0.019, z + 0.472 * dz), (width + 0.037, 0.041, dz + 0.016), color, "Card", SILL)
        p.slab((0, h - 0.031, z - 0.02), (width - 0.038, 0.022, 0.012), STRAW, "Kraft")
        for side in (-1, 1):
            p.slab((side * (a - 0.142), h + 0.004, z + 0.045), (0.142, 0.006, 0.029), TEAL, "Kraft")
    root = Vector(foot)
    rot = turn(0, yaw, 0)
    for side in (-1, 1):
        x = side * (a - 0.062)
        start = Vector((x, dy, dz * 0.427))
        finish = Vector((x, rise, run - 0.052))
        handrail(p, start, finish, 1.031, RAIL - 0.047, BUCKRAM)
        for h, w, c in ((0.589, 0.025, TEAL), (0.965, 0.029, GOLD)):
            p.beam(start + Y * h, finish + Y * h, w, c)
        edge = side * (a + 0.024)
        p.beam((edge, 0.037, 0.028), (edge, rise - 0.133, run - 0.024), 0.067, LIMESTONE)
        p.beam((edge, 0.018, 0.051), (edge, rise - 0.161, run - 0.016), 0.021, SANDSTONE)
        # The stone stringer projects beyond the handrail. Keep the inner face fixed
        # and carry the outside edge to the actual 67 mm strip at the stair cheek.
        outside = edge + side * .067 / 2
        inside = x - side * .088 / 2
        for i in range(5):
            pos = root + rot @ Vector(((inside+outside)*.5, 0, run * (i + 0.5) / 5))
            book.block(pos, abs(outside-inside), run / 5 + 0.007, rise * (i + 1) / 5 + RAIL, yaw, "Rail")
    center = root + rot @ Vector((0, 0, run / 2))
    book.block(center, width, run, 0.015, yaw, "Ramp", rise=rise)
    # Pavilion marks the lower level only. The inclined tread above remains walkable.
    back, size = stair_back(width, run, rise)
    book.part(f"Return_{name}", back, parent=p, role="Pavilion", extents=size)


def _court(book: Book) -> None:
    p = book.part("LiteratureCourt")
    plan = [
        (-7.297, -0.653),
        (-7.384, -4.285),
        (-4.85, -5.665),
        (-2.143, -6.488),
        (4.751, -5.339),
        (7.701, -3.459),
        (7.42, 0.962),
        (5.92, 2.181),
        (-4.81, 2.181),
    ]
    p.flat(plan, BASE - 0.016, 0.084, SILL, "Kraft", CORE)
    for i in range(14):
        z = -5.962 + i * 0.377
        span = min(6.983, 1.196 + (z + 6.394) * 2.69)
        p.slab(
            (0, BASE - 0.01, z),
            (span * 2, 0.026, 0.357),
            ("f9dbac", "edc796", "ffe4c9", "eec48e")[i % 4],
            "Card",
            SAND,
        )
        for sign in (-1, 1):
            u = sign * (span - 0.121)
            p.slab((u, BASE + 0.005, z), (0.053, 0.01, 0.321), STONE, "Kraft")
    # The first and last paper tread end at existing road coordinates.
    book.block((0, 0.019, -3.511), 12.826, 5.72, BASE - 0.019, role="Deck")
    for i, x in enumerate((-5.443, 3.999, 7.324)):
        q = (x, BASE, -4.003 + i * 0.243)
        flower_bed(
            book.part(f"Hibiscus{i}"),
            q,
            1.293 if i != 2 else 0.716,
            0.448,
            ("ffdf95", RED, PALE, ROSE),
            11 + i * 719,
            19,
        )
        book.block(q, 2.316 if i != 2 else 1.204, 0.773, 0.357, role="Planter")


def _cycle_bays(book: Book, p: Part) -> None:
    for side in (-1, 1):
        for j in range(3):
            q = (side * (3.122 + j * 0.391), 0.064, -2.227)
            cycle = book.part(f"WheelBay{side}_{j}", q, (0, 88 - j, 0))
            bicycle(cycle, (TEAL, "e6ad46", RED)[(j + side) % 3])
            x, y, z = q
            p.stroke(
                [
                    (x - 0.107, y, z + 0.63),
                    (x - 0.107, y + 0.487, z + 0.63),
                    (x + 0.107, y + 0.487, z + 0.63),
                    (x + 0.107, y, z + 0.63),
                ],
                0.047,
                BUCKRAM,
            )
        x = side * 3.517
        p.slab((x, 0.054, -2.182), (1.447, 0.063, 1.951), STONE, "Kraft", SILL)
        p.slab((x, 0.097, -1.327), (1.427, 0.113, 0.096), BUCKRAM, "Card", CORE)
        book.block((x, BASE, -2.182), 1.437, 1.933, 1.016, role="Rail")
        p.slab((x, LECTURE - 0.311, -2.817), (1.348, 0.177, 0.066), BUCKRAM, "Card", CORE)
        for j in range(3):
            wall(p, x - 0.419 + 0.424 * j, LECTURE - 0.329, -2.861, 0.307, 0.047, 0.024, GOLD, "Kraft")
    # Bands at the two ends lead people through the shaded pilotis.
    for x in (-4.972, 6.598):
        for j in range(6):
            z = -0.714 + 0.364 * j
            p.flat(
                [(x - 0.086, z), (x, z - 0.097), (x + 0.086, z), (x, z + 0.097)],
                0.068,
                0.024,
                TIDAL,
                "Kraft",
                SILL,
            )


def _pilotis(book: Book) -> None:
    p = book.part("Pilotis")
    for x in (-4.727, -2.488, 2.498, 4.724, 6.156):
        for z in (-2.783, 1.414, 3.548):
            column(p, (x, 0.039, z), LECTURE - 0.235, 0.276, LIMESTONE, False)
            book.block((x, 0.034, z), 0.361, 0.361, LECTURE - 0.219, role="Trunk")
        p.slab((x, LECTURE - 0.202, 0.437), (0.443, 0.082, 7.136), SAND, "Corrugated", CORE)
        p.slab((x, LECTURE - 0.243, 0.437), (0.242, 0.029, 7.113), CUT, "Card", SILL)
    p.slab((0.81, LECTURE - 0.126, 0.437), (11.722, 0.137, 7.236), PALE, "Corrugated", CORE, CUT)
    p.slab((0.81, LECTURE - 0.038, 0.437), (11.807, 0.049, 7.277), CREAM, "Card", LIMESTONE)
    book.block((0.81, LECTURE - 0.195, 0.437), 11.737, 7.244, 0.195, role="Deck")
    for z in (-2.118, -0.812, 0.494, 1.8, 3.106):
        p.slab((0.813, LECTURE - 0.199, z), (11.275, 0.036, 0.082), SANDSTONE, "Kraft", CORE)
    for x in (-3.691, 0.089, 3.613, 5.475):
        for z in (-1.618, 0.955, 2.862):
            p.slab((x, LECTURE - 0.213, z), (1.544, 0.047, 0.264), CHARCOAL, "Card", CORE)
            p.slab((x, LECTURE - 0.237, z), (1.398, 0.017, 0.159), CUT, "Lamplight")
    _cycle_bays(book, p)


def _balcony(book: Book) -> None:
    p = book.part("SecondFloor")
    p.slab((0.821, LANDING - 0.111, 3.233), (11.693, 0.157, 1.607), CREAM, "Corrugated", CORE, PALE)
    p.slab((0.821, LANDING - 0.017, 3.233), (11.738, 0.036, 1.623), PALE, "Card", SILL)
    book.block((0.821, LANDING - 0.184, 3.233), 11.686, 1.608, 0.184, role="Deck")
    rails = [
        ((-4.937, 2.478), (4.578, 2.478)),
        ((-4.937, 3.978), (6.603, 3.978)),
        ((-4.98, 2.487), (-4.98, 3.953)),
        ((6.567, 2.455), (6.567, 3.974)),
    ]
    for (x, z), (xx, zz) in rails:
        handrail(p, (x, LANDING, z), (xx, LANDING, zz), 1.172, RAIL - 0.055, BUCKRAM)
        p.beam((x, LANDING + 0.548, z), (xx, LANDING + 0.548, zz), 0.032, TEAL)
        book.block(
            ((x + xx) * 0.5, LANDING, (z + zz) * 0.5),
            abs(x - xx) + 0.063,
            abs(z - zz) + 0.062,
            RAIL,
            role="Rail",
        )
    for z in (3.829, 3.135, 2.614):
        p.slab((0.821, LANDING + 0.006, z), (11.301, 0.011, 0.037), SANDSTONE, "Kraft", SANDSTONE)
    for k in range(13):
        x = -4.297 + k * 0.815
        p.slab((x, LANDING + 0.004, 3.251), (0.022, 0.009, 1.297), SILL, "Kraft")


def entrance(book: Book) -> None:
    _court(book)
    _pilotis(book)
    _flight(book, "WestFlight", (-7.863, 0.037, -0.4), 1.697, 2.887, LECTURE, PALE, yaw=90)
    _flight(book, "SouthFlight", (0, BASE, -6.362), 2.617, 3.225, LECTURE, CUT)
    _flight(book, "StudioStair", (5.57, LECTURE, -1.609), 1.644, 4.061, LANDING, CREAM)
    _balcony(book)
