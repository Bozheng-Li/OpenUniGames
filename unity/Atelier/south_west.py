"""The western language pair and the studios across the courtyard."""

from __future__ import annotations

from craft import (
    CORE,
    CREAM,
    CUT,
    MINT,
    PALE,
    RED,
    TEAL,
    Book,
    Part,
    Vector,
)
from fixtures import bicycle
from garden import CANOPY, tuft
from joinery import SAND, SILL, column, wall
from south_fold import bind
from south_joinery import (
    CHINA,
    DUNE,
    FLOOR,
    LANDING,
    NIGHT,
    PINE,
    PITCH,
    SPINE,
    STONE,
    School,
    beam_row,
    curve,
    glass_drum,
    grille,
    ribbon,
    roof,
    slits,
)
from south_rooms import international_hall, language_lab, print_shop, reading_room

ALABASTER = "eadcc8"
BISQUE = "e6c9ac"
JADE = "277577"
CINNABAR = "9b4134"
CHARCOAL = "415461"


def foreign_languages() -> Book:
    s = School(name="ForeignLanguages", half=5.2, accent=PINE)
    s.ground()
    language_lab(s)
    p = s.leaf("InterpretersGallery")
    drum = curve(3.591, -1.903, 1.414, 0.979, 180, 360, 10)
    outline = [
        (-5.258, -2.566),
        (-2.951, -2.566),
        (-2.951, -2.823),
        (-1.832, -2.823),
        (-1.832, -1.903),
        *drum,
        (5.005, 2.54),
        (-5.258, 2.54),
    ]
    for j in range(4):
        y = LANDING + j * PITCH
        if j:
            p.flat(outline, y, 0.141, ALABASTER, "Corrugated", SILL)
        slits(p, (-5.258, -2.566), (-2.955, -2.566), y, 3, 16 + j, width=0.243, height=1.498)
        ribbon(p, (-1.858, -1.903), drum[0], y, 2, 111 + j, sill=0.512, head=0.334, tone=ALABASTER)
        glass_drum(p, drum, y, tone=CREAM, seed=46 + j)
        ribbon(p, (5.005, -1.903), (5.005, 2.54), y, 3, 27 + j, sections=2, tone=ALABASTER)
        ribbon(p, (5.005, 2.54), (-5.258, 2.54), y, 6, 29 * j, frame=PINE, posts=0.193)
        ribbon(
            p,
            (-5.258, 2.54),
            (-5.258, -2.566),
            y,
            3,
            71 + j,
            sill=0.988,
            head=0.918,
            posts=0.457,
            sections=1,
            tone=ALABASTER,
        )
        for i in range(4):
            z = -2.582
            p.slab((-4.986 + i * 0.57, y + PITCH / 2, z), (0.015, PITCH - 0.028, 0.019), DUNE)
    _language_fin(s)
    height = LANDING + 4 * PITCH
    cap = s.leaf("TwinRoof")
    roof(cap, outline, height, surface="36434d", trim=ALABASTER)
    for z in (-1.651, -1.094, -0.537, 0.02, 0.577, 1.134, 1.691, 2.248):
        end = 2.211 if z < -0.532 else 4.9
        cap.slab(((end - 5.125) / 2, height + 0.061, z), (end + 5.125, 0.03, 0.039), "65727a", "Kraft", CHARCOAL)
    for x in (-4.677, -0.857, 1.857):
        cap.slab((x, height + 0.056, -0.439), (0.066, 0.031, 2.837), "2e3b42", "Kraft")
    cap.slab((-0.53, height + 0.186, 0.758), (8.865, 0.261, 0.127), STONE, "Corrugated", CORE)
    cap.slab((-0.53, height + 0.341, 0.759), (8.91, 0.053, 0.19), CREAM, "Card", SILL)
    grille(cap, -3.887, 1.562, height + 0.063, 1.733, 1.069, 5)
    cap.disc((3.591, height + 0.332, -1.738), 1.362, 0.117, CHINA, "Frost", 24, 0.949, SILL)
    cap.ring((3.591, height + 0.373, -1.738), 1.391, 0.127, 0.185, CREAM, "Card", 24, ratio=0.71, edge=SILL)
    _arcade(s)
    bind(s.book, half=5.257)
    return s.book


def _language_fin(s: School) -> None:
    p = s.leaf("InscriptionButtress")
    top = LANDING + PITCH * 4 + 0.822
    wall(p, -2.415, (FLOOR + top) / 2, -2.855, 1.161, top - FLOOR, 1.055, STONE, "Corrugated", SILL)
    s.book.block((-2.415, FLOOR, -2.708), 1.18, 0.334, 2.523)
    for x in (-2.95, -2.421, -1.889):
        p.slab((x, (FLOOR + top) / 2, -2.865), (0.018, top - FLOOR, 0.019), DUNE)
    for i in range(19):
        p.slab((-2.415, 0.743 + 0.718 * i, -2.868), (1.161, 0.018, 0.019), DUNE)
    for x in (-2.824, -2.006):
        p.slab((x, 8.839, -2.886), (0.039, 7.419, 0.031), "e5b16d", "Gold")
    wall(p, -2.415, 8.839, -2.896, 0.764, 7.407, 0.043, STONE, "Card", SILL)
    s.book.part("VerticalSign", Vector((-2.415, 8.839, -2.944)) - SPINE, parent=s.cover)
    for height in (4.859, 12.819):
        p.cut(
            [(-2.415, height + 0.217), (-2.212, height), (-2.415, height - 0.217), (-2.618, height)],
            -2.899,
            0.032,
            "e2b779",
            "Gold",
            SHADE_EDGE,
        )
        p.oval((-2.415, height, -2.922), 0.079, 0.083, 0.043, CUT, "Punched", 8)
    p.slab((-2.417, top + 0.054, -2.343), (1.285, 0.108, 1.193), PALE, "Card", CORE)


SHADE_EDGE = "b98957"


def _arcade(s: School) -> None:
    arcade = s.book.part("Pilotis")
    for x in (-5.055, -3.301, 2.384, 4.787):
        column(arcade, (x, 0.049, -2.83), LANDING - 0.125, 0.191, ALABASTER, False)
        s.book.block((x, 0, -2.83), 0.272, 0.274, LANDING, role="Trunk")
    for j in range(2):
        q = (-4.126 + 1.969 * j, 0.036, -3.279 - j * 0.219)
        bicycle(s.book.part(f"CampusCycle{j}", q, (0, -6 + 13 * j, 0)), (TEAL, "72afac")[j])
        s.book.block(q, 1.887, 0.438, 1.116, -6 + 13 * j, "Rail")


def international() -> Book:
    s = School(name="International", half=5.037, accent="24506b")
    s.ground(bays=3)
    international_hall(s)
    s.layout(west_stair=True, north_start=True)
    west = s.leaf("FlowerFieldEnd")
    north = s.leaf("CourtSpandrels")
    # A deep notch separates the projecting west stair tower from the language classrooms.
    west_plan = [(-5.084, -2.864), (-2.766, -2.864), (-2.766, 1.753), (-5.084, 1.753)]
    hall_plan = [
        (-2.766, -0.946),
        (-1.773, -0.946),
        (-1.773, -2.591),
        (4.951, -2.591),
        (4.951, 2.565),
        (-2.766, 2.565),
    ]
    for j in range(4):
        y = LANDING + PITCH * j
        if j:
            west.flat(west_plan, y, 0.152, CREAM, "Corrugated", CORE)
            north.flat(hall_plan, y, 0.152, PALE, "Corrugated", SAND)
        slits(west, west_plan[0], west_plan[1], y, 1, 26 + j, width=1.316, height=0.553, tone=ALABASTER)
        slits(west, west_plan[3], west_plan[0], y, 2, 41 + j, width=1.542, height=0.45, tone=ALABASTER)
        ribbon(west, west_plan[1], (-2.766, -0.946), y, 1, j + 9, sections=2, tone=ALABASTER)
        ribbon(west, west_plan[2], west_plan[3], y, 1, 39 + j, tone=ALABASTER)
        ribbon(north, hall_plan[0], hall_plan[1], y, 1, j, sections=1, posts=0.085, frame=JADE)
        ribbon(north, hall_plan[1], hall_plan[2], y, 1, 52 + j, sections=2)
        ribbon(
            north,
            hall_plan[2],
            hall_plan[3],
            y,
            4,
            40 + j,
            sections=3,
            sill=0.828,
            head=0.513,
            posts=0.075,
            tone=CREAM,
            frame=JADE,
        )
        ribbon(north, hall_plan[3], hall_plan[4], y, 2, 37 * j, sill=0.523, head=0.317, sections=4)
        ribbon(north, hall_plan[4], hall_plan[5], y, 4, 10 + j, tone=STONE, sections=3)
        ribbon(north, hall_plan[5], (-2.766, 1.753), y, 1, 57 + j, sections=1)
        for k in range(3):
            west.slab((-3.916, y + 0.427 + 0.832 * k, -2.849), (2.325, 0.037, 0.056), DUNE)
    height = LANDING + PITCH * 4
    roof(west, west_plan, height + 0.113, surface=CHARCOAL)
    roof(north, hall_plan, height, surface="4b5059")
    for j in range(5):
        north.slab((1.523, height + 0.061, -1.932 + 0.862 * j), (6.381, 0.017, 0.038), "7b807b", "Kraft")
    north.slab((1.461, height + 0.211, -0.418), (6.551, 0.321, 0.157), STONE, "Corrugated", SILL)
    north.slab((1.461, height + 0.393, -0.417), (6.619, 0.049, 0.218), CREAM, "Card", SILL)
    grille(north, -0.529, 1.765, height + 0.063, 2.911, 0.988, 6, POWDER_BLUE)
    _skywalk(s)
    bind(s.book, half=5.051)
    return s.book


POWDER_BLUE = "7faeb5"


def _skywalk(s: School) -> None:
    p = s.leaf("ClerestoryBridge")
    for j in (0, 2):
        y = LANDING + j * PITCH
        a, b = (-5.087, 1.653), (-1.577, 2.639)
        p.flat([a, (-1.577, a[1]), b, (a[0], b[1])], y + 0.007, 0.177, PALE, "Corrugated", SILL)
        p.flat([a, (-1.577, a[1]), b, (a[0], b[1])], y + PITCH - 0.099, 0.164, CREAM, "Corrugated", SILL)
        for x in (-4.957, -4.206, -3.462, -2.741):
            p.slab((x, y + 1.178, 2.634), (0.063, 2.347, 0.087), PINE)
            p.beam((x, y + 0.747, 2.643), (x + 0.716, y + 2.231, 2.643), 0.045, JADE)
        wall(p, -3.764, y + 0.431, 2.581, 2.657, 0.888, 0.105, CHINA, "Frost", SILL)
        p.slab((-3.756, y + 0.883, 2.683), (2.693, 0.061, 0.093), CREAM)
    for x in (-4.683, -2.221):
        p.slab((x, LANDING + 3.817, 2.751), (0.187, 7.648, 0.195), ALABASTER, "Card", SILL)
    # Strings of small folded pennants are suspended between the language wing and west return.
    for j in (0, 2):
        y = LANDING + PITCH * j + 1.827
        p.beam((-2.73, y, -2.317), (-1.722, y + 0.093, -2.317), 0.024, NIGHT)
        for i in range(4):
            x = -2.59 + i * 0.227
            y0 = y + 0.018 * i
            p.cut(
                [(x - 0.102, y0), (x + 0.083, y0), (x + 0.013, y0 - 0.283)],
                -2.353,
                0.043,
                (RED, OLD_GOLD, TEAL, CREAM)[i],
                "Origami",
                CORE,
            )
    for a in range(2):
        y = LANDING + 3.331 + a * 1.295
        p.slab((1.551, y, -2.658), (6.713, 0.096, 0.243), CHINA, "Card", SILL)
    for side in (-1, 1):
        column(s.book.part(f"ArrivalColumn{side}"), (side * 2.102, 0.051, -2.762), LANDING - 0.147, 0.233, ALABASTER)
        s.book.block((side * 2.102, 0, -2.762), 0.319, 0.327, LANDING, role="Trunk")


OLD_GOLD = "eea848"


def design() -> Book:
    s = School(name="Design", half=5.407, accent=CINNABAR)
    s.ground(bays=2)
    print_shop(s)
    s.layout(north_start=True)
    wing = s.leaf("PrintmakingStudios")
    a, b, c, d = (-5.273, -1.214), (5.299, -1.214), (5.299, 2.585), (-5.273, 2.585)
    for j in range(4):
        y = LANDING + j * PITCH
        if j:
            wing.flat([a, b, c, d], y, 0.167, CREAM, "Corrugated", SILL)
        ribbon(wing, a, b, y, 5, 16 * j, sections=4, posts=0.248, sill=0.48, head=0.339, frame=JADE, tone=ALABASTER)
        ribbon(wing, b, c, y, 2, 11 * j, sections=2, sill=0.673, head=0.485, frame=JADE)
        ribbon(wing, c, d, y, 6, 9 + 13 * j, sections=3, posts=0.177, tone=ALABASTER)
        slits(wing, d, a, y, 2, j + 16, width=1.344, height=0.445, tone=ALABASTER)
    height = LANDING + 4 * PITCH
    roof(wing, [a, b, c, d], height, surface=CHARCOAL)
    p = s.leaf("NorthLights")
    for z in (-0.653, 1.162):
        p.slab((0, height + 0.743, z + 0.972), (10.113, 0.065, 0.091), ALABASTER, "Corrugated", CORE)
        p.slab((0, height + 0.076, z), (10.113, 0.067, 0.108), STONE, "Corrugated", SILL)
        for x in (-4.455, -3.189, -1.923, -0.657, 0.609, 1.875, 3.141, 4.407):
            _northlight(p, x, height + 0.05, z)
    for dx in (-5.241, 5.258, -1.078):
        wall(wing, dx, LANDING + 5.025, -1.451, 0.453, 10.178, 0.381, STONE, "Corrugated", SAND)
    _oculus(s)
    bind(s.book, half=5.335)
    return s.book


def _northlight(p: Part, x: float, y: float, z: float) -> None:
    a, b = x - 0.589, x + 0.589
    peak = y + 0.698
    for end in (a, b):
        p.panel([(end, y, z), (end, peak, z + 0.974), (end, y, z + 0.974)], (0.061, 0, 0), CREAM, "Card", SILL)
    p.panel(
        [(a - 0.032, y, z), (b + 0.082, y, z), (b + 0.082, peak, z + 0.978), (a - 0.032, peak, z + 0.978)],
        (0, -0.048, 0),
        "abc4b1",
        "Frost",
        SILL,
    )
    wall(p, x, y + 0.339, z + 0.923, 1.095, 0.672, 0.047, PINE, "Window", CORE)
    p.slab((x + 0.027, peak + 0.024, z + 0.975), (1.249, 0.075, 0.104), CREAM, "Corrugated", CORE)
    for u in (x - 0.531, x + 0.604):
        p.beam((u, y + 0.04, z), (u, peak + 0.039, z + 0.977), 0.043, ALABASTER)
    p.slab((x, y + 0.33, z + 0.996), (0.046, 0.684, 0.047), PALE)


def _oculus(s: School) -> None:
    p = s.leaf("OculusGallery")
    low = LANDING + PITCH
    left, right = -5.243, -0.791
    ribbon(
        p, (left, -2.892), (right, -2.892), LANDING, 2, 18, sections=4, posts=0.211, sill=0.613, head=0.32, tone=STONE
    )
    slits(p, (left, -1.232), (left, -2.892), LANDING, 1, 17, width=1.156, height=0.533)
    ribbon(p, (right, -2.892), (right, -1.223), LANDING, 1, 21, sections=2)
    roof(p, [(left, -2.892), (right, -2.892), (right, -1.237), (left, -1.237)], low, surface=CHARCOAL)
    cx, cz = -3.043, -2.046
    p.disc((cx, low + 0.168, cz), 1.373, 0.092, CHINA, "Frost", 32, 0.648, CORE)
    p.ring((cx, low + 0.209, cz), 1.409, 0.112, 0.148, CREAM, "Card", 32, ratio=0.493, edge=SILL)
    for j in range(7):
        x = (j - 3) * 0.336
        d = 0.548 * (1 - (x / 1.348) ** 2) ** 0.5
        p.slab((cx + x, low + 0.194, cz), (0.019, 0.03, d * 2), PINE)
    for j in (0, 2):
        y = LANDING + PITCH * (j + 1)
        p.flat([(1.199, -1.219), (1.199, -2.234), (5.281, -2.234), (5.281, -1.219)], y, 0.188, CUT, "Corrugated", SILL)
        for i in range(6):
            x = 1.362 + 0.751 * i
            p.slab((x, y + 0.472, -2.166), (0.071, 0.944, 0.074), JADE)
            if i < 5:
                wall(
                    p,
                    x + 0.376,
                    y + 0.508,
                    -2.171,
                    0.713,
                    0.699,
                    0.052,
                    (CHINA, RED, MINT, OLD_GOLD, PINE)[i],
                    "Frost",
                    SILL,
                )
        p.beam((1.201, y + 0.943, -2.167), (5.277, y + 0.943, -2.167), 0.059, PINE)
    for x in (1.221, 5.213):
        p.slab((x, LANDING + 3.76, -2.112), (0.211, 7.543, 0.239), PALE, "Corrugated", DUNE)
    beam_row(p, LANDING + 8.069, 3.218, -1.872, 4.111, 1.401, 8, ALABASTER)


def oriental() -> Book:
    s = School(name="Oriental", half=4.91, accent="694537")
    s.ground()
    reading_room(s)
    s.layout(west_stair=True)
    p = s.leaf("ReadingCourt")
    route = [
        (-4.989, -2.744),
        (-2.631, -2.744),
        (-2.631, -0.459),
        (2.539, -0.459),
        (2.539, -2.733),
        (4.991, -2.733),
        (4.991, 2.571),
        (-4.989, 2.571),
    ]
    for j in range(2):
        y = LANDING + j * PITCH
        if j:
            p.flat(route, y, 0.194, PALE, "Corrugated", SILL)
        for a, b, bays in ((0, 1, 1), (1, 2, 1), (2, 3, 3), (3, 4, 1), (4, 5, 1), (5, 6, 3), (6, 7, 6), (7, 0, 3)):
            ribbon(
                p,
                route[a],
                route[b],
                y,
                bays,
                j + 11 * a,
                sill=0.721,
                head=0.407,
                posts=0.162,
                sections=3,
                tone=ALABASTER,
                frame="64483e",
                shade="b68562",
            )
        for x in (-4.755, -2.91, 2.82, 4.707):
            p.slab((x, y + PITCH / 2, -2.887), (0.112, PITCH, 0.249), "86543a", "Kraft", SILL)
        for k in range(11):
            x = (k - 5) * 0.471
            p.slab((x, y + PITCH / 2, -0.702), (0.079, PITCH - 0.049, 0.23), "d5a06b", "Kraft", SILL)
    top = LANDING + PITCH * 2
    cap = s.leaf("LibraryTerrace")
    roof(cap, route, top, surface="c99b73", trim=STONE)
    cap.flat(
        [(-5.027, -2.876), (-2.493, -2.876), (-2.493, -0.276), (5.077, -0.276), (5.077, 1.118), (-5.027, 1.118)],
        top + 0.327,
        0.122,
        CHARCOAL,
        "Corrugated",
        CORE,
        ALABASTER,
    )
    cap.flat(
        [(2.448, -2.893), (5.087, -2.893), (5.087, -0.271), (2.448, -0.271)],
        top + 0.328,
        0.122,
        CHARCOAL,
        "Corrugated",
        CORE,
    )
    for x in (-3.88, 3.792):
        for i in range(5):
            cap.slab((x + (i - 2) * 0.438, top + 0.341, -0.894), (0.021, 0.039, 3.716), "75827f", "Card", CORE)
    grille(cap, 1.989, 1.828, top + 0.066, 2.237, 0.924, 5, "668972")
    beam_row(cap, top + 0.173, 0, -1.276, 5.168, 1.829, 12, "915d41")
    _moon_screen(s)
    return s.book


def _moon_screen(s: School) -> None:
    p = s.leaf("CourtyardLattice")
    p.local((0, LANDING + 1.358, -1.727), (90, 0, 0))
    p.ring((0, 0.052, 0), 1.164, 0.142, 0.11, "b0523e", "Kraft", 36, edge=CORE)
    p.ring((0, 0.073, 0), 1.108, 0.032, 0.042, OLD_GOLD, "Gold", 36)
    p.local()
    for sign in (-1, 1):
        x = sign * 1.77
        for dx in (-0.616, 0.616):
            wall(p, x + dx, LANDING + 1.223, -1.777, 0.093, 2.446, 0.107, "784638", "Kraft", CORE)
        for i in range(4):
            wall(p, x - 0.408 + 0.269 * i, LANDING + 1.159, -1.773, 0.039, 2.129, 0.083, "a96140", "Kraft", CORE)
        for j in range(6):
            wall(p, x, LANDING + 0.289 + 0.359 * j, -1.804, 1.245, 0.047, 0.093, "a96140", "Kraft", CORE)
        p.slab((x, LANDING + 0.167, -1.473), (1.171, 0.286, 0.356), STONE, "Kraft", SILL)
        for j in range(4):
            tuft(p, (x + (j - 1.5) * 0.238, LANDING + 0.291, -1.484), 0.353, CANOPY, 11 + j)
    p.slab((0, LANDING + 0.132, -1.632), (5.291, 0.258, 0.429), PALE, "Kraft", SILL)
    p.slab((0, LANDING + 2.487, -1.729), (5.314, 0.133, 0.261), "814731", "Kraft", CORE)
    beam_row(p, LANDING + 2.662, 0, -1.315, 5.118, 1.752, 12, STONE)
    for x in (-2.864, 2.871):
        column(s.book.part(f"CedarPost{round(x)}"), (x, 0.058, -2.936), LANDING - 0.151, 0.184, "885236", False)
        s.book.block((x, 0, -2.936), 0.289, 0.29, LANDING, role="Trunk")
