"""Climbing vine, timber seat and a perforated trellis for two readers."""

from __future__ import annotations

from math import cos, sin

from craft import Part, Vector, X, Y, Z
from south_foliage import BARK, FRESH, MYRTLE, Plant, leaf, polar, strip
from south_street_stock import CHAIR, WOOD, eye, silhouette, tube

PINE = "376457"
DARK = "204640"
POST = 1.117
SEAT_Z = -0.112
SEAT_X = 0.491


def _joinery(p: Part, far: bool) -> None:
    strut = silhouette if far else tube
    for s in (-1, 1):
        x = s * POST
        p.slab((x, 1.137, 0.312), (0.108, 2.274, 0.113), PINE, "Kraft", DARK)
        if not far:
            p.slab((x, 0.104, 0.312), (0.177, 0.208, 0.168), DARK, "Kraft", PINE)
            p.slab((x, 2.154, 0.312), (0.141, 0.101, 0.145), WOOD[4], "Kraft", WOOD[1])
            p.slab((x, 2.273, 0.312), (0.174, 0.081, 0.172), PINE, "Kraft", DARK)
            p.rod((x, 2.312, 0.312), (x, 2.393, 0.312), 0.088, WOOD[4], "Kraft", n=4, top=0)
            strut(p, (x, 1.833, 0.306), (x, 2.197, -0.214), 0.052, PINE, "Kraft")
        u = s * 0.898
        for z in (-0.346, 0.103):
            strut(p, (u, 0.006, z), (u, CHAIR - 0.032, z * 0.882), 0.082, DARK, "Kraft")
        strut(p, (u, 0.394, -0.391), (u, 0.394, 0.25), 0.073, PINE, "Kraft")
        if far:
            strut(p, (u, 0.392, 0.138), (u, 1.069, 0.239), 0.067, PINE, "Kraft")
            strut(p, (u, CHAIR, -0.284), (u, 0.706, -0.283), 0.048, PINE, "Kraft")
            strut(p, (u, 0.692, -0.282), (u, 0.753, 0.238), 0.071, WOOD[4], "Kraft")
            continue
        for z in (-0.346, 0.103):
            p.slab((u, 0.024, z), (0.139, 0.048, 0.116), PINE, "Kraft")
        tube(p, (u, 0.266, -0.311), (u, 0.378, 0.037), 0.054, PINE, "Kraft")
        tube(p, (u, 0.304, 0.071), (u, 0.443, 0.297), 0.062, PINE, "Kraft")
        tube(p, (u, CHAIR, -0.284), (u, 0.706, -0.283), 0.048, PINE, "Kraft")
        tube(p, (u, 0.692, -0.282), (u, 0.753, 0.238), 0.071, WOOD[4], "Kraft")
        tube(p, (u, 0.392, 0.138), (u, 1.069, 0.239), 0.067, PINE, "Kraft")
    if far:
        p.slab((0, CHAIR - 0.036, SEAT_Z), (2.096, 0.072, 0.578), WOOD[3], "Kraft", WOOD[1])
        p.face(
            [(-1.043, 0.572, 0.16), (1.043, 0.572, 0.16), (1.043, 1.012, 0.216), (-1.043, 1.012, 0.216)],
            WOOD[3],
            "Kraft",
        )
    else:
        for j in range(5):
            z = SEAT_Z + (j - 2) * 0.114
            p.slab((0, CHAIR - 0.025, z), (2.094, 0.05, 0.104), WOOD[(j + 1) % 3 + 3], "Kraft", WOOD[1])
            for s in (-1, 1):
                p.disc((s * 0.904, CHAIR + 0.004, z), 0.014, 0.007, WOOD[1], "Kraft", n=5)
        for j in range(4):
            y = 0.557 + j * 0.121
            z = 0.128 + j * 0.019
            p.panel(
                [(-1.036, y, z), (1.036, y, z), (1.036, y + 0.106, z + 0.016), (-1.036, y + 0.106, z + 0.016)],
                (0, 0, 0.041),
                WOOD[3 + j % 3],
                "Kraft",
                WOOD[1],
            )
            for s in (-1, 1):
                eye(p, (s * 0.897, y + 0.046, z + 0.004), 0.016, 0.016, WOOD[1], 6, "Kraft")
        p.slab((0, 0.251, 0.132), (1.822, 0.067, 0.046), PINE, "Kraft")
    for y in (0.411, 1.037, 2.101):
        strut(p, (-POST, y, 0.312), (POST, y, 0.312), 0.066, PINE, "Kraft")
    for sign in (-1, 1):
        for i in range(-4, 5, 2 if far else 1):
            offset = 0.394 * i
            t0 = max(-0.527, -1.099 - offset)
            t1 = min(0.527, 1.099 - offset)
            if t0 >= t1:
                continue
            z = 0.315 + sign * 0.022
            a = (offset + t0, 1.571 + sign * t0, z)
            b = (offset + t1, 1.571 + sign * t1, z)
            strut(p, a, b, 0.032 if not far else 0.046, WOOD[3] if sign > 0 else WOOD[2], "Kraft")
    for x in (-POST, POST):
        strut(p, (x, 2.189, -0.466), (x, 2.189, 0.486), 0.088, PINE, "Kraft")
    for i in range(0, 7, 2 if far else 1):
        z = 0.472 - 0.151 * i
        p.slab((0, 2.237, z), (2.518, 0.046, 0.073 if not far else 0.13), WOOD[i % 2 + 3], "Kraft", WOOD[1])


def _leaf(t: Plant, q: Vector, axis: Vector, n: Vector, r: float, seed: int, base: Vector | None = None) -> None:
    color = (MYRTLE if seed % 4 else FRESH)[1 + seed % 5]
    end = q + axis.normalized() * r
    side = axis.cross(n).normalized() * r * 0.308
    leaf(t.near, q, end, n, r * 0.372, color, style="oval", vein=seed % 3 != 0, seed=seed)
    center = q.lerp(end, 0.536) + n.normalized() * r * 0.092
    t.far.face([q if base is None else base, center + side, end, center - side], color, "Leaf")


def _raceme(t: Plant, q: Vector, j: int) -> None:
    t.wood([q, q - Y * 0.264], [0.013, 0.006], sides=3, distant=False)
    shades = ("713c83", "81469e", "a56cca", "cfa1de", "eac5ee")
    for k in range(7):
        start = q - Y * (0.021 + 0.036 * k)
        d = polar(j + k * 2.396)
        radius = 0.071 - k * 0.0054
        end = start + (d * 0.775 - Y) * radius
        tip = end - Y * 0.019
        side = d.cross(Y) * radius * 0.687
        bend = start.lerp(end, 0.599) + Y * 0.032
        t.near.face([start, bend, end + side], shades[k % 4 + 1], "Origami")
        t.near.face([start, end - side, bend], shades[k % 4], "Origami")
        t.near.face([bend, end + side, tip], shades[k % 3 + 1], "Origami")
        t.near.face([bend, tip, end - side], shades[k % 3 + 2], "Origami")
    tip = q - Y * 0.311
    for d in (X, Z):
        t.far.face([q, q + d * 0.071 - Y * 0.082, tip, q - d * 0.062 - Y * 0.078], shades[j % 3 + 1], "Origami")


def _vine(t: Plant, sign: int) -> None:
    points = []
    for i in range(16):
        a = 0.982 * i + sign * 0.63
        q = Vector((POST * sign, 0.021 + i * 0.145, 0.321)) + polar(a) * (0.079 + 0.019 * cos(a))
        points.append(q)
    points += [Vector((POST * sign, 2.292, 0.288))]
    for j in range(1, 14):
        x = sign * (POST - j * 0.101)
        z = 0.407 - 0.052 * j + 0.176 * sin(j * 0.791 + 0.683 * sign)
        points.append(Vector((x, 2.308 + 0.052 * sin(j + sign), z)))
    radii = [0.029 * (1 - 0.689 * j / len(points)) for j in range(len(points))]
    t.wood(points, radii, sides=4)
    for j, q in enumerate(points):
        if j < 5 and j % 2:
            continue
        a = j * 2.44 + sign * 0.843
        if j <= 15:
            out = Vector((sign * (0.539 + 0.369 * cos(a)), 0.222 + 0.555 * cos(1.736 * j), sin(a)))
        else:
            out = Vector((0.377 * sin(a), 0.361 + 0.493 * cos(a), 0.959 if j % 2 else -0.969))
        n = (Y - Z * 0.413 + sign * X * 0.381).normalized()
        base = q + out * 0.083
        strip(t.near, q, base, 0.013, 0.008, WOOD[2])
        for k in (-1, 1):
            direction = out + k * 0.731 * out.cross(n) + Y * (0.275 + k * 0.262)
            _leaf(t, base, direction, n, 0.256 + 0.068 * cos(j * 0.742 + k), j + sign * 3 + k * 5, q)
        if j > 16 and j % 3 == 2:
            d = Vector((q.x, 2.279, -0.486 + 0.036 * cos(j * 0.427)))
            support = q.lerp(d, 0.54) + Y * 0.051 - X * (0.107 * sign)
            t.wood([q, support, d], [0.017, 0.013, 0.008], sides=3)
            for k in (-1, 1):
                outward = Vector((sign * k * 0.572, 0.216, -0.478))
                _leaf(t, support, outward, Y - X * 0.324, 0.286, j * 3 + k + sign)
            _raceme(t, d, j + sign)
    branch = []
    for i in range(11):
        x = sign * (POST - 0.122 * i)
        branch.append(Vector((x, 1.351 + 0.057 * i + 0.117 * sin(i + sign), 0.322 + 0.059 * cos(1.716 * i))))
    branch[0] = points[9]
    t.wood(branch, [0.021 - 0.0014 * i for i in range(len(branch))], sides=3)
    for j, q in enumerate(branch[1:]):
        _leaf(t, q, Vector((sign * 0.239, cos(j * 2.423), -0.744)), Y - Z * 0.379, 0.206, j + sign)


def trellis(near: Part, far: Part) -> None:
    _joinery(near, False)
    _joinery(far, True)
    vine = Plant(near, far, BARK)
    for sign in (-1, 1):
        _vine(vine, sign)
