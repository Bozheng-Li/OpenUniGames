"""Spring court. A twelve-storey crescent, a public crossing and a folding service hall.

From the project root run
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- south_assembly
"""

from __future__ import annotations

from itertools import pairwise

from assembly import pyramid
from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    NAVY,
    PALE,
    RED,
    TEAL,
    Book,
    Part,
    Vector,
    Y,
    Z,
)
from fixtures import bench, handrail, open_book, table_lamp
from garden import CANOPY, tuft
from joinery import SILL, SPINES, arc_frame, column, glass, stairs, wall
from lettering import capitals, mail_plane
from south_bays import (
    BASE_PIN,
    CHARCOAL,
    EAST,
    FRONT_PIN,
    HONEY,
    JADE,
    MIST,
    NAVE,
    OCEAN,
    OCHRE,
    PAPER,
    STATIONS,
    WALK,
    WEST,
    bridge,
    front,
    plate,
    rear,
    shell,
)
from south_joinery import FLOOR, LANDING, PITCH, SCALE, STREET

X0 = 1.114
WIDTH = 2.336
RUN = 8 * SCALE["tread"]
LAND = 3.341
TURN = LAND + RUN
MID = FLOOR + PITCH * 0.5
NORTH_RUN = 6.717
SOUTH_RUN = 5.657
LOW = SOUTH_RUN - 0.533
HIGH = NORTH_RUN + 0.533
RAIL = SCALE["rail"]


def _wall_glass(p: Part, a: Vector, b: Vector, seed: int) -> tuple[float, float]:
    w, yaw = arc_frame(p, a, b)
    base = FLOOR + 0.436
    wall(p, 0, base / 2, -0.026, w + 0.058, base, 0.227, PAPER, "Corrugated", SILL)
    wall(p, 0, 0.139, -0.084, w + 0.06, 0.213, 0.344, JADE, "Card", OCEAN)
    wall(p, 0, LANDING - 0.163, -0.076, w + 0.064, 0.326, 0.27, CREAM, "Card", CORE)
    wall(p, 0, LANDING - 0.163, -0.132, w + 0.043, 0.054, 0.087, HONEY, "Kraft", SILL)
    glass(
        p,
        w - 0.117,
        LANDING - base - 0.315,
        0,
        (LANDING + base - 0.315) / 2,
        0.022,
        seed,
        3 if w > 1.53 else 2,
        clear=True,
        timber=JADE,
        open_height=0.72,
    )
    wall(p, -w * 0.5, LANDING * 0.5, -0.111, 0.175, LANDING + 0.027, 0.341, CREAM, "Card", SILL)
    p.slab((0, base - 0.036, -0.058), (w + 0.063, 0.085, 0.401), PALE, "Corrugated", CORE)
    p.local()
    return w, yaw


def _paving(book: Book, p: Part, u: float, v: float) -> None:
    plate(p, u, v, FLOOR, FLOOR, "f6dab3")
    a, b, c, d = front(u), front(v), rear(v), rear(u)
    # Narrow successive deck volumes follow the curved front and rear sills without a stair in the main path.
    for j in range(3):
        k = (j + 0.5) / 3
        start = a.lerp(b, k)
        end = d.lerp(c, k)
        book.block((start + end) * 0.5, (v - u) / 3 + 0.011, end.z - start.z + 0.079, FLOOR, role="Deck")
        p.beam(start + Y * (FLOOR + 0.005), end + Y * (FLOOR + 0.005), 0.011, HONEY, "Kraft")
    for j in range(4):
        t = (j + 0.5) / 4
        p.beam(a.lerp(d, t) + Y * (FLOOR + 0.006), b.lerp(c, t) + Y * (FLOOR + 0.006), 0.011, HONEY, "Kraft", normal=Y)


def _glazed_floor(book: Book, lid: Part) -> None:
    p = book.part("Gallery")
    folding = book.part("ServiceCasements", -BASE_PIN, parent=lid)
    for k, (u, v) in enumerate(pairwise(STATIONS)):
        if bridge(u):
            continue
        _paving(book, p, u, v)
        if u == NAVE[2]:
            continue
        for a, b, pane in ((front(u), front(v), folding if EAST <= u < 3.77 else p), (rear(v), rear(u), p)):
            w, yaw = _wall_glass(pane, a, b, 7 + k)
            book.block((a + b) * 0.5, w + 0.02, 0.265, LANDING, yaw)
        if u in (-10.317, -8.967, 8.18, 9.43, 10.537):
            point = front(u) - Z * 0.231
            column(p, point, LANDING, 0.217, PAPER, False)
            book.block(point, 0.244, 0.239, LANDING)
    for x in (STATIONS[0], STATIONS[-1]):
        depth = rear(x).z - front(x).z
        a = (rear(x) + front(x)) * 0.5
        p.slab(a + Y * (LANDING * 0.5), (0.133, LANDING, depth), PALE, "Corrugated", SILL)
        book.block(a, 0.167, depth, LANDING)


def _crossing(book: Book) -> None:
    p = book.part("WestCrossing")
    for sign, x in ((-1, WEST), (1, EAST)):
        a, b = front(x), rear(x)
        depth = b.z - a.z
        mid = (a + b) * 0.5
        book.block(mid, 0.234, depth + 0.034, WALK)
        w, _ = arc_frame(p, b if sign > 0 else a, a if sign > 0 else b)
        wall(p, 0, WALK * 0.5, -0.075, w, WALK - 0.081, 0.191, "ac9274", "Corrugated", HONEY)
        wall(p, 0, 0.346, -0.098, w + 0.038, 0.659, 0.239, JADE, "Kraft", OCEAN)
        for k in range(4):
            y = FLOOR + k * PITCH
            wall(p, 0, y + 1.316, -0.112, w - 0.397, 1.625, 0.067, OCEAN, "Window", CHARCOAL)
            for i in range(5):
                u = (i - 2) * (w - 0.368) / 4
                wall(p, u, y + 1.318, -0.164, 0.051, 1.742, 0.114, MIST, "Card", JADE)
            for h in (0.481, 1.716, 2.144):
                wall(p, 0, y + h, -0.16, w - 0.233, 0.059, 0.087, PALE, "Card", SILL)
        p.local()
        for point in (a, b):
            p.slab(point + Y * (WALK * 0.5), (0.334, WALK, 0.499), PAPER, "Corrugated", SILL)
            book.block(point, 0.359, 0.516, WALK)
            for k in range(1, 9):
                p.slab(point + Y * (k * PITCH * 0.5), (0.361, 0.031, 0.526), HONEY, "Kraft", SILL)
            p.slab(point + Y * 0.186, (0.442, 0.382, 0.622), JADE, "Card", OCEAN)
            p.slab(point + Y * (WALK - 0.419), (0.537, 0.653, 0.641), CUT, "Card", SILL)
    for a, b in ((WEST, -5.17), (-5.17, EAST)):
        w, _ = arc_frame(p, front(a), front(b))
        wall(p, 0, WALK - 0.241, -0.246, w + 0.097, 0.456, 0.629, MIST, "Corrugated", SILL)
        wall(p, 0, WALK - 0.407, -0.285, w + 0.113, 0.081, 0.656, JADE, "Card", OCEAN)
        w, _ = arc_frame(p, rear(b), rear(a))
        wall(p, 0, WALK - 0.176, -0.184, w + 0.099, 0.331, 0.471, PAPER, "Corrugated", CORE)
        p.local()
    for k in range(7):
        x = WEST + (k + 0.5) * (EAST - WEST) / 7
        start, end = front(x), rear(x)
        p.beam(start + Y * (WALK - 0.247), end + Y * (WALK - 0.247), 0.211, PALE, "Corrugated")
        if k % 2 == 1:
            q = (start + end) * 0.5
            p.rod(q + Y * (WALK - 0.301), q + Y * (WALK - 1.221), 0.047, JADE, n=6)
            p.rod(q + Y * (WALK - 1.478), q + Y * (WALK - 1.196), 0.277, OCEAN, "Card", 10, 0.095)
            p.disc(q + Y * (WALK - 1.47), 0.248, 0.093, "ffd99a", "Lamplight", 10, edge=HONEY)
    p.local((-5.147, WALK - 0.433, 3.933), (0, -20.6, 0))
    wall(p, 0, 0.098, -0.011, 2.143, 0.37, 0.676, JADE, "Card", SILL)
    capitals(p, "CAMPUS", (0, 0.113, -0.027), 0.215, CUT)
    p.local()
    for x in (-6.627, -3.684):
        # The road itself is drawn by the atlas. These are inlaid edges of the undercroft.
        z = front(x).z
        p.beam((x, 0.048, z + 0.081), (x - 0.163, 0.048, rear(x).z - 0.087), 0.046, "eeb872", "Gold", 0.009, normal=Y)
    book.part("LakeCrossing", (-5.212, STREET, 6.005))


def _porch(book: Book, lid: Part) -> None:
    p = book.part("RainLip", -BASE_PIN, parent=lid)
    # A square lintel preserves headroom across the full width of the accessible opening.
    for side in (-1, 1):
        x = X0 + side * WIDTH * 0.5
        p.slab((x, (LANDING + FLOOR) * 0.5, 5.236), (0.099, PITCH, 0.439), JADE, "Card", SILL)
        # The east leaf opens outwards to clear the first return flight.
        z = 5.321 - 0.341 * side
        p.slab((x, 1.474, z), (0.089, 2.311, 0.776), OCEAN, "Card", CORE)
        p.slab((x, 1.564, z), (0.106, 1.543, 0.663), MIST, "Cellophane", JADE)
        p.rod(
            (x - side * 0.061, 1.052, z - 0.303 * side),
            (x - side * 0.061, 1.415, z - 0.303 * side),
            0.019,
            GOLD,
            "Gold",
            7,
        )
        book.block((x, FLOOR, z), 0.15, 0.817, PITCH)
        q = (X0 + side * 1.517, 0.033, 4.904)
        column(p, q, LANDING - 0.147, 0.184, PAPER, False)
        book.block(q, 0.237, 0.247, LANDING)
        p.beam((q[0], LANDING - 0.086, 4.374), (q[0], LANDING - 0.479, 4.902), 0.047, JADE)
    p.slab((X0, LANDING - 0.069, 5.322), (WIDTH + 0.063, 0.137, 0.47), PALE, "Card", SILL)
    p.flat(
        [
            (X0 - 1.972, 5.379),
            (X0 - 1.972, 4.467),
            (X0 - 1.66, 4.294),
            (X0 + 1.66, 4.294),
            (X0 + 1.972, 4.467),
            (X0 + 1.972, 5.379),
        ],
        LANDING + 0.034,
        0.121,
        PAPER,
        "Corrugated",
        SILL,
    )
    for j in range(10):
        x = X0 + (j - 4.5) * 0.384
        p.beam((x, LANDING + 0.049, 4.438), (x, LANDING + 0.049, 5.319), 0.042, JADE)
    wall(p, X0, LANDING + 0.056, 4.196, 3.483, 0.358, 0.19, NAVY, "Kraft", HONEY)
    wall(p, X0, LANDING + 0.208, 4.164, 3.501, 0.046, 0.143, GOLD, "Gold", CORE)
    capitals(p, "ASSEMBLY", (X0, LANDING + 0.046, 4.172), 0.202, CUT)
    rear_gate = book.part("NorthDoors")
    for sign in (-1, 1):
        x = X0 + sign * WIDTH * 0.5
        rear_gate.slab((x, LANDING / 2, 7.981), (0.125, LANDING, 0.318), JADE, "Card", CORE)
        book.block((x, FLOOR, 7.966), 0.123, 0.299, PITCH)
    rear_gate.slab((X0, LANDING - 0.069, 7.977), (WIDTH + 0.086, 0.137, 0.389), TEAL, "Card", SILL)
    for name, z, yaw, edge in (("FoyerSteps", 4.456, 0, 5.551), ("ExitSteps", 8.766, 180, 7.789)):
        tread = SCALE["tread"]
        stairs(book, book.part(name), (X0, STREET, z), 2.851, 2, 2 * tread, FLOOR - STREET, yaw, CREAM, False)
        start = z + (2 * tread if yaw == 0 else -2 * tread)
        mid = (start + edge) / 2
        length = abs(start - edge)
        rear_gate.slab((X0, (FLOOR - 0.007) / 2, mid), (2.703, FLOOR - 0.007, length), CUT, "Corrugated", CORE)
        book.block((X0, 0, mid), 2.684, length + 0.029, FLOOR, role="Threshold")
    rear_gate.slab((X0, FLOOR + 0.013, 6.629), (1.723, 0.019, 2.963), "cf8c57", "Washi", CORE)
    for side in (-1, 1):
        rear_gate.slab((X0 + side * 0.799, FLOOR + 0.026, 6.629), (0.046, 0.009, 2.94), HONEY, "Gold")
    for j in range(5):
        z = 5.531 + 0.538 * j
        rear_gate.flat(
            [(X0 - 0.147, z), (X0, z + 0.174), (X0 + 0.147, z), (X0, z - 0.174)],
            FLOOR + 0.026,
            0.006,
            "f6c984",
            "Kraft",
        )
    book.part("Entrance", (X0, FLOOR, 5.31))
    book.part("Exit", (X0, FLOOR, 7.997), (0, 180, 0))
    book.part("ServicePoint", (X0, FLOOR, 6.633))


def _staircase(book: Book) -> None:
    p = book.part("ArchiveStairs")
    for j, (x, z, level, sense) in enumerate(((LAND, SOUTH_RUN, FLOOR, 1), (TURN, NORTH_RUN, MID, -1))):
        rise = PITCH / 2
        tread = RUN / 8
        for i in range(8):
            u = x + sense * (i + 0.5) * tread
            high = rise * (i + 1) / 8
            p.slab((u, level + high * 0.5, z), (tread, high, 1.044), PAPER, "Corrugated", CORE)
            p.slab((u - 0.014 * sense, level + high - 0.013, z), (tread + 0.032, 0.033, 1.067), CUT, "Kraft", HONEY)
            p.slab((u - 0.118 * sense, level + high + 0.008, z), (0.034, 0.011, 0.981), JADE, "Card")
        mid = (LAND + TURN) / 2
        book.block((mid, level, z), 1.059, RUN, 0.015, sense * 90, "Ramp", rise=rise)
        for side in (-1, 1):
            edge = z + 0.486 * side
            a = (x, level + rise / 8, edge)
            b = (x + RUN * sense, level + rise, edge)
            handrail(p, a, b, 0.763, RAIL, JADE)
            p.beam((x, level + 0.043, edge), (x + RUN * sense, level + rise - 0.074, edge), 0.094, OCHRE, "Kraft")
            book.block((mid, level, edge), RUN, 0.069, rise + RAIL, role="Rail")
        if j:
            p.slab((mid, FLOOR + rise * 0.5, z), (RUN, rise, 1.048), PAPER, "Corrugated", SILL)
            book.block((mid, FLOOR, z), RUN, 1.048, rise, role="Pavilion")
    for left, right, edge, high, level, outer in (
        (TURN, 6.512, LOW, HIGH, MID, 6.512),
        (2.482, LAND, NORTH_RUN - 0.524, HIGH, LANDING, 2.482),
    ):
        h = level - FLOOR
        mid = ((left + right) / 2, (edge + high) / 2)
        width, depth = right - left, high - edge
        p.slab((mid[0], FLOOR + h * 0.5, mid[1]), (width, h, depth), PALE, "Corrugated", CORE)
        p.slab((mid[0], level - 0.019, mid[1]), (width + 0.017, 0.049, depth + 0.013), CUT, "Kraft", SILL)
        book.block((mid[0], level - 0.148, mid[1]), width, depth, 0.148, role="Deck")
        book.block((mid[0], FLOOR, mid[1]), width, depth, h - 0.191)
        for a, b in (((left, edge), (right, edge)), ((left, high), (right, high)), ((outer, edge), (outer, high))):
            handrail(p, (a[0], level, a[1]), (b[0], level, b[1]), 0.551, RAIL, JADE)
            book.block(
                ((a[0] + b[0]) / 2, level, (a[1] + b[1]) / 2),
                abs(b[0] - a[0]) + 0.071,
                abs(b[1] - a[1]) + 0.069,
                RAIL,
                role="Rail",
            )
    p.local((2.475, FLOOR, NORTH_RUN), (0, 90, 0))
    wall(p, 0, 1.369, -0.008, 0.894, 1.456, 0.049, OCEAN, "Card", SILL)
    for j in range(5):
        h = 0.823 + j * 0.242
        wall(p, 0, h, -0.046, 0.627, 0.061, 0.069, MIST, "Card", CORE)
        wall(p, -0.271, h, -0.059, 0.078, 0.098, 0.068, HONEY)
    p.local()
    book.part("Lookout", (2.911, LANDING, NORTH_RUN))


def _folding_plates(book: Book, lid: Part) -> None:
    # The stair cut goes through both leaves. No collision box is attached to the moving roof.
    sheet = book.part("AtriumSoffit", -BASE_PIN, parent=lid)
    for u, v in pairwise(NAVE):
        if u < NAVE[3]:
            plate(sheet, u, v, LANDING, 0.091)
        else:
            # A deep reveal frames the stair mouth and leaves space for the upper railing.
            north = [rear(u), rear(v), Vector((v, 0, HIGH + 0.042)), Vector((u, 0, HIGH + 0.042))]
            sheet.panel([pt + Y * LANDING for pt in north], (0, -0.126, 0), PAPER, "Card", SILL, CUT)
            south = [front(u), front(v), Vector((v, 0, LOW - 0.048)), Vector((u, 0, LOW - 0.048))]
            sheet.panel([pt + Y * LANDING for pt in south], (0, -0.119, 0), PAPER, "Card", SILL, CUT)
    sheet.slab((2.351, LANDING - 0.061, 6.164), (0.151, 0.122, 2.292), CUT, "Corrugated", CORE)
    sheet.slab((6.621, LANDING - 0.061, 6.156), (0.191, 0.122, 2.301), CUT, "Corrugated", CORE)
    lower = book.part("AtriumFerrules")
    returned = next(p for p in book.parts if p.name == "AtriumReturn")
    cuff = book.part("AtriumLeadingEdge", -FRONT_PIN, parent=returned)
    for j in range(12):
        x = -2.67 + 0.424 * j
        part = sheet if j % 2 else lower
        part.rod((x - 0.201, LANDING, BASE_PIN.z), (x + 0.201, LANDING, BASE_PIN.z), 0.078, HONEY, "Gold", 8)
        part.slab((x, LANDING - 0.066, 8.034), (0.249, 0.071, 0.362), JADE if j % 2 else TEAL)
    for j in range(22):
        x = -2.624 + 0.431 * j
        part = sheet if j % 2 else cuff
        part.rod(
            (x - 0.206, LANDING, FRONT_PIN.z),
            (x + 0.206, LANDING, FRONT_PIN.z),
            0.067,
            HONEY if j % 2 else GOLD,
            "Gold",
            7,
        )
        side = 1 if x < 2.264 else -1
        part.slab((x, LANDING + 0.037, FRONT_PIN.z + 0.143 * side), (0.208, 0.043, 0.329), PALE, "Card", SILL)
    cuff.slab((-0.318, LANDING + 0.058, FRONT_PIN.z + 0.213), (5.055, 0.136, 0.434), PAPER, "Corrugated", SILL)
    cuff.slab((4.442, LANDING + 0.058, FRONT_PIN.z - 0.212), (4.483, 0.131, 0.427), PAPER, "Corrugated", SILL)
    for x in (-2.344, -0.722, 1.114, 2.421):
        sheet.beam((x, LANDING - 0.103, 5.363), (x, LANDING - 0.103, 7.928), 0.039, "b58359", "Kraft")
    for j in range(4):
        x = j * 1.078 - 1.167
        lamp = book.part(f"PorticoLight{j}", Vector((x, LANDING - 0.103, 7.057)) - BASE_PIN, parent=lid)
        lamp.slab((0, 0.028, 0), (0.415, 0.062, 0.227), JADE, "Card", SLATE_LAMP)
        lamp.slab((0, -0.016, 0), (0.338, 0.032, 0.169), "ffcb88", "Lamplight", HONEY)


SLATE_LAMP = "2a4761"


def _post_counter(book: Book) -> None:
    desk = (-1.336, FLOOR, 6.559)
    h = SCALE["desk"]
    p = book.part("Enquiries", desk, (0, -6, 0))
    half = 0.993
    outline = [(-half, -0.231), (-0.821, -0.41), (0.851, -0.41), (half, -0.243), (half, 0.344), (-half, 0.344)]
    p.flat(outline, h - 0.055, h - 0.055, TEAL, "Corrugated", JADE)
    p.flat([(u * 1.066, v * 1.071) for u, v in outline], h, 0.093, CUT, "Kraft", HONEY)
    wall(p, 0, 0.386, -0.431, 1.439, 0.384, 0.06, PALE, "Card", SILL)
    mail_plane(p, (0, 0.373, -0.462), 0.137, RED)
    for i in range(10):
        wall(p, -0.811 + i * 0.18, 0.147, -0.448, 0.127, 0.045, 0.063, HONEY)
    book.block(desk, 2.123, 0.872, h + 0.034, -6, "Table")
    open_book(book.part("Register", (-1.194, FLOOR + h + 0.031, 6.532), (0, 173, 0)), 0.611)
    table_lamp(book.part("CounterLamp", (-2.107, FLOOR + h, 6.592), (0, 72, 0)), OCEAN)
    for j in range(4):
        p.slab((0.724, h + 0.014 + j * 0.024, -0.118), (0.427, 0.021, 0.259), SPINES[3 + j], "Stationery", CORE)
    p.rod((0.702, h + 0.112, -0.111), (0.702, h + 0.244, -0.111), 0.052, OCHRE, "Kraft", 9, 0.092)
    # Post slots look into the hall. Their folds and the register are visible from the door.
    p = book.part("ArchivePigeonholes", (-2.544, FLOOR, 6.414), (0, -90, 0))
    wall(p, 0, 1.124, 0.018, 2.203, 2.231, 0.116, OCHRE, "Kraft", SILL)
    for j in range(6):
        height = 0.118 + j * 0.386
        p.slab((0, height, -0.071), (2.219, 0.065, 0.331), PAPER, "Card", CORE)
        for k in range(4):
            x = (k - 1.5) * 0.532
            if j % 3 == k:
                wall(p, x, height + 0.193, -0.178, 0.402, 0.267, 0.129, MIST, "Stationery", CORE)
                mail_plane(p, (x, height + 0.173, -0.197), 0.076, NAVY)
            else:
                wall(
                    p, x, height + 0.182, -0.234, 0.476, 0.286, 0.294, SPINES[(j * 3 + k) % len(SPINES)], "Card", CORE
                )
                wall(p, x, height + 0.192, -0.258, 0.203, 0.093, 0.031, CUT, "Stationery", CORE)
    book.block((-2.544, FLOOR, 6.414), 2.207, 0.39, 2.197, -90)
    bench(book.part("Visitors", (8.665, FLOOR, 4.795), (0, 58, 0)), TEAL)
    book.block((8.665, FLOOR, 4.795), 2.074, 0.599, 1.087, 58, "Bench")
    for j, q in enumerate(((-1.917, FLOOR, 5.591), (9.84, FLOOR, 3.047), (-9.452, FLOOR, 4.368))):
        p = book.part(f"SpringReed{j}", q)
        p.rod((0, 0, 0), (0, 0.432, 0), 0.19, OCHRE, "Kraft", 9, 0.274)
        p.ring((0, 0.492, 0), 0.303, 0.064, 0.068, CUT, "Kraft", 9, edge=SILL)
        tuft(p, (0, 0.437, 0), 0.661, CANOPY, j + 17, 10)
        book.block(q, 0.518, 0.481, 0.848, role="Planter")


def make() -> None:
    """Print a standalone book while retaining the four registered pyramid axes."""
    book = Book("Crescent")
    lid = book.part("AtriumFold", BASE_PIN)
    shell(book, lid)
    _glazed_floor(book, lid)
    _crossing(book)
    _porch(book, lid)
    _staircase(book)
    _folding_plates(book, lid)
    _post_counter(book)
    pyramid(book)
    book.save()
