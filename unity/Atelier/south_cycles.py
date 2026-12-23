"""Five different commuter frames underneath a ribbed translucent bicycle shelter."""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from math import cos, pi, sin, tau

from craft import CORE, CREAM, CUT, GOLD, INK, SHADOW, Part, Vector, X, Y, Z
from south_street_stock import BICYCLE, BLUE, WOOD, eye, mat, rect, silhouette, tube

TYRE, RIM, CHROME = "262033", "b6d5d1", "d8e5ca"
PITCH = 0.849


@dataclass(frozen=True, slots=True)
class Frame:
    paint: str
    radius: float
    length: float
    saddle: float
    handle: float
    tube: float
    yaw: float
    offset: float
    basket: bool = False
    rack: bool = False
    folded: bool = False
    drop: bool = False


RIDES = (
    Frame("f8b224", 0.299, 0.962, 0.902, 1.084, 0.348, 57, -0.015, basket=True),
    Frame("37b1ce", 0.335, 1, 0.935, 1.125, 0.514, 61, 0.038, rack=True),
    Frame("d73d36", 0.271, 0.836, 0.837, 0.999, 0.482, 63, -0.091, folded=True),
    Frame("20567a", 0.339, 1, 1.018, 0.945, 0.857, 58, 0.023, drop=True),
    Frame("55b99a", 0.305, 0.968, 0.947, 1.133, 0.387, 66, 0.088, basket=True, rack=True),
)


def _rim(p: Part, hub: Vector, r: float, n: int, z: float) -> list[Vector]:
    return [hub + Vector((r * cos(a * tau / n), r * sin(a * tau / n), z)) for a in range(n)]


def _band(p: Part, outer: list[Vector], inner: list[Vector], dye: str) -> None:
    for i, b in enumerate(outer):
        p.face([outer[i - 1], b, inner[i], inner[i - 1]], dye)


def _wheel(p: Part, x: float, r: float, paint: str, far: bool, guard: bool) -> Vector:
    hub = Vector((x, r + 0.018, 0))
    n = 12 if far else 20
    if far:
        outer = _rim(p, hub, r, n, 0)
        inner = _rim(p, hub, r - 0.066, n, 0)
        _band(p, outer, inner, TYRE)
        for i, a in enumerate(outer):
            b = outer[i - 1]
            p.face([a + Z * 0.028, b + Z * 0.028, b - Z * 0.028, a - Z * 0.028], TYRE)
        for k in range(0, n, 3):
            arm = (inner[k] - hub).cross(Z).normalized() * 0.043
            p.face([hub - arm, inner[k], hub + arm], RIM)
        return hub
    _band(p, _rim(p, hub, r, n, -0.026), _rim(p, hub, r, n, 0.026), TYRE)
    for d in (-1, 1):
        outer = _rim(p, hub, r, n, 0.026 * d)
        rim = _rim(p, hub, r - 0.038, n, 0.026 * d)
        inner = _rim(p, hub, r - 0.052, n, 0.013 * d)
        _band(p, outer, rim, TYRE)
        _band(p, rim, inner, RIM)
        eye(p, hub + Z * d * 0.054, 0.042, 0.042, GOLD, 8)
        for k in range(0, n, 2):
            side = (inner[k] - hub).cross(Z).normalized() * 0.0052
            base = hub + Z * d * 0.034 + side * (2.25 * d)
            tip = inner[(k + d) % n]
            p.face([base - side, base + side, tip + side * 0.58, tip - side * 0.58], CHROME)
    p.rod(hub - Z * 0.052, hub + Z * 0.052, 0.039, BLUE[1], n=6)
    if guard:
        angles = [pi * (0.328 + i * 0.064) for i in range(10)]
        lip = [hub + (X * cos(a) + Y * sin(a)) * (r + 0.047) for a in angles]
        _band_open(p, [t - Z * 0.038 for t in lip], [t + Z * 0.038 for t in lip], paint)
        for d in (-1, 1):
            end = lip[-1] + Z * d * 0.038
            tube(p, hub + Z * d * 0.044, end, 0.012, BLUE[0])
    return hub


def _band_open(p: Part, a: list[Vector], b: list[Vector], color: str) -> None:
    for i in range(1, len(a)):
        p.face([a[i - 1], a[i], b[i], b[i - 1]], color)


def _basket(p: Part, post: Vector, color: str, far: bool) -> None:
    center = Vector((post.x + 0.231, post.y - 0.273, 0))

    def loop(h: float) -> list[Vector]:
        x = 0.119 + h * 0.248
        z = 0.128 + h * 0.226
        return [center + Vector((a * x, h, b * z)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]

    base = loop(0)
    top = loop(0.202)
    p.face(base, WOOD[1], "Kraft")
    for j, b in enumerate(base):
        dye = WOOD[4 - j % 2]
        p.face([base[j - 1], b, top[j], top[j - 1]], dye, "Kraft")
        if far:
            continue
        for k in range(1, 5):
            a = base[j - 1].lerp(b, k * 0.2)
            d = top[j - 1].lerp(top[j], k * 0.2)
            direction = Vector((d.x - center.x, 0, d.z)).normalized() * 0.004
            stripe = (b - base[j - 1]).normalized() * 0.008
            p.face(
                [a - stripe + direction, a + stripe + direction, d + stripe + direction, d - stripe + direction],
                WOOD[2],
                "Kraft",
            )
        tube(p, top[j - 1], top[j], 0.023, CUT, "Kraft")
        for y in (0.041, 0.107, 0.163):
            q = loop(y)
            tube(p, q[j - 1], q[j], 0.012, CORE, "Kraft")
    if far:
        return
    tube(p, post - Y * 0.115, center - X * 0.119 + Y * 0.153, 0.036, BLUE[0])
    p.slab(center + Y * 0.135, (0.183, 0.204, 0.077), color, "Card", CUT)
    p.slab(center + Y * 0.126 + Z * 0.071, (0.139, 0.209, 0.048), CREAM, "Card", CORE)


def _drive(p: Part, back: Vector, axle: Vector) -> None:
    for side in (-1, 1):
        guide = axle + Z * (0.093 * side)
        tip = guide + X * (0.072 * side) + Y * (0.117 * side)
        tube(p, guide, tip, 0.022, CHROME)
        p.slab(tip + Z * (0.055 * side), (0.092, 0.025, 0.117), INK, "Card", WOOD[2])
    p.oval(axle - Z * 0.091, 0.092, 0.092, 0.039, BLUE[0], n=12, edge=RIM)
    eye(p, axle - Z * 0.093, 0.064, 0.064, CUT, 10)
    eye(p, axle - Z * 0.096, 0.031, 0.031, INK, 8)
    for sign in (-1, 1):
        tube(p, back + Y * sign * 0.042 - Z * 0.071, axle + Y * sign * 0.085 - Z * 0.071, 0.012, INK)
    tube(p, axle - X * 0.023 + Z * 0.051, Vector((-0.212, 0.021, 0.159)), 0.026, BLUE[0])


def _frame(p: Part, f: Frame, far: bool) -> None:
    strut = silhouette if far else tube
    step = (BICYCLE * f.length) * 0.5 - f.radius
    back = _wheel(p, -step, f.radius, f.paint, far, not f.drop)
    front = _wheel(p, step, f.radius, f.paint, far, not f.drop)
    neck = Vector((step - 0.138, f.handle - 0.225, 0))
    post = neck - X * 0.043 + Y * 0.224
    axle = Vector((-0.052, 0.313 if f.folded else 0.352, 0))
    saddle = Vector((-0.19, f.saddle - 0.037, 0))
    collar = saddle.lerp(axle, 0.285)
    pedal = axle.lerp(saddle, (f.tube - axle.y) / (saddle.y - axle.y))
    bends = [collar, neck] if f.drop else [pedal, neck - Y * 0.044]
    if f.folded:
        bends.insert(1, Vector((0.171, 0.508, 0)))
    elif f.basket:
        bends.insert(1, Vector((0.102, f.tube + 0.013, 0)))
    for start, end in itertools.pairwise(bends):
        strut(p, start, end, 0.074 if not f.drop else 0.049, f.paint)
    strut(p, axle, neck, 0.05, f.paint)
    strut(p, saddle, axle, 0.051, f.paint)
    strut(p, neck, post, 0.045, RIM)
    strut(p, front, neck, 0.049, BLUE[0])
    strut(p, axle, back, 0.032, f.paint)
    strut(p, back, collar, 0.031, f.paint)
    seat = saddle - X * 0.014 + Y * 0.021
    if far:
        p.slab(seat, (0.259, 0.067, 0.153), SHADOW, "Kraft")
        strut(p, post - Z * 0.274, post + Z * 0.274, 0.057, BLUE[0])
    else:
        p.flat(
            [
                (seat.x + x, z)
                for x, z in [
                    (-0.129, -0.065),
                    (-0.048, -0.09),
                    (0.073, -0.051),
                    (0.147, -0.023),
                    (0.144, 0.034),
                    (-0.023, 0.087),
                    (-0.134, 0.071),
                ]
            ],
            seat.y + 0.029,
            0.052,
            WOOD[1],
            "Kraft",
            WOOD[0],
        )
        for s in (-1, 1):
            a = post + Z * s * 0.191
            b = a - X * (0.064 if not f.drop else -0.047) + Z * s * 0.083 + Y * 0.037
            tube(p, post, a, 0.033, RIM)
            tube(p, a, b, 0.039, BLUE[0])
            if f.drop:
                c = b - Y * 0.132 + X * 0.02
                tube(p, b, c, 0.038, "dd5143")
                tube(p, c, c - X * 0.104, 0.037, BLUE[0])
            else:
                tube(p, b, b - X * 0.105, 0.049, SHADOW)
            tube(p, neck + Z * s * 0.026, front + Z * s * 0.047, 0.031, f.paint)
        p.rod(post + Z * 0.081, post + Z * 0.081 + Y * 0.054, 0.035, GOLD, n=6, top=0.019)
        p.rod(neck + X * 0.018 + Y * 0.017, neck + X * 0.086 + Y * 0.017, 0.041, CUT, n=8, top=0.051)
        _drive(p, back, axle)
        if f.folded:
            p.oval((0.162, 0.514, -0.048), 0.054, 0.054, 0.096, BLUE[0], n=8)
            eye(p, (0.162, 0.514, -0.05), 0.029, 0.029, GOLD, 8)
            p.slab((0.139, 0.443, -0.067), (0.099, 0.028, 0.018), RIM)
        if f.drop:
            top = Vector((0.061, 0.574, 0.002))
            p.rod(axle.lerp(neck, 0.164), top, 0.041, CREAM, n=6)
            p.rod(top, top + Y * 0.027, 0.025, f.paint, n=6)
    if f.rack:
        q = back + Y * (f.radius + 0.097)
        p.slab(q, (0.415, 0.032, 0.181), BLUE[0], "Card", RIM)
        for s in (-1, 1):
            strut(p, q + X * 0.163 + Z * s * 0.071, back + Z * s * 0.057, 0.023, RIM)
        if not far:
            for i in range(5):
                p.slab(q + X * (i - 2) * 0.077 + Y * 0.021, (0.025, 0.012, 0.183), RIM)
            p.slab(q - X * 0.206, (0.026, 0.057, 0.087), "e13636")
    if f.basket:
        _basket(p, post, f.paint, far)


def _roof(p: Part, far: bool) -> None:
    def arch(k: float) -> tuple[float, float]:
        return (2.228 + 0.386 * sin(pi * k) + 0.106 * (1 - k), 2.413 * (k - 0.5))

    n = 5 if far else 12
    span = 2.417
    profile = [arch(i / n) for i in range(n + 1)]
    for i in range(1, n + 1):
        a, b = profile[i - 1 : i + 1]
        p.face(
            [(-span, *a), (-span, *b), (span, *b), (span, *a)], ("a1d8dc", "bae3d6", "91c7d2")[(i + 2) % 3], "Frost"
        )
    for x in (-span, span):
        above = [Vector((x, y + 0.014, z)) for y, z in profile]
        below = [v - Y * 0.097 for v in above]
        if far:
            _band_open(p, above, below, BLUE[2])
        else:
            p.band(above, below, (-0.064 if x > 0 else 0.064, 0, 0), BLUE[1], "Card", BLUE[4])
    for y, z in (profile[0], profile[-1]):
        p.slab((0, y - 0.052, z), (2 * span, 0.121, 0.083), BLUE[2], "Card", BLUE[0])
        if not far:
            p.slab((0, y + 0.011, z), (2 * span, 0.028, 0.091), BLUE[4])
            p.slab((0, y - 0.083, z * 1.035), (2 * span, 0.027, 0.014), CUT)
    if far:
        for i in range(-2, 3):
            start = [Vector((i * PITCH - 0.031, y + 0.009, z)) for y, z in profile]
            _band_open(p, start, [v + X * 0.062 for v in start], BLUE[4])
        return
    for i in range(-2, 3):
        x = PITCH * i
        above = [Vector((x - 0.021, y + 0.018, z)) for y, z in profile]
        _band_open(p, above, [v + X * 0.042 for v in above], BLUE[4])
        for offset in (-0.311, -0.175, 0.165, 0.312):
            seam = [v + X * offset - Y * 0.011 for v in above]
            _band_open(p, seam, [v + X * 0.019 for v in seam], CREAM)
        rib = [Vector((x - 0.018, y - 0.006, z)) for y, z in profile]
        p.band(rib, [q - Y * 0.044 for q in rib], (0.036, 0, 0), BLUE[0], "Card", BLUE[2])
    for i in (2, 6, 10):
        y, z = profile[i]
        p.slab((0, y - 0.068, z), (2 * span, 0.048, 0.058), BLUE[0])


def _placard(p: Part) -> None:
    p.local((0, 1.997, -1.172))
    p.cut(
        [
            (-0.377, 0.146),
            (0.377, 0.146),
            (0.394, 0.119),
            (0.394, -0.111),
            (0.367, -0.144),
            (-0.375, -0.144),
            (-0.394, -0.106),
            (-0.394, 0.124),
        ],
        -0.018,
        0.036,
        BLUE[0],
        "Card",
        BLUE[3],
    )
    for s in (-1, 1):
        x = s * 0.106
        wheel = Vector((x, -0.039, -0.022))
        _band(p, _rim(p, wheel, 0.062, 12, 0), _rim(p, wheel, 0.049, 12, 0), CREAM)
        tube(p, (s * 0.317, 0.131, 0), (s * 0.317, 0.337, 0), 0.022, BLUE[0])
        for j in range(3):
            x0 = s * (0.225 + j * 0.041)
            p.face(
                [
                    (x0, -0.078, -0.021),
                    (x0 + s * 0.024, -0.078, -0.021),
                    (x0 + s * 0.037, 0.077, -0.021),
                    (x0 + s * 0.014, 0.077, -0.021),
                ],
                GOLD,
            )
    for a, b in (
        ((-0.106, -0.039), (-0.03, 0.063)),
        ((-0.106, -0.039), (0.002, -0.04)),
        ((-0.03, 0.063), (0.002, -0.04)),
        ((0.002, -0.04), (0.059, 0.048)),
        ((0.059, 0.048), (-0.039, 0.048)),
        ((0.106, -0.039), (0.049, 0.087)),
    ):
        tube(p, (*a, -0.023), (*b, -0.023), 0.013, CUT)
    p.local()


def _stand(p: Part, far: bool) -> None:
    strut = silhouette if far else tube
    if far:
        mat(p, 0, 0.016, 0, 4.69, 2.253, "b3b6a4")
    else:
        p.slab((0, 0.003, 0), (4.69, 0.031, 2.253), "a9b9b4", "Card", "879d9b")
    for x in (-2.274, 2.274):
        for z in (-0.913, 0.913):
            p.slab((x, 1.211, z), (0.108, 2.423, 0.108), BLUE[1], "Card", BLUE[0])
            if far:
                continue
            p.slab((x, 0.117, z), (0.183, 0.234, 0.183), BLUE[3], "Card", BLUE[1])
            p.slab((x, 0.021, z), (0.234, 0.046, 0.234), BLUE[0])
            p.slab((x, 0.954, z), (0.123, 0.037, 0.121), GOLD)
            p.slab((x, 1.034, z), (0.123, 0.037, 0.121), CUT)
            tube(p, (x, 1.924, z), (x, 2.565, z * 0.412), 0.061, BLUE[2])
            tube(p, (x, 1.871, z), (x * 0.807, 2.371, z), 0.055, BLUE[2])
        strut(p, (x, 0.617, -0.913), (x, 0.617, 0.913), 0.062, BLUE[0])
        if not far:
            strut(p, (x, 0.259, -0.913), (x, 0.259, 0.913), 0.038, BLUE[2])
            strut(p, (x, 2.369, -0.913), (x, 2.369, 0.913), 0.062, BLUE[2])
    for y in (0.184, 0.619):
        strut(p, (-2.274, y, 0.913), (2.274, y, 0.913), 0.057, BLUE[0])
    if not far:
        for i in range(6):
            x = PITCH * (i - 2.5)
            mat(p, x, 0.02, 0.012, 0.027, 2.097, "fff2c8")
            for j in range(3):
                mat(p, x, 0.021, -0.924 - j * 0.056, 0.068, 0.031, GOLD)
    for index, ride in enumerate(RIDES):
        x = (index - 2) * PITCH
        if not far:
            mat(p, x, 0.02, -1.059, 0.756, 0.038, CUT)
            mat(p, x, 0.02, 0.996, 0.769, 0.089, ride.paint)
            p.slab((x, 0.061, 0.849), (0.625, 0.085, 0.063), BLUE[2])
        p.local((x, 0, ride.offset), (0, ride.yaw, 0))
        _frame(p, ride, far)
        p.local()
    if far:
        p.local((0, 1.997, -1.172))
        rect(p, 0, 0, 0, 0.787, 0.287, BLUE[0])
        for sign in (-1, 1):
            rect(p, sign * 0.317, 0.219, 0.01, 0.023, 0.232, BLUE[0])
            wheel = Vector((sign * 0.107, -0.023, -0.008))
            _band(p, _rim(p, wheel, 0.072, 7, 0), _rim(p, wheel, 0.045, 7, 0), CREAM)
            rect(p, sign * 0.273, 0, -0.008, 0.083, 0.143, GOLD)
        rect(p, 0, 0.039, -0.007, 0.205, 0.035, CUT)
        p.local()
    else:
        _placard(p)


def shelter(near: Part, far: Part) -> None:
    for sheet, reduced in ((near, False), (far, True)):
        _roof(sheet, reduced)
        _stand(sheet, reduced)
