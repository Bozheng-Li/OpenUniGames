"""Common stepped parvis, glazed box office, operable entrances and load-bearing north pylons."""

from __future__ import annotations

from math import cos, sin, tau

from craft import CORE, CUT, GOLD, KRAFT, PALE, Book, Part, Vector, X, Y, Z, turn
from east_arena_frame import (
    ARENA,
    BONE,
    CELADON,
    INDIGO,
    JEWEL,
    LEMON,
    MINT,
    PRACTICE,
    PUMPKIN,
    RIM,
    SILK,
    STEEL,
    STONE,
    Hall,
)
from east_binding import DOOR, FLOOR, HEAD, RISE
from garden import flower_bed
from joinery import SILL, arc_frame, wall
from lettering import capitals


def parvis(book: Book) -> None:
    """Keep the outer benches and all eight pairs of track marks in the notch below the dais."""
    p = book.part("Parvis")
    # Walkable stadium forecourt, cut away on the track and tennis sides.
    bands = [
        (-10.95, -5.42, 21.78, 22.50),
        (-12.24, -5.42, 22.50, 23.82),
        (-13.12, -4.12, 23.82, 24.37),
        (-13.13, -3.29, 24.37, 24.81),
        (-13.52, 13.49, 24.81, 25.38),
        (-14.51, 14.994, 25.38, 37.22),
        (-13.79, 14.53, 37.22, 38.32),
        (-11.73, 13.48, 38.32, 38.82),
    ]
    for left, right, south, north in bands:
        x = (left + right) / 2
        z = (south + north) / 2
        w, d = right - left, north - south
        p.slab((x, 0.041, z), (w, 0.126, d), STONE, "Corrugated", KRAFT)
        p.slab((x, RISE - 0.028, z), (w, 0.056, d), PALE, "Card", SILL)
        book.block((x, 0, z), w, d, RISE, role="Deck")
    # Two different paving rhythms draw a continuous path up the centre and across to the side doors.
    for j in range(18):
        z = 25.221 + j * 0.741
        p.slab((2.68, RISE + 0.003, z), (1.846, 0.009, 0.725), SILK if j % 3 else BONE, "Kraft", STONE)
        for sign in (-1, 1):
            p.slab((2.68 + sign * 0.847, RISE + 0.011, z), (0.028, 0.011, 0.587), STEEL, "Card")
            if j % 3 == 1:
                p.slab((2.68 + sign * 0.737, RISE + 0.011, z), (0.142, 0.012, 0.146), GOLD, "Gold")
    for j in range(10):
        x = -0.222 + j * 0.479
        p.slab((x, RISE + 0.017, 32.535), (0.462, 0.011, 1.634), CUT if j % 2 else BONE, "Book", SILL)
        p.slab((x, RISE + 0.025, 31.819), (0.454, 0.008, 0.025), JEWEL, "Card")
    for x, z, n in ((ARENA.x, 22.022, 4), (PRACTICE.x, 25.281, 6)):
        bay = 1.128 if x < 0 else 1.781
        for j in range(n):
            for sign in (-1, 1):
                p.slab(
                    (x + sign * bay * 0.5, RISE + 0.006, z + j * 0.398),
                    (bay - 0.019, 0.012, 0.382),
                    BONE if j % 2 else SILK,
                    "Card",
                    STONE,
                )
                p.slab(
                    (x + sign * (bay - 0.177), RISE + 0.012, z + j * 0.398),
                    (0.224, 0.012, 0.342),
                    CORE,
                    "Kraft",
                )
    # These two asters keep the source garden names and their thin-edged ceramic pots.
    for suffix, x, z in (("-4.479", -10.14, 22.77), ("4.479", 12.152, 26.122)):
        root = (x, RISE + 0.001, z)
        flower_bed(
            book.part(f"Fennel{suffix}"), root, 0.873, 0.428, (SILK, LEMON, PUMPKIN), round(x * 173), 14
        )
        book.block(root, 1.58, 0.765, 0.55, role="Planter")
    for side in (-1, 1):
        x = 2.68 + side * 1.372
        for j in range(2):
            z = 27.56 + j * 8.57
            p.slab((x, RISE + 0.029, z), (0.489, 0.054, 1.237), STONE, "Corrugated", SILL)
            p.slab((x, RISE + 0.062, z), (0.458, 0.017, 1.164), BONE, "Card", CORE)
            for k in range(3):
                p.slab((x, RISE + 0.077, z + 0.377 * (k - 1)), (0.343, 0.013, 0.258), SILK, "Card")


def _floors(book: Book, hall: Hall, p: Part) -> None:
    outline = hall.contour(FLOOR, inset=-0.079)
    p.panel(outline[:-1], -Y * RISE, "e6be87", "Kraft", SILL)
    # The broad floor colliders finish under the walls. The entries and flights have dedicated treads.
    for j in range(hall.count // 4):
        a, b = outline[j * 2], outline[j * 2 + 2]
        w = (a.x + b.x) / 2
        for side in (-1, 1):
            book.block((hall.x, RISE, hall.z + side * (a.z + b.z) / 2), 2 * w, b.z - a.z, RISE, role="Deck")
        if hall.corners and b.z >= hall.rz + 0.07:
            break
    p.band(
        hall.contour(FLOOR + 0.009, inset=0.086),
        hall.contour(FLOOR + 0.009, inset=0.178),
        -Y * 0.014,
        BONE,
        "Card",
        CORE,
    )
    # Carpentry marks follow the curved court edge, separate from the printed field underfoot.
    for j in range(hall.count):
        a, b = hall.at(j, FLOOR + 0.012, inset=0.228), hall.at(j + 1, FLOOR + 0.012, inset=0.228)
        p.beam(a.lerp(b, 0.12), a.lerp(b, 0.88), 0.023, JEWEL, "Card", 0.008, Y)


def _window(p: Part, w: float, index: int) -> None:
    """One double light with an awning pane and a folded stone sill."""
    wall(p, 0, FLOOR + 0.126, 0, w + 0.009, 0.26, 0.201, STONE, "Kraft", CORE, BONE)
    wall(p, 0, FLOOR + 0.238, -0.04, w + 0.012, 0.073, 0.248, SILK, "Card", CORE)
    wall(p, 0, RIM - 0.126, -0.042, w + 0.015, 0.209, 0.239, BONE, "Card", STONE, SILK)
    wall(p, 0, RIM - 0.041, -0.103, w + 0.042, 0.071, 0.302, STEEL, "Card", SILL)
    for s in (-1, 1):
        x = s * w * 0.25
        c = ("6c9dac", "5288a1", "74abb4", "447f96", "538899")[(index + s) % 5]
        wall(p, x, 1.587, 0.064, w * 0.5 - 0.023, 2.061, 0.024, c, "Cellophane", STEEL, c)
        if (index + s) % 3 == 1:
            p.face(
                [
                    (x - 0.201 * w, 2.56, 0.06),
                    (x - 0.095 * w, 2.56, 0.06),
                    (x + 0.166 * w, 1.716, 0.06),
                    (x + 0.074 * w, 1.716, 0.06),
                ],
                "90c6c8",
                "Cellophane",
            )
        wall(p, x, 2.274, 0.017, w * 0.5, 0.044, 0.103, INDIGO, "Card", STEEL, BONE)
    wall(p, 0, 1.579, 0.021, 0.061, 2.066, 0.11, STEEL, "Card", INDIGO, BONE)
    wall(p, -w * 0.5, 1.551, -0.016, 0.119, 2.522, 0.218, BONE, "Card", CORE, SILK)
    wall(p, -w * 0.5, 1.582, -0.099, 0.049, 2.362, 0.096, SILK, "Card", STONE)
    wall(p, -w * 0.5, FLOOR + 0.102, -0.146, 0.169, 0.187, 0.288, JEWEL, "Kraft", CORE)
    if index % 2 == 0:
        # The lower pairs are open on the front edge, like two folded sides of a white reed.
        for side in (-1, 1):
            p.beam(
                (side * 0.047, FLOOR + 0.179, -0.139),
                (side * 0.025, RIM - 0.084, -0.071),
                0.043,
                SILK,
                "Card",
                0.098,
            )
        p.slab((0, FLOOR + 0.217, -0.114), (0.186, 0.114, 0.223), BONE, "Card", SILL)
        p.slab((0, FLOOR + 0.226, -0.231), (0.113, 0.052, 0.024), STEEL, "Card", CORE)
    if index % 3 == 1:
        p.slab((0, 1.56, 0.117), (w, 0.084, 0.091), STEEL, "Card", SILL)
        p.slab((0, 1.56, 0.169), (w * 0.727, 0.056, 0.017), CELADON, "Frost")


def _threshold(book: Book, p: Part, w: float, at: Vector, yaw: float, south: bool, main: bool) -> None:
    """The first broad riser is the shared terrace. This one meets the interior hardwood."""
    span = (2.414 if main else w + 0.339) if south else w + 0.092
    landing = 0.941 if south else 0.603
    p.slab((0, RISE * 1.5, -landing / 2 + 0.028), (span, RISE, landing + 0.146), BONE, "Corrugated", SILL)
    p.slab(
        (0, FLOOR - 0.024, -landing / 2 - 0.016), (span + 0.038, 0.049, landing + 0.101), SILK, "Card", STONE
    )
    for k in range(3):
        p.slab(
            (0, FLOOR + 0.005, -landing + 0.036 + k * 0.051),
            (span - 0.081, 0.009, 0.023),
            JEWEL if main else PUMPKIN,
            "Card",
        )
    for k in range(-4, 5):
        p.slab((0.22 * k, FLOOR + 0.003, -0.084), (0.032, 0.006, 0.101), CORE, "Kraft")
    book.block(
        at + turn(0, yaw, 0) @ Vector((0, RISE, -landing / 2 + 0.012)),
        span,
        landing + 0.105,
        RISE,
        yaw,
        "Deck",
    )


def _portal(book: Book, hall: Hall, key: str, notch: int, hood: Part) -> None:
    half = 1.262 if hall.main and key in {"East", "West"} else 1
    a, b = hall.at(notch - half), hall.at(notch + half)
    mid = (a + b) / 2
    p = book.part("HallStair" if hall.main and key == "South" else hall.name + key + "Entry", hall.base)
    w, yaw = arc_frame(p, a, b)
    base = hall.base + mid
    front = key == "South"
    _threshold(book, p, w, base, yaw, front, hall.main)
    for side in (-1, 1):
        x = side * (w / 2 - 0.065)
        wall(p, x, 1.535, -0.151, 0.146, 2.598, 0.352, BONE, "Card", CORE, SILK)
        wall(p, x, 1.579, -0.188, 0.067, 2.493, 0.071, SILK, "Card", STONE)
        wall(p, x, FLOOR + 0.104, -0.192, 0.214, 0.208, 0.423, INDIGO, "Card", SILL)
        # The bi-folds stow against each jamb, leaving sightlines on both axes.
        for j in range(2):
            u = x - side * (0.063 + j * 0.035)
            z = 0.08 + j * 0.227
            p.slab((u, 1.52, z), (0.041, 2.237, 0.241), MINT, "Cellophane", STEEL)
            p.slab((u, 1.52, z + 0.106), (0.049, 2.261, 0.031), JEWEL, "Card", SILL)
            for yy in (0.423, 1.271, 2.598):
                p.slab((u, yy, z), (0.047, 0.052, 0.238), STEEL, "Card", CORE)
        p.rod((x - side * 0.155, 1.113, 0.363), (x - side * 0.155, 1.486, 0.363), 0.021, GOLD, "Gold", 6)
        book.block(
            base + turn(0, yaw, 0) @ Vector((x - side * 0.041, FLOOR, 0.154)),
            0.224,
            0.668,
            DOOR,
            yaw,
            "Trunk",
        )
    wall(p, 0, HEAD + 0.076, -0.162, w + 0.058, 0.151, 0.328, SILK, "Card", SILL, BONE)
    wall(p, 0, HEAD + 0.068, -0.195, w - 0.21, 0.087, 0.044, STEEL, "Card", CORE)
    if not front:
        for side in (-1, 1):
            p.slab(
                (side * (w * 0.5 - 0.063), HEAD - 0.27, -0.204),
                (0.094, 0.422, 0.044),
                LEMON if hall.main else CELADON,
                "Lamplight",
                CORE,
            )
        return
    arc_frame(hood, a + turn(0, yaw, 0) @ (Z * 0.088), b + turn(0, yaw, 0) @ (Z * 0.088))
    # The projecting ticket canopy lifts with the shell and clears both folded doors.
    hood.slab((0, RIM + 0.108, -0.52), (w + 0.841, 0.126, 1.341), SILK, "Corrugated", SILL, BONE)
    hood.slab((0, RIM + 0.061, -0.668), (w + 0.927, 0.061, 1.131), MINT, "Card", JEWEL)
    for x in (-1.431, -0.675, 0.675, 1.431):
        hood.beam((x, RIM + 0.566, -0.119), (x, RIM + 0.176, -1.021), 0.074, STEEL, "Card")
        hood.beam((x, RIM + 0.029, -0.233), (x, RIM + 0.029, -1.172), 0.034, LEMON, "Lamplight")
    wall(hood, 0, RIM + 0.239, -1.258, w + 0.808, 0.381, 0.132, INDIGO, "Card", CORE, BONE)
    wall(hood, 0, RIM + 0.441, -1.281, w + 0.846, 0.041, 0.154, SILK, "Card", SILL)
    capitals(hood, "HANDBALL" if hall.main else "BASKETBALL", (0, RIM + 0.236, -1.279), 0.199, SILK)
    for sign in (-1, 1):
        hood.oval((sign * 1.402, RIM + 0.233, -1.289), 0.098, 0.098, 0.034, LEMON, "Gold", 10)
        hood.oval((sign * 1.402, RIM + 0.233, -1.294), 0.059, 0.059, 0.019, PUMPKIN, "Origami", 8)
    # A blind-stamped sunflower becomes visible under the awning when the hall is opened.
    y = RIM + 0.026
    for k in range(14):
        d = Vector((cos(k * tau / 14), 0, sin(k * tau / 14)))
        side = d.cross(Y) * 0.056
        centre = Vector((0, y, -0.678))
        hood.panel(
            [centre + d * 0.096, centre + d * 0.217 + side, centre + d * 0.393, centre + d * 0.217 - side],
            Y * 0.014,
            SILK if k % 2 else LEMON,
            "Origami",
            CORE,
        )
    hood.disc((0, y + 0.009, -0.678), 0.148, 0.045, JEWEL, "Card", 16, edge=STEEL)
    hood.disc((0, y - 0.029, -0.678), 0.096, 0.02, GOLD, "Gold", 12)
    hood.local()


def _axle(book: Book, hall: Hall, shell: Part) -> None:
    """A high rear pin lets the lifted glass clear the north walk without shrinking the roof."""
    p = book.part(hall.name + "Gantry", hall.base)
    x = 1.734 if hall.main else 1.949
    top = hall.pin
    z = hall.throw
    for side in (-1, 1):
        foot = Vector((side * x, RISE, hall.rz + 0.339))
        joint = Vector((side * x, top, z))
        # Both cheek plates meet a pier, with an open triangular brace under the step.
        p.slab(foot + Y * 0.131, (0.503, 0.262, 0.502), INDIGO, "Corrugated", CORE)
        p.slab(foot + Y * 0.296, (0.453, 0.087, 0.456), SILK, "Card", SILL)
        book.block(hall.base + foot, 0.496, 0.494, 2.924, role="Trunk")
        for sign in (-1, 1):
            offset = X * (sign * 0.101)
            p.beam(foot + offset, joint + offset, 0.091, SILK, "Card", 0.197, Z)
            p.beam(foot + offset + Z * 0.06, joint + offset + Z * 0.061, 0.037, STEEL, "Card", 0.116, Z)
        for n in range(7):
            point = foot.lerp(joint, (n + 0.72) / 8)
            p.beam(point - X * 0.098, point + X * 0.098, 0.086, STONE, "Kraft")
            if n % 2:
                p.beam(point - X * 0.098, point + X * 0.098 + (joint - foot) * 0.125, 0.047, CORE, "Card")
        p.rod(joint - X * 0.217, joint + X * 0.217, 0.174, INDIGO, "Card", 10)
        p.rod(joint + X * 0.211 * side, joint + X * 0.269 * side, 0.131, GOLD, "Gold", 10)
        p.rod(joint + X * 0.269 * side, joint + X * 0.285 * side, 0.074, JEWEL, "Card", 8)
        sleeve = joint - X * 0.355 * side
        shell.rod(sleeve - X * 0.138, sleeve + X * 0.138, 0.162, JEWEL, "Card", 10)
        attach = Vector((sleeve.x, hall.crown - 0.139, hall.eave_z - (0.187 if hall.main else 0.028)))
        shell.beam(attach, sleeve, 0.156, BONE, "Card", 0.126)
        shell.beam(attach + Z * 0.059, sleeve + Z * 0.059, 0.053, GOLD, "Gold")
    p.rod((-x, top, z), (x, top, z), 0.074, CORE, "Kraft", 10)
    for j in range(5):
        u = (j - 2) * 0.476
        p.rod((u - 0.21, top, z), (u + 0.21, top, z), 0.093, SILK if j % 2 else STEEL, "Card", 8)


def box_office(book: Book, hall: Hall, shell: Part) -> None:
    p = book.part(hall.name + "Outer", hall.base)
    _floors(book, hall, p)
    gated: set[int] = set()
    for key, index in hall.gates.items():
        gated.update(((index - 1) % hall.count, index))
        _portal(book, hall, key, index, shell)
    for i in range(hall.count):
        if i in gated:
            continue
        extra = 0.262 if hall.main else 0
        first = i + extra if i in (hall.gates["East"] + 1, hall.gates["West"] + 1) else i
        last = i + 1 - extra if i in (hall.gates["East"] - 2, hall.gates["West"] - 2) else i + 1
        a, b = hall.at(first), hall.at(last)
        w, yaw = arc_frame(p, a, b)
        _window(p, w, i)
        book.block(hall.base + (a + b) * 0.5 + Y * FLOOR, w + 0.033, 0.214, RIM - FLOOR, yaw)
    p.local()
    for i in range(hall.count):
        if i not in gated and (i - 1) % hall.count not in gated:
            p.disc(hall.at(i, RIM - 0.004), 0.139, 0.159, SILK, "Corrugated", 8, edge=CORE)
    _axle(book, hall, shell)
