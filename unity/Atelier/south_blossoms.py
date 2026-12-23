"""Spring ornamental trees, flowering shrubs and a clipped, jointable hedge."""

from __future__ import annotations

from math import cos, sin
from random import Random

from craft import Vector, X, Y, Z
from south_foliage import (
    FRESH,
    IVORY,
    MYRTLE,
    ROSE,
    TEA,
    Plant,
    leaf,
    polar,
    strip,
)


def _willow_arc(t: Plant, start: Vector, direction: Vector, seed: int, r: float, crown: float) -> Vector:
    tangent = direction.cross(Y)
    rise = crown - start.y
    a = start + direction * r * 0.257 + tangent * 0.167 + Y * rise * 0.529
    b = start + direction * r * 0.724 + tangent * 0.038 + Y * rise
    tip = start + direction * r + Y * rise * 0.895 - tangent * 0.147
    t.wood([start, a, b, tip], [0.114, 0.068, 0.043, 0.026], sides=5)
    forward = (Y * 0.384 + direction).normalized()
    t.leaf_group(b, forward, 0.512, FRESH, seed + 21, count=6, layers=1, style="lance", vein=False)
    return tip


def weeping_cherry(t: Plant, seed: int) -> None:
    rng = Random(seed)
    trunk = [
        Vector((0, -0.042, 0)),
        Vector((-0.121, 0.741, 0.077)),
        Vector((0.102, 1.466, 0.271)),
        Vector((0.278, 2.166, 0.141)),
        Vector((0.094, 2.967, 0.039)),
        Vector((-0.221, 3.887, -0.168)),
        Vector((-0.077, 4.727, -0.146)),
    ]
    t.wood(trunk, [0.281, 0.212, 0.173, 0.146, 0.103, 0.064, 0.023], sides=8, trunk=True)
    t.roots(0.225, seed)
    for j in range(8):
        angle = seed * 0.223 + j * 2.36 + rng.uniform(-0.165, 0.249)
        d = polar(angle)
        side = d.cross(Y)
        start = trunk[3 + j // 3]
        top = 4.263 + j * 0.187 + rng.uniform(-0.224, 0.069)
        tip = _willow_arc(t, start, d, seed + j * 3, rng.uniform(1.78, 2.189) - 0.065 * j, top)
        for i in (-1, 1):
            length = rng.uniform(1.619, 2.586)
            bow = tip + d * 0.254 + side * i * 0.346 - Y * 0.209
            mid = tip + d * 0.469 + side * i * 0.479 - Y * length * 0.554
            end = tip + d * 0.532 + side * i * 0.414 - Y * length
            t.wood([tip, bow, mid, end], [0.031, 0.022, 0.016, 0.008], sides=3)
            pendant = [tip.lerp(bow, 0.49), bow.lerp(mid, 0.278), bow.lerp(mid, 0.836), mid.lerp(end, 0.466), end]
            for k, q in enumerate(pendant):
                c = (j + k * i) * 1.392
                out = (d * 0.712 + side * 0.606 * sin(c) + Y * 0.417 * cos(c)).normalized()
                pos = q + out * 0.116
                strip(t.near, q, pos, 0.013, 0.009, "913d4c")
                t.blossom(pos, out, 0.29 - 0.016 * k + 0.042 * sin(i + j + k * 3), seed + 17 * j + 5 * i + k, anchor=q)
                if k == 2:
                    leaf(
                        t.near,
                        q,
                        q + d * 0.133 - Y * 0.386,
                        side * 0.587 + d * 0.374,
                        0.122,
                        FRESH[(j + 3) % 6],
                        style="lance",
                        vein=True,
                        seed=seed + j + k,
                    )
    for j in range(4):
        d = polar(0.646 + j * 1.571)
        start = trunk[-1]
        end = start + Y * (0.507 + j * 0.112) + d * 0.491
        t.wood([start, end], [0.035, 0.014], sides=3)
        t.blossom(end, (Y * 0.55 + d).normalized(), 0.412, seed + j + 119)


def magnolia(t: Plant, seed: int) -> None:
    rng = Random(seed)
    trunk = [
        Vector((0, -0.032, 0)),
        Vector((-0.102, 0.648, 0.055)),
        Vector((-0.129, 1.469, -0.114)),
        Vector((0.079, 2.244, -0.217)),
        Vector((0.087, 3.163, -0.036)),
        Vector((-0.121, 4.166, 0.047)),
        Vector((0.086, 5.259, 0.129)),
    ]
    t.wood(trunk, [0.234, 0.171, 0.149, 0.131, 0.101, 0.074, 0.016], sides=7, trunk=True)
    t.roots(0.207, seed)
    for j in range(9):
        d = polar(2.366 * j + seed * 0.331 + rng.uniform(-0.211, 0.192))
        side = d.cross(Y)
        base = trunk[2 + j // 3].lerp(trunk[3 + j // 3], rng.uniform(0.001, 0.695))
        x = d * (1.877 - 0.093 * j)
        tip = x + Y * (3.937 + 0.193 * j + rng.uniform(-0.134, 0.176))
        knee = base.lerp(tip, 0.39) + d * 0.261 - Y * 0.461
        fork = base.lerp(tip, 0.643) + side * 0.205 + d * 0.137 - Y * 0.184
        t.wood([base, knee, fork, tip], [0.108 - 0.006 * j, 0.078, 0.045, 0.019], sides=5)
        for i in (-1, 0, 1):
            q = tip
            a = (Y * 0.94 + d * 0.174 + i * side * 0.201).normalized()
            if i:
                node = knee.lerp(fork, 0.479 if i < 0 else 0.956)
                q = (
                    tip
                    + side * i * rng.uniform(0.377, 0.696)
                    + d * rng.uniform(-0.163, 0.254)
                    - Y * rng.uniform(0.107, 0.85)
                )
                t.wood([node, q - Y * 0.321 + d * 0.063, q], [0.043, 0.026, 0.011], sides=4)
                bud = node.lerp(q, 0.582) + side * i * 0.161
                t.wood([node, bud], [0.036, 0.011], sides=3)
                t.bud(bud, a, 0.106, IVORY[(seed + j) % 4 + 2])
            r = rng.uniform(0.233, 0.314)
            t.blossom(q, a, r, seed + j * 5 + i, style="magnolia", colors=IVORY)
            if j % 2 == 0 or i == 0:
                leaf(
                    t.near, q, q + side * 0.271 + d * 0.134 + Y * 0.167, a, 0.111, FRESH[4], style="lance", seed=j + i
                )
    t.blossom(trunk[-1], Y, 0.327, seed + 120, style="magnolia", colors=IVORY)


def crabapple(t: Plant, seed: int) -> None:
    rng = Random(seed)
    trunk = [
        Vector((0, -0.032, 0)),
        Vector((0.071, 0.513, -0.069)),
        Vector((-0.126, 1.335, 0.083)),
        Vector((-0.26, 2.229, 0.076)),
        Vector((-0.117, 2.907, 0.137)),
        Vector((0.251, 3.626, -0.124)),
        Vector((0.369, 4.251, -0.283)),
    ]
    t.wood(trunk, [0.194, 0.163, 0.144, 0.128, 0.096, 0.077, 0.03], sides=7, trunk=True)
    t.roots(0.186, seed)
    for j in range(9):
        d = polar(2.386 * j + rng.uniform(-0.205, 0.247))
        side = d.cross(Y)
        start = trunk[2 + j // 3].lerp(trunk[3 + j // 3], rng.uniform(0.12, 0.659))
        tip = d * (1.488 - 0.079 * j) + Y * (3.132 + 0.233 * j + rng.uniform(-0.151, 0.191))
        bow = start.lerp(tip, 0.51) - Y * 0.289 + d * 0.159 + side * 0.168
        t.wood([start, bow, tip], [0.088, 0.056, 0.023], sides=5)
        for k in (-1, 1):
            node = bow.lerp(tip, 0.723 if k < 0 else 1.0)
            end = node + d * rng.uniform(0.238, 0.557) + side * k * 0.317 + Y * rng.uniform(-0.079, 0.35)
            t.wood([node, end], [0.034, 0.011], sides=3)
            t.leaf_group(
                end,
                (d + Y * 0.814 + side * k * 0.588).normalized(),
                0.528,
                FRESH,
                seed + j * 9 + k,
                count=6,
                style="lance",
                layers=1,
            )
            for i in range(3):
                q = end + d * (0.157 + 0.136 * i) - Y * (0.326 + 0.107 * cos(j + 8.355 * i)) + side * (i - 1) * 0.223
                n = (d - Y * 0.256 + side * (i - 1) * 0.52).normalized()
                strip(t.near, end, q, 0.017, 0.01, "a34353")
                strip(t.far, end, q, 0.025, 0.019, "b35153")
                if i == 2 and j % 3 == 1:
                    t.bud(q, Y * -1 + d * 0.471, 0.082, "ec4569")
                else:
                    t.blossom(q, n, rng.uniform(0.16, 0.237), seed + 7 * i + j * 13 + k, style="apple", colors=ROSE)


def azalea(t: Plant, seed: int) -> None:
    rng = Random(seed)
    base = Vector((0, -0.021, 0))
    for j in range(16):
        angle = seed * 0.111 + j * 2.401
        d = polar(angle)
        tangent = d.cross(Y)
        s = ((j + 0.5) / 16) ** 0.519
        reach = 0.418 * s
        top = 0.534 - 0.208 * s + rng.uniform(-0.041, 0.031)
        q = d * reach + Y * top
        joint = q * 0.486 + tangent * 0.074 - Y * 0.014
        t.wood([base, joint, q], [0.028, 0.018, 0.008], sides=3)
        out = (d * s * 1.5 + Y * (1.199 - s)).normalized()
        t.leaf_group(q.lerp(joint, 0.114), out, 0.221 - 0.042 * s, TEA, seed + j * 7, count=7, style="lance", layers=1)
        for k in (-1, 1):
            axis = (out + tangent * k * 0.507 + Y * 0.277).normalized()
            point = q + out * 0.059 + tangent * k * 0.071
            strip(t.near, q, point, 0.009, 0.006, "9c7141")
            if k == 1 and j % 2:
                t.bud(point, axis, 0.042, "e8546a")
                continue
            t.blossom(
                point,
                axis,
                0.107 + 0.021 * cos(seed + j * 0.661),
                seed + j * 17 + k,
                style="azalea",
                colors=ROSE,
                anchor=q,
            )


def hedge(t: Plant, seed: int) -> None:
    rng = Random(seed)
    for j in range(6):
        x = (j - 2.5) * 0.229
        base = Vector((x, -0.041, 0.034 * cos(j * 3.71)))
        fork = Vector((x - 0.026, 0.246, 0.015 * sin(j * 0.573)))
        t.wood([base, fork], [0.041, 0.019], sides=4)
        for k in (-1, 0, 1):
            q = Vector((x + rng.uniform(-0.018, 0.017), 0.412 - 0.117 * abs(k), k * 0.198))
            d = (Y * (1 if not k else 0.297) + Z * k + X * 0.19 * cos(j * 3.812)).normalized()
            t.wood([fork, q], [0.019, 0.009], sides=3)
            t.leaf_group(q, d, 0.231 if k else 0.219, MYRTLE, seed + j * 7 + k, count=8, style="box")
            if k:
                low = q - Y * 0.177
                strip(t.near, fork, low, 0.012, 0.008, "a16838")
                t.leaf_group(low, d, 0.174, MYRTLE, seed + j * 11 + k, count=6, style="box", layers=1, vein=False)
    for x in (-0.623, 0.623):
        for k in range(2):
            q = Vector((x, 0.173 + 0.146 * k, 0))
            strip(t.near, q, Vector((x * 0.919, 0.223, 0)), 0.009, 0.017, "a16838")
            t.leaf_group(q, Vector((x, 0.113, -0.039)), 0.234, MYRTLE, seed + k, count=8, style="box", layers=1)
