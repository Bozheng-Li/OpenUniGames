"""The small Garden Road entrance, with an inset watch room and a second covered lane."""

from __future__ import annotations

from math import pi, sin

from bank_stock import BRASS, BRICK, FLAX, INK, IVORY, MOSS, OXIDE, PLAN, WARM
from craft import CREAM, Book, Part, Y

TEAL = "387185"
VENEER = "c37243"
PAPER = "f3dabb"
GRANITE = "89969a"
GLASS = "89cdd6"


def _clip(w: float, d: float, r: float) -> list[tuple[float, float]]:
    x, z = w / 2, d / 2
    return [
        (-x + r, -z),
        (x - r, -z),
        (x, -z + r),
        (x, z - r),
        (x - r, z),
        (-x + r, z),
        (-x, z - r),
        (-x, -z + r),
    ]


def _paving(book: Book) -> None:
    p = book.part("BothThresholds")
    for x, w in ((0, 4.973), (-4.519, 2.892)):
        p.slab((x, 0.007, 0.124), (w, 0.106, 2.908), PAPER, "Kraft", OXIDE)
        for j in range(8):
            z = (j - 3.5) * 0.36 + 0.124
            color = ("eed5ac", "f5dfc3", "f1debf", "edd7b5")[j % 4]
            p.slab((x, 0.064, z), (w - 0.016, 0.019, 0.351), color, "Card", "c69a74")
        for side in (-1, 1):
            edge = x + side * (w / 2 - 0.202)
            p.slab((edge, 0.076, 0.124), (0.048, 0.01, 2.837), IVORY)
            if x:
                continue
            for i in range(5):
                z = (i - 2) * 0.552 + 0.125
                p.slab((edge - side * 0.081, 0.079, z), (0.09, 0.011, 0.241), BRASS, "Gold")
        book.block((x, 0, 0.124), w, 2.908, 0.074, role="Deck")


def _stamp(p: Part) -> None:
    # Cut upright once. The reverse direction is assembled with a half-turn.
    p.oval((0, 0, -0.024), 0.297, 0.297, 0.043, INK, "Card", 22, PAPER)
    p.oval((0, 0, -0.039), 0.271, 0.271, 0.026, BRASS, "Gold", 22, BRICK)
    p.oval((0, 0, -0.055), 0.246, 0.246, 0.018, BRICK, "Card", 22, OXIDE)
    p.cut(
        [
            (-0.118, -0.165),
            (0.115, -0.165),
            (0.115, -0.117),
            (0.048, -0.117),
            (0.048, 0.163),
            (-0.023, 0.163),
            (-0.122, 0.097),
            (-0.097, 0.048),
            (-0.031, 0.087),
            (-0.031, -0.117),
            (-0.118, -0.117),
        ],
        -0.08,
        0.031,
        CREAM,
        "Stationery",
        FLAX,
    )


def _pier(book: Book, x: float, name: str, tall: bool) -> None:
    p = book.part(name, (x, 0, 0))
    height = 2.659 if tall else 1.865
    p.slab((0, height * 0.5, 0), (0.498, height, 0.62), BRICK, "Kraft", "bc5837")
    for y, w, h, d, color in (
        (0.083, 0.596, 0.236, 0.827, INK),
        (0.255, 0.565, 0.122, 0.764, GRANITE),
        (0.335, 0.535, 0.056, 0.69, IVORY),
        (height - 0.177, 0.542, 0.124, 0.761, PAPER),
        (height - 0.069, 0.596, 0.069, 0.824, INK),
        (height + 0.014, 0.578, 0.109, 0.814, IVORY),
    ):
        p.slab((0, y, 0), (w, h, d), color, "Card", color)
    for side in (-1, 1):
        for j in range(4 if tall else 3):
            y = 0.507 + j * 0.315
            p.slab((0, y, side * 0.312), (0.472, 0.018, 0.019), "e8946a")
            p.slab((side * 0.251, y, 0), (0.016, 0.018, 0.603), "da835f")
        for dx in (-0.194, 0.194):
            p.slab((dx, (height + 0.09) / 2, side * 0.325), (0.032, height - 0.561, 0.051), OXIDE, "Kraft")
        if x > -4:
            p.local((0, height - 0.648, side * 0.327), (0, 180 if side == 1 else 0, 0))
            _stamp(p)
            p.local()
        else:
            p.slab((0, 1.908, side * 0.345), (0.273, 0.623, 0.104), INK)
            p.slab((0, 1.908, side * 0.401), (0.218, 0.546, 0.032), WARM, "Lamplight")
            for y in (1.77, 1.908, 2.046):
                p.slab((0, y, side * 0.419), (0.23, 0.017, 0.022), OXIDE)
    book.block((x, 0, 0), 0.596, 0.825, height + 0.074)
    if not tall:
        p.slab((0, height + 0.189, 0), (0.411, 0.249, 0.501), WARM, "Lamplight")
        p.slab((0, height + 0.335, 0), (0.512, 0.071, 0.584), TEAL)
        for dx in (-0.191, 0.191):
            for dz in (-0.241, 0.241):
                p.slab((dx, height + 0.163, dz), (0.032, 0.315, 0.032), INK)


def _canopy(book: Book) -> None:
    p = book.part("GardenLane", (-4.506, 0, 0))
    p.slab((0, 2.717, 0), (3.921, 0.162, 0.773), MOSS, "Kraft", INK)
    for h, d, c, thick in (
        (2.846, 1.174, TEAL, 0.126),
        (2.904, 1.205, IVORY, 0.067),
        (2.964, 1.183, TEAL, 0.079),
    ):
        p.slab((0, h, 0.074), (3.966, thick, 2 * d), c, "Card", c)
    for j in range(10):
        x = (j - 4.5) * 0.379
        p.slab((x, 2.729, 0.073), (0.062, 0.132, 2.265), INK, "Kraft")
        p.slab((x, 2.655, 0.073), (0.044, 0.029, 2.231), PAPER)
        y = 3.036 + 0.373 * sin((j + 0.5) * pi / 10)
        p.slab((x, (y + 3.00) / 2, 0.074), (0.102, y - 2.98, 1.872), MOSS, "Kraft", TEAL)
        if j % 2 == 0:
            for z in (-0.779, 0.886):
                p.slab((x + 0.16, 2.771, z), (0.161, 0.06, 0.412), WARM, "Lamplight")
    for side in (-1, 1):
        p.slab((side * 1.604, 2.593, 0.053), (0.279, 0.211, 1.104), OXIDE)
        for z in (-0.807, 0.807):
            p.beam((side * 1.689, 2.203, 0), (side * 1.689, 2.676, z), 0.106, INK, "Card")
    xs = [(j - 5) * 0.379 for j in range(11)]
    ys = [3.094 + 0.39 * sin(j * pi / 10) for j in range(11)]
    p.band(
        [(x, y, -0.982) for x, y in zip(xs, ys, strict=True)],
        [(x, y, 1.129) for x, y in zip(xs, ys, strict=True)],
        (0, -0.089, 0),
        IVORY,
        "Washi",
        PAPER,
        MOSS,
    )
    for x, y in zip(xs[1:-1], ys[1:-1], strict=True):
        p.slab((x, y, 0.073), (0.021, 0.023, 2.074), BRASS, "Gold")
    for z in (-0.947, 1.091):
        p.stroke([(x, y + 0.008, z) for x, y in zip(xs, ys, strict=True)], 0.035, TEAL, "Card", 0.043, Y)


def _screen(book: Book) -> None:
    """Nested scissor fence parked to one side of the vehicle opening."""
    p = book.part("ConcertinaLatch", (2.791, 0, -0.774))
    p.slab((0, 0.059, 0), (0.523, 0.162, 0.729), GRANITE)
    for j in range(6):
        dx = (j - 2.5) * 0.083
        p.slab((dx, 0.73, 0), (0.036, 1.117, 0.235), TEAL, "Kraft", INK)
        p.slab((dx, 1.289, 0), (0.064, 0.079, 0.26), PAPER)
        p.rod((dx, 0.172, -0.112), (dx, 0.172, 0.112), 0.05, INK, "Kraft", 7)
        if j == 5:
            continue
        for side in (-1, 1):
            for k in (-1, 1):
                z = side * (0.136 + k * 0.009)
                p.beam(
                    (dx, 0.728 + k * 0.462, z),
                    (dx + 0.083, 0.728 - k * 0.462, z),
                    0.024,
                    IVORY,
                    "Card",
                    0.014,
                )
            p.oval((dx + 0.041, 0.728, side * 0.172 - 0.014), 0.016, 0.024, 0.029, BRASS, "Gold", 7)
    book.block((2.791, 0, -0.774), 0.523, 0.729, 1.331, role="Rail")


def _room_face(p: Part, w: float) -> None:
    # Three genuine lights with inset glass and a sliding lower sash.
    for j in range(3):
        x = (j - 1) * w / 3
        p.slab((x, 1.774, 0), (w / 3 - 0.043, 1.187, 0.029), GLASS, "Window", "5291a0")
        p.slab((x, 2.481, 0), (w / 3 - 0.043, 0.142, 0.035), INK, "Window")
        p.cut(
            [(x - 0.213, 1.941), (x - 0.113, 1.941), (x + 0.215, 2.293), (x + 0.113, 2.293)],
            -0.021,
            0.008,
            "b2e0de",
            "Tracing",
        )
        for side in (-1, 1):
            p.slab((x, 1.322, 0.022 * side), (w / 3 - 0.026, 0.166, 0.018), MOSS, "Frost")
    for j in range(4):
        x = (j - 1.5) * w / 3
        p.slab((x, 1.83, 0), (0.058, 1.561, 0.116), INK, "Kraft", TEAL)
        p.slab((x, 1.83, -0.065), (0.032, 1.478, 0.023), PAPER)
    for y in (1.151, 1.733, 2.382, 2.573):
        p.slab((0, y, -0.009), (w + 0.024, 0.052, 0.109), INK)
    p.slab((0, 1.079, 0), (w + 0.109, 0.124, 0.252), IVORY, "Card", PAPER)
    p.slab((0, 1.013, 0), (w + 0.064, 0.032, 0.197), BRASS, "Gold")


def _guard_room(book: Book) -> None:
    x, z = 4.491, 0.17
    p = book.part("WatchRoom", (x, 0, z))
    for y, w, t, d, c, edge in (
        (0.151, 2.678, 0.191, 2.598, INK, "5b727c"),
        (0.252, 2.566, 0.084, 2.483, IVORY, FLAX),
        (0.994, 2.496, 0.721, 2.417, PAPER, BRICK),
        (1.068, 2.561, 0.085, 2.48, PAPER, "efcc9e"),
    ):
        p.flat(_clip(w, d, 0.156), y, t, c, "Kraft", edge)
    for side in (-1, 1):
        for j in range(4):
            y = 0.392 + 0.142 * j
            p.slab((0, y, 1.21 * side), (2.164, 0.014, 0.018), "e68758")
            p.slab((1.248 * side, y, 0), (0.017, 0.014, 2.089), "e68758")
        for dx in (-1, 1):
            pos = (dx * 1.092, 1.822, side * 1.061)
            p.slab(pos, (0.241, 1.566, 0.251), IVORY, "Kraft", PAPER)
            p.slab((dx * 1.194, 1.822, side * 1.133), (0.094, 1.497, 0.153), OXIDE)
        p.local((0, 0, side * 1.151), (0, 180 if side > 0 else 0, 0))
        _room_face(p, 2.048)
        p.local((side * 1.173, 0, 0), (0, -side * 90, 0))
        _room_face(p, 1.976)
        p.local()
    book.block((x, 0, z), 2.643, 2.55, 2.823)
    for side in (-1, 1):
        p.slab((0, 2.711, side * 1.23), (2.431, 0.136, 0.142), MOSS)
        p.slab((0, 2.264, side * 1.299), (1.899, 0.092, 0.221), TEAL)
        for dx in (-0.914, 0.914):
            p.beam((dx, 2.398, side * 1.183), (dx, 2.271, side * 1.391), 0.042, INK)
        for j in range(7):
            p.slab(((j - 3) * 0.259, 2.241, side * 1.412), (0.252, 0.072, 0.026), IVORY if j % 2 else BRICK)
    roof = book.part("FoldedEaves", parent=p)
    for y, d, t, c, edge in (
        (2.67, 2.708, 0.108, INK, TEAL),
        (2.756, 2.969, 0.103, IVORY, PAPER),
        (2.851, 3.08, 0.122, TEAL, INK),
        (2.888, 2.916, 0.046, PAPER, BRASS),
    ):
        roof.flat(_clip(d + 0.081, d, 0.191), y, t, c, "Card", edge)
    for side in (-1, 1):
        roof.panel(
            [
                (-1.424, 2.891, side * 1.382),
                (1.424, 2.891, side * 1.382),
                (0.826, 3.337, 0),
                (-0.826, 3.337, 0),
            ],
            (0, -0.069, 0),
            MOSS,
            "Kraft",
            INK,
        )
        roof.panel(
            [(side * 1.424, 2.891, -1.382), (side * 1.424, 2.891, 1.382), (side * 0.826, 3.337, 0)],
            (0, -0.069, 0),
            TEAL,
            "Kraft",
            INK,
        )
        for j in range(-4, 5):
            roof.beam((0.27 * j, 2.897, side * 1.369), (0.173 * j, 3.343, 0), 0.023, TEAL)
        for dz in (-1, 1):
            roof.beam((side * 1.424, 2.897, dz * 1.39), (side * 0.826, 3.341, 0), 0.05, IVORY)
    roof.slab((0, 3.354, 0), (1.779, 0.073, 0.114), IVORY, "Card", FLAX)
    # The east wall terminates at a matching brick post on the campus boundary.
    p.slab((1.476, 0.864, -z), (0.569, 1.786, 0.362), BRICK, "Kraft", "ba5943")
    p.slab((1.476, 1.752, -z), (0.627, 0.086, 0.413), IVORY)
    book.block((5.971, 0, 0), 0.582, 0.398, 1.798)


def make_gate() -> None:
    book = Book("GardenGate")
    half = (PLAN["wallEnds"][1][0] - PLAN["wallEnds"][0][0]) / 2
    _paving(book)
    _pier(book, -half + 0.298, "SidePost", True)
    _pier(book, -2.811, "WestNumber", True)
    _pier(book, half - 0.298, "EndPost", False)
    _canopy(book)
    _guard_room(book)
    _screen(book)
    book.save()
