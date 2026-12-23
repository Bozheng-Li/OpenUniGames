"""Northern C wing with a double return, north loggia and an exposed west stair."""

from __future__ import annotations

from math import cos, sin, tau

from craft import CORE, CREAM, CUT, GOLD, PALE, RED, Book, Part
from east_binding import (
    CHARCOAL,
    CINNAMON,
    DESK,
    FLOOR,
    MASONRY,
    STONE,
    STRAW,
    TOP,
    H,
    Survey,
    binding,
    counterfold,
    divide,
    letter,
    outside,
    piers,
    portals,
)
from east_endpapers import night_book
from east_fronts import (
    course,
    floors,
    gable,
    narrow_lights,
    ribbon,
    roof,
    skylight,
    trellis,
    vent,
    veranda,
    well,
)
from east_interiors import chair, gallery, note, planter, stack, table
from fixtures import open_book, table_lamp
from joinery import SILL, glass, wall

_CARMINE = "a44732"
_RUSSET = "974033"
_SKY = "365573"
_BAY = [
    (-6.82, -1.398),
    (-4.49, -1.398),
    (-4.49, -2.939),
    (4.687, -2.939),
    (4.687, -1.811),
    (6.777, -1.811),
    (6.777, 1.964),
    (5.42, 1.964),
    (5.42, 2.975),
    (-4.49, 2.975),
    (-4.49, 2.358),
    (-6.82, 2.358),
]
_WINDOWS = divide(_BAY[2], _BAY[3], 5)


def _upper(book: Book, s: Survey, cover: Part) -> None:
    p = floors(book, cover, "NorthGallery", s.floors)
    well(book, cover, p, _BAY, (-5.651, 0.48), _CARMINE, s.floors, run=2.092)
    ribbon(p, _WINDOWS, _SKY, columns=4, seed=17, stool=0.74, brow=0.182, setback=0.198, divider=0.167)
    # Twin raised sun-shades and a warmer paper score bind the five reading bays.
    for j in range(2):
        course(p, _WINDOWS, 2.073 - j * 0.206, 0.089, 0.391, CREAM, offset=-0.107)
    course(p, _WINDOWS, 0.252, 0.053, 0.101, _CARMINE, offset=0.031)
    for x, z in _WINDOWS:
        wall(p, x, 1.182, z - 0.093, 0.162, H - 0.117, 0.523, STONE, "Card", CORE)
    veranda(p, divide(_BAY[8], _BAY[9], 6), _SKY, 0.871, posts=2, seed=27)
    narrow_lights(p, [_BAY[1], _BAY[2]], _SKY)
    gable(p, _BAY[3], _BAY[4], _SKY)
    narrow_lights(p, [_BAY[4], _BAY[5]], _RUSSET, slots=3)
    gable(p, _BAY[5], _BAY[6], _SKY)
    narrow_lights(p, _BAY[6:9], _SKY, slots=1)
    narrow_lights(p, [_BAY[9], _BAY[10]], _SKY, slots=1)
    gable(p, _BAY[10], _BAY[11], _SKY)
    # A lamellar cage over a genuine switchback, visible through the west curtain.
    for x in (-6.748, -4.582):
        wall(p, x, 1.178, -1.532, 0.193, H - 0.143, 0.331, STONE, "Card", SILL)
    glass(p, 1.994, 2.256, -5.671, 1.174, -1.377, 1, 3, timber=_SKY, clear=True)
    p.local((-6.802, 0, 0.491), (0, 90, 0))
    glass(p, 3.613, 2.242, 0, 1.186, 0.031, 4, 4, timber=_SKY, clear=True)
    for i in range(5):
        wall(p, -1.697 + i * 0.849, 1.176, -0.103, 0.08, H - 0.133, 0.319, CREAM, "Card", SILL)
    p.local()
    for j in range(4):
        p.slab((-5.665, 0.303 + j * 0.46, -1.509), (2.091, 0.067, 0.204), CUT, "Card", MASONRY)
    top = TOP + H * s.floors
    front = book.part("CloisterFrames", parent=cover)
    for side, x in ((-1, -4.426), (1, 4.641)):
        wall(
            front,
            x,
            TOP + (top - TOP) / 2,
            -3.114,
            0.411,
            top - TOP + 0.402,
            0.711,
            STONE,
            "Corrugated",
            MASONRY,
        )
        for pos in (-1, 1):
            wall(
                front,
                x + pos * 0.138,
                TOP + (top - TOP) / 2,
                -3.126,
                0.024,
                top - TOP,
                0.034,
                CINNAMON,
                "Kraft",
            )
        for k in range(s.floors):
            wall(front, x, TOP + 0.487 + k * H, -3.131, 0.366, 0.045, 0.029, CREAM, "Book")
    wall(front, 5.69, top - 1.31, -1.997, 1.571, 2.992, 0.329, CREAM, "Card", MASONRY)
    letter(front, "C", (5.679, top - 1.271, -2.051), _CARMINE, size=1.168)
    # Raised ribs, bridle arms and two return hooks support the red folding canopy.
    front.slab((0, TOP + 0.067, -3.654), (4.597, 0.15, 1.897), CREAM, "Corrugated", CORE)
    front.slab((0, TOP + 0.162, -3.666), (4.654, 0.052, 1.936), _CARMINE, "Kraft", _RUSSET)
    for k in range(10):
        x = -2.124 + k * 0.472
        front.slab((x, TOP + 0.207, -3.616), (0.052, 0.056, 1.966), STRAW, "Kraft")
    for side in (-1, 1):
        x = side * 2.061
        front.stroke(
            [(x, TOP + 0.184, -4.515), (x, TOP + 0.778, -2.734), (x, TOP + 0.182, -3.346)], 0.06, _SKY
        )
    cap = book.part("CappedReturns", (0, top, 0), parent=cover)
    roof(cap, _BAY, CHARCOAL)
    trellis(cap, (-4.129, 1.778), (4.296, 1.778), 13, depth=1.128)
    for k in range(3):
        skylight(cap, (-2.746 + 2.687 * k, 0, -0.658), 2.326, 1.927, _SKY, bays=4, yaw=90)
    vent(cap, (-5.654, 0.086, 0.967), 1.75, 1.617, 1.209, _RUSSET, yaw=90)
    for x in (-6.497, -4.77):
        for z in (-1.145, 1.953):
            cap.slab((x, 0.791, z), (0.12, 1.587, 0.138), STONE, "Card", CORE)
    trellis(cap, (-6.537, 0.447), (-4.731, 0.447), 5, depth=3.124, height=1.497)


def _lamp(book: Book, p: Part) -> None:
    x, z = -2.134, 1.196
    base = FLOOR + DESK
    pivot = (x, base + 0.938, z)
    p.disc((x, base + 0.11, z + 0.249), 0.289, 0.114, _RUSSET, "Kraft", 12, edge=CORE)
    p.disc((x, base + 0.043, z + 0.249), 0.347, 0.047, _SKY, "Card", 12, edge=MASONRY)
    p.stroke(
        [
            (x, base + 0.11, z + 0.241),
            (x - 0.453, base + 0.58, z + 0.241),
            (x, base + 0.938, z + 0.241),
            pivot,
        ],
        0.092,
        _SKY,
    )
    p.oval((x - 0.454, base + 0.58, z + 0.168), 0.104, 0.104, 0.112, GOLD, "Gold", 9)
    beam = book.part("Exhibit", pivot)
    beam.rod((0, 0, 0), (0.334, 0.307, 0), 0.059, _CARMINE, "Kraft", 7)
    beam.oval((0, 0, -0.07), 0.128, 0.128, 0.101, STRAW, "Gold", 10)
    beam.oval((0, 0, -0.084), 0.053, 0.053, 0.019, _SKY, "Card", 9)
    beam.local((0.407, 0.301, 0), (0, 0, 21))
    beam.rod((0, 0.024, 0), (0, -0.411, 0), 0.162, _CARMINE, "Origami", 12, 0.416)
    beam.ring((0, -0.389, 0), 0.44, 0.051, 0.071, GOLD, "Gold", 12)
    beam.disc((0, -0.417, 0), 0.394, 0.038, "ffd585", "Lamplight", 12)
    beam.rod((0, -0.401, 0), (0, -0.532, 0), 0.126, "ffeb7a", "Lamplight", 9, 0.072)
    for i in range(12):
        a = i * tau / 12
        beam.beam(
            (cos(a) * 0.164, 0.019, sin(a) * 0.164), (cos(a) * 0.42, -0.398, sin(a) * 0.42), 0.018, STRAW
        )
    book.block((x, base, z + 0.079), 0.643, 0.41, 1.234)


def _room(book: Book) -> None:
    p = book.part("NightStudy")
    table(book, p, (-2.699, 1.347), 2.594, 0.964, _SKY)
    _lamp(book, p)
    p.local((-3.315, FLOOR + DESK, 1.291), (0, -3, 0))
    open_book(p, 0.851, _RUSSET)
    p.local()
    chair(book, p, (-3.34, 0.458), CINNAMON, yaw=12)
    stack(p, (-1.826, FLOOR + DESK, 0.982), 2, 9)
    # The reading list is cut through at one corner under a round clock.
    wall(p, -5.49, 1.692, 1.833, 2.296, 2.343, 0.126, STONE, "Kraft", MASONRY)
    wall(p, -5.49, 1.342, 1.812, 2.161, 1.511, 0.031, _SKY, "Book")
    book.block((-5.49, FLOOR, 1.917), 2.296, 0.174, 2.59)
    p.oval((-5.484, 2.415, 1.769), 0.382, 0.382, 0.103, _RUSSET, "Kraft", 24, CORE)
    p.oval((-5.484, 2.415, 1.754), 0.334, 0.334, 0.031, CREAM, "Book", 24)
    for j in range(12):
        a = tau * j / 12
        p.oval((-5.484 + 0.292 * cos(a), 2.415 + 0.292 * sin(a), 1.744), 0.017, 0.019, 0.017, _SKY, n=6)
    p.stroke([(-5.681, 2.434, 1.733), (-5.484, 2.415, 1.733), (-5.27, 2.53, 1.733)], 0.027, RED)
    for j in range(6):
        note(
            p,
            (-6.207 + 0.683 * (j % 3), 1.041 + 0.671 * (j // 3), 1.776 - 0.006 * j),
            0.504,
            0.532,
            (PALE, "ffcf9c", "ade1de")[j % 3],
            roll=8 - 3 * j,
        )
    level = gallery(book, p, 5.267, 0.48, 2.156, 2.156, _SKY, yaw=90)
    table(book, p, (5.89, 0.47), 1.673, 0.591, _RUSSET, yaw=90, base=level)
    stack(p, (5.884, level + DESK, 0.931), 4, 2)
    p.local((5.839, level + DESK, 0.068), (0, -51, 0))
    table_lamp(p, _SKY)
    p.local()
    for j, z in enumerate((-1.638, 1.972)):
        table(book, p, (2.19, z), 1.493, 0.736, _SKY)
        chair(book, p, (2.195, z - 0.616), _RUSSET, yaw=6 - j * 18)
        stack(p, (2.685, FLOOR + DESK, z), j + 2, 8 + j)
        p.local((1.993, FLOOR + DESK, z), (0, 7, 0))
        open_book(p, 0.612, _SKY)
        p.local()
    planter(book, p, (-5.484, -0.762), 3)


def evening(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth / 2
    plan = [
        (-6.82, -1.398),
        (-4.49, -1.398),
        (-4.49, -d),
        (4.687, -d),
        (4.687, -1.811),
        (6.777, -1.811),
        (6.777, 1.964),
        (5.42, 1.964),
        (5.42, d),
        (-4.49, d),
        (-4.49, 2.358),
        (-6.82, 2.358),
    ]
    cover = binding(book, s, plan, _RUSSET, "efcc9a")
    portals(book, s, cover, _RUSSET)
    p = book.part("ReturnSupports")
    piers(
        book,
        p,
        [
            (-6.643, -1.215),
            (-4.21, -2.885),
            (-2.711, -2.885),
            (3.626, -2.885),
            (4.382, -2.885),
            (6.585, -1.53),
        ],
    )
    outside(
        book,
        p,
        [
            (-1.272, d - 0.101),
            (-2.862, d - 0.101),
            (-4.38, d - 0.101),
            (-4.38, 2.257),
            (-6.691, 2.257),
            (-6.691, 0.655),
            (-6.691, -1.365),
        ],
        _SKY,
    )
    outside(
        book,
        p,
        [
            (6.66, -1.637),
            (6.66, 0.387),
            (6.66, 1.886),
            (5.312, 1.886),
            (5.312, d - 0.101),
            (3.179, d - 0.101),
            (1.257, d - 0.101),
        ],
        _SKY,
    )
    _upper(book, s, counterfold(book, s, cover, plan, _RUSSET))
    night_book(book, cover)
    _room(book)
    book.save()
