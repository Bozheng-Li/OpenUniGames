"""A handball match on one side of the common walk, basketball training on the other."""

from __future__ import annotations

from math import cos, sin, tau

from craft import CORE, GOLD, Book, Part, Vector, Y, arc
from east_arena_frame import (
    BONE,
    CELADON,
    COQUELICOT,
    INDIGO,
    JEWEL,
    LEMON,
    MINT,
    PETROL,
    PUMPKIN,
    SILK,
    STEEL,
    STONE,
    Hall,
)
from east_binding import FLOOR, RAIL, RISE, SEAT
from joinery import SILL, wall
from lettering import capitals
from stadium import chair


def _boundary(p: Part, x: float, z: float, y: float, dye: str) -> None:
    p.stroke([(-x, y, -z), (x, y, -z), (x, y, z), (-x, y, z), (-x, y, -z)], 0.047, dye, "Card", 0.013, Y)
    p.beam((0, y, -z), (0, y, z), 0.041, dye, "Card", 0.012, Y)
    p.ring((0, y + 0.005, 0), 0.751, 0.042, 0.014, dye, "Card", 36)
    p.disc((0, y + 0.004, 0), 0.076, 0.013, dye, "Card", 12)


def _handball(book: Book, p: Part, hall: Hall) -> None:
    x, z = 4.326, 2.239
    p.slab((0, 0.006, 0), (2 * x + 0.561, 0.018, 2 * z + 0.482), JEWEL, "Book", STONE)
    p.slab((0, 0.013, 0), (2 * x, 0.011, 2 * z), "52adc1", "Card", PETROL)
    _boundary(p, x, z, 0.029, SILK)
    for side in (-1, 1):
        start = 90 if side > 0 else -90
        p.panel(arc((side * x, 0.021, 0), 1.709, 24, start, start + 180), -Y * 0.011, PETROL, "Card", INDIGO)
        p.ring((side * x, 0.032, 0), 1.742, 0.038, 0.014, SILK, "Card", 24, start, start + 180)
        for k in range(21):
            u = start + k * 180 / 21
            p.ring((side * x, 0.031, 0), 2.108, 0.032, 0.013, LEMON, "Card", 2, u, u + 5.078)
        p.slab(((x - 1.878) * side, 0.034, 0), (0.044, 0.014, 0.401), SILK, "Card")
        p.slab(((x - 0.554) * side, 0.035, 0), (0.044, 0.014, 0.176), LEMON, "Card")
        q = book.part(f"HandballNet{side}", (side * x, 0.036, 0), (0, side * 90, 0), parent=p)
        _goal(q)
        book.block(hall.base + Vector((side * (x + 0.297), FLOOR, 0)), 0.749, 2.426, 1.624, role="Rail")
    # A small pair of alternate-sport court ticks records the reuse of the main floor after the Games.
    for sign in (-1, 1):
        for i in range(8):
            u = (i - 3.5) * 0.674
            p.slab((u, 0.025, sign * 2.362), (0.131, 0.011, 0.056), SILK, "Book", CORE)


def _goal(p: Part) -> None:
    width, height = 1.154, 1.573
    for side in (-1, 1):
        x = width * side
        p.slab((x, 0.046, 0.329), (0.113, 0.092, 0.779), STEEL, "Card", CORE)
        p.stroke([(x, 0.036, 0.672), (x, height, 0.298), (x, height, 0)], 0.052, SILK, "Card")
        for j in range(9):
            h = height / 9
            p.slab(
                (x, (j + 0.5) * h, 0), (0.093, h + 0.001, 0.094), COQUELICOT if j % 2 else SILK, "Card", STONE
            )
            q = j / 9
            p.beam((x, height * q, 0.019), (x, height * q, 0.671 - q * 0.373), 0.013, BONE, "Card")
    for j in range(13):
        dx = 2 * width / 13
        p.slab(
            (-width + (j + 0.5) * dx, height, 0),
            (dx + 0.003, 0.096, 0.093),
            SILK if j % 2 else COQUELICOT,
            "Card",
            CORE,
        )
    for j in range(17):
        x = width * 2 * j / 16 - width
        p.stroke([(x, height, 0.021), (x, height, 0.298), (x, 0.019, 0.671)], 0.014, BONE, "Card")
    for j in range(11):
        h = height * j / 10
        z = 0.671 - 0.373 * j / 10 + 0.008
        p.beam((-width, h, z), (width, h, z), 0.014, SILK, "Card")
    p.beam((-width, 0.029, 0.677), (width, 0.029, 0.677), 0.047, STEEL, "Card")


def _basketball(book: Book, p: Part, hall: Hall) -> None:
    x, z = 3.866, 2.223
    p.slab((0, 0.005, 0), (8.218, 0.017, 4.931), PETROL, "Card", BONE)
    samples = ("efa452", "f2bb75", "ffd994", "f4be6c", "edb15d")
    for row in range(19):
        d = z * 2 / 19
        length = x * 2 / 4
        for i in range(4):
            coupon = (i * 17 + row * 13 + row // 2) % len(samples)
            p.slab(
                ((i - 1.5) * length, 0.013, (row - 9) * d),
                (length - 0.007, 0.012, d - 0.005),
                samples[coupon],
                "Kraft",
                CORE,
            )
    _boundary(p, x, z, 0.039, SILK)
    p.disc((0, 0.024, 0), 0.697, 0.013, COQUELICOT, "Card", edge=CORE)
    p.disc((0, 0.026, 0), 0.571, 0.011, PUMPKIN, "Card", edge=CORE)
    for side in (-1, 1):
        start = 90 if side > 0 else -90
        rear = side * (x - 1.706)
        p.slab((side * (x - 0.852), 0.022, 0), (1.704, 0.012, 1.342), COQUELICOT, "Card", STONE)
        p.ring((rear, 0.035, 0), 0.649, 0.038, 0.012, SILK, "Card", 26)
        for sign in (-1, 1):
            p.beam(
                (side * x, 0.036, sign * 0.672), (rear, 0.036, sign * 0.672), 0.036, SILK, "Card", 0.013, Y
            )
            for k in range(3):
                p.slab(
                    (side * (x - 0.44 - k * 0.335), 0.036, sign * 0.741), (0.028, 0.013, 0.12), INDIGO, "Card"
                )
        p.beam((rear, 0.036, -0.674), (rear, 0.036, 0.674), 0.041, SILK, "Card", 0.013, Y)
        p.ring((side * x, 0.036, 0), 2.124, 0.039, 0.013, INDIGO, "Card", 33, start, start + 180, 1.001)
        p.ring((side * (x - 0.171), 0.036, 0), 0.382, 0.029, 0.013, LEMON, "Card", 18, start, start + 180)
        q = book.part(f"PracticeHoop{side}", (side * x, 0, 0), (0, side * 90, 0), parent=p)
        _hoop(q)


def _hoop(p: Part) -> None:
    """A portal-supported basket leaves the whole side aisle open under the net."""
    level = 2.873
    for side in (-1, 1):
        tip = (side * 0.511, level + 0.238, 0.061)
        foot = (side * 1.171, 2.439, 0.934)
        knee = (side * 1.171, 2.449, 0.579)
        p.stroke([foot, knee, tip], 0.098, INDIGO)
        p.stroke([(side * 0.547, 2.437, 0.942), (side * 0.547, 2.437, 0.563), tip], 0.085, SILK)
        p.beam((side * 0.195, level - 0.021, 0.002), (side * 0.154, level - 0.13, -0.148), 0.034, PUMPKIN)
    wall(p, 0, level + 0.362, 0.003, 1.672, 0.901, 0.062, MINT, "Cellophane", SILK, MINT)
    for x in (-0.816, 0.816):
        wall(p, x, level + 0.363, -0.028, 0.051, 0.937, 0.109, SILK, "Card", STONE)
    for dy in (-0.087, 0.813):
        wall(p, 0, level + dy, -0.031, 1.68, 0.059, 0.113, SILK, "Card", STONE)
    p.stroke(
        [
            (-0.281, level, -0.029),
            (-0.281, level + 0.387, -0.029),
            (0.281, level + 0.387, -0.029),
            (0.281, level, -0.029),
        ],
        0.039,
        COQUELICOT,
        "Card",
    )
    p.slab((0, level - 0.006, -0.089), (0.394, 0.068, 0.138), COQUELICOT, "Card", CORE)
    p.ring((0, level + 0.012, -0.311), 0.259, 0.044, 0.052, COQUELICOT, "Card", 20, edge=PUMPKIN)
    for j in range(12):
        a, b = j * tau / 12, (j + 0.5) * tau / 12
        q, r = (
            (cos(a) * 0.237, level - 0.023, sin(a) * 0.237 - 0.311),
            (cos(b) * 0.169, level - 0.234, sin(b) * 0.169 - 0.311),
        )
        p.beam(q, r, 0.013, SILK)
        p.beam((cos(a + tau / 12) * 0.237, level - 0.023, sin(a + tau / 12) * 0.237 - 0.311), r, 0.013, SILK)
        p.beam(r, (cos(a) * 0.141, level - 0.392, sin(a) * 0.141 - 0.311), 0.012, BONE)
    p.ring((0, level - 0.377, -0.311), 0.153, 0.021, 0.022, SILK, "Card", 14)


def _stands(book: Book, hall: Hall, p: Part) -> None:
    """Four stepped banks with a central sightline and an independent stair on every aisle."""
    master: dict[str, Part] = {}
    first = 3.411 if hall.main else 2.703
    pitch = 0.601 if hall.main else 0.632
    module = 0.525 if hall.main else 0.556
    rows = (5, 4, 3, 1) if hall.main else (3, 3)
    for sign in (-1, 1):
        for side in (-1, 1):
            name = f"{hall.name}Stand{side}_{sign}"
            frame = book.part(name, parent=p)
            x = 1.558 * side
            # Both steps of each riser can be visited from the court by a walking character.
            for j in range(len(rows) * 2):
                y = (j + 1) * RISE
                z = sign * (first + (j + 0.5) * pitch * 0.5)
                frame.slab((x, y * 0.5, z), (0.739, y, pitch * 0.5), BONE, "Corrugated", CORE)
                frame.slab((x, y - 0.013, z), (0.748, 0.029, pitch * 0.5), SILK, "Card", STONE)
                frame.slab((x, y + 0.004, z - sign * 0.113), (0.615, 0.011, 0.031), INDIGO, "Card", CORE)
                book.block(hall.base + Vector((x, FLOOR, z)), 0.735, pitch * 0.5, y, role="Deck")
            start = Vector((side * 1.216, RISE, sign * (first + 0.129)))
            end = Vector((side * 1.216, len(rows) * 2 * RISE, sign * (first + pitch * len(rows) + 0.092)))
            frame.beam(start + Y * RAIL, end + Y * RAIL, 0.067, JEWEL)
            frame.beam(start + Y * 0.467, end + Y * 0.467, 0.031, BONE)
            for k in range(len(rows) + 1):
                q = start.lerp(end, k / len(rows))
                frame.rod(q - Y * 0.096, q + Y * RAIL, 0.027, STEEL, "Card", 6)
                frame.disc(q + Y * 0.012, 0.046, 0.07, GOLD, "Gold", 6)
            book.block(
                hall.base + Vector((start.x, FLOOR, (start.z + end.z) / 2)),
                0.062,
                abs(start.z - end.z),
                RAIL + end.y,
                role="Rail",
            )
            for j, n in enumerate(rows):
                z = sign * (first + (j + 0.5) * pitch)
                height = (j + 1) * 2 * RISE
                length = n * module
                centre = side * (1.926 + length * 0.5)
                frame.slab(
                    (centre, height / 2, z), (length, height, pitch - 0.003), STONE, "Corrugated", CORE
                )
                frame.slab(
                    (centre, height - 0.028, z), (length + 0.019, 0.059, pitch - 0.007), BONE, "Card", CORE
                )
                frame.slab(
                    (centre, height - 0.126, z - sign * 0.324),
                    (length, 0.109, 0.027),
                    PETROL if j % 2 else INDIGO,
                    "Card",
                    SILK,
                )
                book.block(
                    hall.base + Vector((centre, FLOOR, z)), length, pitch - 0.023, height + 0.849, role="Seat"
                )
                for k in range(n):
                    colour = (
                        (JEWEL, "457eb4", CELADON, "457eb4")
                        if sign > 0
                        else ("f8bd49", PUMPKIN, COQUELICOT, "f8bd49")
                    )[(k // 2 + j) % 4]
                    q = (side * (1.926 + (k + 0.5) * module), height, z)
                    rot = (0, 180 if sign < 0 else 0, 0)
                    tag = (
                        f"{hall.name}Seats{side}_{k}"
                        if sign == 1 and j == 0 and k < 3
                        else f"{name}Row{j}Seat{k}"
                    )
                    if colour in master:
                        book.link(master[colour], tag, q, rot, parent=p)
                    else:
                        seat = book.part(tag, q, rot, parent=p)
                        chair(seat, colour)
                        seat.slab((0, SEAT + 0.301, 0.18), (0.132, 0.059, 0.042), SILK, "Card", STONE)
                        master[colour] = seat
            edge = (first + len(rows) * pitch + 0.097) * sign
            frame.slab((x, end.y * 0.5, edge - sign * 0.042), (0.739, end.y, 0.133), BONE, "Corrugated", CORE)
            frame.slab((x, end.y - 0.014, edge - sign * 0.046), (0.743, 0.031, 0.129), SILK, "Card", SILL)
            book.block(hall.base + Vector((x, FLOOR, edge - sign * 0.047)), 0.735, 0.127, end.y, role="Deck")
            frame.beam((1.207 * side, end.y + 0.991, edge), (1.933 * side, end.y + 0.991, edge), 0.048, STEEL)
            frame.rod(
                (1.892 * side, end.y, edge), (1.892 * side, end.y + 0.991, edge), 0.031, JEWEL, "Card", 6
            )
            book.block(hall.base + Vector((x, FLOOR + end.y, edge)), 0.712, 0.074, 0.99, role="Rail")


def _ball(p: Part, centre: Vector, radius: float, color: str, trim: str) -> None:
    """A small stitched twelve-gore ball sits on the dowels, no borrowed textures."""
    count = 12

    def point(a: float, b: float, growth: float = 1) -> Vector:
        return centre + Vector((cos(a) * cos(b), sin(b), sin(a) * cos(b))) * (radius * growth)

    for j in range(6):
        b, bb = (j - 3) * tau / 12, (j - 2) * tau / 12
        for i in range(count):
            a, aa = i * tau / count, (i + 1) * tau / count
            p.face(
                [point(a, b), point(a, bb), point(aa, bb), point(aa, b)],
                color if i % 3 or j % 3 else PUMPKIN,
                "Origami",
            )
    for k in range(4):
        a = k * tau / 4
        p.stroke([point(a, (j - 3) * tau / 12, 1.012) for j in range(7)], 0.009, trim, "Card")
    p.stroke([point(i * tau / count, 0, 1.01) for i in range(count + 1)], 0.009, trim, "Card")


def _basket(book: Book, hall: Hall, p: Part) -> None:
    x = -5.16 if hall.main else -4.261
    z = -2.258 if hall.main else -2.096
    rack = book.part(hall.name + "Trolley", (x, 0, z), (0, 90, 0), parent=p)
    for side in (-1, 1):
        for s in (-1, 1):
            u, w = 0.487 * side, 0.14 * s
            rack.rod((u, 0.074, w), (u, 0.853, w), 0.025, STEEL, "Card", 6)
            rack.oval((u, 0.074, w - 0.031), 0.071, 0.071, 0.064, INDIGO, "Card", 9, edge=CORE)
            rack.oval((u, 0.075, w - 0.043), 0.026, 0.026, 0.018, SILK, "Card", 7)
        for h in (0.199, 0.521):
            rack.beam((-0.511, h, side * 0.084), (0.511, h, side * 0.084), 0.044, JEWEL)
            rack.beam((side * 0.484, h, -0.131), (side * 0.484, h, 0.131), 0.036, INDIGO)
        rack.beam((side * 0.487, 0.84, -0.153), (side * 0.487, 0.84, 0.153), 0.042, GOLD)
    for j in range(2):
        for k in range(3):
            if k == 0 and j == 1:
                continue
            _ball(
                rack,
                Vector(((k - 1) * 0.292, 0.319 + j * 0.323, 0)),
                0.126 if hall.main else 0.137,
                MINT if hall.main else PUMPKIN,
                JEWEL if hall.main else INDIGO,
            )
    book.block(hall.base + Vector((x, FLOOR, z)), 0.404, 1.104, 0.857, role="Table")


def _score(book: Book, hall: Hall, shell: Part) -> None:
    p = book.part(hall.name + "Score", (0, 4.186 if hall.main else 3.746, hall.rz - 0.283), parent=shell)
    wall(p, 0, 0, -0.104, 2.787, 1.068, 0.17, STEEL, "Corrugated", CORE, BONE)
    for side in (-1, 1):
        x = side * 0.678
        wall(p, x, 0.001, -0.135, 1.281, 0.906, 0.072, INDIGO, "Card", CORE)
        wall(p, x, 0.349, -0.142, 1.237, 0.161, 0.034, JEWEL if side < 0 else COQUELICOT, "Card")
        capitals(p, "HOME" if side < 0 else "AWAY", (x, 0.361, -0.164), 0.108, SILK)
        numbers = ("20", "26") if hall.main else ("12", "18")
        capitals(p, numbers[side > 0], (x, -0.078, -0.162), 0.376, LEMON)
        h = hall.crown - (4.186 if hall.main else 3.746) - 0.441
        p.rod((side * 1.087, 0.511, 0), (side * 1.087, h, 0.707), 0.024, STEEL, "Card", 6)
        p.beam((side * 1.087, 0.523, 0), (side * 1.341, 0.521, 0.454), 0.069, BONE)
    for j in range(2):
        p.oval((0, j * 0.184 - 0.153, -0.173), 0.051, 0.051, 0.037, GOLD, "Lamplight", 8)


def games(book: Book, hall: Hall, shell: Part) -> None:
    p = book.part(hall.name + "Court", hall.base + Y * FLOOR)
    if hall.main:
        _handball(book, p, hall)
    else:
        _basketball(book, p, hall)
    _stands(book, hall, p)
    _basket(book, hall, p)
    _score(book, hall, shell)
