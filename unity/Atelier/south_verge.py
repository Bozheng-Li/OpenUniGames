"""Roadside paper flowers and a windblown mulch of individually creased ginkgo leaves."""

from __future__ import annotations

from math import cos, sin, tau
from random import Random

from craft import SHADOW, Part, Vector, Y, Z, tint
from south_foliage import (
    FRESH,
    IVORY,
    MYRTLE,
    ROSE,
    TEA,
    WARM,
    Plant,
    basis,
    leaf,
    polar,
    strip,
)

SUN = ("d55d18", "ed8326", "f5a122", "ffca37", "ffed7d")
BLUSH = ("a94444", "d86961", "ed7265", "ffa18b", "ffb485", "ffcfb3")
GINKGO = ("a95623", "ba6226", "d77a24", "e59923", "f7ac19", "ffbb25", "ffcc32", "ffdf4f", "ffe879", "fff1ab")


def _daisy(t: Plant, q: Vector, n: Vector, r: float, seed: int, palette: tuple[str, ...]) -> None:
    u, v = basis(n)
    rim = []
    for j in range(10):
        a = j * tau / 10 + seed
        d = u * cos(a) + v * sin(a)
        side = d.cross(n) * r * 0.237
        outer = q + d * r * (1 + 0.073 * sin(j + seed)) + n * r * (0.235 + 0.211 * cos(j * 3.781 + seed))
        mid = (q + outer) * 0.5 + n * r * 0.149
        origin = q + d * r * 0.083
        inner = outer - d * r * 0.262
        dye = palette[len(palette) - 1 - (seed + j) % 3]
        for sign in (-1, 1):
            ink = dye if sign > 0 else tint(dye, 0.126, SHADOW)
            a0 = inner + side * sign
            b = outer + side * sign * 0.761
            t.near.face([origin, a0, mid], ink, "Origami")
            t.near.face([mid, a0, b, outer], ink, "Origami")
        rim.append(outer)
    for i in range(8):
        k = i * tau / 8
        j = (i - 1) * tau / 8
        a = q + (u * cos(k) + v * sin(k)) * r * 0.316 + n * r * 0.185
        b = q + (u * cos(j) + v * sin(j)) * r * 0.316 + n * r * 0.185
        t.near.face([q, a, b], "ab5b1e", "Origami")
        t.near.face([a, b, q + n * r * 0.41], "f0a126" if i % 2 else "df871d", "Origami")
    for j in range(0, len(rim), 2):
        t.far.face([q, rim[j - 2], rim[j]], palette[-1 - (seed + j) % 2], "Origami")
    t.far.face(
        [
            q + u * r * 0.349 + n * r * 0.26,
            q + v * r * 0.331 + n * r * 0.26,
            q - u * r * 0.324 + n * r * 0.26,
            q - v * r * 0.324 + n * r * 0.26,
        ],
        "b16123",
        "Origami",
    )


def _blade(t: Plant, base: Vector, tip: Vector, d: Vector, r: float, i: int) -> None:
    color = MYRTLE[1 + (i % 5)]
    leaf(t.near, base, tip, d, r, color, style="lance", vein=i % 2 == 1, seed=i)
    side = (tip - base).cross(d).normalized() * r
    t.far.face([base, base.lerp(tip, 0.494) - side, tip, base.lerp(tip, 0.447) + side], color, "Leaf")


def verge(near: Part, far: Part) -> None:
    t = Plant(near, far, TEA)
    rng = Random(412)
    for row in range(3):
        for j in range(9 - row % 2):
            i = row * 9 + j
            a = i * 2.399
            x = (j - 4 + 0.5 * (row % 2)) * 0.187 + rng.uniform(-0.027, 0.027)
            z = (row - 1) * 0.211 + rng.uniform(-0.033, 0.051)
            height = 0.24 + 0.108 * row + 0.068 * sin(i * 0.738) + rng.uniform(-0.026, 0.053)
            root = Vector((x, -0.022, z))
            drift = polar(a)
            base = root + Y * 0.109 + drift * 0.041
            tip = root + Y * height + drift * 0.102
            knee = base.lerp(tip, 0.591) - drift * 0.057
            t.wood([root, base, knee, tip], [0.014, 0.011, 0.008, 0.006], sides=3)
            for k in range(4):
                d = polar(k * 2.277 + a)
                out = base.lerp(knee, k * 0.244)
                end = out + d * (0.126 + 0.064 * sin(i + k * 0.98)) + Y * (0.081 + 0.05 * cos(i + k * 2))
                _blade(t, out, end, Y + d * 0.468, 0.055 - 0.005 * k, i * 4 + k)
            for k in range(5):
                d = polar(k * 1.257 + a)
                end = root + Y * (0.104 + 0.092 * (1 + sin(4 * i + k * 2.19))) + d * (0.064 + 0.085 * rng.random())
                q = root.lerp(end, 0.491) + Y * 0.051
                n = (end - root).cross(d).normalized() * 0.018
                c = FRESH[(i + k) % 4 + 1]
                near.face([root, q + n, end, q], c, "Leaf")
                near.face([root, q, end, q - n], tint(c, 0.183, SHADOW), "Leaf")
                if k % 2 == 0:
                    far.face([root - n * 1.864, end, root + n * 1.864], c, "Leaf")
            n = (Y * 0.879 - Z * 0.466 + drift * 0.469).normalized()
            radius = 0.067 + 0.041 * rng.random()
            if (j * 3 + row) % 5 < 3:
                _daisy(t, tip, n, radius, i, IVORY if i % 3 else SUN)
            else:
                t.blossom(tip, n, radius, i, style="apple", colors=ROSE if i % 2 else BLUSH)
            if i % 3 == 1:
                bud = knee + Y * 0.099 + polar(a + 1.316) * 0.079
                strip(near, knee, bud, 0.007, 0.004, TEA[1])
                strip(far, knee, bud, 0.008, 0.005, TEA[1])
                t.bud(bud, n, 0.022, ROSE[3] if i % 2 else WARM[2])


def _mound(x: float, z: float) -> float:
    return 0.003 + max(0.0, 1 - ((x + 0.077) / 0.488) ** 2 - (z / 0.231) ** 2) * 0.08


def _fan(near: Part, far: Part, base: Vector, angle: float, r: float, index: int) -> None:
    d = polar(angle)
    width = d.cross(Y)
    petiole = base - d * r * 0.568 + width * r * 0.044
    lift = base.y - _mound(base.x, base.z)
    petiole.y = _mound(petiole.x, petiole.z) + 0.002
    strip(near, petiole, base, 0.0024, 0.0045, GINKGO[index % 3])
    root = base
    ink = (5, 3, 4, 6, 5, 7, 3, 6, 4, 2, 5, 6, 4, 1)[index % 14]
    rim = []
    for k in range(-6, 7):
        a = k * 0.198
        length = r * (1 - 0.006 * k * k + 0.052 * cos(k + index * 0.93))
        if not k:
            length *= 0.729 + 0.118 * cos(index * 0.661)
        elif abs(k) == 1:
            length *= 0.921
        q = base + polar(angle + a) * length
        rise = r * (0.103 + 0.117 * (k % 2) + 0.042 * cos(index * 3.163 + k) + 0.0027 * k * k)
        q.y = _mound(q.x, q.z) + rise + 0.006 * cos(index * 0.796) + lift
        rim.append(q)
    medial = []
    for k, end in enumerate(rim):
        mid = root.lerp(end, 0.744)
        mid.y = _mound(mid.x, mid.z) + (0.043 + 0.099 * (k % 2)) * r + 0.0026 * sin(k * 0.79 + index) + lift
        medial.append(mid)
    for i in range(1, len(rim)):
        a, b = medial[i - 1], medial[i]
        color = GINKGO[ink + i % 2]
        near.face([root, a, b], color, "Origami")
        near.face([a, rim[i - 1], rim[i], b], GINKGO[ink + 1 + i % 2], "Origami")
        if i % 2:
            gap = (b - a) * 0.112
            top = a.lerp(rim[i - 1], 0.327) + Y * 0.002
            near.face([root + Y * 0.001, a - gap + Y * 0.002, a + gap + Y * 0.002], GINKGO[ink + 2], "Origami")
            near.face([a - gap + Y * 0.002, top, a + gap + Y * 0.002], GINKGO[ink + 2], "Origami")
    brow = [rim[k] for k in (0, 3, 5, 6, 7, 9, 12)]
    for i in range(1, len(brow)):
        far.face([root, brow[i - 1], brow[i]], GINKGO[ink + i % 2], "Origami")
    if index % 4 == 1:
        far.face([petiole, root - width * 0.013, root + width * 0.013], GINKGO[ink - 1], "Origami")


def drift(near: Part, far: Part) -> None:
    rng = Random(877)
    for i in range(69):
        theta = i * 2.394 + rng.uniform(-0.187, 0.183)
        slope = ((i + 0.5) / 69) ** 0.596
        x = -0.079 + slope * (0.719 + 0.151 * sin(theta * 0.735)) * cos(theta)
        z = 0.046 * sin(i * 6.315) + slope * 0.331 * sin(theta)
        if i > 56:
            x += 0.177 * cos(0.351 * i)
            z += 0.037 * sin(i * 0.633)
        overlap = max(0, 1 - slope / 0.631)
        root = Vector((x, _mound(x, z) + 0.003 * (i % 4) + overlap * (i % 3) * 0.013, z))
        a = rng.uniform(0, tau) if i % 4 else theta + 0.37
        _fan(near, far, root, a, rng.uniform(0.114, 0.184), i)
    for j, (x, z, theta) in enumerate(
        (
            (-0.397, -0.103, 0.258),
            (-0.283, 0.124, -1.224),
            (-0.012, -0.085, 2.127),
            (0.097, 0.007, 0.316),
            (0.276, 0.167, -1.049),
            (0.395, -0.091, 2.799),
        )
    ):
        q = Vector((x, _mound(x, z) + 0.037 + 0.012 * (j % 3), z))
        _fan(near, far, q, theta, 0.15 + 0.032 * cos(j), 60 + j * 4)
