"""Curved, twelve-storey archive wings measured from the spring-court centre."""

from __future__ import annotations

from itertools import pairwise
from math import cos, exp, pi, sin

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    MINT,
    NAVY,
    PALE,
    TEAL,
    Book,
    Part,
    Vector,
    Y,
    Z,
    tint,
)
from joinery import SHUTTER, SILL, WINDOWS, arc_frame, wall
from south_joinery import FLOOR, LANDING, PITCH

PAPER = "f3e7d1"
HONEY = "d49d65"
JADE = "236a71"
OCEAN = "275069"
MIST = "add3d1"
OCHRE = "a86940"
CHARCOAL = "425966"
SLATE = "2c4651"
WEST = -7.45
EAST = -2.89
NAVE = (EAST, -1.481, -0.054, 2.282, 3.77, 5.188, 6.72)
STATIONS = (-11.48, -10.317, -8.967, WEST, -5.17, *NAVE, 8.18, 9.43, 10.537, 11.48)
WALK = FLOOR + 4 * PITCH
CROWN = FLOOR + 10 * PITCH
TOP = FLOOR + 12 * PITCH
BASE_PIN = Vector((1.114, LANDING, 8.092))
FRONT_PIN = Vector((1.114, LANDING, 5.079))


def front(x: float) -> Vector:
    return Vector((x, 0, 5.355 - 0.0335 * x**2 - 0.0000556 * x**4))


def rear(x: float) -> Vector:
    annexe = 0.439 * exp(-(((x - 6.039) / 2.58) ** 2))
    return Vector((x, 0, 7.997 - 0.015 * x**2 - 0.000136 * x**4 + annexe))


def bridge(x: float) -> bool:
    return WEST <= x < EAST


def plate(p: Part, a: float, b: float, y: float, thickness: float = 0.131, tone: str = PAPER) -> None:
    p.local()
    p.panel(
        [point + Y * y for point in (front(a), front(b), rear(b), rear(a))],
        (0, -thickness, 0),
        tone,
        "Corrugated",
        CORE,
        PALE,
    )


def _glazing(p: Part, w: float, base: float, seed: int, *, south: bool) -> None:
    """Laminated office bands. A few rooms have a warm paper lamp behind the window frame."""
    sill, head = base + 0.515, base + PITCH - 0.311
    if not south:
        sill += 0.143
        head -= 0.066
    h = head - sill
    c = WINDOWS[(seed * 5) % len(WINDOWS)]
    wall(p, 0, (base + sill) / 2, -0.033, w + 0.018, sill - base, 0.219, PAPER, "Card", SILL)
    wall(p, 0, (head + base + PITCH) / 2, -0.061, w + 0.016, base + PITCH - head, 0.266, CREAM, "Card", SILL)
    shade = seed % 11 in (2, 7)
    glass = tint(c, 0.133, MIST) if shade else c
    office = south and seed % 17 in (3, 11) and base > LANDING + 1
    if office:
        _lit_office(p, w, base, h, sill, head, seed)
    else:
        wall(
            p, 0, (sill + head) / 2, 0.089, w - 0.047, h, 0.054, glass, "Window" if shade else "Card", SLATE, "a1b6ad"
        )
    if not office and seed % 3 != 1:
        x = -0.467 * w
        p.face(
            [
                (x, head - 0.029, 0.081),
                (x + 0.245 * w, head - 0.029, 0.081),
                (x + 0.689 * w, sill + 0.116, 0.081),
                (x + 0.444 * w, sill + 0.116, 0.081),
            ],
            tint(c, 0.137, MIST),
            "Window" if shade else "Card",
        )
    if seed % 7 in (1, 3):
        for j in range(3):
            y = head - 0.114 * (j + 1)
            x = 0.219 * w if seed % 2 else -0.219 * w
            p.face(
                [
                    (x - 0.197 * w, y, 0.075),
                    (x + 0.197 * w, y, 0.075),
                    (x + 0.197 * w, y - 0.072, 0.075),
                    (x - 0.197 * w, y - 0.072, 0.075),
                ],
                MIST,
            )
    if shade and seed % 3 == 0:
        wall(p, w * 0.217, head - 0.406, 0.046, 0.29 * w, 0.085, 0.049, "ffd392", "Lamplight", HONEY)
    for j in (1, 2) if south and w > 1.99 else (1,):
        x = (j / 3 - 0.5) * w if south and w > 1.99 else 0
        wall(p, x, (sill + head) / 2, 0.018, 0.048, h, 0.079, SHUTTER, "Kraft", SLATE)
    wall(p, 0, head - 0.458, 0.016, w - 0.053, 0.039, 0.069, SHUTTER, "Kraft", SLATE)
    wall(p, -w / 2, (sill + head) / 2, -0.053, 0.132, h + 0.027, 0.286, CREAM, "Card", SILL)
    wall(
        p,
        0,
        base + 0.154,
        -0.253 if south else -0.194,
        w + 0.061,
        0.253,
        0.426,
        PALE if south else PAPER,
        "Corrugated",
        SILL,
        PAPER,
    )
    wall(p, 0, base + 0.245, -0.294 if south else -0.218, w + 0.069, 0.06, 0.389, CUT, "Kraft", SILL)
    wall(p, 0, base + 0.011, -0.193, w + 0.051, 0.047, 0.285, OCHRE, "Kraft", CORE)
    p.slab((0, sill - 0.018, -0.051), (w + 0.052, 0.073, 0.302), PAPER, "Card", CORE)


def _transom(p: Part, w: float, base: float, k: int) -> None:
    for j in range(4):
        x = (j - 1.5) * w / 4
        ink = ("225377", "397886", "2c637f")[(j + k) % 3]
        wall(
            p,
            x,
            base + 0.5 * PITCH,
            0.008,
            w / 4,
            PITCH,
            0.105,
            ink,
            "Window" if (k + j) % 3 else "Card",
            SLATE,
            GLASS_BACK,
        )
        p.face(
            [
                (x - 0.11 * w, base + PITCH - 0.043, -0.001),
                (x + 0.097 * w, base + PITCH - 0.043, -0.001),
                (x + 0.097 * w, base + 1.318, -0.001),
            ],
            tint(ink, 0.241, MIST),
        )
        wall(p, x - 0.125 * w, base + 0.5 * PITCH, -0.103, 0.045, PITCH, 0.174, JADE, "Card", SLATE)
    for height in (0.117, 1.024, 1.974):
        wall(p, 0, base + height, -0.071, w, 0.049, 0.125, OCEAN, "Kraft", SLATE)
    for x in (-w * 0.5, w * 0.5):
        wall(p, x, base + 0.5 * PITCH, -0.27, 0.125, PITCH, 0.453, PAPER, "Card", SILL)


GLASS_BACK = "97bfc0"


def _high_windows(p: Part, u: float, v: float, k: int) -> None:
    cut = bridge(u)
    glass_lift = u == NAVE[2]
    w, _ = arc_frame(p, front(u), front(v))
    for level in range(4 if cut else 1, 10):
        floor = FLOOR + level * PITCH
        if glass_lift:
            _transom(p, w, floor, level)
        else:
            _glazing(p, w, floor, 19 * k + level * 11 + level // 3, south=True)
    w, _ = arc_frame(p, rear(v), rear(u))
    for level in range(4 if cut else 1, 10):
        _glazing(p, w, FLOOR + level * PITCH, 8 * k + 7 * level, south=False)
    for level in range(4 if cut else 2, 10):
        plate(p, u, v, FLOOR + level * PITCH - .009)
    if not cut and not EAST <= u < NAVE[-1]:
        plate(p, u, v, LANDING - .009)
    plate(p, u, v, CROWN - .009, 0.192)


def _lantern(p: Part, u: float, v: float, k: int) -> None:
    # The light well above the western passage stays open through both clerestory levels.
    hole = bridge(u)
    base = front(u)
    end = front(v)
    w, _ = arc_frame(p, base, end)
    wall(p, 0, CROWN + 0.037, -0.286, w + 0.067, 0.311, 0.511, PALE, "Corrugated", CORE)
    wall(p, 0, TOP - 0.083, -0.548, w + 0.142, 0.196, 0.897, SLATE, "Kraft", CORE)
    wall(p, 0, TOP + 0.064, -0.579, w + 0.154, 0.129, 0.971, "657a7b", "Corrugated", SILL)
    wall(p, 0, TOP + 0.117, -0.596, w + 0.174, 0.041, 0.721, CUT, "Card", SILL)
    wall(p, -0.5 * w, CROWN + PITCH, -0.11, 0.137, 2 * PITCH, 0.325, CREAM, "Corrugated", SILL)
    p.beam((-0.5 * w, TOP - 1.34, 0.104), (-0.5 * w, TOP - 0.093, -0.481), 0.088, JADE)
    if not hole:
        wall(
            p,
            0,
            CROWN + PITCH,
            0.677,
            w + 0.012,
            2 * PITCH,
            0.108,
            OCEAN,
            "Window" if k % 5 == 2 else "Card",
            SLATE,
            MIST,
        )
        for y in (0.258, 1.163, 2.453, 3.724, 4.786):
            wall(p, 0, CROWN + y, 0.611, w, 0.067, 0.11, JADE, "Card", SLATE)
        for x in (-0.5 * w, -0.076 * w, 0.281 * w):
            wall(p, x, CROWN + PITCH, 0.541, 0.063, 2 * PITCH, 0.212, SLATE, "Card", SLATE)
        p.face(
            [
                (-w * 0.481, TOP - 0.27, 0.668),
                (-w * 0.263, TOP - 0.27, 0.668),
                (w * 0.446, TOP - 2.736, 0.668),
                (w * 0.246, TOP - 2.736, 0.668),
            ],
            "427283",
        )
        p.slab((0, CROWN + PITCH, 1.037), (w + 0.066, 0.133, 1.108), "84958f", "Card", CORE)
    # The glazed north parapet is set behind its own separated ribbon.
    w, _ = arc_frame(p, rear(v), rear(u))
    wall(p, 0, CROWN + 0.036, -0.186, w + 0.074, 0.271, 0.466, PAPER, "Card", SILL)
    wall(p, 0, TOP, -0.164, w + 0.109, 0.246, 0.781, SLATE, "Corrugated", CORE)
    wall(p, 0, TOP + 0.088, -0.21, w + 0.137, 0.059, 0.798, CREAM, "Card", SILL)
    wall(p, w * 0.472, CROWN + PITCH, -0.082, 0.16, 2 * PITCH, 0.316, SLATE, "Card", SILL)
    if not hole:
        wall(p, 0, CROWN + PITCH, 0.235, w, PITCH * 2, 0.106, SLATE, "Card", JADE)
        wall(p, 0, CROWN + PITCH, 0.187, w - 0.127, PITCH * 2 - 0.463, 0.105, "427484", "Window", MIST)
        wall(p, 0, CROWN + 1.395, 0.134, w, 0.141, 0.138, PAPER, "Card", SILL)
        wall(p, 0, CROWN + 2.838, 0.159, w, 0.071, 0.094, MIST, "Card", CORE)
        wall(p, 0, CROWN + PITCH, 0.097, 0.063, PITCH * 2, 0.152, JADE, "Card", SLATE)
    p.local()
    for j in range(2):
        x = u + (v - u) * (0.042 + 0.467 * j)
        if hole or (-0.06 <= x <= 2.3):
            continue
        a = front(x) + Z * 0.091 + Y * (TOP + 0.012)
        b = rear(x) + Y * (TOP + 0.012)
        p.beam(a, b, 0.159, "617174", "Kraft", 0.206)
        p.beam(a + Y * 0.091, b + Y * 0.091, 0.069, PAPER)
    p.beam(base + Y * (TOP - 0.413), end + Y * (TOP - 0.413), 0.041, JADE)


def _oculus(p: Part, x: float, z: float, r: float, depth: float) -> None:
    p.ring((x, TOP + 0.091, z), r, 0.231, 0.204, "778889", "Corrugated", 30, ratio=depth / r, edge=CORE)
    p.ring((x, TOP + 0.146, z), r - 0.185, 0.066, 0.077, PALE, "Card", 30, ratio=(depth - 0.185) / (r - 0.185))
    p.ring((x, TOP - 0.062, z), r - 0.257, 0.034, 0.104, GOLD, "Gold", 30, ratio=(depth - 0.257) / (r - 0.257))
    for a in range(8):
        u = cos(a * pi / 4)
        v = sin(a * pi / 4)
        p.beam(
            (x + u * r, TOP - 0.033, z + v * depth),
            (x + 1.253 * u * r, TOP - 0.055, z + 1.29 * v * depth),
            0.089,
            CHARCOAL,
        )
    p.ring((x, CROWN + 0.107, z), r * 0.799, 0.107, 0.091, TEAL, "Corrugated", 24, ratio=depth / r, edge=CORE)
    p.disc((x, CROWN + 0.058, z), r * 0.742, 0.076, MIST, "Frost", 24, depth * 0.756, SILL)
    for u in (-0.417, 0.417):
        p.beam(
            (x + u * r, CROWN + 0.089, z - 0.709 * depth), (x + u * r, CROWN + 0.089, z + 0.709 * depth), 0.052, JADE
        )


def _jamb(p: Part, a: Vector, b: Vector, high: float, *, vent: bool = False) -> None:
    w, _ = arc_frame(p, a, b)
    wall(p, 0, high * 0.5, -0.079, w + 0.084, high, 0.298, "e1cfb3", "Corrugated", CORE)
    for j in range(1, 4):
        x = (j * 0.25 - 0.5) * w
        wall(p, x, high * 0.5, -0.088, 0.019, high, 0.015, "cda883", "Kraft", SILL)
    for k in range(1, round(high / PITCH) * 2):
        wall(p, 0, k * PITCH * 0.5, -0.09, w, 0.021, 0.021, "c6a37d", "Kraft", HONEY)
    for x in (-0.47 * w, 0.47 * w):
        wall(p, x, high * 0.5, -0.116, 0.086, high, 0.169, PAPER, "Kraft", SILL)
    if vent:
        for k in range(10):
            wall(p, 0, FLOOR + (k + 0.589) * PITCH, -0.107, w * 0.341, 0.594, 0.076, OCEAN, "Card", SLATE)
            wall(p, 0, FLOOR + (k + 0.465) * PITCH, -0.169, w * 0.397, 0.076, 0.167, CUT, "Kraft", CORE)
    wall(p, 0, 0.471, -0.149, w + 0.046, 0.943, 0.331, JADE, "Kraft", SLATE)
    p.local()


def _returns(book: Book, sign: int) -> None:
    a, b = front(sign * STATIONS[-1]), rear(sign * STATIONS[-1])
    c = Vector((sign * 12.457, 0, -1.071))
    d = Vector((sign * 13.976, 0, 1.581))
    e = Vector((sign * 13.189, 0, 2.219))
    path = [a, c, d, e, b]
    if sign < 0:
        path.reverse()
    wing = book.part(f"Shoulder{sign}")
    _jamb(wing, a if sign > 0 else c, c if sign > 0 else a, CROWN + 0.079)
    _jamb(wing, d if sign > 0 else e, e if sign > 0 else d, TOP + 0.017, vent=True)
    for p, q in ((c, d), (e, b)):
        if sign < 0:
            p, q = q, p
        w, yaw = arc_frame(wing, p, q)
        for k in range(10):
            _glazing(wing, w, FLOOR + k * PITCH, 23 * sign + k * 5, south=p == c or q == c)
        for k in range(2):
            _transom(wing, w, CROWN + k * PITCH, 2 + k)
        wing.local()
        book.block((p + q) * 0.5, w, 0.337, TOP, yaw)
    for p, q in ((a, c), (d, e)):
        w, yaw = arc_frame(wing, p, q)
        book.block((p + q) * 0.5, w + 0.033, 0.379, TOP, yaw)
    for h in (FLOOR, LANDING, CROWN, CROWN + PITCH):
        wing.local()
        wing.panel([pt + Y * h for pt in path], (0, -0.161, 0), PALE, "Corrugated", CORE)
    w, _ = arc_frame(wing, c if sign < 0 else a, a if sign < 0 else c)
    for k in range(2):
        _transom(wing, w, CROWN + k * PITCH, 9 + k)
    wing.local()
    focal = (a + b + c + d + e) / 5
    for factor, h, tone in ((1.172, TOP - 0.05, SLATE), (1.231, TOP + 0.104, "5d7175"), (1.229, TOP + 0.153, PAPER)):
        wing.panel(
            [focal + factor * (pt - focal) + Y * h for pt in path],
            (0, -0.14 if tone != PAPER else -0.04, 0),
            tone,
            "Corrugated",
            CORE if tone == PAPER else CHARCOAL,
        )
    for p, q in pairwise(path):
        wing.beam(p + Y * (TOP + 0.217), q + Y * (TOP + 0.217), 0.041, CHARCOAL, "Kraft")
        wing.beam(p + Y * (TOP + 0.117), p + Y * (TOP + 0.247), 0.051, JADE)
    # The landing projects from the end wall. Concrete spandrels run uninterrupted to the top.
    fin = book.part("WesternFin" if sign < 0 else "MullionEastButtress")
    base = front(10.321 * sign)
    shift = Vector((0.602 * sign, 0, -0.549))
    start = base - shift * 0.5
    end = start + shift
    w, _ = arc_frame(fin, start if sign > 0 else end, end if sign > 0 else start)
    wall(fin, 0, CROWN * 0.5, -0.896, w + 0.324, CROWN + 0.099, 1.253, "e0c9a8", "Corrugated", SILL)
    for side in (-1, 1):
        wall(fin, side * 0.519, CROWN * 0.5, -0.949, 0.092, CROWN + 0.162, 0.111, CUT, "Kraft", SILL)
    for k in range(1, 20):
        wall(fin, 0, k * PITCH * 0.5, -0.918, w + 0.295, 0.019, 0.032, "b59474")
    wall(fin, 0, CROWN + PITCH, -0.717, w + 0.162, PITCH * 2, 0.796, OCEAN, "Card", CORE)
    for i in range(4):
        wall(fin, (i - 1.5) * 0.245, CROWN + PITCH, -0.745, 0.038, PITCH * 2, 0.122, MIST, "Card", SILL)
    fin.slab((0, TOP, -0.324), (w + 0.722, 0.223, 1.694), SLATE, "Card", CORE)
    fin.local()
    book.block(base - Vector((0.281 * sign, 0, 0.306)), 1.263, 1.219, TOP, sign * 44)


def _drum(book: Book) -> None:
    # The low cylinder beside the west tower has three paired cuts and a dark roof.
    p = book.part("WestMusicRoom")
    center = Vector((-11.893, 0, -1.991))
    high = FLOOR + 3 * PITCH
    p.disc(center + Y * high, 1.313, high, PAPER, "Corrugated", 24, edge="d8c7ac")
    for j in range(1, 9):
        p.ring(center + Y * (high * j / 9), 1.326, 0.038, 0.028, "b7997b", "Kraft", 24)
    for j in range(6):
        a = (j - 2.5) * 0.227
        d = Vector((sin(a), 0, -cos(a)))
        p.local(center + d * 1.332, (0, -a * 180 / pi, 0))
        wall(p, 0, 0.49 * high, -0.019, 0.129, high * 0.679, 0.094, SLATE, "Kraft", CORE)
        for k in range(3):
            wall(p, 0, 1.936 + k * 1.856, -0.072, 0.165, 0.061, 0.108, CREAM)
    p.local()
    p.disc(center + Y * (high + 0.049), 1.387, 0.127, CHARCOAL, "Kraft", 30, edge=SILL)
    p.ring(center + Y * (high + 0.205), 1.341, 0.119, 0.236, PALE, "Corrugated", 30, edge=CORE)
    for j in range(7):
        x = (j - 3) * 0.292
        d = (0.989**2 - x * x) ** 0.5
        p.slab((center.x + x, high + 0.066, center.z), (0.024, 0.029, 2 * d), "788d8a")
    p.slab((-11.797, high * 0.43, -0.532), (1.843, high * 0.859, 1.19), PAPER, "Corrugated", CORE)
    for k in range(3):
        book.block(center, 2.466, 1.636, high, k * 60)
    book.block((-11.797, 0, -0.532), 1.817, 1.178, high * 0.858)


def _dressed_stones(book: Book) -> None:
    for i, x in ((-3, WEST - 0.267), (4, EAST + 0.246), (6, NAVE[-1] + 0.249)):
        p = book.part(f"SandstoneRib{i}")
        c = front(x)
        bottom = FLOOR if i != 6 else 0
        width = 0.559 if i != 6 else 0.612
        wall(
            p, x, 0.5 * (CROWN + bottom), c.z - 0.54, width, CROWN - bottom + 0.144, 1.06, "e1cfb2", "Corrugated", SILL
        )
        for j in range(1, 21):
            wall(p, x, FLOOR + j * PITCH / 2, c.z - 0.551, width + 0.013, 0.024, 0.021, HONEY, "Kraft", CORE)
        wall(p, x + 0.161, 0.5 * CROWN, c.z - 0.596, 0.081, CROWN, 0.071, PALE, "Card", SILL)
        wall(p, x, CROWN + 0.136, c.z - 0.577, width + 0.091, 0.204, 1.126, PALE, "Card", CORE)
        wall(p, x, 0.381, c.z - 0.642, width + 0.039, 0.724, 1.108, TEAL, "Card", SLATE)
        book.block((x, 0, c.z - 0.054), width + 0.038, 1.129, CROWN)
    # Close the section at both sides of the travelling leaf. The narrow underside is visible when open.
    for i, x in enumerate((EAST, NAVE[-1])):
        p = book.part(f"CutSection{i}")
        a, b = front(x), rear(x)
        w, _ = arc_frame(p, a if i else b, b if i else a)
        for k in range(1, 12):
            y = FLOOR + (k + 0.5) * PITCH
            wall(p, 0, y, -0.028, w + 0.039, PITCH, 0.091, PAPER, "Corrugated", CORE)
            wall(p, 0, y - 1.183, -0.063, w + 0.037, 0.095, 0.116, CORE)
            wall(p, 0, y + 0.19, -0.072, w * 0.733, 0.717, 0.068, "56868d", "Card", JADE)
            for u in (-0.168, 0.168):
                wall(p, w * u, y + 0.193, -0.092, 0.041, 0.792, 0.128, JADE)
        p.local()


def shell(book: Book, lid: Part) -> None:
    """Make two independent fixed wings with a reversible centre section."""
    west = book.part("FlaredWings")
    left = book.part("Crown")
    east = book.part("MullionEast")
    right = book.part("MullionEastCrown")
    returned = book.part("AtriumReturn", FRONT_PIN - BASE_PIN, parent=lid)
    inner = book.part("SkyOffice", -FRONT_PIN, parent=returned)
    roof = book.part("RoofPanel", -FRONT_PIN, parent=returned)
    for k, (u, v) in enumerate(pairwise(STATIONS)):
        if u < EAST:
            facade, cap = west, left
        elif u < NAVE[-1]:
            facade, cap = inner, roof
        else:
            facade, cap = east, right
        _high_windows(facade, u, v, k)
        _lantern(cap, u, v, k)
    _oculus(left, -5.194, 5.879, 1.827, 1.637)
    _oculus(roof, 1.114, 6.679, 1.13, 1.343)
    for part, points in ((left, STATIONS[:6]), (roof, NAVE), (right, STATIONS[11:])):
        _fascia(part, points)
    _crown_balcony(left)
    _buttresses(book, returned)
    for sign in (-1, 1):
        _returns(book, sign)
    _drum(book)
    _dressed_stones(book)


def _lit_office(p: Part, w: float, base: float, h: float, sill: float, head: float, seed: int) -> None:
    # Recessed work bays have depth behind their transparent skin, even in an oblique elevation.
    wall(p, 0, (head + sill) / 2, 0.091, w - 0.051, h, 0.009, "8bbacf", "Cellophane", OCEAN, MIST)
    wall(p, 0, (head + sill) / 2, 0.667, w - 0.089, h + 0.193, 0.064, "728f91", "Window", OCEAN)
    for side in (-1, 1):
        wall(p, side * w * 0.454, (head + sill) / 2, 0.124, 0.056, h + 0.018, 0.547, "94aeab", "Kraft", CORE)
    p.slab((0, head - 0.141, 0.381), (0.691 * w, 0.073, 0.249), "ffcea1", "Lamplight", HONEY)
    p.slab((0, base + 0.803, 0.364), (0.844 * w, 0.099, 0.419), "bc8650", "Kraft", CORE)
    wall(p, -0.154 * w, base + 1.118, 0.249, w * 0.351, 0.412, 0.101, NAVY, "Card", OCEAN)
    p.slab((-0.154 * w, base + 0.877, 0.36), (0.071, 0.207, 0.114), OCEAN)
    for j, paint in enumerate((HONEY, MINT, PALE, "89412f")):
        size = 0.166 + 0.035 * ((seed + j) % 4)
        wall(p, (0.099 + 0.062 * j) * w, base + 0.844 + 0.5 * size, 0.236, 0.052 * w, size, 0.171, paint, "Book", CORE)


def _fascia(p: Part, stations: tuple[float, ...]) -> None:
    # Cover the mitres with unbroken scored strips. The front and the back remain independent.
    for edge, side in ((front, 1), (rear, -1)):
        skirt = []
        rim = []
        narrow = []
        for x in stations:
            tangent = (edge(x + 0.01) - edge(x - 0.01)).normalized()
            d = Vector((tangent.z, 0, -tangent.x)) * side
            at = edge(x) + Y * (TOP + 0.148)
            skirt.append(at + d * (0.723 if side == 1 else 0.261))
            rim.append(at - d * 0.562)
            narrow.append(at + d * (0.692 if side == 1 else 0.225))
        p.band(skirt, rim, (0, -0.167, 0), "5a747a", "Kraft", CHARCOAL)
        p.band([a + Y * 0.023 for a in skirt], [b + Y * 0.023 for b in narrow], (0, -0.063, 0), CUT, "Card", SILL)
        p.stroke([a + Y * 0.013 for a in rim], 0.061, MIST)
        # Both fixed wings already carry the joint caps at the hinge.
        for i, (a, b) in enumerate(zip(narrow, rim, strict=True)):
            if p.name == "RoofPanel" and i in (0, len(stations) - 1):
                continue
            p.beam(a + Y * 0.012, b + Y * 0.012, 0.038, SLATE)
    # The tapered rooftop fins cast their own separated shadows onto the eaves.
    for i in range(len(stations) - 1):
        x = (stations[i] + stations[i + 1]) * 0.5
        if bridge(x) or NAVE[2] < x < NAVE[3]:
            continue
        p.beam(
            front(x) + Y * (TOP + 0.092) + Z * 0.441, rear(x) + Y * (TOP + 0.092) - Z * 0.41, 0.126, "6e8b8f", "Card"
        )


def _crown_balcony(p: Part) -> None:
    for a, b in ((WEST, -5.17), (-5.17, EAST)):
        for view in (front, rear):
            u, v = view(a), view(b)
            w, _ = arc_frame(p, u, v) if view is front else arc_frame(p, v, u)
            wall(p, 0, CROWN + 0.966, 0.129, w + 0.041, 1.604, 0.106, "416879", "Window", OCEAN)
            wall(p, 0, CROWN + 1.768, 0.029, w + 0.053, 0.12, 0.258, CUT, "Card", SILL)
            for j in range(6):
                x = (j - 2.5) * w / 6
                wall(p, x, CROWN + 0.949, 0.058, 0.054, 1.548, 0.125, JADE, "Card", SLATE)
            wall(p, 0, CROWN + 1.314, 0.036, w, 0.045, 0.163, MIST)
            for side in (-1, 1):
                p.beam((side * w * 0.494, TOP - 1.045, 0.107), (side * w * 0.092, TOP - 0.117, 0.133), 0.074, "577570")
            p.local()
    for x in (-7.083, -3.237):
        p.beam(front(x) + Y * (TOP - 0.067), rear(x) + Y * (TOP - 0.067), 0.168, SLATE)


def _buttresses(book: Book, returned: Part) -> None:
    # The two flanks of the covered north crossing are broad masonry stacks in the aerial view.
    for i, x in enumerate((WEST - 0.412, EAST + 0.413, 8.215)):
        q = rear(x)
        depth = 0.561 if i != 1 else 0.416
        width = 0.871 if i != 2 else 0.706
        if i == 1:
            sections = (
                (book.part("NorthJamb"), 0, LANDING),
                (book.part("MullionNorthJamb", -FRONT_PIN, parent=returned), LANDING, TOP),
            )
        else:
            sections = ((book.part(f"MullionNorthPier{i}"), 0, TOP),)
        for p, low, high in sections:
            mid = (high + low) / 2
            p.slab((x, mid, q.z + 0.067), (width, high - low, depth + 0.394), "dbccb4", "Corrugated", "decdb2")
            z = q.z + 0.282 + depth / 2
            for j in range(24):
                y = FLOOR + j * PITCH * 0.5
                if low < y < high:
                    p.slab((x, y, z), (width + 0.012, 0.024, 0.079), "bf9f80", "Kraft", HONEY)
            for side in (-1, 1):
                p.slab((x + side * width * 0.469, mid, z), (0.063, high - low, 0.086), PALE, "Card", CORE)
            if high >= TOP:
                p.slab((x, TOP + 0.134, q.z - 0.041), (width + 0.276, 0.284, depth + 1.042), CHARCOAL, "Card", SILL)
                p.slab((x, TOP + 0.262, q.z - 0.039), (width + 0.336, 0.119, depth + 1.118), PAPER, "Corrugated", CORE)
        book.block((x, 0, q.z + 0.144), width, depth + 0.269, LANDING)
    for k, x in enumerate((-9.836, 9.917)):
        p = book.part(f"ReturnFin{k}")
        q = rear(x)
        p.slab((x, CROWN * 0.5, q.z + 0.179), (0.536, CROWN, 0.865), MIST, "Corrugated", JADE)
        for j in range(10):
            y = FLOOR + (j + 0.514) * PITCH
            wall(p, x, y, q.z + 0.616, 0.469, 1.369, 0.043, SLATE, "Window", HONEY, OCEAN)
            p.slab((x, y + 0.471, q.z + 0.687), (0.489, 0.076, 0.197), PALE, "Card", SILL)
        for u in (-0.244, 0.244):
            p.slab((x + u, CROWN * 0.5, q.z + 0.66), (0.071, CROWN, 0.149), PAPER, "Kraft", CORE)
        book.block((x, 0, q.z + 0.237), 0.597, 0.889, CROWN)
