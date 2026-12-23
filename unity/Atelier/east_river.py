"""Southern A block: a bowed curtain wall, a fan room and a diagonal glazed bridge."""

from __future__ import annotations

from math import cos, sin

from craft import CORE, CREAM, CUT, GOLD, PALE, RED, Book, Part
from east_binding import (
    BLUE,
    CHARCOAL,
    CHESTNUT,
    CINNAMON,
    DESK,
    FLOOR,
    JADE,
    MASONRY,
    SEA,
    STONE,
    STRAW,
    TIDAL,
    TOP,
    H,
    Survey,
    binding,
    canopy,
    counterfold,
    curve,
    divide,
    letter,
    outside,
    piers,
    portals,
    position,
)
from east_endpapers import river_sketch
from east_fronts import (
    course,
    floors,
    gable,
    narrow_lights,
    ribbon,
    roof,
    section,
    skylight,
    trellis,
    vent,
    well,
)
from east_interiors import chair, gallery, note, planter, stack, stand, table
from fixtures import open_book
from joinery import SILL, wall
from lettering import capitals

_BOW = [
    (-6.94, -2.19),
    (-5.21, -2.42),
    (-3.54, -2.68),
    (-1.95, -2.849),
    (-0.35, -2.905),
    (1.24, -2.856),
    (2.78, -2.721),
    (4.23, -2.465),
]
_END = [(4.23, -2.465), (4.23, -0.832), (4.23, 0.925), (4.23, 2.97)]
_REAR = divide((4.23, 2.97), (-6.94, 2.97), 7)
_BODY = [*_BOW, (4.23, 2.97), (-6.94, 2.97)]
_FAN = curve(4.74, -0.90, 2.221, 2.235, -90, 0, 8)
_FAN_CAP = [*_FAN, (6.961, 0.138), (4.74, 0.138)]
_DYE = "225e72"


def _fan(book: Book, cover: Part) -> None:
    fan = book.part("QuarterCircleSeminar", (0, TOP, 0), parent=cover)
    section(fan, _FAN_CAP, TIDAL)
    ribbon(fan, _FAN, TIDAL, columns=1, stool=0.497, brow=0.231, divider=0.093)
    gable(fan, _FAN[-1], (6.961, 0.138), _DYE)
    gable(fan, (6.961, 0.138), (4.74, 0.138), _DYE)
    narrow_lights(fan, [(4.74, 0.138), _FAN[0]], _DYE)
    roof(fan, _FAN_CAP, TIDAL, y=H)
    # The radial frame converges inside a cut-out rose instead of meeting in a needle point.
    for x, z in _FAN:
        fan.beam((4.74, H + 0.141, -0.909), (x, H + 0.145, z), 0.045, CUT)
    for j, radius in enumerate((0.73, 1.32, 1.90)):
        fan.ring((4.74, H + 0.168, -0.901), radius, 0.05, 0.045, STRAW, "Kraft", 8, -90, 0, ratio=0.963)
    fan.disc((5.144, H + 0.193, -0.954), 0.301, 0.115, CHARCOAL, "Kraft", 12, edge=SILL)
    fan.disc((5.144, H + 0.204, -0.954), 0.232, 0.029, SEA, "Frost", 12)
    # Short transparent diagonal neck above the open ground-floor passage.
    neck = book.part("ObliqueLink", (0, TOP, 0), parent=cover)
    diagonal = [(4.16, 0.245), (4.91, -0.521), (6.019, 0.078), (4.189, 1.755)]
    section(neck, diagonal, TIDAL)
    roof(neck, diagonal, _DYE, y=H - 0.146)
    ribbon(neck, diagonal[:2], _DYE, stool=0.266, columns=2)
    ribbon(neck, diagonal[2:], _DYE, stool=0.266)
    a, b = diagonal[2:]
    w = position(neck, a, b)
    for sign in (-1, 1):
        neck.beam(
            (-0.46 * w, H * (0.49 + 0.397 * sign), -0.067),
            (0.46 * w, H * (0.49 - 0.397 * sign), -0.067),
            0.067,
            CREAM,
        )


def _upper(book: Book, s: Survey, cover: Part) -> None:
    p = floors(book, cover, "RiverClass", s.floors)
    well(book, cover, p, _BODY, (-5.61, 0.343), _DYE, s.floors)
    ribbon(p, _BOW, _DYE, stool=0.531, brow=0.263, columns=3, divider=0.136)
    ribbon(p, _REAR, CHARCOAL, stool=0.736, brow=0.354, columns=3, seed=4)
    narrow_lights(p, _END, TIDAL, slots=2)
    narrow_lights(p, divide(_BODY[-1], _BODY[0], 3), _DYE, slots=3)
    # White eyebrows reflect the nearby water in long, slightly bowed score lines.
    course(p, _BOW, 0.214, 0.263, 0.214, CREAM, offset=-0.085)
    course(p, _BOW, 0.114, 0.046, 0.099, TIDAL, offset=-0.12)
    for x, z in _BOW[::2]:
        p.slab((x, H * 0.483, z - 0.066), (0.177, H - 0.09, 0.311), STONE, "Card", CREAM)
        p.slab((x, H * 0.498, z - 0.23), (0.056, H - 0.174, 0.023), CORE, "Kraft")
    top = TOP + s.floors * H
    frieze = book.part("SlateTrim", parent=cover)
    for k in range(s.floors):
        y = TOP + k * H
        # Narrow teacher's balcony on the river side with a staggered plant box.
        i = (2, 5, 3, 1, 4)[k]
        w = position(frieze, _BOW[i], _BOW[i + 1], y)
        frieze.slab((0, 0.392, -0.172), (w * 0.741, 0.188, 0.269), STONE, "Kraft", CINNAMON)
        for j in range(9):
            x = w * (0.072 * j - 0.291)
            frieze.blade(
                (x, 0.465, -0.168),
                (x + 0.111 * cos(j * 2), 0.68 + 0.07 * sin(j), -0.233),
                (0.093, 0, 0),
                (0, 0.024, -0.082),
                JADE if j % 3 else "84ad44",
                "Leaf",
            )
    frieze.local()
    wall(frieze, -5.27, (top + TOP) / 2, -2.825, 1.385, top - TOP + 0.917, 0.533, STONE, "Corrugated", SILL)
    for j in range(2 * s.floors):
        wall(frieze, -5.27, TOP + 0.479 + j * H * 0.5, -2.841, 1.378, 0.023, 0.043, MASONRY, "Kraft")
    letter(frieze, "A", (-5.27, top - 1.393, -2.896), _DYE, size=1.073)
    canopy(frieze, s, _DYE, extent=1.236, width=4.323, folds=12)
    cap = book.part("DeltaLantern", (0, top, 0), parent=cover)
    roof(cap, _BODY, _DYE)
    skylight(cap, (-0.154, 0, 0.214), 5.668, 1.549, TIDAL, bays=9)
    vent(cap, (-5.502, 0.081, -0.399), 1.597, 1.476, 0.967, _DYE)
    trellis(cap, (-4.063, 1.892), (3.619, 1.892), 17, depth=0.638)
    for x in (-3.74, -3.277, 3.11, 3.59):
        cap.slab((x, 0.099, -0.039), (0.029, 0.03, 4.215), CORE, "Kraft")
    _fan(book, cover)


def _plane(book: Book) -> None:
    # The suspended craft has a keel, independent return folds and a split tail.
    p = book.part("Exhibit", (2.031, 1.976, 1.253))
    p.local(rot=(12, -26, 0))
    nose = (0.643, 0.307, -0.277)
    keel = (-0.376, -0.232, 0.056)
    tail = (-0.531, -0.031, 0.106)
    for sign in (-1, 1):
        tip = (-0.712 + 0.13 * sign, -0.049, 0.116 + 0.489 * sign)
        root = (-0.523, -0.067, 0.124 + 0.132 * sign)
        p.panel([nose, tip, root, tail], (0, -0.028, 0), CREAM if sign == 1 else CUT, "Origami", CORE)
        p.panel([nose, keel, root], (0, 0, 0.025 * sign), TIDAL if sign == 1 else BLUE, "Origami", CORE)
        p.beam(nose, tip, 0.018, RED, "Book")
        p.panel(
            [tip, (-0.522, 0.006, 0.19 + 0.391 * sign), (-0.451, 0.018, 0.132 + 0.311 * sign)],
            (0, 0.009, 0),
            RED,
            "Origami",
            CORE,
        )
    p.beam(nose, keel, 0.037, CINNAMON, "Kraft")
    p.rod((0, 0, 0.001), (0, 0, 0.187), 0.049, GOLD, "Gold", 7)
    p.oval((0, 0, -0.074), 0.072, 0.072, 0.089, GOLD, "Gold", 8)


def _room(book: Book) -> None:
    p = book.part("CareerFair")
    gallery(book, p, -5.342, 0.942, 2.386, 1.879, _DYE)
    # A waved pinboard of invitations and a stack of extra copies.
    wall(p, -5.344, 1.934, 1.746, 2.339, 1.711, 0.112, CHESTNUT, "Kraft", CORE)
    wall(p, -5.344, 1.924, 1.727, 2.209, 1.575, 0.034, TIDAL, "Stationery")
    book.block((-5.344, FLOOR, 1.775), 2.339, 0.186, 2.481)
    for i in range(4):
        note(
            p,
            (-6.089 + 0.485 * i, 1.893 + 0.171 * sin(i * 2.13), 1.686 - 0.006 * i),
            0.444,
            0.613,
            (PALE, "ffdf95", CUT, "acd7ce")[i],
            roll=-7 + 0.92 * i * i,
        )
    capitals(p, "A 124", (-5.327, 2.551, 1.702), 0.186, CREAM)
    for j in range(2):
        x = -2.575 + 0.254 * j
        table(book, p, (x, 0.961 - j * 1.976), 1.569, 0.657, _DYE)
        chair(book, p, (x, 0.435 - j * 1.976), CINNAMON, yaw=9 - 13 * j)
        stack(p, (x - 0.371, FLOOR + DESK, 0.967 - j * 1.976), 2 + j, 5 + j)
        p.local((x + 0.306, FLOOR + DESK, 0.98 - j * 1.976), (0, j * 16 - 3, 0))
        open_book(p, 0.562, RED if j == 0 else _DYE)
        p.local()
    stand(book, p, (2.019, 1.513), 1.488, 0.837, _DYE)
    p.stroke([(2.031, 1.152, 1.571), (2.031, 1.976, 1.571), (2.031, 1.976, 1.253)], 0.059, CHESTNUT)
    p.disc((2.031, 1.166, 1.571), 0.141, 0.052, GOLD, "Gold", 8)
    book.block((2.031, FLOOR, 1.513), 1.276, 0.567, 1.936)
    _plane(book)
    p.ring((2.031, FLOOR + 0.009, 1.432), 1.167, 0.044, 0.011, _DYE, "Kraft", 23, 185, 346, ratio=0.784)
    for k in range(3):
        chair(book, p, (4.431 + k * 0.574, -1.585 + k * 0.377), (RED, STRAW, TIDAL)[k], yaw=-47)
    planter(book, p, (3.491, -2.143), 71)
    planter(book, p, (-4.648, 2.451), 72)


def river(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth / 2
    plan = [
        (-6.94, -2.19),
        (-3.54, -2.68),
        (-1.984, -d),
        (1.984, -d),
        (4.74, -3.135),
        *_FAN[1:],
        (6.961, 0.138),
        (5.965, 0.138),
        (4.23, 1.744),
        (4.23, d),
        (-6.94, d),
    ]
    cover = binding(book, s, plan, _DYE, "efd2a0")
    portals(book, s, cover, _DYE)
    p = book.part("RiverPilotis")
    piers(
        book,
        p,
        [
            (-6.661, -1.926),
            (-4.124, -2.278),
            (-2.271, -2.763),
            (2.254, -2.77),
            (4.129, -2.646),
            (4.064, 0.238),
        ],
        round_post=True,
    )
    outside(book, p, divide((-6.912, 3.097), (-6.912, -2.179), 3), TIDAL)
    outside(book, p, divide((4.227, d - 0.09), (1.271, d - 0.09), 2), _DYE)
    outside(book, p, divide((-1.271, d - 0.09), (-6.914, d - 0.09), 3), _DYE)
    outside(
        book, p, [*_FAN, (6.961, 0.129), (5.97, 0.129), (4.23, 1.744), (4.23, d - 0.09)], TIDAL, sill=0.418
    )
    _upper(book, s, counterfold(book, s, cover, plan, _DYE))
    river_sketch(book, cover)
    _room(book)
    book.save()
