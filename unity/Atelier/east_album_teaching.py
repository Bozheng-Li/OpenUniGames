"""A, C, D, E and F at pocket scale. All retain a pilotis level under five teaching storeys."""

from __future__ import annotations

from collections.abc import Callable
from math import cos, pi, sin

from craft import GOLD, Part, Vector, Y, arc
from east_album_stock import (
    BUFF,
    CYAN,
    DENIM,
    HONEY,
    LIGHT_BLUE,
    NIGHT,
    ROOF,
    TURQUOISE,
    columns,
    lintel,
    mount,
    pane,
    roof,
    round_end,
    side_windows,
    skylight,
    wall,
    windows,
)
from east_album_study import lamp, plane, planner, scales, streets
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    IVORY,
    JADE,
    MANGO,
    NAVY,
    OCEAN,
    ORE,
    PAPER,
    PEARL,
    RED,
    SNOW,
    SOY,
    SPRUCE,
    WINE,
    card,
)

OPEN, LEVEL = 0.526, 0.414
CAP = OPEN + 5 * LEVEL
HALVES = (-1, 1)


def _mark(p: Part, x: float, draw: Callable[[Part], None], size: float = 1, y: float = 0) -> None:
    p.local((x, y, -0.719), scale=(size,) * 3)
    draw(p)
    p.local()


def _pilotis(p: Part, x: float, extent: float, door_x: float, accent: str) -> None:
    """A genuine gap below the upper block and a recessed flight behind a pair of columns."""
    mount(p, 2.961, -0.899, 1.246)
    for s in HALVES:
        u = x + s * (extent * 0.5 - 0.061)
        wall(p, u, 0, 0.811, 0.117, OPEN, 0.131, dye=IVORY)
        for x_post in (u, x + s * 0.468):
            wall(p, x_post, 0, -0.069, 0.066, OPEN, 0.084, dye=PEARL)
            lintel(p, x_post, 0.031, -0.092, 0.109, 0.129, 0.051, edge=EARTH)
    for j in range(5):
        y = 0.048 + 0.086 * j
        lintel(p, x - extent * 0.5 + 0.229, y, 0.118 + j * 0.127, 0.309, 0.139, 0.083, edge=HONEY)
    wall(p, door_x, 0, 0.588, 0.926, OPEN, 0.363, dye=EARTH)
    windows(p, door_x, 0.231, 0.581, 0.742, 0.362, 2, k=1, dye=NIGHT, frame=BUFF)
    lintel(p, door_x, 0.029, -0.481, 0.917, 1.127, 0.052, edge=BUFF)
    for s in HALVES:
        wall(p, door_x + s * 0.382, 0.024, -0.316, 0.051, 0.422, 0.056, dye=accent, edge=EARTH)
    lintel(p, door_x, 0.451, -0.417, 0.996, 0.583, 0.047, top=accent, edge=accent)
    card(p, door_x, 0.416, -0.422, 1.017, 0.024, 0.116, GOLD, ORE)
    for u in columns(door_x, 0.959, 8):
        lintel(p, u, 0.476, -0.442, 0.037, 0.504, 0.021, top=PEARL, edge=BUFF)
    lintel(p, x, OPEN, -0.117, extent + 0.098, 1.237, 0.079, edge=PAPER)


def _stairs(p: Part, x: float, z: float, d: float, sign: int, *, shade: str = DENIM) -> None:
    for k in range(5):
        y = OPEN + (k + 0.5) * LEVEL
        side_windows(p, x, y, z, d, 0.219, sign, n=2, dye=shade)


def _roof_well(p: Part, x: float, y: float, z: float, w: float, d: float, n: int) -> None:
    for u in columns(x, w, n):
        lintel(p, u, y + 0.059, z, 0.053, d, 0.091)
    for t in (z + 0.045, z + d - 0.045):
        lintel(p, x, y + 0.028, t, w + 0.079, 0.067, 0.052)


def _planter(p: Part, x: float, y: float, z: float, dye: str) -> None:
    card(p, x, y, z, 0.206, 0.042, 0.063, BRICK, ORE)
    for j, u in enumerate(columns(x, 0.154, 3)):
        p.oval(
            (u, y + 0.036 + 0.022 * (j % 2), z + 0.004 - 0.009 * j),
            0.043,
            0.039,
            0.059,
            dye if j == 1 else SOY,
            "Origami",
            6,
            edge=SPRUCE,
        )


def teaching_a(p: Part) -> None:
    """The bow-faced fan hall, long south lights and west book-spine end pier."""
    _pilotis(p, -0.231, 2.246, -0.164, TURQUOISE)
    wall(p, -0.231, OPEN, 0.016, 2.246, 5 * LEVEL, 1.069)
    _stairs(p, 0.892, 0.019, 1.054, 1)
    for j in range(5):
        y = OPEN + (j + 0.5) * LEVEL
        windows(p, -0.054, y, 0.012, 1.717, 0.273, 5, k=j, dye=DENIM, frame=PEARL, post=0.041)
        pane(p, -1.249, y, -0.071, 0.099, 0.31, NIGHT, glint=j % 2 == 1)
        if j in {1, 3}:
            _planter(p, 0.414, y - 0.126, -0.107, RED)
    roof(p, -0.232, CAP, 0.011, 2.26, 1.067)
    wall(p, -1.042, 0, -0.116, 0.246, CAP + 0.103, 0.352, dye=PAPER)
    card(p, -1.039, 1.144, -0.157, 0.041, 1.654, 0.047, HONEY, ORE)
    lintel(p, -1.034, CAP + 0.094, -0.191, 0.364, 0.536)
    wall(p, -0.909, CAP + 0.043, 0.481, 0.436, 0.171, 0.388, dye=BUFF)
    lintel(p, -0.909, CAP + 0.231, 0.432, 0.487, 0.481, 0.042)
    skylight(p, 0.028, CAP + 0.065, 0.156, 1.315, 0.417, 5, dye=CYAN, pitch=0.094)
    _roof_well(p, 0.041, CAP + 0.072, 0.723, 1.384, 0.305, 9)
    round_end(p, 1.014, 0, 0.055, 0.421, 0.499, 2, 0.517, n=9, dye=TURQUOISE, bars=PAPER)
    wall(p, 1.078, 0, 0.055, 0.552, 1.041, 0.503, dye=HONEY)
    for j in range(2):
        side_windows(p, 1.358, 0.253 + 0.515 * j, 0.074, 0.491, 0.391, 1, n=2)
    p.disc((1.013, 1.103, 0.06), 0.465, 0.072, ROOF, "Card", 18, depth=0.522, edge=PEARL)
    for v in arc((1.013, 1.151, 0.061), 0.402, 5, 180, 360, 0.44):
        p.beam((1.013, 1.147, 0.061), v, 0.031, PEARL, normal=Y)
    p.rod((-1.087, 0, -0.651), (-1.039, 0.277, -0.756), 0.027, GOLD, "Gold", 6)
    _mark(p, -0.909, plane, 1.073, 0.051)


def teaching_c(p: Part) -> None:
    """Recessed ends, a long vertical lantern and a raised left roof duct."""
    _pilotis(p, 0, 2.674, 0.017, BRICK)
    wall(p, 0, OPEN, -0.066, 1.768, LEVEL * 5, 1.118, dye=PAPER)
    wall(p, -1.087, OPEN, 0.102, 0.417, LEVEL * 5, 0.882, dye=HONEY)
    wall(p, 1.09, OPEN, 0.137, 0.415, LEVEL * 5, 0.857, dye=BUFF)
    _stairs(p, 1.298, 0.144, 0.848, 1, shade=NAVY)
    for j in range(5):
        y = OPEN + (j + 0.5) * LEVEL
        windows(p, 0, y, -0.067, 1.72, 0.218, 5, k=j, dye=DEEP, frame=IVORY, glow=True)
        lintel(p, 0, y + 0.163, -0.123, 1.731, 0.145, 0.046, edge=BUFF)
        for u in columns(1.089, 0.327, 3):
            pane(p, u, y, 0.088, 0.064, 0.313, NIGHT)
        windows(p, -1.093, y, 0.082, 0.382, 0.362, 2, dye=TURQUOISE, frame=HONEY, sill=False)
        for k in HALVES:
            card(p, -1.098, y + k * 0.097, 0.015, 0.422, 0.024, 0.119, PAPER, ORE)
    for s in HALVES:
        x = s * 0.854
        wall(p, x, OPEN, -0.181, 0.077, 5 * LEVEL, 0.138, dye=PEARL)
    for u in columns(0, 1.707, 6):
        wall(p, u, OPEN, -0.137, 0.034, 5 * LEVEL, 0.085, dye=BUFF)
    roof(p, 0, CAP, -0.067, 1.781, 1.079)
    roof(p, 1.098, CAP + 0.013, 0.141, 0.427, 0.847, dye=DEEP)
    wall(p, -1.089, CAP - 0.017, 0.091, 0.435, 0.293, 0.929, dye=HONEY)
    _roof_well(p, -1.089, CAP + 0.274, 0.088, 0.422, 0.893, 4)
    for x in columns(0, 1.628, 3):
        skylight(p, x, CAP + 0.072, 0.101, 0.491, 0.603, 2, pitch=0.177, dye=LIGHT_BLUE)
    _roof_well(p, 0.074, CAP + 0.06, 0.733, 1.537, 0.236, 10)
    _mark(p, 1.119, lamp, 1.119)


def teaching_d(p: Part) -> None:
    """Double-rank columns form a grid of deep loggias. The river wing turns through 35 degrees."""
    _pilotis(p, -0.331, 2.039, -0.227, JADE)
    wall(p, -0.333, OPEN, 0.132, 2.074, 5 * LEVEL, 0.937, dye=EARTH)
    _stairs(p, 0.704, 0.133, 0.932, 1)
    for j in range(5):
        y = OPEN + (j + 0.5) * LEVEL
        for i, u in enumerate(columns(-0.306, 1.871, 5)):
            pane(p, u, y, 0.109, 0.34, 0.369, JADE if (i + j) % 3 else NIGHT, glint=(i + j) % 4 == 0)
            if (i + 2 * j) % 5 in {0, 3}:
                _planter(p, u, y - 0.081, -0.176, MANGO if j % 2 else RED)
        lintel(p, -0.312, y - 0.187, -0.183, 1.97, 0.397, 0.056, top=IVORY, edge=PEARL)
        card(p, -0.313, y - 0.052, -0.156, 1.919, 0.032, 0.053, HONEY, ORE)
    for u in columns(-0.305, 2.244, 6):
        wall(p, u, OPEN, -0.189, 0.063, LEVEL * 5, 0.102, dye=PAPER)
        wall(p, u, OPEN, 0.026, 0.057, LEVEL * 5, 0.161, dye=BUFF)
    wall(p, -1.33, 0, -0.221, 0.114, CAP + 0.077, 0.411, dye=PEARL)
    roof(p, -0.337, CAP, -0.185, 2.101, 1.256)
    wall(p, -1.059, CAP + 0.047, 0.281, 0.398, 0.17, 0.422, dye=HONEY)
    lintel(p, -1.057, CAP + 0.235, 0.264, 0.461, 0.478, 0.042)
    skylight(p, -0.136, CAP + 0.069, 0.232, 1.283, 0.469, 5, dye=TURQUOISE, pitch=0.096)
    outline = [(0.66, -0.267), (1.134, -0.267), (1.418, -0.062), (1.418, 1.063), (0.66, 1.063)]
    p.flat(outline, 1.106, 1.106, ROOF, "Card", BUFF, EARTH)
    for j in range(2):
        y = 0.271 + j * 0.558
        windows(p, 0.896, y, -0.267, 0.403, 0.401, 2, dye=OCEAN, frame=IVORY)
        p.local((1.276, y, -0.166), (0, -35, 0))
        pane(p, 0, 0, -0.034, 0.267, 0.397, TURQUOISE, glint=j == 1)
        p.local()
        p.flat(
            [(x * 1.07 - 0.072, z * 1.065 - 0.022) for x, z in outline],
            y + 0.304,
            0.089,
            PAPER,
            "Card",
            PEARL,
            ORE,
        )
        side_windows(p, 1.422, y, -0.039, 1.051, 0.414, 1, n=3, dye=TURQUOISE)
        for u in columns(0.409, 0.837, 7):
            p.slab((1.475, y, u), (0.069, 0.428, 0.032), PEARL, "Book")
    p.flat(outline, 1.208, 0.057, DEEP, "Card", IVORY)
    skylight(p, 1.037, 1.222, 0.077, 0.526, 0.545, 3, dye=CYAN, pitch=0.091)
    _mark(p, 0.821, streets, 1.037)


def teaching_e(p: Part) -> None:
    """An offset left wing, copper slots and a half-turn stair following the landing."""
    _pilotis(p, -0.164, 2.359, -0.153, BRICK)
    wall(p, -1.09, OPEN, 0.243, 0.471, 5 * LEVEL, 0.876, dye=HONEY)
    _stairs(p, -1.326, 0.241, 0.879, -1)
    wall(p, 0.213, OPEN, -0.048, 1.557, 5 * LEVEL, 1.181, dye=PAPER)
    wall(p, -0.692, 0, -0.198, 0.428, CAP + 0.111, 1.144, dye=PEARL)
    for j in range(5):
        y = OPEN + (j + 0.5) * LEVEL
        windows(p, -1.093, y, 0.227, 0.36, 0.249, 2, k=j, dye=NIGHT)
        windows(p, 0.249, y, -0.049, 1.401, 0.269, 6, k=j, dye=NAVY, post=0.029, transom=True)
        for u in columns(-0.695, 0.319, 3):
            card(p, u, y, -0.224, 0.046, 0.303, 0.045, BRICK, EARTH)
    for u in (-0.443, -0.003, 0.466, 0.96):
        wall(p, u, OPEN, -0.167, 0.083, 5 * LEVEL, 0.139, dye=PAPER)
    roof(p, -1.109, CAP - 0.044, 0.236, 0.446, 0.861, dye=BRICK)
    roof(p, 0.218, CAP, -0.092, 1.564, 1.181)
    lintel(p, -0.696, CAP + 0.119, -0.262, 0.526, 1.246, 0.048, edge=IVORY)
    skylight(p, 0.217, CAP + 0.081, 0.236, 1.191, 0.44, 4, dye=CYAN, pitch=0.11)
    wall(p, 0.692, CAP + 0.042, 0.584, 0.326, 0.172, 0.421, dye=HONEY)
    _roof_well(p, -0.119, CAP + 0.056, 0.638, 0.751, 0.306, 6)
    round_end(p, 1.172, 0, 0.109, 0.315, 0.512, 2, 0.531, n=8, dye=JADE, rim=IVORY, bars=SNOW)
    wall(p, 1.142, 0, 0.116, 0.538, 1.062, 0.544, dye=BUFF)
    p.disc((1.157, 1.117, 0.103), 0.397, 0.077, PAPER, "Card", 20, depth=0.569, edge=ORE)
    tip = Vector((1.172, 1.414, 0.098))
    for j in range(12):
        a, b = 2 * pi * j / 12, 2 * pi * (j + 1) / 12
        u, v = [Vector((1.177 + 0.361 * cos(t), 1.123, 0.091 + 0.513 * sin(t))) for t in (a, b)]
        p.panel([u, v, tip], -Y * 0.034, DENIM if j % 2 else NIGHT, "Origami", EARTH)
        p.beam(u, tip, 0.026, PEARL, normal=Y)
    _mark(p, -0.976, planner, 1.167)


def teaching_f(p: Part) -> None:
    """A dark square stair and two actual setbacks with flower-box parapets."""
    _pilotis(p, 0, 2.632, 0.042, WINE)
    left = -0.793
    tower = -1.079
    wall(p, tower, OPEN, -0.184, 0.557, LEVEL * 5 + 0.094, 1.296, dye=DEEP, edge=NIGHT)
    _stairs(p, -1.362, -0.173, 1.289, -1)
    for j in range(5):
        y = OPEN + (j + 0.5) * LEVEL
        end = 1.357 - 0.327 * max(0, j - 2)
        w = end - left
        u = left + w / 2
        wall(p, u, y - LEVEL * 0.5, -0.01, w, LEVEL, 1.097, dye=IVORY)
        windows(p, u, y, -0.012, w - 0.074, 0.256, 7 - max(0, j - 2), k=j, dye=OCEAN, frame=IVORY)
        side_windows(p, end, y, 0.011, 1.068, 0.249, 1, n=3)
        pane(p, tower, y, -0.22, 0.354, 0.272, NIGHT, glint=True)
        card(p, tower, y - 0.157, -0.267, 0.397, 0.037, 0.091, BUFF, ORE)
        for x in (-1.295, -0.861):
            wall(p, x, y - LEVEL * 0.5, -0.231, 0.039, LEVEL, 0.079, dye=DENIM)
        lintel(p, u, y - 0.195, -0.079, w + 0.063, 1.182, 0.047)
        if j in {2, 3}:
            x = end - 0.142
            deck = y + LEVEL * 0.5
            lintel(p, x, deck, -0.101, 0.372, 1.226, 0.077, edge=HONEY)
            for z in (-0.068, 0.252, 0.641, 1.062):
                wall(p, end, deck, z, 0.023, 0.194, 0.032, dye=DEEP)
            wall(p, x - 0.134, deck, -0.061, 0.031, 0.177, 0.039, dye=DEEP)
            card(p, x, deck + 0.178, -0.076, 0.317, 0.033, 0.044, NAVY, EARTH)
            lintel(p, end, deck + 0.178, -0.087, 0.034, 1.196, 0.037, top=NAVY, edge=DEEP)
            _planter(p, x, deck + 0.069, -0.032, RED)
    roof(p, -0.057, CAP, -0.008, 1.501, 1.075, dye=NIGHT)
    roof(p, tower, CAP + 0.106, -0.191, 0.556, 1.301, dye=TURQUOISE, rim=DEEP)
    skylight(p, -0.518, CAP + 0.076, 0.139, 0.436, 0.759, 2, pitch=0.199, dye=TURQUOISE)
    _roof_well(p, 0.17, CAP + 0.062, 0.294, 0.831, 0.67, 6)
    _mark(p, -0.786, scales, 1.135)
