"""Teaching E: curved stair drum, inset guest wing and the seminar spinner."""

from __future__ import annotations

import itertools
from math import ceil, cos, radians, sin

from craft import CORE, CREAM, CUT, GOLD, PALE, RED, SUN, Book, Part, Y, Z, arc
from east_binding import (
    BLUE,
    CHARCOAL,
    CINNAMON,
    DESK,
    FLOOR,
    MASONRY,
    RAIL,
    RISE,
    SEA,
    STONE,
    STRAW,
    TIDAL,
    TOP,
    H,
    Survey,
    aim,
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
    rail,
)
from east_endpapers import plate
from east_fronts import (
    course,
    floors,
    narrow_lights,
    ribbon,
    roof,
    section,
    skylight,
    stair_end,
    trellis,
    vent,
    veranda,
    well,
)
from east_interiors import chair, gallery, note, planter, stack, table
from fixtures import open_book
from joinery import SILL, glass, wall
from lettering import capitals

_ORANGE, _RUST, _INK = "d3773b", "904427", "244e62"
_TOWER = (5.529, -0.867)
_CHEEK = curve(4.277, _TOWER[1], 2.651, 2.561, -90, 90, 10)
_BAR = [(-4.073, -3.055), (4.293, -3.055), (4.293, 3.237), (-4.073, 3.237)]
_GUEST = [(-6.95, -1.407), (-5.144, -1.407), (-5.144, 3.129), (-6.331, 3.129), (-6.95, 2.577)]
_BRIDGE = [(-5.178, -0.35), (-4.041, -0.35), (-4.041, 1.959), (-5.178, 1.959)]


def _spiral(p: Part) -> None:
    """One complete clockwise turn with fan treads, a folded handrail and a returned landing."""
    x, z = _TOWER
    count = ceil(H / RISE)
    height = H / count
    p.rod((x, -0.066, z), (x, H, z), 0.231, STONE, "Corrugated", 10, 0.213)
    for j in range(count):
        a, b = 180 + j * 360 / count, 180 + (j + 1) * 360 / count
        y = (j + 1) * height
        inner = arc((x, y, z), 0.21, 2, a, b)
        outer = arc((x, y, z), 1.137, 2, a, b)
        p.band(inner, outer, (0, -0.084, 0), CREAM, "Corrugated", MASONRY, PALE)
        p.beam(inner[0], outer[0], 0.024, _RUST, "Kraft")
        qa = arc((x, y, z), 1.109, 1, a, b)
        if j % 2 == 0:
            p.rod(qa[0], qa[0] + Y * RAIL, 0.031, _INK, n=6)
        for rise, width, c in ((RAIL, 0.061, _RUST), (RAIL * 0.547, 0.026, _INK)):
            p.beam(qa[0] + Y * rise, qa[1] + Y * (rise + height), width, c)
    p.slab((3.977, H - 0.06, z), (1.311, 0.111, 1.342), STONE, "Corrugated", CORE)


def _east(book: Book, cover: Part, count: int) -> None:
    p = floors(book, cover, "CopperDrum", count)
    for k, (a, b) in enumerate(itertools.pairwise(_CHEEK)):
        w = position(p, a, b)
        wall(p, 0, 0.153, -0.019, w + 0.053, 0.392, 0.216, CREAM, "Card", SILL)
        wall(p, 0, H - 0.062, -0.04, w + 0.021, 0.156, 0.228, STONE, "Card", SILL)
        wall(p, -w / 2, H / 2, -0.039, 0.094, H, 0.227, CUT, "Card", CORE)
        if k in (1, 2, 3, 4, 5):
            rail(p, (-w / 2, 0.089, 0.037), (w / 2, 0.089, 0.037), _INK, panels=1)
            wall(p, 0, 2.259, 0.038, w + 0.01, 0.077, 0.134, _RUST, "Card", SILL)
        else:
            glass(
                p,
                w - 0.06,
                H - 0.494,
                0,
                H / 2 + 0.102,
                0.069,
                k,
                1,
                timber=_INK,
                clear=True,
                open_height=0.821,
            )
    p.local()
    # Do not fill the intermediate stair well with a horizontal floor.
    p.band(
        arc((4.277, 0.034, _TOWER[1]), 2.715, 10, -90, 90, 2.621),
        arc((4.277, 0.034, _TOWER[1]), 2.497, 10, -90, 90, 2.403),
        (0, -0.094, 0),
        STRAW,
        "Corrugated",
        _RUST,
        CUT,
    )
    rise = book.part("HelicalFlight", (0, TOP, 0), parent=cover)
    _spiral(rise)
    base = book.part("HalfRoundLanding", (0, TOP, 0), parent=cover)
    section(base, _CHEEK, _RUST)
    cap = book.part("PaperFanRoof", (0, TOP + count * H, 0), parent=cover)
    roof(cap, _CHEEK, CHARCOAL)
    _x, z = _TOWER
    for k, (a, b) in enumerate(itertools.pairwise(_CHEEK)):
        root = (4.298, 0.361, z)
        cap.panel(
            [root, (a[0], 0.289, a[1]), (b[0], 0.289, b[1])],
            (0, -0.038, 0),
            (BLUE, CHARCOAL)[k % 2],
            "Origami",
            CUT,
        )
        cap.beam(root, (a[0], 0.294, a[1]), 0.036, CREAM)
    vent(cap, (5.044, 0.34, z), 1.433, 2.578, 0.843, _INK, yaw=-90)


def _upper(book: Book, s: Survey, cover: Part) -> None:
    p = floors(book, cover, "SeminarSpandrels", s.floors)
    well(book, cover, p, _BAR, (3.144, 0.046), _INK, s.floors)
    front = divide(_BAR[0], _BAR[1], 4)
    ribbon(p, front, _INK, stool=0.614, brow=0.137, columns=4, seed=71, divider=0.202, setback=0.126)
    course(p, front, 0.366, 0.134, 0.233, CUT, offset=-0.097)
    course(p, front, 0.179, 0.043, 0.093, _ORANGE, offset=-0.045)
    ribbon(
        p,
        divide(_BAR[2], _BAR[3], 5),
        TIDAL,
        stool=0.471,
        brow=0.334,
        columns=2,
        seed=62,
        divider=0.261,
        setback=0.28,
    )
    narrow_lights(p, divide(_BAR[3], _BAR[0], 3), _INK)
    stair_end(p, _BAR[1], _BAR[2], _INK)
    for i in range(3):
        x = -1.982 + i * 2.091
        wall(p, x, H * 0.489, -3.301, 0.318, H - 0.053, 0.477, CREAM, "Card", MASONRY)
        for side in (-1, 1):
            wall(p, x + side * 0.112, H * 0.49, -3.309, 0.027, H - 0.323, 0.023, MASONRY, "Kraft")
    p = floors(book, cover, "FellowsWing", s.floors - 1)
    section(p, _GUEST, _RUST)
    ribbon(p, _GUEST[:2], _INK, columns=3, seed=76)
    narrow_lights(p, divide(_GUEST[1], _GUEST[2], 2), _INK)
    narrow_lights(p, _GUEST[2:], _RUST, slots=1)
    veranda(p, divide(_GUEST[-1], _GUEST[0], 2), _RUST, 0.537, posts=2, seed=7)
    section(p, _BRIDGE, _INK)
    for a, b in ((_BRIDGE[0], _BRIDGE[1]), (_BRIDGE[2], _BRIDGE[3])):
        w = position(p, a, b)
        rail(p, (-w * 0.5, 0, 0.114), (w * 0.5, 0, 0.114), _RUST, panels=2)
        wall(p, 0, H - 0.306, 0.038, w + 0.01, 0.351, 0.134, STONE, "Card", SILL)
        p.beam((-w * 0.5, 0, 0.026), (w * 0.5, RAIL, 0.026), 0.054, _ORANGE)
    p.local()
    y = TOP + s.floors * H
    cap = book.part("LowParapet", (0, y, 0), parent=cover)
    roof(cap, _BAR, TIDAL)
    roof(cap, _GUEST, _RUST, y=-H)
    roof(cap, _BRIDGE, _INK, y=-H)
    skylight(cap, (0.424, 0, -0.962), 5.132, 1.712, _INK, bays=8)
    vent(cap, (2.592, 0.078, 1.825), 1.778, 1.616, 0.713, _INK)
    trellis(cap, (-3.523, 1.866), (1.049, 1.866), 11, depth=1.023)
    frame = book.part("OchreBookmark", parent=cover)
    wall(frame, -3.221, TOP + H * 2.46, -3.429, 1.513, H * 5 + 0.466, 0.66, STONE, "Corrugated", CORE)
    for i in range(5):
        for k in range(3):
            wall(
                frame,
                -3.68 + k * 0.457,
                TOP + i * H + 0.841,
                -3.452,
                0.111,
                1.36,
                0.046,
                _RUST,
                "Punched",
                MASONRY,
            )
    letter(frame, "E", (-3.219, y - 1.263, -3.556), _RUST, size=1.207)
    canopy(frame, s, _RUST, extent=1.074, width=4.644, folds=6)
    _east(book, cover, 1)


def _spinner(book: Book, p: Part) -> None:
    x, z = -2.233, 1.189
    table(book, p, (x, z), 1.77, 0.884, _INK)
    y = FLOOR + DESK + 0.773
    p.slab((x, FLOOR + DESK + 0.067, z), (1.217, 0.126, 0.467), CINNAMON, "Kraft", CORE)
    for side in (-1, 1):
        p.beam((x + 0.498 * side, FLOOR + DESK + 0.121, z + 0.112), (x, y, z + 0.112), 0.091, _INK)
    p.rod((x, y, z - 0.229), (x, y, z + 0.168), 0.077, GOLD, "Gold", 9)
    p.oval((x, y, z + 0.044), 0.773, 0.773, 0.061, _INK, "Kraft", 32, CORE)
    p.cut(
        [(x - 0.129, y + 0.949), (x + 0.129, y + 0.949), (x, y + 0.618)],
        z - 0.187,
        0.071,
        RED,
        "Origami",
        CORE,
    )
    p.beam((x, y + 0.753, z + 0.105), (x, y + 0.911, z - 0.149), 0.053, _RUST)
    spinner = book.part("Exhibit", (x, y, z - 0.059))
    spinner.oval((0, 0, 0.019), 0.728, 0.728, 0.081, STRAW, "Card", 32, CORE)
    for i, c in enumerate((_ORANGE, PALE, "6fbbbb", RED, SEA, STRAW, TIDAL, "af6480")):
        spinner.local(rot=(0, 0, i * 45))
        spinner.cut(
            [
                (0.096, 0.241),
                (0.257, 0.621),
                (0.124, 0.667),
                (-0.121, 0.667),
                (-0.257, 0.621),
                (-0.096, 0.241),
            ],
            -0.011,
            0.039,
            c,
            "Book",
            CUT,
        )
        capitals(spinner, str(i + 1), (0, 0.483, -0.041), 0.178, _INK if i % 2 == 0 else CREAM)
        spinner.oval((0, 0.699, -0.024), 0.031, 0.031, 0.043, _RUST, "Kraft", 7)
    spinner.local()
    spinner.oval((0, 0, -0.038), 0.253, 0.253, 0.06, _INK, "Card", 12)
    spinner.oval((0, 0, -0.094), 0.139, 0.139, 0.097, GOLD, "Gold", 8)
    book.block((x, FLOOR + DESK, z), 1.518, 0.251, 1.716)


def _room(book: Book, cover: Part) -> None:
    p = book.part("TeachingDiscussion")
    _spinner(book, p)
    gallery(book, p, -5.917, 0.826, 1.561, 1.288, _RUST, yaw=-90)
    board = book.part("QuestionWall", (-6.432, 0, 0.826), (0, -90, 0))
    wall(board, 0, 1.973, 0, 1.474, 1.628, 0.124, _RUST, "Kraft")
    wall(board, 0, 1.95, -0.018, 1.35, 1.514, 0.043, "296a60", "Book")
    book.block((-6.453, FLOOR, 0.826), 0.176, 1.474, 2.481)
    for j in range(4):
        note(
            board,
            (-0.265 + 0.556 * (j % 2), 1.625 + 0.578 * (j // 2), -0.073 - 0.009 * j),
            0.38,
            0.469,
            (CREAM, STRAW, SEA, CUT)[j],
            roll=-12 + 8 * j,
        )
    for k, (x, z, yaw) in enumerate(((2.389, -1.427, -34), (2.486, 0.458, -74), (3.069, 2.063, -131))):
        table(book, p, (x, z), 1.614, 0.784, _INK, yaw=yaw)
        theta = radians(yaw)
        chair(book, p, (x - 0.692 * sin(theta), z - 0.692 * cos(theta)), _ORANGE, yaw=yaw - 4)
        stack(p, (x + 0.436 * cos(theta), FLOOR + DESK, z - 0.436 * sin(theta)), 2 + k, 3 + k * 2, yaw=yaw)
        p.local((x - 0.299 * cos(theta), FLOOR + DESK, z + 0.299 * sin(theta)), (0, yaw, 0))
        open_book(p, 0.664, _RUST)
        p.local()
    # A semi-circular window seat follows the external stair footprint.
    for j, (a, b) in enumerate(itertools.pairwise(_CHEEK[1:-2])):
        w = position(p, a, b, FLOOR)
        p.slab((0, 0.206, 0.536), (w - 0.113, 0.416, 0.364), STONE, "Kraft", CORE)
        p.slab((0, 0.424, 0.536), (w - 0.041, 0.096, 0.467), _ORANGE if j % 2 else STRAW, "Kraft", _RUST)
        q = p.frame.translation + p.frame.to_3x3() @ Z * 0.536
        book.block(q, w - 0.104, 0.413, 0.478, aim(a, b), "Bench")
    p.local()
    planter(book, p, (-3.178, -2.565), 13)
    planter(book, p, (4.794, -2.224), 14)
    end = plate(book, cover, "a1d1c8")
    # Three sheets converge on a lightbulb drawn as a raised perforated sun.
    for sign in (-1, 1):
        for j in range(3):
            x = sign * (2.985 - 0.747 * j)
            end.cut(
                [(x - 0.736, -0.622), (x - 0.37, 0.764), (x + 0.673, 0.711), (x + 0.49, -0.543)],
                -0.055 - j * 0.008,
                0.01,
                (STRAW, TIDAL, CREAM)[j],
                "Book",
                CORE,
            )
            for i in range(3):
                end.beam(
                    (x - 0.252, 0.368 - i * 0.232, -0.076 - j * 0.007),
                    (x + 0.342 - i * 0.04, 0.351 - i * 0.232, -0.076 - j * 0.007),
                    0.044,
                    _RUST if j == 2 else CUT,
                    "Book",
                )
    end.oval((0, 0.284, -0.088), 0.691, 0.691, 0.038, SUN, "Gold", 16)
    end.oval((0, 0.284, -0.098), 0.596, 0.596, 0.017, "ffe07d", "Card", 16)
    end.stroke(
        [
            (-0.188, -0.652, -0.116),
            (-0.311, 0.341, -0.116),
            (0, 0.057, -0.116),
            (0.312, 0.342, -0.116),
            (0.18, -0.652, -0.116),
        ],
        0.061,
        _ORANGE,
        "Kraft",
    )
    for j in range(3):
        end.slab((0, -0.646 - j * 0.138, -0.103), (0.68 - j * 0.121, 0.099, 0.037), _INK)


def faculty(s: Survey) -> None:
    book = Book(s.title)
    d = s.depth / 2
    plan = [
        *_GUEST[:2],
        (-5.144, -0.351),
        (-4.073, -0.351),
        (-4.073, -d),
        (4.277, -d),
        *_CHEEK,
        (4.277, d),
        (-4.073, d),
        (-4.073, 1.959),
        (-5.144, 1.959),
        *_GUEST[2:],
    ]
    cover = binding(book, s, plan, _INK, "edd5ac")
    portals(book, s, cover, _RUST)
    p = book.part("QuadrantFrames")
    piers(
        book,
        p,
        [
            (-6.734, -1.197),
            (-5.334, -1.197),
            (-3.886, -3.207),
            (-2.169, -3.207),
            (2.177, -3.207),
            (4.146, -3.207),
        ],
        0.241,
        round_post=True,
    )
    outside(
        book,
        p,
        [
            (-1.258, d - 0.114),
            (-2.543, d - 0.114),
            (-3.977, d - 0.114),
            (-3.977, 1.881),
            (-5.247, 1.881),
            (-5.247, 3.024),
            (-6.293, 3.024),
            (-6.835, 2.481),
            (-6.835, 0.472),
            (-6.835, -1.218),
        ],
        _INK,
    )
    outside(book, p, [*_CHEEK, (4.277, d - 0.114), (2.69, d - 0.114), (1.27, d - 0.114)], _INK, sill=0.379)
    outside(
        book,
        p,
        [(-5.229, -1.186), (-5.229, -0.268), (-3.997, -0.268), (-3.997, -1.755), (-3.997, -3.133)],
        _INK,
    )
    _upper(book, s, counterfold(book, s, cover, plan, _RUST))
    _room(book, cover)
    book.save()
