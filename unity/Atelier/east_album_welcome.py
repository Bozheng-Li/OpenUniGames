"""North gate, the two kitchens and their distinct street-side souvenirs."""

from __future__ import annotations

from craft import GOLD, Part, Vector, Y, bezier
from east_album_keepsakes import globe
from east_album_stock import (
    BUFF,
    CYAN,
    DENIM,
    HONEY,
    LIGHT_BLUE,
    NIGHT,
    ROOF,
    TURQUOISE,
    arc_strip,
    bows,
    columns,
    curve,
    lintel,
    mount,
    pin,
    porch,
    side_windows,
    skylight,
    wall,
    windows,
)
from east_post_stock import (
    BRICK,
    DEEP,
    EARTH,
    FLAME,
    ICE,
    IVORY,
    JADE,
    LIGHT,
    MANGO,
    NAVY,
    ORE,
    PAPER,
    PEARL,
    RED,
    ROSE,
    SNOW,
    SOY,
    SPRUCE,
    WINE,
    card,
    line,
)


def north_gate(p: Part) -> None:
    """A slightly rising sail, a guard booth and a distinct, clear path on either side of the globe."""
    mount(p, 3.193, -0.592, 0.699, rim=HONEY)
    for s in (-1, 1):
        x = s * 0.388
        wall(p, x, 0, -0.213, 0.097, 0.906, 0.339, dye=PAPER, back=BUFF)
        for y in (0.046, 0.858):
            lintel(p, x, y, -0.248, 0.119, 0.411, 0.083, top=NAVY, edge=DEEP)
        for j in range(4):
            card(p, x, 0.217 + j * 0.172, -0.221, 0.101, 0.018, 0.129, BUFF, ORE)
        p.rod((s * 0.86, 0, 0.047), (s * 0.86, 0.933, 0.047), 0.061, IVORY, n=8)
        lintel(p, s * 0.978, 0.716, -0.051, 0.367, 0.251, 0.067)
        for j in range(3):
            z = 0.052 + j * 0.198
            wall(p, s * 0.798, 0, z, 0.031, 0.233, 0.049, dye=DEEP)
            p.disc((s * 0.798, 0.258, z), 0.042, 0.059, GOLD, "Gold", 8)
    wall(p, -1.234, 0, 0.039, 0.552, 0.916, 0.532, dye=PAPER)
    windows(p, -1.231, 0.456, 0.041, 0.52, 0.417, 2, dye=TURQUOISE, frame=NAVY, post=0.046)
    wall(p, -1.227, 0, -0.114, 0.559, 0.217, 0.278, dye=BRICK)
    lintel(p, -1.239, 0.697, -0.183, 0.624, 0.424, 0.076, top=PEARL, edge=NAVY)
    wall(p, 1.225, 0, 0.038, 0.551, 0.94, 0.537, dye=PEARL)
    for i, c in enumerate((JADE, MANGO, RED)):
        y = 0.31 + 0.088 * i
        z = -0.014 - 0.022 * i
        path = bezier((0.982, y, z), (1.196, y + 0.221, z), (1.269, y - 0.133, z), (1.471, y + 0.072, z), 8)
        p.band(path, [v + Y * 0.069 for v in path], (0, 0, 0.119), c, "Origami", ORE)
    pin(p, 1.343, 0.727, 0.003, 0.081)
    for x in (1.091, 1.419):
        p.rod((x, 0, -0.205), (x, 0.155, -0.205), 0.047, WINE, n=7, top=0.089)
        p.oval((x, 0.186, -0.241), 0.096, 0.103, 0.104, JADE, "Origami", 8, edge=SPRUCE)
        p.oval((x + 0.021, 0.239, -0.246), 0.057, 0.092, 0.107, SOY, "Origami", 7, edge=SPRUCE)
    for j in range(4):
        u = 0.643 - 0.035 * j
        lintel(
            p,
            0,
            0.027 + j * 0.038,
            -0.431 + 0.046 * j,
            u,
            0.511 - j * 0.038,
            0.039,
            edge=BRICK if j == 1 else HONEY,
        )
    p.local((0, 0.149, -0.234), scale=(0.801,) * 3)
    globe(p)
    p.local()
    span = [i * 1.557 / 14 for i in range(-14, 15)]
    for y, gauge, lip, tone in (
        (0.951, 0.07, -0.241, DEEP),
        (1.187, 0.247, -0.267, IVORY),
        (1.237, 0.061, -0.306, PEARL),
        (1.263, 0.023, -0.283, HONEY),
    ):
        seam = [Vector((x * (1 + 0.025 * (y - 1.05)), y + 0.057 * x * x, lip + 0.136 * x * x)) for x in span]
        p.band(seam, [v + Vector((0, 0, 0.482)) for v in seam], (0, -gauge, 0), PEARL, "Card", tone, EARTH)
    for x in span[1:-1]:
        z, y = 0.136 * x * x, 0.057 * x * x
        card(p, x, y + 1.071, z - 0.272, 0.011, 0.217, 0.031, BUFF, ORE)
        lintel(p, x, y + 1.262, z - 0.291, 0.013, 0.48, 0.013, edge=BUFF)
    card(p, 0, 1.072, -0.336, 0.925, 0.179, 0.164, WINE, ORE)
    for x in (-0.418, 0.418):
        pin(p, x, 1.071, -0.361, 0.028, GOLD)


def _claw(p: Part) -> None:
    """The canteen claw machine, including a plush rabbit and the open retrieval flap."""
    card(p, 0, 0.387, 0.037, 0.559, 0.775, 0.192, RED, EARTH)
    card(p, 0, 0.434, -0.019, 0.468, 0.473, 0.077, DEEP, NIGHT)
    for u in (-0.223, 0.223):
        card(p, u, 0.433, -0.059, 0.031, 0.482, 0.126, GOLD, EARTH)
    card(p, 0, 0.739, -0.057, 0.609, 0.127, 0.304, ROSE, ORE)
    for u in columns(0, 0.484, 4):
        pin(p, u, 0.739, -0.084, 0.033, LIGHT)
    line(p, [(0.071, 0.671), (0.071, 0.562)], -0.042, 0.039, BUFF, 0.041)
    line(p, [(-0.036, 0.5), (0.071, 0.572), (0.177, 0.5)], -0.082, 0.031, PEARL, 0.063)
    for s in (-1, 1):
        p.oval((-0.063 + 0.056 * s, 0.423, -0.066), 0.036, 0.095, 0.061, PAPER, "Origami", 8, edge=BUFF)
    p.oval((-0.063, 0.316, -0.091), 0.121, 0.108, 0.091, SNOW, "Origami", 12, edge=BUFF)
    for s in (-1, 1):
        p.oval((-0.063 + s * 0.051, 0.321, -0.112), 0.018, 0.022, 0.03, NAVY, "Card", 7)
    p.oval((0.107, 0.273, -0.078), 0.087, 0.076, 0.051, TURQUOISE, "Card", 8)
    card(p, 0, 0.161, -0.136, 0.561, 0.047, 0.228, GOLD, ORE)
    card(p, -0.052, 0.076, -0.038, 0.279, 0.083, 0.124, WINE, ORE)
    pin(p, 0.184, 0.084, -0.042, 0.032)


def _wok(p: Part) -> None:
    """A light egg and curved paper steam rising above a two-handled iron pan."""
    card(p, 0, 0.041, 0.026, 0.371, 0.083, 0.156, BRICK, EARTH)
    for u in (-0.121, 0.085):
        path = bezier((u, 0.51, 0), (u - 0.151, 0.636, 0), (u + 0.112, 0.69, 0), (u, 0.823, 0), 8)
        p.stroke(path, 0.041, PEARL, "Card", 0.057)
    for s in (-1, 1):
        line(
            p,
            [(s * 0.238, 0.28), (s * 0.487, 0.366), (s * 0.444, 0.473), (s * 0.327, 0.435)],
            0.021,
            0.043,
            NIGHT,
            0.073,
        )
    p.cut(
        [(-0.392, 0.369), (-0.281, 0.169), (-0.117, 0.083), (0.146, 0.083), (0.294, 0.17), (0.392, 0.369)],
        -0.021,
        0.193,
        NAVY,
        "Card",
        EARTH,
    )
    p.oval((0, 0.374, -0.066), 0.403, 0.143, 0.117, DEEP, "Book", 16, edge=EARTH)
    p.oval((-0.024, 0.391, -0.108), 0.296, 0.128, 0.116, PEARL, "Book", 14, edge=BUFF)
    p.oval((-0.052, 0.422, -0.142), 0.137, 0.101, 0.103, MANGO, "Card", 12, edge=ORE)
    arc_strip(p, 0, 0.383, -0.149, 0.406, 0.164, 0.033, GOLD, a=177, b=362, n=10)


def qingfeng(p: Part) -> None:
    """Faceted shopfront, square columns, orange fascia and a genuinely open top terrace."""
    mount(p, 2.986, -0.887, 1.364)
    h = 0.559
    top = 3 * h
    west = [(-1.338, 0.248), (-1.172, -0.063), (-0.677, -0.063), (-0.454, 0.124)]
    bows(p, west, 0, h, 3, dye=TURQUOISE, frame=PAPER, bars=0.061)
    plan = [*west, (1.363, 0.124), (1.363, 1.251), (-1.338, 1.251)]
    wall(p, -0.899, 0, 0.273, 0.822, top, 0.953, dye=BUFF)
    for j in range(3):
        side_windows(p, -1.321, (j + 0.5) * h, 0.237, 0.976, 0.361, -1, n=2, dye=JADE)
    wall(p, 0.441, 0, 0.417, 1.742, top - 0.018, 0.821, dye=IVORY)
    for j in range(3):
        y = (j + 0.5) * h
        z = 0.409 if j == 2 else 0.076
        windows(
            p,
            0.441,
            y,
            z,
            1.586,
            0.411,
            5,
            k=j,
            dye=DENIM if j == 2 else LIGHT_BLUE,
            transom=True,
            frame=HONEY,
        )
        lintel(p, 0.44, y + h * 0.5, -0.15, 1.887, 0.891, 0.077, edge=PAPER)
        if j:
            for u in columns(0.438, 1.703, 10):
                card(p, u, y - 0.174, -0.142, 0.016, 0.176, 0.044, JADE, ORE)
            card(p, 0.437, y - 0.083, -0.187, 1.78, 0.03, 0.049, JADE, ORE)
    for u in (-0.467, 0.373, 1.304):
        wall(p, u, 0, -0.167, 0.078, top, 0.147, dye=PEARL)
    card(p, 0.403, h - 0.044, -0.198, 1.857, 0.179, 0.126, FLAME, BRICK)
    card(p, 0.403, h - 0.124, -0.216, 1.867, 0.035, 0.093, MANGO, ORE)
    porch(p, 0.053, 0, 0.012, 0.667, 0.41, canopy=False)
    p.flat(plan, top + 0.071, 0.067, PAPER, "Card", IVORY)
    p.flat([(x * 0.956, z * 0.934 + 0.049) for x, z in plan], top + 0.092, 0.041, ROOF, "Card", HONEY)
    for u in (-0.872, 0.031):
        skylight(p, u, top + 0.104, 0.226, 0.663, 0.64, 3, pitch=0.188, dye=CYAN)
    for u in columns(0.911, 0.741, 3):
        lintel(p, u, top + 0.166, 0.828, 0.192, 0.226, 0.13, edge=BUFF)
    p.local((0.958, 0, -0.684), scale=(1.057,) * 3)
    _claw(p)
    p.local()


def xingyun(p: Part) -> None:
    """A semicylindrical dining room and a ramp in front of two open, suspended gallery levels."""
    mount(p, 3.023, -0.913, 1.288, rim=BUFF)
    h = 0.537
    top = 3 * h
    west = curve(-0.887, 0.086, 0.494, 0.497, 180, 360, 10)
    bows(p, west, 0, h, 3, dye=DENIM, frame=ICE, bars=0.031)
    wall(p, -0.879, 0, 0.081, 0.985, top, 1.058, dye=IVORY)
    wall(p, 0.47, 0, 0.308, 1.743, top, 0.831, dye=BUFF)
    for j in range(3):
        y = h * (j + 0.5)
        side_windows(p, 1.344, y, 0.294, 0.853, 0.329, 1, n=3, dye=NAVY)
        windows(p, 0.476, y, 0.293, 1.711, 0.396, 5, dye=NAVY, k=j, frame=BUFF)
        lintel(p, 0.493, y + h * 0.5, -0.108, 1.791, 0.606, 0.067, edge=IVORY)
        if j:
            card(p, 0.467, y - 0.087, -0.107, 1.754, 0.037, 0.07, NAVY, EARTH)
            for u in columns(0.464, 1.764, 8):
                card(p, u, y - 0.167, -0.091, 0.019, 0.168, 0.054, HONEY, ORE)
    for x in (-0.377, 0.457, 1.32):
        wall(p, x, 0, -0.148, 0.066, top, 0.141, dye=PEARL)
    lintel(p, 0.481, h - 0.061, -0.186, 1.817, 0.631, 0.046, top=BRICK, edge=BRICK)
    porch(p, 0.023, 0, 0.186, 0.571, 0.434, posts=False, canopy=False)
    for j in range(3):
        lintel(p, -0.012, 0.026 + j * 0.048, -0.681 + j * 0.131, 0.901 - j * 0.051, 0.473, 0.047, edge=BUFF)
    p.panel(
        [(0.392, 0.157, -0.573), (1.384, 0.032, -0.573), (1.384, 0.032, -0.124), (0.392, 0.157, -0.124)],
        -Y * 0.053,
        PAPER,
        "Card",
        BUFF,
    )
    for z in (-0.562, -0.173):
        p.beam((0.411, 0.369, z), (1.389, 0.208, z), 0.029, DENIM)
        for j in range(5):
            x = 0.425 + 0.229 * j
            wall(p, x, 0.119 - 0.03 * j, z, 0.021, 0.233, 0.037, dye=NAVY)
    plan = [*west, (-0.341, -0.074), (1.341, -0.074), (1.341, 1.145), (-1.38, 1.145)]
    p.flat(plan, top + 0.079, 0.092, PEARL, "Card", PAPER, ORE)
    p.flat([(x * 0.958, z * 0.936 + 0.019) for x, z in plan], top + 0.102, 0.036, ROOF, "Card", BUFF)
    skylight(p, -0.859, top + 0.116, 0.099, 0.718, 0.549, 4, dye=LIGHT_BLUE)
    skylight(p, 0.467, top + 0.115, 0.276, 0.857, 0.601, 4, dye=CYAN)
    wall(p, -0.88, top + 0.108, 0.736, 0.399, 0.162, 0.301, dye=IVORY)
    p.local((-0.917, 0, -0.714), scale=(0.913,) * 3)
    _wok(p)
    p.local()
