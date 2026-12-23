"""Street trees with different branch habits and forms of pruning."""

from __future__ import annotations

import itertools
from math import cos, pi, sin, tau
from random import Random

from craft import Vector, X, Y, tint
from south_foliage import (
    CAM,
    CEDAR,
    COPPER,
    MYRTLE,
    PLANE,
    WARM,
    Palette,
    Plant,
    leaf,
    polar,
    strip,
)


def camphor(t: Plant, seed: int, *, leaning: bool = False) -> None:
    rng = Random(seed)
    side = -1 if leaning else 1
    base = Vector((0, -0.045, 0))
    trunk = [
        base,
        Vector((0.027, 0.698, -0.01)),
        Vector((-0.079 * side, 1.729, 0.068)),
        Vector((0.077 * side, 2.543, 0.076)),
        Vector((0.362 * side, 3.639, -0.09)),
        Vector((0.317 * side, 4.622, -0.27)),
        Vector((0.711 * side, 5.341, 0.036)),
        Vector((0.405 * side, 5.987, 0.241)),
    ]
    if leaning:
        for j in range(3, len(trunk)):
            trunk[j] += Vector(((j - 2) * 0.203, -0.181, 0.433 * sin(j * 1.73)))
    t.wood(trunk, [0.311, 0.234, 0.202, 0.179, 0.13, 0.103, 0.069, 0.026], sides=8, trunk=True)
    t.roots(0.273, seed)
    for j in range(9):
        theta = j * 2.4 + rng.uniform(-0.241, 0.241) + seed * 0.091
        d = polar(theta)
        cross = d.cross(Y)
        start = trunk[2 + j // 2].lerp(trunk[3 + j // 2], rng.uniform(0.12, 0.48))
        length = rng.uniform(1.656, 2.192) * (1 - max(0, j - 4) * 0.127)
        height = max(start.y + 0.489, 3.83 + j * 0.239 + rng.uniform(-0.219, 0.219))
        tip = d * length + Y * height + X * (0.394 if leaning else 0.094)
        bow = start.lerp(tip, 0.432) - Y * rng.uniform(0.206, 0.521) + cross * rng.uniform(-0.279, 0.347)
        hook = start.lerp(tip, 0.788) - Y * rng.uniform(0.092, 0.369) - cross * 0.175
        t.wood([start, bow, hook, tip], [0.129 - 0.006 * j, 0.094 - 0.005 * j, 0.059 - 0.003 * j, 0.026], sides=5)
        for i in (-1, 0, 1):
            q = tip
            if i:
                root = bow.lerp(hook, rng.uniform(0.18, 0.85))
                q = (
                    tip
                    - d * rng.uniform(0.24, 0.72)
                    + cross * i * rng.uniform(0.546, 0.954)
                    + Y * rng.uniform(-0.366, 0.53)
                )
                knee = root.lerp(q, 0.486) + cross * i * 0.128 - Y * 0.104
                t.wood([root, knee, q], [0.049, 0.032, 0.012], sides=4)
            n = (Y * rng.uniform(0.33, 1.171) + d * 0.75 + cross * i * 0.854).normalized()
            t.leaf_group(q, n, rng.uniform(0.784, 1.017), CAM, seed + j * 7 + i)
    t.leaf_group(trunk[-1], Vector((0.173, 0.979, 0.053)), 0.932, CAM, seed + 99, count=9, layers=3)


def _fruit(t: Plant, root: Vector, seed: int) -> None:
    end = root - Y * 0.584 + X * 0.104
    t.wood([root, end], [0.021, 0.006], sides=3, distant=False)
    for i in range(2):
        q = end + i * (Y * 0.194 - X * 0.047)
        for k in range(6):
            d, f = polar(k * pi / 3), polar((k + 1) * pi / 3)
            t.near.face([q - Y * 0.099, q + d * 0.094, q + f * 0.094], "a25b2c", "Leaf")
            t.near.face([q + Y * 0.108, q + f * 0.094, q + d * 0.094], "d18336" if k % 2 else "b76325", "Leaf")
        if seed % 3 == 2:
            break


def plane(t: Plant, seed: int) -> None:
    rng = Random(seed)
    trunk = [
        Vector((0, -0.031, 0)),
        Vector((0.024, 0.361, -0.013)),
        Vector((0.119, 1.136, 0.079)),
        Vector((0.074, 1.89, 0.123)),
        Vector((-0.062, 2.583, 0.109)),
    ]
    t.wood(trunk, [0.371, 0.293, 0.276, 0.213, 0.202], sides=9, trunk=True)
    t.roots(0.291, seed)
    for j in range(4):
        a = 0.169 + j * pi * 0.5 + rng.uniform(-0.206, 0.192)
        d = polar(a)
        lateral = d.cross(Y)
        graft = trunk[3].lerp(trunk[4], j * 0.297)
        bend = d * rng.uniform(0.53, 0.86) + Y * (2.649 + j * 0.282)
        fork = d * rng.uniform(1.012, 1.47) + Y * (3.611 + j * 0.328) + lateral * 0.221
        pollard = fork + d * 0.155 + Y * rng.uniform(0.582, 0.947)
        t.wood([graft, bend, fork, pollard], [0.203, 0.169, 0.139, 0.17], sides=6)
        for i in range(5):
            angle = a + i * 1.311 + 0.184
            direction = polar(angle)
            x = pollard + direction * rng.uniform(0.681, 1.256) + d * 0.291
            tip = x.lerp(Y * x.y, 0.376 if i == 4 else 0.0) + Y * (0.767 + 0.292 * i + rng.uniform(-0.171, 0.135))
            start = fork if i == 0 else pollard
            kink = start.lerp(tip, 0.507) - Y * 0.211 + lateral * 0.132 * cos(i * 4.917)
            t.wood([start, kink, tip], [0.079, 0.043, 0.019], sides=4)
            n = (direction * 0.703 + Y * (0.423 + 0.241 * i) + d * 0.23).normalized()
            t.leaf_group(tip, n, rng.uniform(0.94, 1.213), PLANE, seed + 23 * j + i, count=8, style="plane")
            if i in (0, 1):
                _fruit(t, kink, 13 * i + j)


def _feather(t: Plant, base: Vector, tip: Vector, n: Vector, width: float, palette: Palette, seed: int) -> None:
    axis = tip - base
    w = axis.cross(n).normalized() * width
    score = base + axis * 0.491 + n * width * 0.498
    hue = palette[(seed % 4) + 1]
    for sign in (-1, 1):
        c = hue if sign > 0 else tint(hue, 0.164)
        fringe = [base]
        for j in range(8):
            k = (j + 1) / 9
            offset = (0.711 if j % 2 else 1.155) * (0.662 + 0.357 * sin(pi * k))
            fringe.append(base + axis * k + sign * w * offset + n * width * (0.186 + 0.173 * cos(k * 4.713)))
        fringe.append(tip)
        for j, (a, b) in enumerate(itertools.pairwise(fringe)):
            ink = tint(c, 0.143) if j % 4 == 1 else c
            t.near.face([score, a, b] if sign > 0 else [score, b, a], ink, "Leaf")
        end = base + axis * 0.615 + w * sign
        t.far.face([base, end, tip] if sign > 0 else [base, tip, end], c, "Leaf")
    t.near.face([base - w * 0.063, score + n * width * 0.024, base + w * 0.063], palette[-1], "Leaf")


def metasequoia(t: Plant, seed: int, *, fall: bool = False) -> None:
    rng = Random(seed)
    palette = COPPER if fall else CEDAR
    trunk = [Vector((0.052 * sin(i * 0.838), i * 1.075 - 0.052, 0.057 * (cos(i * 1.72) - 1))) for i in range(8)]
    t.wood(trunk, [0.266, 0.174, 0.137, 0.105, 0.081, 0.063, 0.042, 0.015], sides=8, trunk=True)
    t.roots(0.234, seed)
    for i in range(13):
        height = 1.939 + i * 0.407
        low = int((height + 0.052) / 1.075)
        for j in range(3):
            angle = (i + seed) * 1.539 + j * tau / 3 + rng.uniform(-0.184, 0.184)
            d = polar(angle)
            cross = d.cross(Y)
            a = trunk[low].lerp(trunk[low + 1], (height - trunk[low].y) / 1.075)
            length = rng.uniform(1.637, 1.856) * (1 - 0.067 * i)
            bend = a + d * length * 0.569 - Y * (0.212 - 0.0163 * i)
            tip = a + d * length + Y * (0.06 + 0.021 * i + 0.137 * sin(j * 6.673 + i * 2.302))
            t.wood([a, bend, tip], [0.052 - 0.002 * i, 0.031 - 0.001 * i, 0.009], sides=3)
            for k in range(4):
                start = a.lerp(bend, 0.582) if k == 0 else bend.lerp(tip, (k - 1) * 0.301)
                side = (-0.326, 0.767, -0.705, 0.195)[k]
                end = start + d * (0.338 + 0.372 * length) + Y * (0.239 + 0.294 * cos(k * 0.985))
                end += cross * side * (length * 0.433 + 0.223)
                _feather(
                    t,
                    start,
                    end,
                    (Y + d * 0.372 + cross * side * 0.673).normalized(),
                    (0.138 + 0.116 * length) * (1 if k else 1.252),
                    palette,
                    seed + i * 7 + j * 5 + k,
                )
    for k in range(6):
        d = polar(k * pi / 3)
        tip = trunk[-1] + d * 0.447 + Y * (0.198 + 0.113 * cos(k * 2.108))
        _feather(t, trunk[-2].lerp(trunk[-1], 0.573), tip, (d + Y * 0.626).normalized(), 0.133, palette, seed + k)


def osmanthus(t: Plant, seed: int) -> None:
    rng = Random(seed)
    trunk = [
        Vector((0, -0.042, 0)),
        Vector((0.066, 0.712, 0.027)),
        Vector((-0.086, 1.394, 0.095)),
        Vector((-0.253, 2.167, -0.056)),
        Vector((0.079, 3.049, -0.114)),
        Vector((0.224, 3.842, 0.028)),
        Vector((0.152, 4.81, 0.121)),
    ]
    t.wood(trunk, [0.203, 0.152, 0.135, 0.107, 0.081, 0.048, 0.018], sides=7, trunk=True)
    t.roots(0.171, seed)
    for i, count in enumerate((8, 7, 5)):
        for j in range(count):
            a = tau * j / count + 0.823 * i + rng.uniform(-0.131, 0.131)
            d = polar(a)
            branch = trunk[2 + i].lerp(trunk[3 + i], 0.279 + 0.261 * cos(a * 3.225))
            reach = (1.258 - 0.202 * i) + rng.uniform(-0.088, 0.202)
            top = 2.546 + 0.872 * i + rng.uniform(-0.162, 0.194)
            tip = d * reach + Y * top
            curve = branch.lerp(tip, 0.582) - Y * 0.242 + d.cross(Y) * 0.106
            t.wood([branch, curve, tip], [0.079 - i * 0.014, 0.041, 0.016], sides=4)
            n = (d * 0.669 + Y * (0.673 + 0.153 * i)).normalized()
            t.leaf_group(tip, n, 0.714 - 0.049 * i, MYRTLE, seed + i * 9 + j, count=9, style="box")
            cluster = tip + d * 0.291 + Y * 0.083
            t.wood([tip, cluster], [0.018, 0.009], sides=3)
            tangent = d.cross(Y)
            for sign in (-1, 1):
                point = cluster + d * 0.147 + tangent * sign * 0.329 - Y * 0.188
                leaf(
                    t.near,
                    cluster,
                    point,
                    n,
                    0.142,
                    MYRTLE[3 + (j + sign) % 3],
                    style="lance",
                    vein=False,
                    seed=j + sign,
                )
            for k in range(6):
                q = cluster + tangent * 0.196 * cos(k * 2.4) + Y * 0.164 * sin(k * 2.4) + d * (0.095 + 0.017 * k)
                strip(t.near, cluster, q, 0.014, 0.008, "bc8b33")
                t.blossom(
                    q,
                    (d + Y * 0.184 + tangent * 0.027 * k).normalized(),
                    0.126 - 0.004 * k,
                    seed + 7 * i + j * 13 + k,
                    style="gold",
                    colors=WARM,
                    anchor=cluster,
                )
    t.leaf_group(trunk[-1], Y, 0.854, MYRTLE, seed, count=9, layers=3, style="box")
