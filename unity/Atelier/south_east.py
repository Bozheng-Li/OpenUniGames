"""The two parts of the information wing, the food court and the environmental return."""

from __future__ import annotations

from math import cos, pi, sin

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    PALE,
    TEAL,
    Book,
)
from garden import CANOPY, tuft
from joinery import SAND, SILL, column, wall
from south_fold import bind
from south_joinery import (
    CHINA,
    DUNE,
    LANDING,
    NIGHT,
    PINE,
    PITCH,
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
from south_rooms import computer_room, flavour_room, radio_lab, weather_station

ASPHALT = "51545d"
INDIGO = "2a506c"
SUNSCREEN = "82aea2"
TANGERINE = "df7846"
CLAY = "a04c34"
OAK = "b89668"
LIMESTONE = "ebddc4"
BAMBOO = "437770"
MOSS = "70914e"
TOP = LANDING + 4 * PITCH


def computing() -> Book:
    s = School(name="Computing", half=5.164, accent=INDIGO)
    s.ground(bays=3)
    computer_room(s)
    s.layout(north_start=True)
    front = s.leaf("ProcessorGrid")
    back = s.leaf("NetworkGallery")
    outline = [
        (-5.267, -1.998),
        (-4.377, -2.784),
        (-1.517, -2.784),
        (-1.517, -1.472),
        (1.211, -1.472),
        (1.211, -2.619),
        (5.171, -2.619),
        (5.171, 2.606),
        (-1.684, 2.606),
        (-2.497, 2.216),
        (-5.267, 2.216),
    ]
    for j in range(4):
        y = LANDING + j * PITCH
        if j:
            front.flat(outline, y, 0.143, CREAM, "Corrugated", SILL)
        ribbon(front, outline[0], outline[1], y, 1, 42 + j, sections=2, tone=STONE)
        ribbon(
            front, outline[1], outline[2], y, 2, 11 + j, sections=2, sill=0.591, head=0.501, posts=0.201, frame=NIGHT
        )
        ribbon(front, outline[2], outline[3], y, 1, 91 + j, sections=2, tone=STONE)
        ribbon(
            front, outline[3], outline[4], y, 2, 25 + j, sections=2, sill=0.246, head=0.262, posts=0.084, frame=INDIGO
        )
        ribbon(front, outline[4], outline[5], y, 1, 141 + j, sections=2, tone=STONE)
        ribbon(
            front, outline[5], outline[6], y, 3, 51 + j, sections=2, sill=0.592, head=0.51, posts=0.226, frame=NIGHT
        )
        slits(back, outline[6], outline[7], y, 3, 12 + j, width=1.001, height=0.82)
        ribbon(back, outline[7], outline[8], y, 4, 32 + j, sections=2, frame=INDIGO)
        ribbon(back, outline[8], outline[9], y, 1, 75 + j, sections=1, tone=LIMESTONE)
        slits(back, outline[9], outline[10], y, 2, 11 + j, width=0.38, height=1.412)
        ribbon(back, outline[10], outline[0], y, 3, 45 + j, sections=2, tone=STONE)
    roof(back, outline, TOP, surface=ASPHALT, trim=STONE)
    _perforated_bridge(s)
    _network_roof(s)
    bind(s.book, half=5.266)
    return s.book


def _perforated_bridge(s: School) -> None:
    p = s.leaf("PunchedBridge")
    for j in (0, 2, 3):
        y = LANDING + PITCH * j
        p.slab((-0.126, y + 0.133, -2.27), (3.156, 0.202, 1.405), CREAM, "Corrugated", SILL)
        for i in range(8):
            x = -0.143 + (i - 3.5) * 0.347
            h = 0.712 if i % 3 else 0.477
            p.slab((x, y + 0.579, -2.861), (0.283, h, 0.081), CHINA if (i + j) % 3 else INDIGO, "Frost", CORE)
        for x in (-1.572, -0.148, 1.243):
            p.slab((x, y + 0.597, -2.901), (0.064, 0.948, 0.078), NIGHT)
        p.beam((-1.588, y + 1.033, -2.915), (1.278, y + 1.033, -2.915), 0.071, NIGHT)
    for i in range(4):
        x = (-4.342, -1.578, 1.211, 5.022)[i]
        z = -2.89 if i <= 1 else -2.732
        p.slab((x, LANDING + 5.061, z), (0.17, 10.119, 0.181), STONE, "Card", SILL)
    wall(p, -3.688, TOP - 0.867, -2.917, 1.22, 1.224, 0.162, NIGHT, "Card", SILL)
    for i in range(4):
        for j in range(4):
            if (i * 7 + j * 3) % 5 < 2:
                wall(
                    p,
                    -4.123 + j * 0.291,
                    TOP - 0.417 - i * 0.299,
                    -2.954,
                    0.203,
                    0.199,
                    0.07,
                    (TEAL, OLD_BRASS, INDIGO)[j % 3],
                    "Punched",
                    CORE,
                )
    for side in (-1, 1):
        q = (side * 1.925, 0.041, -2.95)
        column(s.book.part(f"NetworkPier{side}"), q, LANDING - 0.121, 0.18, STONE, False)
        s.book.block(q, 0.27, 0.265, LANDING, role="Trunk")


OLD_BRASS = "c69454"


def _network_roof(s: School) -> None:
    p = s.leaf("AtriumLightwells")
    for x in (-3.342, -1.091, 1.16, 3.411):
        for i in range(2):
            z = (i - 0.5) * 1.879 + 0.118
            p.slab((x, TOP + 0.102, z), (1.747, 0.128, 1.396), NIGHT, "Card", DUNE)
            p.slab((x, TOP + 0.181, z), (1.603, 0.062, 1.251), CHINA, "Frost", SILL)
            beam_row(p, TOP + 0.366, x, z, 1.548, 1.394, 5, STONE)
    for z in (-1.62, 1.826):
        p.slab((0, TOP + 0.487, z), (8.958, 0.115, 0.107), STONE, "Card", CORE)
        for x in (-4.344, -2.291, 2.291, 4.344):
            p.slab((x, TOP + 0.247, z), (0.076, 0.462, 0.087), STONE, "Card", SILL)


def electronics() -> Book:
    s = School(name="Electronics", half=5.412, accent="23696c")
    s.ground()
    radio_lab(s)
    s.layout(west_stair=True, north_start=True)
    west = s.leaf("SignalDrum")
    east = s.leaf("CircuitLab")
    arc = curve(-3.33, -0.882, 2.029, 2.068, 106, 355, 15)
    form = [*arc, (-1.199, -1.589), (1.424, -1.589), (1.424, -2.678), (5.349, -2.678), (5.349, 2.589), (-3.888, 2.589)]
    for j in range(4):
        y = LANDING + j * PITCH
        if j:
            west.flat(form, y, 0.151, CREAM, "Corrugated", SAND)
        glass_drum(west, arc, y, tone=LIMESTONE, seed=81 + 5 * j, low=0.58, high=0.405)
        ribbon(west, arc[-1], form[-6], y, 1, 19 + j, sections=1, frame=PINE, posts=0.062)
        ribbon(west, form[-6], form[-5], y, 2, 13 + j, sections=2, frame=PINE, posts=0.111, sill=0.34, head=0.28)
        ribbon(east, form[-5], form[-4], y, 1, 56 + j, sections=2, tone=STONE)
        ribbon(east, form[-4], form[-3], y, 2, 97 + j, sections=4, tone=LIMESTONE, sill=0.893, head=0.484, posts=0.239)
        ribbon(east, form[-3], form[-2], y, 3, 157 + j, sections=2, tone=STONE, frame=PINE)
        ribbon(east, form[-2], form[-1], y, 5, 171 + j, sections=3, tone=LIMESTONE)
        slits(east, form[-1], form[0], y, 1, 7 + j, width=0.299, height=1.477, tone=STONE)
    roof(east, form, TOP, surface=ASPHALT, trim=LIMESTONE)
    _signal_overhang(s)
    _signal_crossing(s)
    drum_seam = [*arc, (-1.206, -2.761), (5.349, -2.761), (5.349, 2.589), (-3.888, 2.589)]
    bind(s.book, half=5.335, plates=[drum_seam])
    return s.book


def _signal_overhang(s: School) -> None:
    p = s.leaf("FloatingArc")
    cx, cz = -3.301, -0.838
    for j in range(7):
        a = pi * (j + 1) / 8
        x = cx + 1.783 * cos(a)
        z = cz - 1.827 * sin(a)
        p.slab((x, TOP + 0.449, z), (0.079, 0.817, 0.083), CREAM, "Card", CORE)
        p.beam((x, TOP + 0.43, z), (x + 0.249 * cos(a), TOP + 0.784, z - 0.254 * sin(a)), 0.054, SILL)
    p.disc((cx, TOP + 0.866, cz), 2.343, 0.151, "526c74", "Kraft", 28, 2.239, SILL)
    p.ring((cx, TOP + 0.921, cz), 2.363, 0.091, 0.169, CREAM, "Card", 28, ratio=0.964, edge=SILL)
    p.ring((cx, TOP + 0.883, cz), 0.887, 0.083, 0.063, CHINA, "Card", 20)
    p.disc((cx, TOP + 0.889, cz), 0.779, 0.042, PINE, "Frost", 20, edge=CORE)
    for i in range(5):
        x = -1.341 + i * 1.351
        p.slab((x, TOP + 0.148, 1.222), (1.062, 0.177, 1.993), NIGHT, "Card", STONE)
        grille(p, x, 1.222, TOP + 0.217, 0.903, 1.755, 8, ALABASTER_CAP)


ALABASTER_CAP = "dccfb3"


def _signal_crossing(s: School) -> None:
    p = s.leaf("FrequencyBridge")
    for j in range(3):
        y = LANDING + j * PITCH
        p.slab((0.134, y + 0.084, -2.252), (2.811, 0.171, 1.226), CUT, "Corrugated", CORE)
        wall(p, 0.151, y + 1.21, -2.709, 2.585, 2.109, 0.046, "77b6b5", "Frost", CORE)
        for i in range(6):
            x = 0.124 + (i - 2.5) * 0.491
            p.slab((x, y + 1.298, -2.772), (0.061, 2.329, 0.06), PINE)
        for h in (0.773, 1.911, 2.294):
            p.slab((0.127, y + h, -2.774), (2.665, 0.056, 0.083), CREAM, "Card", CORE)
        for side in (-1, 1):
            p.beam((0.128 + side * 1.19, y + 0.196, -2.823), (0.128, y + 1.918, -2.823), 0.037, PINE)
    beam_row(p, LANDING + 7.517, 0.117, -2.119, 2.684, 1.714, 6, ALABASTER_CAP)
    for j in range(3):
        x = 1.512 + j * 0.338
        wall(p, x, LANDING + 5.088, -2.854, 0.119, 10.183, 0.28, STONE, "Card", SILL)
    for i in range(3):
        x = -4.638 + i * 1.37
        q = (x, 0.043, -2.871 - 0.108 * (i == 1))
        column(s.book.part(f"WaveSupport{i}"), q, LANDING - 0.104, 0.176, LIMESTONE)
        s.book.block(q, 0.278, 0.272, LANDING, role="Trunk")


def food() -> Book:
    s = School(name="Food", half=5.413, accent=CLAY)
    s.ground()
    flavour_room(s)
    left = s.leaf("WesternKitchen")
    right = s.leaf("EastFoodLaboratories")
    west_shape = [
        (-5.377, -2.716),
        (-1.772, -2.716),
        (-1.772, 1.493),
        (-2.487, 1.493),
        (-2.487, 2.614),
        (-5.377, 2.614),
    ]
    east_shape = [(1.748, -2.716), (5.377, -2.716), (5.377, 2.614), (1.748, 2.614)]
    for j in range(4):
        y = LANDING + j * PITCH
        if j:
            left.flat(west_shape, y, 0.146, CREAM, "Corrugated", SILL)
            right.flat(east_shape, y, 0.146, CREAM, "Corrugated", SILL)
        for p, form in ((left, west_shape), (right, east_shape)):
            ribbon(
                p,
                form[0],
                form[1],
                y,
                2,
                11 + j,
                sill=0.571,
                head=0.483,
                sections=3,
                posts=0.231,
                tone=LIMESTONE,
                frame=PINE,
            )
        ribbon(left, west_shape[1], west_shape[2], y, 2, 25 + j, tone=STONE, sections=3)
        slits(left, west_shape[2], west_shape[3], y, 1, 31 + j, width=0.283)
        ribbon(left, west_shape[3], west_shape[4], y, 1, 71 + j, sections=1, tone=STONE)
        ribbon(left, west_shape[4], west_shape[5], y, 2, 19 + j, sections=2, tone=LIMESTONE)
        ribbon(left, west_shape[5], west_shape[0], y, 3, 21 + j, sections=3, tone=LIMESTONE)
        slits(right, east_shape[1], east_shape[2], y, 4, 25 + j, width=0.52, height=1.629)
        ribbon(right, east_shape[2], east_shape[3], y, 2, 92 + j, sections=3, tone=STONE)
        ribbon(right, east_shape[3], east_shape[0], y, 3, 123 + j, sections=3, tone=LIMESTONE)
    roof(left, west_shape, TOP, surface=ASPHALT)
    roof(right, east_shape, TOP, surface=ASPHALT)
    _sensory_bridge(s)
    _herb_house(s)
    bridge = [(-1.772, -2.895), (1.748, -2.895), (1.748, -1.127), (-1.772, -1.127)]
    bind(s.book, half=5.381, plates=[west_shape, east_shape, bridge])
    return s.book


def _sensory_bridge(s: School) -> None:
    p = s.leaf("TastingBridge")
    for j in range(3):
        y = LANDING + j * PITCH
        p.slab((0, y + 0.006, -1.933), (3.627, 0.157, 1.627), PALE, "Corrugated", SILL)
        ribbon(
            p,
            (-1.782, -2.688),
            (1.765, -2.688),
            y,
            2,
            j * 7,
            sections=4,
            head=0.263,
            sill=0.361,
            tone=STONE,
            frame=INDIGO,
            posts=0.072,
        )
        ribbon(
            p,
            (1.755, -1.162),
            (-1.787, -1.162),
            y,
            2,
            j * 5,
            sections=3,
            head=0.376,
            sill=0.441,
            tone=STONE,
            frame=INDIGO,
            posts=0.103,
        )
        for i in range(6):
            x = (i - 2.5) * 0.561
            wall(p, x, y + 0.189, -2.834, 0.443, 0.123, 0.081, (CLAY, OAK, SUNSCREEN)[i % 3], "Card", CORE)
    top = LANDING + 3 * PITCH
    bridge = [(-1.797, -2.895), (1.798, -2.895), (1.798, -1.147), (-1.797, -1.147)]
    roof(p, bridge, top, surface="839488")
    beam_row(p, top + 0.352, 0, -2.014, 3.217, 1.743, 8, STONE)
    for side in (-1, 1):
        for i in range(2):
            x = side * (1.934 + i * 0.291)
            wall(p, x, LANDING + 4.963, -2.92, 0.122, 10.058, 0.286, STONE, "Card", SILL)
        q = (side * 1.986, 0.039, -2.953)
        column(s.book.part(f"FoodPier{side}"), q, LANDING - 0.119, 0.211, STONE)
        s.book.block(q, 0.301, 0.298, LANDING, role="Trunk")
    deck = s.leaf("CitrusCourt")
    deck.slab((0, LANDING + 0.038, 0.687), (3.614, 0.093, 3.723), SUNSCREEN, "Kraft", SILL)
    for i in range(3):
        x = (i - 1) * 0.911
        deck.slab((x, LANDING + 0.211, 1.621), (0.683, 0.277, 0.691), "b46739", "Kraft", SILL)
        tuft(deck, (x, LANDING + 0.296, 1.621), 0.774, CANOPY, 32 + i)
    for i in range(6):
        deck.slab(((i - 2.5) * 0.568, LANDING + 0.417, 2.424), (0.077, 0.84, 0.074), PINE)
    deck.slab((0, LANDING + 0.836, 2.424), (3.326, 0.071, 0.088), PINE)


def _herb_house(s: School) -> None:
    p = s.leaf("FoldedGreenhouse")
    for side in (-1, 1):
        x = side * 3.593
        for pos in (-1, 1):
            edge = x + pos * 1.1
            p.panel(
                [
                    (edge, TOP + 0.197, -2.241),
                    (x, TOP + 0.732, -2.241),
                    (x, TOP + 0.732, 0.842),
                    (edge, TOP + 0.197, 0.842),
                ],
                (0, -0.049, 0),
                "9ac9b4",
                "Frost",
                CORE,
            )
            for j in range(6):
                z = -2.231 + j * 0.611
                p.beam((edge, TOP + 0.223, z), (x, TOP + 0.758, z), 0.047, PALE)
            p.slab((edge, TOP + 0.14, -0.699), (0.057, 0.217, 3.122), SILL)
        for z in (-2.221, 0.826):
            p.cut(
                [(x - 1.066, TOP + 0.174), (x + 1.066, TOP + 0.174), (x, TOP + 0.742)],
                z,
                0.036,
                SUNSCREEN,
                "Frost",
                CORE,
            )
        p.slab((x, TOP + 0.754, -0.695), (0.097, 0.077, 3.176), CREAM, "Card", SILL)
        grille(p, x, 1.761, TOP + 0.079, 1.912, 0.96, 6, STONE)


def environment() -> Book:
    s = School(name="Environment", half=5.212, accent="266559")
    s.ground(west=True)
    weather_station(s)
    s.layout(north_start=True)
    p = s.leaf("WindLaboratory")
    front, east, turn = (-5.139, -2.704), (5.18, -2.704), (5.18, -0.057)
    heel, northwest, back = (-2.453, -0.057), (-2.453, 2.6), (-5.139, 2.6)
    outline = [front, east, turn, heel, northwest, back]
    for j in range(4):
        y = LANDING + j * PITCH
        if j:
            p.flat(outline, y, 0.162, CREAM, "Corrugated", CORE)
        ribbon(
            p,
            front,
            east,
            y,
            6,
            47 + 13 * j,
            sections=3,
            sill=0.549,
            head=0.321,
            posts=0.184,
            tone=LIMESTONE,
            frame=BAMBOO,
        )
        slits(p, east, turn, y, 2, 8 + j, width=0.367, height=1.503, tone=STONE)
        ribbon(p, turn, heel, y, 4, 45 + j, sections=4, sill=0.518, head=0.39, tone=STONE)
        ribbon(p, heel, northwest, y, 2, 67 + j, sections=2, tone=LIMESTONE, frame=BAMBOO)
        ribbon(p, northwest, back, y, 2, 82 + j, sections=2, tone=LIMESTONE)
        ribbon(p, back, front, y, 3, 51 + j, sections=3, sill=0.664, head=0.413, tone=STONE)
    roof(p, outline, TOP, surface="657a70", trim=LIMESTONE)
    _west_screen(s)
    low = _lower_lab(s)
    _wind_monitor(s)
    bind(s.book, half=5.185, plates=[outline, low])
    return s.book


def _west_screen(s: School) -> None:
    p = s.leaf("LouvreScreen")
    for j in range(4):
        y = LANDING + PITCH * j
        for i in range(7):
            x = -4.831 + i * 0.47
            p.panel(
                [
                    (x, y + 0.276, -2.827),
                    (x + 0.169, y + 0.276, -3.131),
                    (x + 0.169, y + 2.489, -3.131),
                    (x, y + 2.489, -2.827),
                ],
                (0.057, 0, 0),
                BAMBOO if i % 2 else SUNSCREEN,
                "Card",
                CORE,
                MOSS,
            )
        for x in (-5.069, -1.549):
            p.slab((x, y + 1.319, -2.939), (0.131, 2.669, 0.428), LIMESTONE, "Corrugated", DUNE)
        for k in range(3):
            p.slab((2.026, y + 1.92 + 0.182 * k, -2.954), (5.986, 0.068, 0.287), SUNSCREEN, "Card", BAMBOO)
        for x in (-0.789, 1.041, 3.208, 4.89):
            p.beam((x, y + 2.388, -2.689), (x, y + 1.849, -3.013), 0.059, CREAM)
    for i in range(3):
        x = -4.873 + i * 1.543
        q = (x, 0.043, -2.957)
        column(s.book.part(f"HerbariumPost{i}"), q, LANDING - 0.15, 0.161, LIMESTONE, False)
        s.book.block(q, 0.269, 0.266, LANDING, role="Trunk")
    for z in (-1.766, 0.953):
        p.slab((-5.358, LANDING + 4.991, z), (0.291, 10.049, 0.196), STONE, "Corrugated", SILL)


def _lower_lab(s: School) -> list[tuple[float, float]]:
    p = s.leaf("ReturningGreenWing")
    outline = [(1.748, -0.052), (5.179, -0.052), (5.179, 2.343), (4.421, 2.768), (1.748, 2.768)]
    for j in range(2):
        y = LANDING + j * PITCH
        if j:
            p.flat(outline, y, 0.157, PALE, "Corrugated", SILL)
        for i, count in ((1, 2), (2, 1), (3, 2), (4, 2)):
            ribbon(
                p,
                outline[i],
                outline[(i + 1) % 5],
                y,
                count,
                13 * i + j,
                sections=2 if count > 1 else 1,
                tone=STONE,
                frame=BAMBOO,
            )
    top = LANDING + PITCH * 2
    roof(p, outline, top, surface=SUNSCREEN)
    for i in range(4):
        x = 2.211 + 0.783 * i
        p.slab((x, top + 0.165, 1.421), (0.552, 0.239, 1.568), "9e633b", "Kraft", SILL)
        for j in range(3):
            tuft(p, (x, top + 0.263, 0.916 + 0.459 * j), 0.481, CANOPY, 11 * j + i)
    bridge = [(-2.579, 1.694), (1.796, 1.694), (1.796, 2.606), (-2.579, 2.606)]
    p.flat(bridge, LANDING + 0.057, 0.129, CUT, "Corrugated", SILL)
    for z in (1.708, 2.565):
        p.slab((-0.353, LANDING + 0.975, z), (4.286, 0.077, 0.066), BAMBOO)
        for j in range(7):
            p.slab((-2.398 + 0.661 * j, LANDING + 0.51, z), (0.052, 0.913, 0.054), PINE)
    beam_row(p, LANDING + 2.477, -0.352, 2.118, 4.267, 1.104, 9, "8eaa91")
    for x in (-2.314, -0.329, 1.626):
        p.slab((x, LANDING + 1.207, 2.569), (0.091, 2.375, 0.084), BAMBOO)
    return outline


def _wind_monitor(s: School) -> None:
    p = s.leaf("WindAndRain")
    grille(p, -3.857, 1.208, TOP + 0.067, 1.673, 1.524, 6, CHINA)
    for j in range(4):
        x = -0.653 + 1.472 * j
        p.panel(
            [
                (x - 0.642, TOP + 0.146, -2.228),
                (x + 0.642, TOP + 0.146, -2.228),
                (x + 0.642, TOP + 0.663, -0.484),
                (x - 0.642, TOP + 0.663, -0.484),
            ],
            (0, -0.066, 0),
            "527e8c",
            "Card",
            SILL,
        )
        for k in range(4):
            u = x + (k - 1.5) * 0.389
            p.beam((u, TOP + 0.159, -2.228), (u, TOP + 0.671, -0.484), 0.022, CHINA)
        for sign in (-1, 1):
            p.slab((x + sign * 0.564, TOP + 0.309, -0.553), (0.072, 0.567, 0.051), STONE)
    x, z = -3.517, -1.245
    p.disc((x, TOP + 0.164, z), 0.372, 0.121, CUT, "Corrugated", 14, edge=CORE)
    p.rod((x, TOP + 0.128, z), (x, TOP + 1.321, z), 0.047, PINE, n=8)
    p.cut(
        [
            (x - 0.83, TOP + 0.803),
            (x - 0.189, TOP + 0.986),
            (x + 0.34, TOP + 0.986),
            (x + 0.723, TOP + 0.763),
            (x + 0.612, TOP + 1.104),
            (x + 0.723, TOP + 1.373),
            (x + 0.34, TOP + 1.108),
            (x - 0.189, TOP + 1.108),
            (x - 0.457, TOP + 1.217),
        ],
        z - 0.047,
        0.072,
        TANGERINE,
        "Origami",
        CORE,
    )
    p.oval((x, TOP + 1.056, z - 0.096), 0.114, 0.114, 0.108, GOLD, "Gold", 12)
