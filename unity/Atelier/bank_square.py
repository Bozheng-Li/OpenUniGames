"""Two young trees framing the book-and-shoot paving by the west walk."""

from __future__ import annotations

from math import cos, pi, sin, tau

from bank_stock import BRASS, FLAX, INK, IVORY, MOSS, OXIDE, PLAN, SIZE, leaf
from craft import CREAM, Book, Part, Vector, X, Y, Z, tint
from garden import bough, cushion

LEVEL = 0.073
POOL_X = 2.167
POOL_Z = 2.211


def _square(book: Book) -> None:
    p = book.part("Courtyard")
    mark = next(site for site in PLAN["places"] if site["id"] == "ShurenSquare")
    w, d = mark["width"], mark["depth"]
    p.slab((0, 0.004, 0), (w, 0.094, d), "c3ab92", "Corrugated", "ad7350")
    book.block((0, 0, 0), w, d, LEVEL, role="Deck")
    for i in range(-4, 5):
        for j in range(-4, 5):
            x, z = i * (w - 0.32) / 9, j * (d - 0.32) / 9
            color = ("eddabb", "f8e5cb", "f1dcbd", "f5ddc2", "f3e2ca")[(i * i + j * 3 + 5) % 5]
            p.slab(
                (x, 0.06, z), ((w - 0.32) / 9 - 0.017, 0.026, (d - 0.32) / 9 - 0.017), color, "Card", "c69767"
            )
    for side in (-1, 1):
        p.slab((0, 0.062, (d / 2 - 0.08) * side), (w - 0.015, 0.028, 0.148), IVORY, "Kraft")
        p.slab(((w / 2 - 0.08) * side, 0.062, 0), (0.148, 0.028, d - 0.326), IVORY, "Kraft")
        p.slab((0, 0.075, (d / 2 - 0.12) * side), (w - 0.078, 0.012, 0.023), FLAX)
        p.slab(((w / 2 - 0.12) * side, 0.075, 0), (0.023, 0.012, d - 0.27), FLAX)
        for i in range(5):
            x = (i - 2) * 0.372 - 1.55
            z = (d / 2 - 0.303) * side
            p.flat(
                [(x - 0.095, z), (x, z + 0.093), (x + 0.095, z), (x, z - 0.093)],
                0.083,
                0.016,
                MOSS if i % 2 else FLAX,
            )
    for x in (-2.976, 2.903):
        for j in range(7):
            z = (j - 3) * 0.253
            p.slab((x, 0.077, z), (0.064, 0.012, 0.121), BRASS, "Gold")
    for i in (-6, -5, -4, -3, -2, 2, 3, 4, 5, 6):
        z = i * 0.466
        x = -2.991
        p.flat(
            [(x - 0.032, z), (x + 0.015, z + 0.047), (x + 0.061, z), (x + 0.015, z - 0.047)],
            0.083,
            0.015,
            FLAX,
        )


def _seal(book: Book) -> None:
    # A split leaf, its veins, and the exposed page edges are all separate inlays.
    p = book.part("BookAndShoot", (-0.837, 0, 0))
    for r, y, c, stock in (
        (2.089, 0.082, OXIDE, "Kraft"),
        (2.044, 0.087, BRASS, "Gold"),
        (1.991, 0.092, INK, "Card"),
        (1.706, 0.096, IVORY, "Card"),
        (1.655, 0.099, "ebc080", "Stationery"),
        (1.621, 0.103, MOSS, "Card"),
    ):
        p.disc((0, y, 0), r, 0.016, c, stock, 56, edge=FLAX)
    for i in range(32):
        a = tau * i / 32
        ray = Vector((cos(a), 0, sin(a)))
        if i % 4 == 0:
            p.local((ray.x * 1.846, 0, ray.z * 1.846), (0, -i * 360 / 32, 0))
            p.flat([(-0.131, 0), (0, 0.054), (0.116, 0), (0, -0.054)], 0.101, 0.014, BRASS, "Gold")
            p.local()
        else:
            p.beam(ray * 1.806 + Y * 0.094, ray * 1.914 + Y * 0.094, 0.038, IVORY, "Kraft", 0.013, Y)
    for sign in (-1, 1):
        for scale, dy, h, dye in (
            (1.04, -0.136, 0.109, INK),
            (1, -0.082, 0.114, FLAX),
            (0.978, -0.024, 0.118, IVORY),
        ):
            page = [
                (0.026, -0.877),
                (0.312, -0.751),
                (0.743, -0.662),
                (1.128, -0.696),
                (1.128, 0.021),
                (0.779, 0.074),
                (0.382, -0.025),
                (0.026, -0.232),
            ]
            p.flat([(sign * x * scale, z + dy) for x, z in page], h, 0.019, dye, "Stationery")
        for j in range(3):
            z = -0.47 + j * 0.16
            p.stroke(
                [
                    (sign * 0.198, 0.118, z - 0.115),
                    (sign * 0.535, 0.118, z),
                    (sign * 0.949, 0.118, z + 0.014),
                ],
                0.024,
                OXIDE,
                "Kraft",
                0.014,
                Y,
            )
        base = (0, 0.056 + sign * 0.149)
        tip = (sign * 1.038, 0.866 + sign * 0.161)
        wing = [(sign * 0.187, 0.432 + sign * 0.15), (sign * 0.562, 0.741 + sign * 0.153)]
        edge = [(sign * 0.675, 0.177 + sign * 0.153), (sign * 0.348, 0.104 + sign * 0.159)]
        p.flat([base, *wing, tip], 0.114, 0.015, CREAM, "Kraft")
        p.flat([base, tip, *edge], 0.112, 0.013, "dbe793", "Stationery")
        p.beam((base[0], 0.115, base[1]), (tip[0], 0.115, tip[1]), 0.034, INK, "Card", 0.012, Y)
    p.slab((0, 0.116, 0.063), (0.072, 0.019, 0.607), BRASS, "Gold")
    p.disc((-0.223, 0.116, 1.055), 0.223, 0.018, BRASS, "Gold", 24)
    p.ring((-0.223, 0.116, 1.055), 0.298, 0.024, 0.015, IVORY, n=24, start=0, end=234)
    book.block((-0.837, 0, 0), 3.12, 3.12, 0.105, role="Deck")
    book.block((-0.837, 0, 0), 3.82, 1.413, 0.092, role="Deck")
    book.block((-0.837, 0, 0), 1.413, 3.82, 0.092, role="Deck")


def _seat(book: Book, bed: Part, label: str) -> None:
    p = book.part(label + "Seat", parent=bed)
    level = LEVEL + SIZE["chair"]
    for j in range(4):
        r = 1.116 - j * 0.109
        p.ring(
            (0, level, 0),
            r,
            0.095,
            0.076,
            ("c87842", "db8c47", "eca75f", "de8d4d")[j],
            "Kraft",
            15,
            133,
            227,
            edge=OXIDE,
        )
    for j in range(5):
        a = pi + (j - 2) * 0.373
        u = X * cos(a) + Z * sin(a)
        p.beam(
            u * 0.533 + Y * (level - 0.109), u * 1.082 + Y * (level - 0.109), 0.065, INK, "Kraft", 0.092, Y
        )
        p.rod(u * 0.929 + Y * LEVEL, u * 0.929 + Y * (level - 0.119), 0.051, MOSS, "Card", 6)
        for r in (1.069, 0.742):
            p.disc(u * r + Y * (level + 0.004), 0.017, 0.013, BRASS, "Gold", 6)
    for j in range(-2, 3):
        a = pi + j * 0.326
        u = X * cos(a) + Z * sin(a)
        book.block(u * 0.912 + Y * LEVEL, 0.433, 0.316, SIZE["chair"], -j * 18.68, role="Seat", parent=bed)


def _tree(p: Part, first: bool) -> None:
    pal = (
        ("196b65", "428961", "72ad53", "95c155", "bfd775")
        if first
        else ("aa562e", "d5752f", "e99b34", "f6b439", "fcda65")
    )
    tilt = 1 if first else -1
    roots = [
        Vector((0, 0.227, 0)),
        Vector((0.026, 1.067, -0.043 * tilt)),
        Vector((-0.076, 1.913, 0.027 * tilt)),
        Vector((0.012, 2.884, 0.027 * tilt)),
        Vector((0.035, 3.755, 0)),
        Vector((0, 4.31, 0)),
    ]
    bough(p, roots, 0.155, 0.024, 8)
    for i in range(14):
        a = i * 2.4 + 0.313 * tilt
        ray = X * cos(a) + Z * sin(a)
        tier = i / 14
        height = 2.721 + 1.762 * tier
        width = 0.544 + 0.138 * sin(tier * pi) - 0.553 * tier**4
        centre = ray * width + Y * height
        normal = (ray * 0.806 + Y * 0.76).normalized()
        start = roots[2].lerp(roots[4], tier * 0.913)
        joint = start.lerp(centre, 0.59) - Y * 0.097
        bough(p, [start, joint, centre], 0.057, 0.018, 5)
        color = pal[min(4, int(tier * 2.71) + i % 3)]
        cushion(p, centre, 0.421, 0.943, color, normal, i)
        cushion(p, centre + Y * 0.121, 0.366, 0.901, tint(color, 0.103), Y, i + 1)
        for j in range(-1, 2):
            direction = (ray * 1.043 + Y * 0.51 + Y.cross(ray) * j * 0.644).normalized()
            end = centre + direction * (0.482 - 0.069 * abs(j))
            leaf(p, centre, end, direction.cross(Y) * 0.117, Y * 0.117, pal[(i + j) % 3 + 2])
    for j in range(3):
        a = j * tau / 3
        ray = X * cos(a) + Z * sin(a)
        p.rod(ray * 0.466 + Y * 0.248, ray * 0.081 + Y * 1.31, 0.029, OXIDE, "Kraft", 6)
    for y in (1.158, 1.235, 1.302):
        p.ring((0.009, y, -0.031 * tilt), 0.154, 0.033, 0.054, FLAX, "Kraft", 9)


def _tree_bed(book: Book, side: int) -> None:
    label = "Spring" if side > 0 else "Autumn"
    p = book.part(label + "Garden", (POOL_X, 0, POOL_Z * side))
    p.disc((0, 0.233, 0), 0.697, 0.179, INK, "Kraft", 20, edge=OXIDE)
    p.disc((0, 0.274, 0), 0.612, 0.061, "78974a", "Leaf", 20)
    p.ring((0, 0.376, 0), 0.662, 0.094, 0.162, MOSS, "Kraft", 20, edge="48846b")
    p.ring((0, 0.41, 0), 0.691, 0.138, 0.048, IVORY, "Card", 20, edge=FLAX)
    for i in range(15):
        a = i * tau / 15
        ray = X * cos(a) + Z * sin(a)
        centre = ray * 0.387 + Y * 0.272
        for j in (-1, 0, 1):
            end = centre + ray * 0.097 + Y * (0.193 + 0.076 * cos(a * 4 + j)) + Y.cross(ray) * (0.139 * j)
            leaf(p, centre, end, Y.cross(ray) * 0.071, Y * 0.055, ("589b59", "a5be5e", "cece58")[j + 1])
    _tree(book.part(label + "Sapling", parent=p), side > 0)
    _seat(book, p, label)
    for k in (-1, 0, 1):
        book.block((0, LEVEL, k * 0.45), 1.397 if k == 0 else 1.065, 0.482, 0.337, role="Planter", parent=p)
    book.block((0, 0, 0), 0.317, 0.341, 2.584, role="Trunk", parent=p)


def make_square() -> None:
    book = Book("ShurenSquare")
    _square(book)
    _seal(book)
    for side in (-1, 1):
        _tree_bed(book, side)
    book.save()
