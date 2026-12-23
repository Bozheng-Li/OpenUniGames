"""Three reaches of the teaching precinct canal and their two stepped footbridges."""

from __future__ import annotations

from itertools import pairwise
from math import ceil, cos, sin, tau
from random import Random

from bank_stock import BRASS, BRICK, FLAX, INK, IVORY, MOSS, OXIDE, PLAN, SIZE, WARM, leaf
from craft import Book, Part, Vector, X, Y, Z, tint

LEVEL = 0.067
POOL = "498cc1"
TIDE = "70bdec"
SPARK = "d7fcfa"
ORIGIN = Vector((PLAN["origins"]["YueyaLake"][0], 0, PLAN["origins"]["YueyaLake"][1]))


def _shore(p: Part, path: list[Vector]) -> None:
    # The water runs counterclockwise in plan. Intersect the adjacent offset edges.
    normals = [Y.cross(b - a).normalized() for a, b in pairwise(path)]
    miter = [normals[0], *((a + b) / (1 + a.dot(b)) for a, b in pairwise(normals)), normals[-1]]

    def row(distance: float, y: float) -> list[Vector]:
        return [q + n * distance + Y * y for q, n in zip(path, miter, strict=True)]

    for lo, hi, top, depth, c, core, stock in (
        (-0.064, -0.014, 0.074, 0.013, "93daf0", "6ebdd7", "Ripple"),
        (-0.008, 0.193, 0.152, 0.193, "407a84", "316079", "Kraft"),
        (0.009, 0.201, 0.167, 0.021, "e2a666", "b5623f", "Corrugated"),
        (-0.001, 0.209, 0.201, 0.038, "f1dcc1", "cf9b75", "Card"),
        (0.133, 0.157, 0.205, 0.007, "a2b271", "8b9c4a", "Stationery"),
    ):
        p.band(row(lo, top), row(hi, top), (0, -depth, 0), c, stock, core)
    near, far = row(0.012, 0.204), row(0.195, 0.204)
    for i, (a, b) in enumerate(pairwise(path)):
        count = ceil((b - a).length / 0.686)
        for k in range(count):
            t = (k + 0.5) / count
            p.beam(
                near[i].lerp(near[i + 1], t),
                far[i].lerp(far[i + 1], t),
                0.016,
                "bb966d",
                depth=0.009,
                normal=Y,
            )


def _water(book: Book, p: Part, low: list[Vector], high: list[Vector]) -> None:
    # Cross sections give the small strip a stable triangulation on all platforms.
    p.band(
        [v + Y * LEVEL for v in low], [v + Y * LEVEL for v in high], (0, -0.104, 0), POOL, "Ripple", "27546f"
    )
    for i, (a, b) in enumerate(pairwise(low)):
        c, d = high[i], high[i + 1]
        for bottom, top, color, t in ((0.08, 0.31, "539dd0", 0.071), (0.57, 0.91, "599dcc", 0.073)):
            u, v = bottom + 0.036 * sin(i * 1.5), top + 0.038 * cos(i * 1.31)
            p.face(
                [
                    a.lerp(c, u) + Y * t,
                    a.lerp(c, v) + Y * t,
                    b.lerp(d, top) + Y * t,
                    b.lerp(d, bottom) + Y * t,
                ],
                color,
                "Ripple",
            )
        count = ceil(max(b.x - a.x, abs(b.z - a.z) * 3, abs(d.z - c.z) * 3) / 0.61)
        for k in range(count):
            u, v = k / count, (k + 1) / count
            lo = min(a.lerp(b, u).z, a.lerp(b, v).z) - 0.16
            hi = max(c.lerp(d, u).z, c.lerp(d, v).z) + 0.16
            book.block(
                (a.lerp(b, (u + v) / 2).x, 0, (lo + hi) / 2),
                (b.x - a.x) / count + 0.002,
                hi - lo,
                2.12,
                role="Water",
            )


def _boat(p: Part, c: str) -> None:
    for side in (-1, 1):
        bow = Vector((0.372, 0.181, 0))
        aft = Vector((-0.391, 0.165, 0))
        rim = Vector((-0.004, 0.123, 0.132 * side))
        base = Vector((-0.02, -0.009, 0.061 * side))
        fore = Vector((0.196, -0.004, 0))
        rear = Vector((-0.228, -0.004, 0))
        peak = Vector((0.01, 0.325, 0.003))
        dye = c if side > 0 else tint(c, 0.21, OXIDE)
        p.panel([bow, rim, base, fore], (0, -0.014, 0.006 * side), dye, "Origami", IVORY, IVORY)
        p.panel([aft, rim, base, rear], (0, -0.014, 0.006 * side), tint(dye, 0.32), "Origami", IVORY, IVORY)
        p.panel([peak, fore, base, rear], (0, -0.009, -0.005 * side), IVORY, "Stationery", FLAX)
        for end in (bow, aft):
            p.beam(rim, end, 0.012, BRASS, "Gold")
    for sign in (-1, 1):
        p.flat(
            [(-0.55, sign * 0.179), (-0.28, sign * 0.145), (-0.23, sign * 0.164), (-0.539, sign * 0.207)],
            0.020,
            0.009,
            SPARK,
            "Ripple",
        )


def _iris(p: Part, root: Vector, rng: Random, c: str) -> None:
    for i in range(7):
        a = i * tau / 7
        outward = X * cos(a) + Z * sin(a)
        q = root + outward * 0.049
        tip = q + Y * rng.uniform(0.206, 0.474) + outward * rng.uniform(0.075, 0.178)
        leaf(p, q, tip, Y.cross(outward) * 0.033, outward * 0.023, "9bba57" if i % 2 else "52a371")
    centre = root + Y * rng.uniform(0.35, 0.48)
    p.rod(root, centre, 0.011, MOSS, "Kraft", 5)
    for i in range(6):
        a = i * tau / 6
        ray = X * cos(a) + Z * sin(a)
        tip = centre + ray * (0.116 if i % 2 else 0.069) + Y * (-0.028 if i % 2 else 0.112)
        leaf(p, centre, tip, Y.cross(ray) * 0.052, Y * 0.041, c if i % 2 else tint(c, 0.48))
    p.disc(centre + Y * 0.045, 0.035, 0.034, WARM, n=6)


def _decor(book: Book, index: int, low: list[Vector], high: list[Vector]) -> None:
    p = book.part(f"Reeds{index}")
    rng = Random(725 + index)
    for i in range(1, len(low) - 1):
        a, b = low[i], high[i]
        q = a.lerp(b, rng.uniform(0.34, 0.66)) + Y * 0.084
        if i % 3 == 1:
            width = min((b - a).length * 0.13, 0.154)
            p.ring(q, 0.317, 0.022, 0.008, TIDE, "Ripple", 16, 23, 324, width / 0.317)
            p.ring(q + Y * 0.002, 0.168, 0.016, 0.009, SPARK, "Ripple", 10, 159, 359, width / 0.317)
        else:
            for j in (-1, 1):
                half = rng.uniform(0.116, 0.235)
                v = q + Z * (0.064 * j)
                p.flat(
                    [(v.x - half, v.z), (v.x, v.z + 0.018), (v.x + half, v.z), (v.x, v.z - 0.019)],
                    v.y,
                    0.008,
                    SPARK if j > 0 else TIDE,
                    "Ripple",
                )
    for i, side in (
        ((2, 1), (4, -1), (7, 1), (8, 1), (10, -1)),
        ((2, -1), (5, 1), (8, -1), (9, -1), (12, 1)),
        ((2, 1), (5, -1)),
    )[index]:
        q = low[i].lerp(high[i], 0.11 if side < 0 else 0.89) + Y * LEVEL
        _iris(p, q, rng, ("8262cc", "ed7085", "8773c5")[index])
        for j in range(3):
            v = q + X * (0.18 + j * 0.077) + Z * (side * rng.uniform(0.038, 0.099))
            p.disc(
                (v.x, 0.125 + 0.022 * j, v.z),
                0.063 + j * 0.011,
                0.085,
                "93afab" if j % 2 else "d8b287",
                "Kraft",
                7,
                0.072,
            )
    centre = [6, 10, 4][index]
    q = low[centre].lerp(high[centre], 0.49) + Y * LEVEL
    boat = book.part(f"PaperSkiff{index}", q, (0, (5, 173, -7)[index], 0))
    _boat(boat, ("ff6b41", "f7b62d", "e45454")[index])


def _reach(book: Book, index: int, outline: list[list[float]]) -> None:
    corners = [Vector((x, 0, z)) - ORIGIN for x, z in outline]
    n = len(corners) // 2
    low, high = corners[:n], corners[: n - 1 : -1]
    p = book.part(("GinkgoReach", "TeachingReach", "CrescentReach")[index])
    _water(book, p, low, high)
    if index == 0:
        _shore(p, corners[n:] + low)
    elif index == 1:
        _shore(p, low)
        _shore(p, corners[n:])
    else:
        _shore(p, corners)
    _decor(book, index, low, high)


def _rail(p: Part, x: float, dyed: str, east: bool) -> None:
    # Paired cutouts follow the crest. The railing remains a full metre over the steps.
    trace = [
        (-1.081, 0.157),
        (-0.733, 0.261),
        (-0.395, 0.316),
        (0, 0.327),
        (0.395, 0.316),
        (0.733, 0.261),
        (1.081, 0.157),
    ]
    for level, width, dye in (
        (0.111, 0.071, dyed),
        (0.303, 0.039, BRASS),
        (0.907, 0.051, IVORY),
        (SIZE["rail"] - 0.029, 0.072, dyed),
    ):
        p.stroke([(x, h + level, z) for z, h in trace], width, dye, "Kraft", width * 1.24, Y)
    for i, (z, h) in enumerate(trace):
        if i % 3 != 0:
            p.slab((x, h + 0.52, z), (0.07, 0.826, 0.042), dyed)
            continue
        q = Vector((x, h, z))
        p.slab(q + Y * 0.481, (0.115, 1.078, 0.107), dyed, "Kraft")
        p.slab(q + Y * 0.118, (0.165, 0.184, 0.152), INK)
        p.slab(q + Y * 1.028, (0.155, 0.054, 0.154), BRASS, "Gold")
        p.slab(q + Y * 1.118, (0.12, 0.149, 0.12), WARM, "Lamplight")
        p.rod(q + Y * 1.186, q + Y * 1.261, 0.091, dyed, "Card", 4, 0.034)
    for (u, a), (v, b) in pairwise(trace):
        lo = Vector((x, a + 0.602, u))
        hi = Vector((x, b + 0.602, v))
        mid = (lo + hi) * 0.5
        if east:
            p.stroke([lo, mid + Y * 0.264, hi, mid - Y * 0.264, lo], 0.023, MOSS, "Kraft", 0.046, X)
            p.beam(mid - Y * 0.262, mid + Y * 0.262, 0.014, BRASS, "Gold", 0.025, X)
            p.rod(mid - X * 0.034, mid + X * 0.034, 0.052, BRASS, "Gold", 6)
        else:
            p.beam(lo, hi, 0.035, dyed, "Kraft", 0.045, X)
            for sign in (-1, 1):
                p.stroke([lo, mid + Y * (0.221 * sign), hi], 0.027, dyed, "Kraft", 0.048, X)


def _crossing(book: Book, index: int, bridge: dict) -> None:
    east = bool(index)
    x = bridge["x"] - ORIGIN.x
    half = bridge["clear"] / 2
    span = bridge["north"] - bridge["south"]
    z = (bridge["north"] + bridge["south"]) / 2 - ORIGIN.z
    body = book.part("JadeBridge" if east else "RussetBridge", (x, 0, z))
    dye = MOSS if east else BRICK
    width = 2 * (half + 0.142)
    # A rigid paper saddle below the treads. It ends exactly at the two abutments.
    body.slab((0, 0.052, 0), (2.82, 0.167, 1.647), INK, "Corrugated", "386079")
    for side in (-1, 1):
        body.slab((side * (half + 0.07), 0.138, 0), (0.131, 0.204, 1.76), dye, "Kraft")
        body.slab((side * (half + 0.097), 0.184, 0), (0.131, 0.035, 1.8), IVORY)
    for level, length, offset in (
        (0.101, 0.36, (span - 0.36) * 0.5),
        (0.201, 0.36, (span - 1.08) * 0.5),
        (0.302, span - 1.44, 0),
    ):
        for sign in (-1, 1) if offset else (1,):
            q = Vector((0, 0, offset * sign))
            body.slab(q + Y * (level - 0.091), (width, 0.109, length - 0.003), FLAX, "Corrugated", OXIDE)
            body.slab(q + Y * (level - 0.032), (width + 0.016, 0.047, length - 0.001), IVORY, "Card", dye)
            count = round(length / 0.117)
            for j in range(count):
                strip = q + Z * (((j + 0.5) / count - 0.5) * length)
                col = ("efd5a2", "f5dfaa", "e8c793")[j % 3] if east else ("dc9156", "eaa15d", "f0b873")[j % 3]
                body.slab(
                    strip + Y * (level - 0.006),
                    (width + 0.01, 0.012, length / count - 0.007),
                    col,
                    "Kraft",
                    OXIDE,
                )
            for side in (-1, 1):
                body.slab(
                    q + X * (side * 1.146) + Y * (level + 0.002), (0.031, 0.009, length - 0.01), BRASS, "Gold"
                )
            book.block(q, width, length + 0.002, level, role="Deck", parent=body)
    rail = book.part("JadeLights" if east else "RussetLights", parent=body)
    for side in (-1, 1):
        dx = (half + 0.092) * side
        _rail(rail, dx, dye, east)
        book.block((dx, 0, 0), 0.184, span, 1.348, role="Rail", parent=body)


def make_lake() -> None:
    book = Book("YueyaLake")
    for i, outline in enumerate(PLAN["water"]):
        _reach(book, i, outline)
    for i, bridge in enumerate(PLAN["bridges"]):
        _crossing(book, i, bridge)
    book.save()
