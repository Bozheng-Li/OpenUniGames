"""Paired cuts for a tree and its distant silhouette. All points are relative to the root."""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from math import cos, pi, sin, tau

from craft import CREAM, PALE, SHADOW, Part, Vector, X, Y, Z, tint

Palette = tuple[str, ...]
BARK = ("724336", "945334", "b37343", "935534", "c4874e")
PATCHED = ("816447", "9c8056", "ceab76", "bea174", "dfc596")
REDWOOD = ("754134", "9f482d", "ae5c38", "bc7942", "d49454")
SLATE = ("5d4439", "78584c", "94694b", "9a7653", "bc9b71")
BLOSSOM = ("b93f60", "dd5776", "ff8497", "ffb1b1", "ffd3c4")
CAM = ("194e4a", "317361", "408b64", "7bad5d", "9ac557", "c5db72")
PLANE = ("386342", "588148", "86a738", "a7c74e", "c9d864", "efc251")
CEDAR = ("184952", "21655c", "338465", "4f9c72", "73b665", "a7ca5e")
COPPER = ("803424", "ac4224", "c25b33", "e37836", "ef9b4a", "f9bd65")
MYRTLE = ("194647", "206558", "21765a", "539255", "89ae4d", "b0c961")
TEA = ("164949", "235f56", "3e7d56", "719b4f", "92b34e", "afc960")
FRESH = ("40583f", "5d7835", "75a249", "9eba4d", "bcca55", "dddb77")
ROSE = ("ac244c", "d73856", "ee515d", "fa7582", "fea896", "ffd7c8")
WARM = ("ce7c20", "e9a41c", "ffbe35", "ffd267", "ffe598")
IVORY = ("cc9099", "dda99e", "f3ccc6", "ffe1d5", "fff0de", "fff8ec")


def polar(angle: float) -> Vector:
    return X * cos(angle) + Z * sin(angle)


def basis(axis: Vector) -> tuple[Vector, Vector]:
    normal = axis.normalized()
    a = normal.cross(Z if abs(normal.z) < 0.928 else X).normalized()
    return a, normal.cross(a).normalized()


def _sweep(
    p: Part, path: Sequence[Vector], radii: Sequence[float], sides: int, palette: Palette, seed: int, patches: bool
) -> None:
    section: list[Vector] = []
    skew = polar(seed * 0.717)
    for i, (point, radius) in enumerate(zip(path, radii, strict=True)):
        tangent = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        skew -= tangent * tangent.dot(skew)
        skew = skew.normalized() if skew.length > 0.15 else basis(tangent)[0]
        across = tangent.cross(skew).normalized()
        next_ring = [
            point
            + (skew * cos(a * tau / sides) + across * sin(a * tau / sides))
            * radius
            * (1 + 0.064 * cos(3 * a + 0.44 * i + seed))
            for a in range(sides)
        ]
        if not i:
            p.face(reversed(next_ring), palette[1], "Kraft")
        else:
            for j in range(sides):
                a, b, c, d = section[j - 1], section[j], next_ring[j], next_ring[j - 1]
                color = palette[(seed + j * 7 + i // 3) % len(palette)]
                p.face([a, b, c, d], color, "Kraft")
                if patches and (seed + i + j) % 4 in (0, 1):
                    n = ((a + b + c + d) * 0.25 - (path[i - 1] + point) * 0.5).normalized() * 0.004
                    flat = palette[(j + i * 11) % len(palette)]
                    p.face(
                        [
                            a.lerp(b, 0.24).lerp(d, 0.13) + n,
                            b.lerp(c, 0.32).lerp(a, 0.13) + n,
                            c.lerp(b, 0.28).lerp(d, 0.18) + n,
                            d.lerp(c, 0.31).lerp(a, 0.11) + n,
                            d.lerp(a, 0.469).lerp(c, 0.11) + n,
                        ],
                        flat,
                        "Kraft",
                    )
        section = next_ring
    p.face(section, palette[-1], "Kraft")


def strip(p: Part, a: Vector, b: Vector, r: float, t: float, color: str, *, paper: str = "Kraft") -> None:
    v = (b - a).cross(Vector((0.256, 0.337, -0.909))).normalized()
    p.face([a - v * r, a + v * r, b + v * t, b - v * t], color, paper)


def _vein(p: Part, a: Vector, b: Vector, side: Vector, shade: str) -> None:
    p.face([a - side, a + side, b], shade, "Leaf")


def leaf(
    p: Part,
    base: Vector,
    tip: Vector,
    normal: Vector,
    width: float,
    color: str,
    *,
    style: str = "oval",
    vein: bool = True,
    seed: int = 0,
) -> None:
    """Emboss one paper midrib, and fold each lobe independently around it."""
    axis = tip - base
    span = axis.cross(normal).normalized()
    up = span.cross(axis).normalized()
    ridge = base + axis * 0.527 + up * width * 0.097
    curled = up * width * (0.373 + 0.21 * sin(seed * 17))
    for index, sign in enumerate((-1, 1)):
        side = span * width * sign
        shade = tint(color, 0.139, SHADOW) if index else tint(color, 0.057, CREAM)
        if style == "plane":
            rim = [
                base,
                base + axis * 0.236 + side * 0.78 + curled * 0.43,
                base + axis * 0.447 + side * 1.131 + curled * 0.731,
                base + axis * 0.395 + side * 0.508 + curled * 0.233,
                base + axis * 0.852 + side * 0.747 + curled,
                base + axis * 0.718 + side * 0.254 + curled * 0.438,
                tip,
            ]
        elif style == "lance":
            rim = [
                base,
                base + axis * 0.346 + side * 0.927 + curled * 0.397,
                base + axis * 0.683 + side * 0.817 + curled,
                tip,
            ]
        elif style == "box":
            rim = [
                base,
                base + axis * 0.286 + side * 0.762 + curled * 0.476,
                base + axis * 0.658 + side + curled,
                base + axis * 0.912 + side * 0.704 + curled * 0.723,
                tip,
            ]
        else:
            rim = [
                base,
                base + axis * 0.246 + side * 0.824 + curled * 0.488,
                base + axis * 0.529 + side + curled,
                base + axis * 0.78 + side * 0.619 + curled * 0.424,
                tip,
            ]
        for j, (a, b) in enumerate(itertools.pairwise(rim)):
            dye = tint(shade, 0.129) if j == len(rim) - 2 and seed % 4 == 2 else shade
            p.face([ridge, a, b] if sign > 0 else [ridge, b, a], dye, "Leaf")
        if vein and style in ("plane", "oval"):
            _vein(
                p,
                base + axis * 0.115 + curled * 0.041 + up * 0.003,
                rim[2].lerp(ridge, 0.116) + up * 0.005,
                up * 0.005 + span * 0.007,
                tint(color, 0.42),
            )
    if vein:
        r = span * min(0.012, width * 0.052)
        y = up * min(0.004, width * 0.02)
        p.face([base - r + y, ridge - r + y, ridge + r + y, base + r + y], tint(color, 0.376), "Leaf")
        p.face([ridge - r + y, tip + y, ridge + r + y], tint(color, 0.518), "Leaf")


class Plant:
    """Draw corresponding near and distant geometry during one traversal of the branches."""

    def __init__(self, near: Part, far: Part, bark: Palette = BARK) -> None:
        self.near = near
        self.far = far
        self.bark = bark
        self.serial = 0

    def wood(
        self,
        path: Sequence[Vector],
        radii: Sequence[float],
        *,
        sides: int = 5,
        distant: bool = True,
        trunk: bool = False,
    ) -> None:
        self.serial += 1
        _sweep(self.near, path, radii, sides, self.bark, self.serial, self.bark == PATCHED and sides >= 5)
        if not distant:
            return
        if trunk or radii[0] > 0.11:
            _sweep(self.far, path, radii, 4 if trunk else 3, self.bark, self.serial, False)
            return
        previous = None
        for i, (point, rad) in enumerate(zip(path, radii, strict=True)):
            tangent = path[min(len(path) - 1, i + 1)] - path[max(0, i - 1)]
            across = tangent.cross(Vector((0.256, 0.337, -0.909))).normalized() * (rad * 1.234)
            if previous is not None:
                if across.dot(previous[1] - previous[0]) < 0:
                    across = -across
                self.far.face([*previous, point + across, point - across], self.bark[1 + self.serial % 3], "Kraft")
            previous = (point - across, point + across)

    def roots(self, r: float, seed: int) -> None:
        for i in range(5):
            a = i * 1.257 + seed * 0.341 + 0.139 * cos(i * 3.173)
            d = polar(a)
            h = r * (1.33 + 0.594 * sin(seed + i * 0.979))
            t = r * (1.472 + 0.399 * sin(i * 5.174 + seed))
            q = Vector((0, h, 0)) + d * r * 0.233
            self.wood(
                [q, d * r * 1.115 + Y * r * 0.316, d * t - Y * 0.019],
                [r * 0.556, r * 0.413, 0.022],
                sides=4,
                distant=False,
            )

    def leaf_group(
        self,
        q: Vector,
        normal: Vector,
        r: float,
        colors: Palette,
        seed: int,
        *,
        count: int = 8,
        style: str = "oval",
        layers: int = 2,
        vein: bool = True,
    ) -> None:
        """Trace the perimeter from the same leaf tips used by the thin detailed stock."""
        n = normal.normalized()
        u, v = basis(n)
        border = []
        for j in range(count):
            a = tau * (j / count) + seed * 1.371 + 0.141 * sin(seed + 1.817 * j)
            f = u * cos(a) + v * sin(a)
            length = r * (0.957 + 0.171 * sin(0.773 * seed + 3.735 * j))
            height = r * (0.074 + 0.265 * cos(j * 4.113 + seed))
            ink = colors[(seed + 3 * j + int(3 * cos(a * 2))) % (len(colors) - 1) + 1]
            tip = q + f * length + n * height
            border.append(tip)
            leaf(
                self.near,
                q,
                tip,
                n,
                r * (0.326 + 0.068 * cos(j * 5.179 + seed)),
                ink,
                style=style,
                vein=vein and (j + seed) % 3 == 1,
                seed=j + seed * 7,
            )
        for i, a in enumerate(border):
            b = border[i - 1]
            cut = q.lerp((a + b) * 0.5, 0.886) - n * r * 0.118
            tinting = colors[(seed + i) % (len(colors) - 2) + 1]
            for part, scale in ((self.near, 0.769), (self.far, 1.0)):
                peak = q
                for side in ((b, cut), (cut, a)):
                    part.face([peak, *[q.lerp(t, scale) for t in side]], tinting, "Leaf")
        if layers < 2:
            return
        for j in range(layers + 1):
            a = tau * j / (layers + 1) + 0.921 * seed
            f = u * cos(a) + v * sin(a)
            tip = q + (f * (0.444 + 0.097 * sin(seed + j)) + n * (0.553 + 0.16 * cos(seed * 2 + j))) * r
            ink = colors[2 + (seed + j) % (len(colors) - 2)]
            leaf(self.near, q, tip, n, r * 0.223, ink, style="lance", vein=False, seed=seed + j)
            if j == 0:
                self.far.face([q - u * r * 0.237, q + u * r * 0.157, tip], ink, "Leaf")

    def blossom(
        self,
        q: Vector,
        normal: Vector,
        r: float,
        seed: int,
        *,
        style: str = "cherry",
        colors: Palette = BLOSSOM,
        anchor: Vector | None = None,
    ) -> None:
        n = normal.normalized()
        u, v = basis(n)
        count = {"cherry": 5, "apple": 5, "azalea": 5, "magnolia": 9, "gold": 4}.get(style, 5)
        bright = colors[min(len(colors) - 1, 2 + (seed % 3))]
        center = q + n * r * 0.284
        flower_base = q if anchor is None else anchor
        rim_cut = []
        for i in range(count):
            a = i * tau / count + 0.973 * seed
            f = u * cos(a) + v * sin(a)
            side = n.cross(f)
            lift = 0.297 + 0.114 * cos(i * 2.931 + seed * 0.257)
            if style == "magnolia":
                lift += 0.738 + 0.513 * (i % 3)
            if style == "azalea":
                lift += 0.436
            if style == "gold":
                lift *= 0.71
            tip = q + r * (f * (1.016 + 0.069 * sin(seed + i) - 0.131 * (i % 3) * (style == "magnolia")) + n * lift)
            shoulder = r * sin(pi / count) * (0.889 if style != "magnolia" else 1.238)
            inner = q + f * r * 0.425 + n * r * (0.152 * lift)
            stain = colors[1 + (i + seed) % (len(colors) - 1)] if style != "magnolia" else IVORY[3 + (i + seed) % 3]
            if style == "gold":
                self.near.face(
                    [
                        q,
                        tip - f * r * 0.342 + side * shoulder * 0.627,
                        tip,
                        tip - f * r * 0.342 - side * shoulder * 0.627,
                    ],
                    bright,
                    "Origami",
                )
            else:
                for sense in (-1, 1):
                    color = stain if sense < 0 else tint(stain, 0.253, CREAM)
                    k = side * shoulder * sense
                    outer = tip - f * r * 0.331 + k + n * r * 0.127
                    if style == "magnolia":
                        outer = tip - k * 0.07 + k * 1.158 - n * r * 0.591
                        rim = [q, q + (tip - q) * 0.31 + k * 0.623, outer, tip + k * 0.567 - n * r * 0.096, tip]
                    elif style == "azalea":
                        rim = [q, q + f * 0.453 * r + k * 0.416 + n * r * 0.638, outer, tip + k * 0.453, tip]
                    elif style == "cherry":
                        rim = [q, outer, tip + k * 0.396 + n * r * 0.063, tip - f * r * 0.13]
                    else:
                        rim = [q, outer, tip + k * 0.434, tip]
                    for j, (a0, a1) in enumerate(itertools.pairwise(rim)):
                        if j == 0 and style == "magnolia":
                            color = IVORY[1 + (seed + i) % 2]
                        elif style == "magnolia":
                            color = stain if sense < 0 else tint(stain, 0.237)
                        self.near.face([inner, a0, a1] if sense > 0 else [inner, a1, a0], color, "Origami")
            rim_cut.append((tip, stain))
            if style in ("apple", "azalea", "magnolia") and i % 2 == 0:
                dot = q + r * (
                    f * 0.196 + n * (0.963 if style == "magnolia" else 0.807 if style == "azalea" else 0.479)
                )
                line = side * 0.043 * r
                self.near.face([q - line, q + line, dot], PALE, "Origami")
                self.near.face(
                    [dot - side * r * 0.091, dot + n * r * 0.139, dot + side * r * 0.091, dot - n * r * 0.131],
                    "f5b036",
                    "Origami",
                )
        if style == "gold":
            d = u if anchor is None else (q - flower_base).normalized()
            side = n.cross(d).normalized() * r
            self.far.face([flower_base, q - side, q + d * r, q + side], bright, "Origami")
            return
        for i, (tip, stain) in enumerate(rim_cut):
            self.far.face([flower_base, rim_cut[i - 1][0], tip], stain, "Origami")
        for i in range(4):
            a = i * 0.5 * pi
            k = (u * cos(a) + v * sin(a)) * r * 0.166
            t = n.cross(k)
            self.near.face([center, q + k, q + t], "ffa42d" if i % 2 else "ffd468", "Origami")

    def bud(self, base: Vector, d: Vector, r: float, color: str) -> None:
        n = d.normalized()
        u, v = basis(n)
        for j in range(4):
            a = j * 0.5 * pi
            side = (u * cos(a) + v * sin(a)) * r
            mid = base + n * r * 1.157
            tip = base + n * r * 2.792
            t = n.cross(side)
            self.near.face([base, mid + side, mid + t], "b8985b", "Leaf")
            self.near.face([mid + t, mid + side, tip], color, "Origami")
        self.far.face([base, mid - u * r, tip, mid + u * r], color, "Origami")
