"""Bake NCUT's near-view folds from the planted paper, leaving all pivots and volumes intact.

Run with Python 3 and NumPy after exporting NcutGardens.folio. Source faces use
Blender loop order. Fail loudly if a street has been retopologized.
"""

from collections import defaultdict
from math import cos, sin, tau, pi
from pathlib import Path
from random import Random
from struct import pack, unpack
import gzip

import numpy as np

ROOT = Path(__file__).resolve().parent
TARGET = ROOT.parent / "Assets/Campuses/Resources/NcutFoliage.bytes"
# Mesh name, botanical form, bark swatch, sides of the trunk, tufts per tree.
STREETS = {
    "Ginkgo": ("fan", "76563b", 7, 11),
    "PlaneTrees": ("plane", "c9b398", 8, 15),
    "ScholarTrees": ("locust", "554737", 5, 15),
    "Avenue_Yulan": ("magnolia", "765747", 5, 8),
    "Pines": ("pine", "664336", 5, 17),
    "Willows": ("willow", "63503a", 5, 15),
}
BEDS = {
    "Street_Gardens",
    "Peony",
    "MoonGate",
    "Yuxiu",
    "Fangxiu",
    "PineGarden",
    "AxisWalks",
    "WestRoads",
    "LabMarker",
    "WestBeds",
    "LivingWalks",
}
FLOWERS = {
    "f2cb6c": "gold",
    "fff1d1": "ivory",
    "ae5169": "rose",
    "de8290": "rose",
    "e34928": "scarlet",
    "d14126": "scarlet",
    "f6c43e": "gold",
    "cb4831": "scarlet",
    "eb8d26": "orange",
    "f1be39": "gold",
}
NEEDLES = {"426448", "526d44", "628147", "658052"}
OLD_PINE = {"234d3d", "366049", "426e4e", "58794d"}
BUSHES = set(
    "647f43 52743e 486d41 577837 698749 627942 7e8e3d 89494a ac682e 879335 71853a 697d38 b47442 8c4752 627039 7a853b 946239 8e983e a25f33 668840 718542 859848 ab542e d19133 7e883c 967431 86a036 758536 637639 6a8048 647a37 ac4737 d88827 873935".split()
)


def parts():
    """Only inspect pigments and the triangles carrying them, in Unity world axes."""
    with gzip.open(ROOT / "Exports/NcutGardens.folio", "rb") as f:

        def integer():
            return unpack("<i", f.read(4))[0]

        def text():
            return f.read(integer()).decode()

        assert f.read(8) == b"FOLIO04\n"
        for index in range(integer()):
            name = text()
            parent, x, y, z, *pose = unpack("<i10f", f.read(44))
            text()
            f.read(16)
            if integer() != index:
                continue
            count, slots = integer(), integer()
            vertices = np.frombuffer(f.read(count * 36), dtype="3f4,3f4,2f4,4u1")
            for _ in range(slots):
                stock = text()
                indices = np.frombuffer(f.read(integer() * 4), dtype="<i4").reshape(-1, 3)
                if name not in BEDS and stock != "Leaf":
                    continue
                assert parent == -1 and np.allclose(pose, [0, 0, 0, 1, 1, 1, 1])
                triangles = vertices["f0"][indices] + (x, y, z)
                ink = vertices["f3"][indices[:, 0], :3]
                yield name, triangles, [bytes(row).hex() for row in ink]


def anchors(name, faces, ink):
    """Find one original cone, eight-sided folded crown or two-ring tuft at a time."""
    street = STREETS.get(name)
    stems = tufts = i = 0
    while i < len(ink):
        color = ink[i]
        if street and color == street[1]:
            stems += 1
            sides = street[2]
        elif color in {"66422d", "674736", "604030"} and name not in BEDS:
            sides = 9 if color == "604030" else 7
        else:
            sides = 0
        if sides:
            base = faces[i : i + sides - 2].reshape(-1, 3)
            ring = np.unique(base, axis=0)
            assert len(ring) == sides
            pos = ring.mean(axis=0)
            radius = np.linalg.norm(ring - pos, axis=1).mean()
            key = "pale" if name == "PlaneTrees" else "bark"
            yield key, pos, radius, radius, radius
            i += sides * 4 - 4
            continue
        # The apex is the middle corner after the exporter's winding swap.
        if street:
            n = 7 if i + 28 <= len(ink) and np.array_equal(faces[i, 1], faces[i + 24, 1]) else 6
            size = 4 * n
            if (
                i + size > len(ink)
                or not np.array_equal(faces[i, 1], faces[i + 4, 1])
                or not np.all(faces[i : i + size : 4, 1] == faces[i, 1])
                or not np.all(faces[i + 3 : i + size : 4, 1] == faces[i + 3, 1])
            ):
                i += 1
                continue
            form = street[0]
            tufts += 1
        elif (
            i + 16 <= len(ink)
            and np.array_equal(faces[i, 1], faces[i + 2, 1])
            and np.all(faces[i : i + 16 : 2, 1] == faces[i, 1])
            and np.all(faces[i + 1 : i + 16 : 2, 1] == faces[i + 1, 1])
        ):
            size = 16
            if color in OLD_PINE:
                form = "pine"
            elif color in FLOWERS:
                form = FLOWERS[color]
            elif color in NEEDLES:
                form = "pine" if faces[i, 1, 1] > 2 else "bush"
            elif color in BUSHES:
                r, g, b = bytes.fromhex(color)
                form = "rust" if r > g * 1.14 else "bush"
            elif color in {"aa4834", "95464b", "c86648", "d77631", "cc512c", "cc7d29"}:
                form = "red"
            elif color in {"eda42a", "fab838", "f4c44a"}:
                form = "amber"
            else:
                i += size
                continue
        elif (
            color in NEEDLES
            and i + 28 <= len(ink)
            and faces[i, :, 1].min() > 0.95
            and (np.ptp(faces[i : i + 6, :, 1]) < 0.001 and np.ptp(faces[i + 7 : i + 12, :, 1]) < 0.001)
        ):
            size = 32 if np.ptp(faces[i : i + 7, :, 1]) < 0.001 else 28
            form = "fir"
        elif (
            name in ("Street_Gardens", "AxisWalks")
            and color in NEEDLES
            and ink[i : i + 12] == [color] * 12
        ):
            size = 12
            form = "hedge"
        else:
            i += 1
            continue
        block = faces[i : i + size].reshape(-1, 3)
        lo, hi = block.min(axis=0), block.max(axis=0)
        pos = (lo + hi) * 0.5
        radius = ((hi - lo)[0] + (hi - lo)[2]) * 0.25
        height = (hi[1] - lo[1]) * 0.5
        if radius > 0.08 and height > 0.05:
            if form == "hedge":
                yield form, pos, (hi[0] - lo[0]) * 0.5, height, (hi[2] - lo[2]) * 0.5
            else:
                yield form, pos, radius, height, radius
        i += size
    if street:
        assert tufts == stems * street[3], (name, stems, tufts)
        print(name, stems, "trees,", tufts, "crowns")


# Dark underside, middle folds and sunlit tips of each cut-paper spray.
PALETTES = {
    "fan": "cb8718 f2ab16 ffc530 ffde47 ffed88",
    "plane": "963620 b45226 d97629 e89335 f2b752 ffcd79",
    "locust": "44572a 607630 849632 a7b34a c6c565",
    "magnolia": "6c6029 96823a b8ac42 d5c565 f1d987",
    "willow": "537331 799630 94ae45 a9c750 d0d974",
    "pine": "1c453c 245747 316650 437859 639463",
    "fir": "2e4939 426448 526d44 628147 819657",
    "amber": "c9701e e78a1f f3a730 ffc348 ffe471",
    "red": "883633 a5412e c34f25 e3722c f39844",
    "bush": "455e2e 597339 72863d 90a348 bac354",
    "hedge": "365634 426448 58793a 719344 94ad64",
    "rust": "703631 944336 b5522d ce752f d99f48",
    "bark": "503525 603e29 76513a 916342",
    "pale": "847259 a28b6a c1aa8c e4cca9",
    "gold": "d28521 faba33 ffd563 fff19c",
    "ivory": "dfac56 f5d896 fff0c4 fffbed",
    "rose": "942b44 b3495c e67980 ffac9f",
    "scarlet": "9b3024 ce3723 ed5227 ff8140",
    "orange": "cc4b23 df6420 f69124 ffba4b",
}
UP = np.array([0.0, 1.0, 0.0])


def radial(a):
    return np.array([cos(a), 0.0, sin(a)])


def paper(form):
    """Shared meshes. A crease has its own face normal and two shades of the same ink."""
    rng = Random(form)
    pick = rng.uniform
    colors = [bytes.fromhex(c) + b"\xff" for c in PALETTES[form].split()]
    vertices = bytearray()

    def fold(a, b, c, tone):
        color = colors[min(len(colors) - 1, max(0, tone))]
        for v in (a, b, c):
            vertices.extend(pack("<3f4s", *v, color))

    def blade(base, axis, side, bend, tone):
        mid = base + 0.56 * axis + bend
        fold(base, mid - side, base + axis, tone)
        fold(base, base + axis, mid + side, tone + 1)

    def fan(base, axis, side, bend, tone, outline):
        last = None
        for j, (x, y) in enumerate(outline):
            point = base + side * x + axis * y + bend * (j % 2)
            if last is not None:
                fold(base, last, point, tone + j % 2)
            last = point

    if form in ("bark", "pale"):
        # Buttresses stop inside the trunk. The walkable footprint stays unchanged.
        for i in range(9):
            a = i * tau / 9
            d, s = radial(a), radial(a + pi / 2)
            root = 0.72 * d + 0.25 * UP
            crest = 0.54 * d + pick(1.6, 4.2) * UP
            toe = pick(1.3, 1.72) * d + 0.24 * UP
            ridge = d * 1.05 + UP * pick(0.74, 1.34)
            for sign in (-1, 1):
                edge = root + s * sign * 0.41
                fold(edge, ridge, toe, 1 + sign)
                fold(edge, crest, ridge, 2 + sign)
    elif form in FLOWERS.values():
        for i in range(9):
            a = i * 2.4
            d, s = radial(a), radial(a + pi / 2)
            r = (i / 9) ** 0.5
            base = d * r + UP * (1.08 - r * 0.83)
            out = d * r + UP * (1 - r * 0.67)
            blade(base - 0.46 * out, out * 0.54, s * 0.16, d * 0.1, 0)
            size = pick(0.28, 0.4)
            for j in range(6):
                b = j * tau / 6 + a
                rim = s * cos(b) + np.cross(out, s) * sin(b)
                side = np.cross(out, rim)
                blade(
                    base,
                    size * (rim + out * pick(0.37, 0.93)),
                    side * size * 0.4,
                    -out * 0.085,
                    1 + (i + j) % 2,
                )
                fold(base + out * 0.22, base + rim * 0.12, base + side * 0.12, 0)
    elif form == "hedge":
        # The clipped hedge is a box. Keep the clipped top and break its
        # rim with paired leaves rooted along each of the four edges.
        for j in range(4):
            d, s = radial(j * pi / 2), radial(j * pi / 2 + pi / 2)
            for i in range(12):
                base = d * 0.91 + s * pick(-0.98, 0.98) + UP * pick(-0.29, 0.93)
                shade = int(1 + base[1] + pick(-0.35, 0.9))
                for sign in (-1, 1):
                    blade(
                        base,
                        d * pick(0.16, 0.29) + s * sign * 0.19 + UP * pick(0.16, 0.47),
                        s * 0.14,
                        -UP * 0.12,
                        shade,
                    )
        for i in range(29):
            d, s = radial(i * 2.4), radial(i * 2.4 + pi / 2)
            base = d * pick(0, 0.94) + UP * 0.91
            blade(base, d * 0.29 + UP * pick(0.2, 0.42), s * 0.16, -UP * 0.13, i % 3 + 1)
    elif form == "fir":
        # Staggered whorls follow the taper of each individual cone.
        for row, n in enumerate((15, 11, 7)):
            for i in range(n):
                a = (i + pick(-0.21, 0.21)) * tau / n + row
                d, s = radial(a), radial(a + pi / 2)
                r = 1 - row * 0.26
                base = d * (r - 0.39) + UP * (-1 + row * 0.54 + 0.55)
                tip = d * pick(0.46, 0.62) - UP * pick(0.48, 0.82)
                blade(base, tip, s * 0.27, -UP * 0.13, row)
                for sign in (-1, 1):
                    blade(base + tip * 0.34, tip * 0.63 + s * sign * 0.17, s * 0.1, -UP * 0.06, row + 1)
    else:
        shrub = form in ("hedge", "bush", "rust")
        # Stagger the sprays around the equator. Their bases penetrate the
        # old paper core, including the narrower single-ring orchard crowns.
        count = 26 if shrub else 44
        for i in range(count):
            a = i * 2.39996 + pick(-0.14, 0.14)
            d, s = radial(a), radial(a + pi / 2)
            y = (i + 0.5) / count
            z = y * (1.16 if shrub else 1.78) - (0.29 if shrub else 0.91)
            width = 1 - abs(z) * (0.38 if form in STREET_FORMS else 0.78)
            base = d * (width * 0.68) + UP * (z * 0.68)
            axis = d * width + UP * z
            axis = axis * pick(0.54, 0.74) + s * pick(-0.19, 0.19)
            if shrub:
                axis += UP * pick(0.12, 0.34)
            shade = min(3, int(2.9 * y + pick(0, 1.24)))
            # Small folded backing under the finer cut edges.
            blade(base, axis * 0.89, s * 0.26, -UP * 0.115, shade - 1)
            # A second, lighter ruffle catches the eye from below the fork.
            if not shrub and z < 0.18:
                stem = base + axis * 0.29
                sweep = d * pick(0.12, 0.34) - UP * pick(0.16, 0.35)
                for sign in (-1, 1):
                    blade(
                        stem,
                        axis * 0.53 + s * sign * 0.24 + sweep,
                        s * 0.19 + d * 0.12,
                        UP * 0.09,
                        shade,
                    )
            p = base + axis * 0.43
            side = s * pick(0.13, 0.225) + UP * pick(-0.12, 0.12)
            tip = axis * 0.58 + UP * pick(-0.23, 0.1)
            if form == "fan":
                fan(
                    p,
                    tip,
                    side,
                    UP * 0.048,
                    shade,
                    [
                        (-1, 0.63),
                        (-0.85, 0.86),
                        (-0.55, 0.98),
                        (-0.17, 1),
                        (0, 0.73),
                        (0.19, 1),
                        (0.55, 0.96),
                        (0.86, 0.82),
                        (1, 0.59),
                    ],
                )
            elif form in ("plane", "red", "amber"):
                fan(
                    p,
                    tip,
                    side,
                    UP * 0.074,
                    shade,
                    [
                        (-0.7, 0.16),
                        (-1, 0.55),
                        (-0.48, 0.51),
                        (-0.59, 0.87),
                        (-0.24, 0.72),
                        (0, 1.19),
                        (0.25, 0.7),
                        (0.62, 0.88),
                        (0.51, 0.45),
                        (1, 0.54),
                        (0.64, 0.15),
                    ],
                )
            elif form == "locust":
                blade(p, tip, side * 0.3, UP * 0.044, shade)
                for j in range(3):
                    for sign in (-1, 1):
                        blade(
                            p + tip * (j * 0.26),
                            tip * 0.34 + side * sign * (1.11 - j * 0.19),
                            tip * 0.18,
                            UP * 0.05,
                            shade + (j % 2),
                        )
            elif form == "willow":
                drop = tip * 0.57 - UP * pick(0.41, 0.92)
                blade(p, drop, side * 0.23, side * 0.23, shade)
                for j in range(4):
                    blade(
                        p + drop * (j * 0.19),
                        drop * 0.48 + side * (-1) ** j,
                        side * 0.26,
                        d * 0.044,
                        shade,
                    )
            elif form == "pine":
                for j in range(-2, 3):
                    blade(
                        p,
                        tip + side * j * 0.47 + UP * pick(-0.025, 0.19),
                        side * 0.31,
                        -UP * 0.05,
                        shade,
                    )
            else:
                fan(
                    p,
                    tip,
                    side,
                    UP * 0.077,
                    shade,
                    [
                        (-0.58, 0.26),
                        (-0.83, 0.64),
                        (-0.56, 0.92),
                        (0, 1.08),
                        (0.65, 0.9),
                        (0.78, 0.51),
                        (0.52, 0.22),
                    ],
                )
                for sign in (-1, 1):
                    blade(
                        base + axis * 0.25,
                        tip * 0.85 + side * sign * 1.22,
                        side * 0.5,
                        UP * 0.08,
                        shade - 1,
                    )
    return vertices


STREET_FORMS = {row[0] for row in STREETS.values()}


def bake():
    groups = defaultdict(list)
    rng = Random(202609)
    for name, p, c in parts():
        for form, pos, r, h, depth in anchors(name, p, c):
            assert 0.08 < r < 4 and 0.05 < h < 3 and -0.1 <= pos[1] < 14
            yaw = rng.randrange(2) * 180 if form == "hedge" else rng.random() * 360
            groups[form].append(pack("<7f", *pos, r, h, depth, yaw))
    assert groups.keys() == PALETTES.keys()
    with TARGET.open("wb") as f:
        f.write(pack("<4si", b"NCF1", len(groups)))
        for form, instances in sorted(groups.items()):
            vertices = paper(form)
            reach = (
                13
                if form in FLOWERS.values()
                else 17 if form in ("bark", "pale", "hedge", "bush", "rust") else 29
            )
            f.write(pack("<B", len(form)) + form.encode())
            f.write(pack("<iii", reach, len(vertices) // 16, len(instances)))
            f.write(vertices)
            f.writelines(instances)
            print(form, len(instances), len(vertices) // 48, "triangles")
    print(TARGET.name, TARGET.stat().st_size, "bytes")


if __name__ == "__main__":
    bake()
