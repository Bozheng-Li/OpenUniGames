"""Gate Four, the covered vehicle ramp and the small outdoor exercise strip."""

from __future__ import annotations

from math import cos, sin, tau

from craft import Book, Part, X
from lettering import capitals, mail_plane
from playing_stock import (
    BLUE,
    CHALK,
    CLAY,
    CORN,
    DUSK,
    EARTH,
    IRON,
    IVORY,
    MIST,
    NAVY,
    PINE,
    RED,
    SAND,
    SHORE,
    board,
    corners,
    filament,
    stripe,
)


def _booth(book: Book) -> None:
    x = -2.941
    p = book.part("GlazedGuardRoom", (x, 0, 0))
    p.slab((0, 0.094, 0), (1.534, 0.213, 1.686), DUSK, "Kraft", EARTH)
    p.slab((0, 0.574, 0), (1.441, 0.797, 1.6), IVORY, "Corrugated", SAND)
    p.slab((0, 0.991, 0), (1.527, 0.087, 1.673), CLAY, "Card", EARTH)
    p.slab((0, 2.397, 0), (1.473, 0.319, 1.617), BLUE, "Card", DUSK)
    for s in (-1, 1):
        p.slab((0.678 * s, 1.626, 0), (0.041, 1.232, 1.424), "75aabd", "Frost", DUSK)
        p.slab((0, 1.624, 0.737 * s), (1.326, 1.231, 0.041), "79bfc6", "Frost", IRON)
        for k in (-1, 1):
            p.slab((s * 0.674, 1.634, k * 0.747), (0.11, 1.287, 0.113), IVORY, "Card", SAND)
        p.slab((s * 0.697, 2.031, 0), (0.063, 0.067, 1.417), DUSK)
        p.slab((0, 2.03, 0.754 * s), (1.31, 0.067, 0.071), DUSK)
        p.slab((0, 1.52, 0.76 * s), (0.043, 0.99, 0.046), IVORY)
        p.slab((s * 0.716, 1.526, 0.29), (0.047, 0.99, 0.047), IVORY)
        for j in range(4):
            p.slab((0, 0.373 + 0.121 * j, s * 0.812), (0.934, 0.049, 0.026), SHORE)
        q = book.part("Marker" + str(s), (x, 2.404, s * 0.834), (0, 90 + 90 * s, 0))
        mail_plane(q, (0, 0, -0.013), 0.207, CHALK)
        for k in (-1, 1):
            q.slab((k * 0.361, 0, -0.01), (0.336, 0.023, 0.02), CORN)
    p.slab((0.348, 1.078, 0), (0.563, 0.057, 1.12), SAND, "Card", EARTH)
    p.slab((0.348, 1.291, 0.131), (0.087, 0.353, 0.489), DUSK)
    p.slab((0.399, 1.292, 0.131), (0.03, 0.271, 0.412), MIST)
    p.slab((-0.189, 0.713, 0.327), (0.491, 0.923, 0.13), PINE)
    book.block((x, 0, 0), 1.551, 1.713, 2.61)


def gate_four() -> None:
    book = Book("GateFour")
    _booth(book)
    p = book.part("RetractedScreen")
    p.slab((3.44, 1.248, 0), (0.479, 2.53, 1.317), SHORE, "Kraft", PINE)
    p.slab((3.447, 0.134, 0), (0.599, 0.267, 1.473), DUSK, "Card", IRON)
    p.slab((3.453, 2.413, 0), (0.586, 0.317, 1.513), CLAY, "Card", EARTH)
    # The X-shaped metal folding gate is fully stacked at one end of the lane.
    for j in range(4):
        x = 2.264 + j * 0.242
        p.slab((x, 0.834, 0), (0.059, 1.37, 0.206), IRON, "Card", DUSK)
        p.oval((x, 0.163, -0.049), 0.101, 0.101, 0.107, DUSK, n=10)
        for s in (-1, 1):
            p.beam((x, 0.287, s * 0.101), (x + 0.231, 1.324, s * 0.101), 0.041, IVORY)
            p.beam((x, 1.324, s * 0.134), (x + 0.231, 0.287, s * 0.134), 0.041, IVORY)
            p.slab((x + 0.123, 0.8, s * 0.162), (0.108, 0.091, 0.054), CORN)
        p.slab((x, 1.549, 0), (0.126, 0.104, 0.233), CLAY)
    p.slab((2.277, 0.813, 0.014), (0.173, 1.347, 0.503), BLUE, "Card", DUSK)
    p.slab((2.278, 1.426, 0), (0.22, 0.177, 0.57), CORN)
    for s in (-1, 1):
        p.slab((2.278, 1.127, s * 0.259), (0.126, 0.204, 0.047), DUSK)
        p.slab((2.276, 1.142, s * 0.291), (0.083, 0.131, 0.023), "a3f1c9")
        p.beam((2.279, 1.474, s * 0.147), (2.279, 2.567, s * 0.597), 0.091, SHORE)
        q = book.part("GatePlate" + str(s), (3.444, 1.47, s * 0.701), (0, 90 + 90 * s, 0))
        q.slab((0, 0, 0), (0.391, 0.764, 0.137), PINE)
        capitals(q, "4", (0, 0, -0.093), 0.454, CORN)
    book.block((3.426, 0, 0), 0.636, 1.523, 2.67)
    book.block((2.694, 0, 0), 1.067, 0.584, 1.59)
    book.block((2.282, 1.48, 0), 0.173, 1.173, 1.143)
    arch = book.part("FoldedPortico")
    arch.slab((0, 2.623, 0), (7.347, 0.181, 1.586), DUSK, "Card", IRON)
    for s in (-1, 1):
        arch.slab((0, 2.778, 0.806 * s), (7.473, 0.231, 0.153), IVORY, "Kraft", SAND)
        arch.slab((0, 2.662, 0.89 * s), (7.51, 0.071, 0.086), CLAY)
        arch.panel(
            [(-3.777, 2.891, 0.963 * s), (3.777, 2.891, 0.963 * s), (3.777, 3.133, 0), (-3.777, 3.133, 0)],
            (0, -0.064, 0),
            BLUE if s < 0 else SHORE,
            "Card",
            DUSK,
        )
        for i in range(-5, 6):
            x = 0.683 * i
            arch.beam((x, 2.903, s * 0.946), (x, 3.142, 0), 0.023, MIST)
        sign = book.part("GatewayNumber" + str(s), (0, 2.812, 0.909 * s), (0, 90 + 90 * s, 0))
        sign.slab((0, 0, 0), (2.323, 0.541, 0.086), DUSK, "Kraft", DUSK)
        for k in (-1, 1):
            sign.slab((0, k * 0.242, -0.044), (2.323, 0.022, 0.019), CORN)
        capitals(sign, "GATE 4", (0.199, 0, -0.071), 0.296, CHALK)
        mail_plane(sign, (-0.799, 0, -0.074), 0.194, CORN)
        for k in (-1, 1):
            sign.oval((k * 1.061, 0, -0.058), 0.041, 0.041, 0.036, CORN, n=9)
    arch.slab((0, 3.143, 0), (7.421, 0.079, 0.127), DUSK)
    for x in (-1.7, 1.7):
        arch.slab((x, 2.509, 0), (0.144, 0.071, 0.657), IVORY)
    book.block((0, 2.486, 0), 7.53, 1.917, 0.701)
    book.save()


def _barrier(book: Book) -> None:
    p = book.part("TicketMachine", (-1.359, 0, -0.941))
    p.slab((0, 0.189, 0), (0.461, 0.307, 0.418), DUSK)
    p.slab((0, 0.727, 0), (0.361, 1.059, 0.361), CORN, "Kraft", CLAY)
    p.slab((0, 1.087, -0.183), (0.267, 0.33, 0.061), NAVY)
    p.slab((0, 1.157, -0.217), (0.187, 0.106, 0.029), MIST)
    p.slab((0, 0.978, -0.229), (0.147, 0.03, 0.047), CHALK)
    p.slab((0, 1.311, 0), (0.406, 0.099, 0.426), IRON)
    q = book.part("GarageArm", (-1.343, 0.93, -0.631))
    q.oval((0, 0, -0.097), 0.151, 0.151, 0.199, IRON, n=13, edge=DUSK)
    q.oval((0, 0, -0.137), 0.086, 0.086, 0.053, CORN, n=11)
    q.slab((1.399, 0, 0), (2.681, 0.123, 0.094), IVORY)
    for j in range(8):
        a = 0.183 + j * 0.331
        q.panel(
            [
                (a, -0.061, -0.052),
                (a + 0.147, -0.061, -0.052),
                (a + 0.208, 0.061, -0.052),
                (a + 0.061, 0.061, -0.052),
            ],
            (0, 0, 0.104),
            RED,
        )
    book.block((-1.367, 0.143, -0.91), 0.473, 0.743, 1.211)
    book.block((0.091, 0.111, -0.626), 3.053, 0.107, 0.967, role="Rail")


def garage_one() -> None:
    book = Book("GarageOne")
    q = book.part("DescendingLane")
    # The depth beyond the shut arm is expressed by nested ribs, keeping the
    # entire visible ramp above the existing terrain and its collision plane.
    q.panel(
        [(-1.813, 0.199, -2.777), (1.813, 0.199, -2.777), (1.813, 0.069, 2.404), (-1.813, 0.069, 2.404)],
        (0, -0.154, 0),
        IRON,
        "Kraft",
        EARTH,
    )
    book.block((0, 0.069, -0.1865), 3.626, 5.181, 0.139, 180, "Ramp", rise=0.13)
    for j in range(23):
        z = -2.663 + j * 0.221
        y = 0.206 - 0.13 * (z + 2.777) / 5.181
        for s in (-1, 1):
            stripe(q, (s * 0.816, y, z + 0.056), (s * 1.419, y, z - 0.054), 0.041, IVORY if j < 11 else BLUE)
    for s in (-1, 1):
        stripe(q, (s * 0.523, 0.203, -2.019), (0, 0.195, -1.677), 0.111, CORN)
        q.panel(
            [
                (s * 1.763, 0.026, -2.779),
                (s * 1.763, 0.299, -2.779),
                (s * 1.763, 0.817, 1.807),
                (s * 1.763, 0.026, 2.623),
            ],
            (s * 0.271, 0, 0),
            IVORY,
            "Kraft",
            SAND,
        )
        q.beam((s * 1.91, 0.307, -2.779), (s * 1.91, 0.831, 1.821), 0.061, SHORE, depth=0.289, normal=X)
        for j in range(5):
            z = -2.513 + 0.697 * j
            q.beam((s * 1.874, 0.783 + z * 0.114, z), (s * 1.874, 0.219 + z * 0.114, z), 0.044, IRON)
        q.beam((s * 1.874, 0.489, -2.589), (s * 1.874, 0.831, 0.423), 0.053, DUSK)
        book.block((s * 1.908, 0.01, 0), 0.319, 5.527, 0.972, role="Rail")
    _barrier(book)
    r = book.part("Portal")
    for i in range(4):
        z = -0.316 + i * 0.927
        w = 1.766 - 0.156 * i
        h = 2.413 - i * 0.356
        color = [SHORE, "48747a", "395767", "293951"][i]
        for s in (-1, 1):
            r.slab((s * w, h / 2 + 0.017, z), (0.231, h, 0.243), color, "Card", DUSK)
            r.slab((s * w, 0.467, z - 0.024), (0.249, 0.79, 0.259), CORN)
            for j in range(3):
                r.slab((s * w, 0.232 + j * 0.227, z - 0.161), (0.254, 0.111, 0.024), DUSK)
            if i < 3:
                r.panel(
                    [
                        (s * w, 0.118, z),
                        (s * w, h, z),
                        (s * (w - 0.156), h - 0.356, z + 0.927),
                        (s * (w - 0.156), 0.083, z + 0.927),
                    ],
                    (s * 0.059, 0, 0),
                    color,
                    "Card",
                    IRON,
                )
                r.slab((s * 0.72, h - 0.021, z - 0.017), (0.414, 0.093, 0.221), IVORY)
        r.slab((0, h + 0.089, z), (2 * w + 0.247, 0.213, 0.237), color, "Card", DUSK)
    r.slab((0, 0.787, 2.613), (2.583, 1.434, 0.117), NAVY, "Kraft", PINE)
    for i in range(8):
        r.slab((0, 0.246 + i * 0.147, 2.537), (2.31, 0.036, 0.049), DUSK)
    book.block((0, 0.03, 1.064), 3.627, 3.217, 2.69)
    roof = book.part("Skylight")
    # Transparent folds and solid ribs follow the perspective of the throat.
    for i in range(3):
        z = -0.46 + i * 1.053
        h = 2.59 - i * 0.31
        a = 2.064 - i * 0.194
        for s in (-1, 1):
            outline = [
                (s * a, h, z),
                (0, h + 0.343, z),
                (0, h + 0.033, z + 1.053),
                (s * (a - 0.194), h - 0.31, z + 1.053),
            ]
            roof.panel(outline, (0, 0.059, 0), "83babe" if s > 0 else MIST, "Frost", BLUE)
            roof.beam((s * a, h + 0.037, z), (0, h + 0.381, z), 0.101, IVORY)
            roof.beam((s * a, h + 0.037, z), (s * (a - 0.194), h - 0.273, z + 1.053), 0.137, SHORE)
    q = book.part("ParkingNumber", (0, 2.62, -0.712))
    q.slab((0, 0, 0), (3.991, 0.493, 0.251), BLUE, "Kraft", DUSK)
    q.slab((0, 0.26, 0), (4.071, 0.059, 0.31), IVORY)
    q.slab((0, -0.251, 0), (3.971, 0.051, 0.249), CORN)
    capitals(q, "P   1", (-0.234, 0, -0.15), 0.334, CHALK)
    q.stroke([(0.597, 0.071, -0.152), (0.791, -0.093, -0.152), (0.997, 0.071, -0.152)], 0.053, CORN)
    q.beam((0.791, 0.169, -0.152), (0.791, -0.087, -0.152), 0.053, CORN)
    for x in (-1.741, 1.741):
        q.oval((x, 0, -0.168), 0.107, 0.107, 0.061, RED, n=14, edge=DUSK)
    book.block((0, 2.319, -0.706), 3.989, 0.313, 0.63)
    book.save()


def _post(p: Part, x: float, z: float, h: float) -> None:
    p.disc((x, 0.099, z), 0.177, 0.111, DUSK, n=10)
    p.disc((x, 0.153, z), 0.131, 0.063, CORN, n=10)
    p.rod((x, 0.149, z), (x, h, z), 0.071, BLUE, n=8)
    p.disc((x, h + 0.031, z), 0.083, 0.069, CORN, n=8)


def exercise_row() -> None:
    book = Book("ExerciseRow")
    p = book.part("RubberTiles")
    board(p, 0, 0, 7.767, 2.778, 0.114, "6e9d83", rad=0.169)
    for i in range(8):
        for j in range(3):
            p.flat(
                corners((i - 3.5) * 0.932, (j - 1) * 0.849, 0.917, 0.834, 0.031),
                0.121,
                0.011,
                "89b396" if (i + j) % 2 else "74a990",
            )
    book.block((0, 0, 0), 7.629, 2.674, 0.121, role="Deck")
    # Open gymnastics frame with rubber-wrapped hands and paired hanging rings.
    p = book.part("HangingRings", (-2.879, 0.069, 0.211))
    for s in (-1, 1):
        _post(p, s * 0.709, 0, 2.291)
        p.beam((s * 0.709, 1.861, 0), (s * 0.434, 2.217, 0), 0.061, SHORE)
        for lag in (-1, 1):
            filament(p, (s * 0.317 + lag * 0.029, 2.234, 0), (s * 0.317, 1.733, 0), 0.039, DUSK)
        p.local((s * 0.317, 1.603, 0), (90, 0, 0))
        p.ring((0, 0.023, 0), 0.153, 0.031, 0.053, CORN, n=17, edge=EARTH)
        p.local()
        book.block((-2.879 + s * 0.709, 0.12, 0.211), 0.237, 0.266, 2.259)
    p.rod((-0.707, 2.221, 0), (0.707, 2.221, 0), 0.041, CORN, n=8)
    book.block((-2.879, 1.492, 0.211), 1.169, 0.119, 0.87, role="Rail")
    # Two swinging footplates do not line up when the walking machine is at rest.
    p = book.part("AirWalker", (-1.091, 0.071, 0.327))
    for s in (-1, 1):
        _post(p, s * 0.626, 0, 1.24)
        p.rod((s * 0.701, 0.911, 0), (s * 0.424, 0.911, 0), 0.082, CORN, n=9)
        p.stroke([(s * 0.441, 0.91, 0), (s * 0.441, 0.201, s * 0.186), (s * 0.213, 0.201, s * 0.186)], 0.059, BLUE)
        p.slab((s * 0.224, 0.236, 0.186 * s), (0.251, 0.061, 0.447), CORN, "Card", EARTH)
        for i in (-1, 0, 1):
            p.slab((s * 0.224, 0.271, 0.186 * s + i * 0.117), (0.213, 0.017, 0.037), DUSK)
        p.beam((s * 0.624, 1.19, 0), (s * 0.546, 1.187, 0.341), 0.069, BLUE)
    p.rod((-0.561, 1.191, 0.341), (0.561, 1.191, 0.341), 0.047, CORN, n=8)
    book.block((-1.091, 0.122, 0.327), 1.559, 1.03, 1.234)
    p = book.part("ShoulderWheels", (1.119, 0.069, 0.257))
    _post(p, 0, 0.291, 1.58)
    for s in (-1, 1):
        p.beam((0, 1.231, 0.291), (s * 0.421, 1.336, 0.223), 0.103, BLUE)
        p.rod((s * 0.421, 1.336, 0.29), (s * 0.421, 1.336, -0.123), 0.084, SHORE, n=8)
        p.local((s * 0.421, 1.336, -0.123), (90, 0, 0))
        p.ring((0, 0.037, 0), 0.373, 0.058, 0.071, CORN, n=21, edge=CLAY)
        p.disc((0, 0.051, 0), 0.109, 0.117, BLUE, n=11)
        for j in range(5):
            a = tau * j / 5 + s * 0.31
            p.beam((0.074 * cos(a), 0, 0.074 * sin(a)), (0.337 * cos(a), 0, 0.337 * sin(a)), 0.039, BLUE)
        p.local()
        p.rod((s * 0.613, 1.587, -0.109), (s * 0.613, 1.587, -0.281), 0.039, DUSK, n=7)
    book.block((1.119, 0.121, 0.287), 1.604, 0.731, 1.706)
    p = book.part("RotatingDiscs", (2.881, 0.071, 0.193))
    _post(p, 0, 0.374, 1.281)
    for s in (-1, 1):
        x = s * 0.413
        p.beam((0, 0.101, 0.383), (x, 0.101, -0.134), 0.088, BLUE)
        p.disc((x, 0.164, -0.166), 0.329, 0.103, SHORE, n=15)
        p.disc((x, 0.203, -0.166), 0.306, 0.046, CORN, n=15, edge=CLAY)
        for k in (-1, 1):
            for j in range(-2, 3):
                p.slab((x + k * 0.114, 0.209, -0.166 + j * 0.059), (0.116, 0.016, 0.029), EARTH)
        p.stroke([(0, 0.997, 0.371), (x, 1.131, 0.316), (x + 0.151 * s, 1.112, 0.079)], 0.068, BLUE)
        p.rod((x - 0.131 * s, 1.113, 0.071), (x + 0.164 * s, 1.113, 0.071), 0.041, CORN, n=7)
    book.block((2.881, 0.121, 0.193), 1.487, 1.126, 1.273)
    book.save()
