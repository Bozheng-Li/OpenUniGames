"""The fixtures around eight independent paper mechanisms. The exposed wheel faces south."""

from __future__ import annotations

from math import cos, pi, radians, sin, tau

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    INK,
    KRAFT,
    LEAF,
    MINT,
    NAVY,
    PALE,
    RED,
    SHADOW,
    SUN,
    TEAL,
    P,
    Part,
    Vector,
    X,
    Y,
    Z,
    tint,
)
from fixtures import open_book
from garden import CANOPY, blossom, tuft, wildflowers
from joinery import SILL, SPINES, bookshelf, wall
from lettering import capitals, mail_plane
from south_joinery import AXLE, CHINA, FLOOR, NIGHT, PINE, SCALE, School

TABLE = FLOOR + SCALE["desk"]
CHAIR = SCALE["chair"]
PAPER = "f8e5c9"
MAHOGANY = "a95735"
SLATE = "184558"
AZURE = "498fba"
VIOLET = "875b96"
AMBER = "ec773d"
OLIVE = "85a243"
OLD_BRASS = "ce9754"
DUNE_EDGE = "e2b080"
PALETTE = (RED, "f57456", SUN, GOLD, "b9cb57", LEAF, "379983", TEAL, AZURE, "525699", VIOLET, "c85c8b")


def _circle(x: float, y: float, radius: float, angle: float) -> tuple[float, float]:
    return x + radius * cos(angle), y + radius * sin(angle)


def _fan(
    p: Part,
    start: float,
    end: float,
    inside: float,
    outside: float,
    z: float,
    c: str,
    stock: str = "Origami",
    dx: float = 0,
    dy: float = 0,
    n: int = 4,
) -> None:
    path = [_circle(dx, dy, outside, start + (end - start) * j / n) for j in range(n + 1)]
    path += [_circle(dx, dy, inside, start + (end - start) * j / n) for j in reversed(range(n + 1))]
    p.cut(path, z, 0.022, c, stock, CORE, PAPER)


def _knob(p: Part, r: float = 0.087) -> None:
    p.oval((0, 0, -0.083), r, r, 0.129, NAVY, "Card", 12, CORE)
    p.oval((0, 0, -0.101), 0.697 * r, 0.697 * r, 0.023, GOLD, "Gold", 12)
    p.beam((-0.26 * r, -0.29 * r, -0.108), (0.26 * r, 0.29 * r, -0.108), 0.021, SHADOW, "Kraft")


def _desk(s: School, name: str, width: float = 2.31, center: float = 0) -> Part:
    q = Vector((AXLE.x + center, FLOOR, 1.0))
    p = s.book.part(name, q)
    h = TABLE - FLOOR
    for sign in (-1, 1):
        x = sign * (width / 2 - 0.149)
        for z in (-0.39, 0.39):
            p.beam((x, h - 0.099, z), (x * 1.052, 0, z * 1.12), 0.099, s.accent, depth=0.093)
        p.beam((x, 0.252, -0.432), (x, 0.252, 0.43), 0.055, KRAFT)
    p.slab((0, h - 0.062, 0), (width, 0.125, 1.147), PAPER, "Kraft", MAHOGANY)
    p.slab((0, h - 0.106, -0.576), (width - 0.047, 0.031, 0.021), SILL)
    p.slab((0, h - 0.226, 0.243), (width - 0.201, 0.205, 0.048), MAHOGANY, "Kraft", CORE)
    for k in (-1, 1):
        x = k * width * 0.218
        wall(p, x, h - 0.187, -0.508, width * 0.423, 0.125, 0.463, KRAFT, "Kraft", CORE)
        p.oval((x, h - 0.187, -0.546), 0.029, 0.029, 0.046, GOLD, "Gold", 8)
    s.book.block(q, width, 1.147, h, role="Table")
    s.book.block((q.x, TABLE, AXLE.z + 0.103), width - 0.17, 0.787, 1.32, role="Wall")
    return s.book.part("RotorHousing", AXLE)


def _pedestal(p: Part, c: str, w: float = 0.284) -> None:
    below = TABLE - AXLE.y
    p.slab((0, below + 0.041, 0.176), (w * 2.766, 0.086, 0.42), c, "Kraft", CORE)
    wall(p, 0, (below + 0.039) / 2, 0.13, w, 0.083 - below, 0.121, NIGHT, "Card", SILL)
    p.rod((0, 0, 0.157), (0, 0, 0.015), 0.074, CORE, "Gold", 10)


def _seat(s: School, x: float, z: float, yaw: float, fabric: str) -> None:
    q = (x, FLOOR, z)
    p = s.book.part("VisitorChair", q, (0, yaw, 0))
    h = CHAIR
    p.slab((0, h - 0.037, 0), (0.527, 0.074, 0.509), PAPER, "Kraft", MAHOGANY)
    p.slab((0, h + 0.013, 0), (0.491, 0.037, 0.476), fabric, "Washi", CORE)
    for u in (-0.196, 0.196):
        for v in (-0.184, 0.184):
            p.beam((u * 1.167, 0, v * 1.211), (u, h - 0.064, v), 0.054, PINE)
        p.beam((u, h, 0.189), (u, h + 0.492, 0.281), 0.047, MAHOGANY)
    for j in range(2):
        wall(p, 0, h + 0.276 + j * 0.152, 0.199 + j * 0.03, 0.512, 0.114, 0.052, fabric, "Kraft", SILL)
    s.book.block(q, 0.564, 0.601, h + 0.506, yaw, "Seat")


def _backboard(s: School, name: str, color: str, x: float, width: float) -> Part:
    q = (x, FLOOR, 2.289)
    p = s.book.part(name, q)
    wall(p, 0, 1.39, 0, width, 1.623, 0.094, KRAFT, "Corrugated", CORE)
    wall(p, 0, 1.39, -0.024, width - 0.115, 1.496, 0.031, color, "Stationery", CORE)
    for side in (-1, 1):
        u = side * (width / 2 - 0.067)
        p.slab((u, 0.34, 0.059), (0.097, 0.689, 0.096), NIGHT)
        p.slab((u, 0.031, 0.027), (0.16, 0.081, 0.258), PINE)
        p.oval((u, 2.122, -0.043), 0.023, 0.023, 0.032, GOLD, "Gold", 8)
    s.book.block(q, width, 0.227, 2.188)
    return p


def _pot(p: Part, q: P, seed: int, scale: float) -> None:
    center = Vector(q)
    p.rod(center, center + Y * scale * 0.714, scale * 0.317, MAHOGANY, "Kraft", 9, scale * 0.466)
    p.ring(center + Y * scale * 0.746, scale * 0.501, 0.046, 0.083, SILL, "Corrugated", 9)
    p.disc(center + Y * scale * 0.72, scale * 0.39, 0.029, SHADOW, "Kraft", 9)
    tuft(p, center + Y * scale * 0.723, scale, CANOPY, seed, 8)


def _cabinet(s: School, name: str, count: int) -> Part:
    q = (-s.half + 0.477, FLOOR, -0.334)
    p = s.book.part(name, q, (0, -90, 0))
    wall(p, 0, 1.043, 0.164, 2.412, 2.055, 0.06, PINE, "Card", CORE, STONE_BACK)
    for x in (-1.179, 1.179):
        wall(p, x, 1.042, -0.257, 0.082, 2.083, 0.512, s.accent, "Kraft", SILL)
    for j in range(count + 1):
        p.slab((0, 0.056 + j * 1.99 / count, 0), (2.414, 0.074, 0.549), PAPER, "Kraft", SILL)
    s.book.block(q, 2.46, 0.604, 2.119, -90)
    return p


STONE_BACK = "eddab7"


def _memo(p: Part, x: float, y: float, z: float, color: str, width: float, height: float) -> None:
    wall(p, x, y, z, width, height, 0.018, color, "Stationery", SILL)
    for j in range(3):
        wall(
            p,
            x - width * 0.028 * j,
            y + height * (0.213 - 0.169 * j),
            z - 0.009,
            width * (0.73 - 0.076 * j),
            0.017,
            0.01,
            PINE,
            "Card",
            PINE,
        )
    p.oval((x, y + height * 0.432, z - 0.025), 0.024, 0.024, 0.028, RED, "Gold", 7)


def _reel(p: Part, x: float, z: float, r: float) -> None:
    p.oval((x, 0, z), r, r, 0.061, INK, "Kraft", 24, SILL)
    for i in range(6):
        a = i * tau / 6
        _fan(p, a + 0.082, a + 0.924, r * 0.54, r * 0.89, z - 0.023, PALE, dx=x, n=3)
    p.oval((x, 0, z - 0.027), r * 0.527, r * 0.527, 0.024, CHINA, "Card", 14)
    p.oval((x, 0, z - 0.038), r * 0.363, r * 0.363, 0.022, NIGHT, "Card", 12)
    for i in range(6):
        a = tau * i / 6
        p.beam((*_circle(x, 0, 0.236 * r, a), z - 0.042), (*_circle(x, 0, 0.397 * r, a), z - 0.042), 0.047, CREAM)


def language_lab(s: School) -> None:
    body = _desk(s, "ListeningDesk", width=2.524, center=0.089)
    wall(body, 0.336, -0.053, 0.062, 1.691, 1.095, 0.393, "c65946", "Card", CORE)
    wall(body, 0.336, 0.021, 0.028, 1.586, 0.756, 0.051, NAVY, "Corrugated", SILL)
    wall(body, 0.336, 0, 0.012, 1.517, 0.67, 0.029, SILL, "Stationery", CORE)
    _reel(s.exhibit, 0, -0.067, 0.303)
    _reel(body, 0.679, -0.064, 0.273)
    body.beam((0, -0.304, -0.027), (0.679, -0.273, -0.027), 0.016, SHADOW)
    capitals(body, "AB", (0.345, 0.221, -0.009), 0.099, RED)
    for j in range(5):
        body.slab(
            (-0.086 + j * 0.225, -0.454, 0.041), (0.186, 0.115, 0.17), (NIGHT, CREAM, CREAM, GOLD, NIGHT)[j], "Card"
        )
    for end in (-0.327, 1.021):
        body.rod((end, 0.428, 0.259), (end, 0.608, 0.259), 0.041, NIGHT)
        body.slab((end, -0.624, 0.233), (0.171, 0.096, 0.293), NIGHT, "Kraft", PINE)
    body.beam((-0.353, 0.608, 0.259), (1.047, 0.608, 0.259), 0.079, PINE)
    p = _backboard(s, "LanguageWaveform", NAVY, -3.115, 2.98)
    capitals(p, "LISTEN", (-0.705, 1.884, -0.043), 0.161, CUT)
    for j in range(41):
        h = 0.069 + 0.511 * abs(sin(j * 0.49) * cos(j * 0.178))
        x = (j - 20) * 0.063
        wall(p, x, 1.332, -0.047, 0.031, h, 0.038, GOLD if j < 17 else MINT)
    _memo(p, 0.913, 1.886, -0.052, CREAM, 0.616, 0.278)
    c = _cabinet(s, "HeadphoneRack", 2)
    for j in range(3):
        x = (j - 1) * 0.687
        y = 1.548
        band = [_circle(x, y, 0.268, pi * k / 12) for k in range(13)]
        c.stroke([(u, v, -0.06) for u, v in band], 0.041, PALE)
        for dx in (-0.251, 0.251):
            c.oval((x + dx, y - 0.076, -0.142), 0.082, 0.156, 0.153, (RED, GOLD, TEAL)[j], "Card", 9)
        c.rod((x, y + 0.26, 0.164), (x, y + 0.26, -0.133), 0.044, SILL, n=7)
    for j in range(12):
        x = (j - 5.5) * 0.17
        h = 0.366 + 0.119 * sin(j + 6)
        wall(c, x, 0.091 + h / 2, -0.224, 0.139, h, 0.305, SPINES[j], "Book")
        wall(c, x, 0.163, -0.237, 0.111, 0.025, 0.014, CREAM)
    _seat(s, -3.342, -0.483, 149, "d87754")


def international_hall(s: School) -> None:
    center = (-2.431, FLOOR + 1.311, 0.377)
    s.place_exhibit(center, (-2.431, -0.741))
    body = s.book.part("MeridianStand", center)
    for y, r, h, col in (
        (-1.261, 0.658, 0.114, TEAL),
        (-1.183, 0.518, 0.073, CREAM),
        (-1.107, 0.317, 0.091, OLD_BRASS),
        (-0.681, 0.286, 0.091, CUT),
    ):
        body.disc((0, y + h / 2, 0.087), r, h, col, "Corrugated", 18, edge=CORE)
    body.rod((0, -1.104, 0.087), (0, -0.697, 0.087), 0.184, PINE, "Card", 10, 0.109)
    body.rod((0, -0.69, 0.087), (0, 0, 0.117), 0.071, OLD_BRASS, "Gold", 8)
    body.rod((0, 0, 0.117), (0, 0, 0.043), 0.078, OLD_BRASS, "Gold", 8)
    _fan(body, 0.748, 3.788, 0.611, 0.681, 0.087, OLD_BRASS, "Gold", n=24)
    _fan(body, 3.809, 5.247, 0.611, 0.681, 0.087, OLD_BRASS, "Gold", n=12)
    for r in (0.795, 0.859):
        body.ring((0, -1.288, 0.087), r, 0.027, 0.012, TEAL, "Card", 32)
    for i in range(12):
        a = tau * i / 12
        body.beam(
            (0.812 * cos(a), -1.283, 0.087 + 0.812 * sin(a)),
            (0.924 * cos(a), -1.283, 0.087 + 0.924 * sin(a)),
            0.021,
            OLD_BRASS,
            "Gold",
        )
    s.book.block((center[0], FLOOR, center[2] + 0.087), 1.246, 1.126, 2.04)
    p = s.exhibit
    p.oval((0, 0, -0.024), 0.546, 0.546, 0.094, "5599b3", "Card", 36, CORE)
    for offset in (-0.311, 0, 0.311):
        h = (0.531**2 - offset**2) ** 0.5
        p.beam((-h, offset, -0.031), (h, offset, -0.031), 0.013, CHINA)
    for j in (-1, 1):
        p.stroke([(j * 0.264 * sin(pi * k / 10), 0.535 * cos(pi * k / 10), -0.032) for k in range(11)], 0.013, CHINA)
    for land in (
        [
            (-0.474, 0.14),
            (-0.338, 0.36),
            (-0.224, 0.396),
            (-0.162, 0.29),
            (-0.04, 0.285),
            (-0.087, 0.124),
            (-0.241, 0.096),
            (-0.205, -0.05),
            (-0.368, -0.021),
        ],
        [
            (-0.157, -0.045),
            (-0.03, -0.061),
            (0.018, -0.142),
            (-0.101, -0.332),
            (-0.137, -0.445),
            (-0.199, -0.31),
            (-0.227, -0.143),
        ],
        [
            (0.032, 0.177),
            (0.091, 0.288),
            (0.276, 0.362),
            (0.387, 0.267),
            (0.443, 0.129),
            (0.316, 0.096),
            (0.25, -0.057),
            (0.19, 0.066),
            (0.04, 0.057),
        ],
        [(0.063, 0.013), (0.209, -0.061), (0.178, -0.268), (0.072, -0.321), (0.015, -0.138)],
        [(0.301, -0.146), (0.407, -0.123), (0.417, -0.232), (0.274, -0.283)],
    ):
        p.cut(land, -0.057, 0.026, "b4d589", "Origami", CORE)
    _fan(p, 0, tau - 0.007, 0.519, 0.55, -0.06, GOLD, "Gold", n=32)
    for j in range(12):
        u = j / 12
        p.oval((-0.307 + 0.618 * u, 0.102 + 0.184 * sin(pi * u), -0.071), 0.012, 0.012, 0.014, CREAM, n=6)
    mail_plane(p, (0.324, 0.115, -0.091), 0.133, RED)
    _knob(p, 0.048)
    notice = _backboard(s, "WorldClocks", "c48753", -2.978, 3.113)
    for j in range(4):
        x = (j - 1.5) * 0.649
        wall(notice, x, 1.035, -0.052, 0.532, 0.374, 0.042, PALE, "Stationery", SILL)
        notice.stroke([(x - 0.266, 1.223, -0.067), (x, 1.02, -0.067), (x + 0.266, 1.223, -0.067)], 0.025, TEAL)
        notice.oval((x, 1.02, -0.088), 0.046, 0.046, 0.047, RED, "Gold", 7)
    for j, code in enumerate(("HGH", "CDG", "JFK")):
        x = (j - 1) * 0.935
        notice.oval((x, 1.763, -0.089), 0.327, 0.327, 0.082, PINE, "Card", 20, SILL)
        notice.oval((x, 1.763, -0.121), 0.282, 0.282, 0.037, CUT, "Card", 20, CORE)
        for k in range(12):
            a = k * tau / 12
            notice.oval((*_circle(x, 1.763, 0.237, a), -0.129), 0.013, 0.013, 0.011, NIGHT, n=5)
        for angle, length, dye in ((radians((23.5, 233.5, 53.5)[j]), 0.153, NIGHT), (radians(12), 0.204, RED)):
            notice.beam((x, 1.763, -0.139), (*_circle(x, 1.763, length, angle), -0.139), 0.023, dye)
        capitals(notice, code, (x, 1.324, -0.091), 0.099, PAPER)
    c = _cabinet(s, "MailSlots", 4)
    for j in range(4):
        for k in range(4):
            x = (k - 1.5) * 0.554
            y = 0.303 + 0.5 * j
            wall(c, x, y, -0.226, 0.51, 0.373, 0.27, (TEAL, "3e8c91", NIGHT)[(j + k) % 3])
            wall(c, x, y + 0.057, -0.244, 0.369, 0.063, 0.025, INK)
            wall(c, x, y - 0.071, -0.254, 0.221, 0.081, 0.04, PALE)
            if (k + j * 2) % 3 == 1:
                c.panel(
                    [
                        (x - 0.153, y + 0.047, -0.247),
                        (x + 0.153, y + 0.047, -0.247),
                        (x + 0.153, y + 0.123, -0.341),
                        (x - 0.153, y + 0.123, -0.341),
                    ],
                    (0, -0.014, 0),
                    CUT,
                    "Stationery",
                    CORE,
                )
    _projection(s)


def print_shop(s: School) -> None:
    center = (-2.093, FLOOR + 1.333, 0.452)
    s.place_exhibit(center, (-2.093, -0.567))
    body = s.book.part("RegistrationTripod", center)
    body.slab((0, -1.283, 0.217), (1.581, 0.106, 0.887), CREAM, "Corrugated", SILL)
    for side in (-1, 1):
        body.beam((side * 0.607, -1.249, 0.081), (side * 0.318, 0.484, 0.117), 0.078, MAHOGANY)
    body.beam((0, -1.249, 0.518), (0, 0.324, 0.121), 0.076, KRAFT)
    body.slab((0, -0.049, 0.138), (0.039, 1.219, 0.083), OLD_BRASS, "Gold", SILL)
    body.slab((0, -0.717, 0.039), (1.588, 0.077, 0.344), SILL, "Kraft", CORE)
    s.book.block((center[0], FLOOR, center[2] + 0.157), 1.594, 0.903, 1.973)
    rotor = s.exhibit
    rotor.oval((0, 0, 0.012), 0.574, 0.574, 0.044, CUT, "Card", 36, CORE)
    for j, col in enumerate(PALETTE):
        a = j * tau / 12
        _fan(rotor, a + 0.022, a + 0.509, 0.269, 0.548, -0.028, col)
        _fan(rotor, a + 0.022, a + 0.509, 0.117, 0.261, -0.038, tint(col, 0.451))
    _knob(rotor, 0.112)
    for j in (-1, 1):
        x = 0.659 * j
        base = Vector((x, -0.676, -0.027))
        body.rod(base, base + 0.252 * Y, 0.128, TEAL, "Kraft", 8, 0.143)
        for k, col in enumerate((RED, GOLD, TEAL, NAVY)):
            end = base + Y * (0.587 + 0.054 * k) + X * (0.107 * k - 0.169)
            body.beam(base + Y * 0.147, end, 0.037, SILL)
            body.rod(end, end + Y * 0.145, 0.046, col, "Card", 6, 0.017)
    board = _backboard(s, "ColourProofs", PAPER, -2.607, 2.583)
    for j, col in enumerate(PALETTE):
        x = (j % 6 - 2.5) * 0.371
        y = 1.117 + 0.55 * (j // 6)
        wall(board, x, y, -0.051, 0.311, 0.428, 0.036, CREAM, "Stationery", CORE)
        wall(board, x, y + 0.051, -0.064, 0.272, 0.285, 0.017, col, "Origami", CORE)
    q = (-3.976, FLOOR, 0.833)
    p = s.book.part("CutoutEasel", q, (0, -13, 0))
    for sign in (-1, 1):
        p.beam((sign * 0.511, 0, -0.349), (sign * 0.325, 2.115, 0.192), 0.072, KRAFT)
    p.beam((0, 0, 0.551), (0, 1.839, 0.153), 0.076, MAHOGANY)
    p.slab((0, 0.759, -0.258), (1.354, 0.091, 0.203), SILL, "Kraft", MAHOGANY)
    wall(p, 0, 1.373, -0.289, 1.277, 1.23, 0.087, CUT, "Corrugated", CORE)
    p.cut([(-0.53, 0.88), (-0.53, 1.11), (0.445, 1.682), (0.523, 0.92)], -0.319, 0.029, TEAL, "Origami", CORE)
    p.oval((-0.128, 1.473, -0.346), 0.311, 0.311, 0.06, AMBER, "Origami", 22, CORE)
    p.cut([(-0.273, 0.895), (0.046, 1.862), (0.363, 0.971)], -0.362, 0.038, GOLD, "Origami", CORE)
    s.book.block(q, 1.425, 1.011, 2.119, -13)
    _studio_drawers(s)


def reading_room(s: School) -> None:
    center = (-2.674, FLOOR + 1.093, 0.516)
    s.place_exhibit(center, (-2.674, -0.571), lift=0.047)
    _reading_nook(s, center)
    rotor = s.exhibit
    for j in range(28):
        a = tau * j / 28
        b = tau * (j + 1) / 28
        high, low = -0.051 if j % 2 else 0.016, 0.016 if j % 2 else -0.051
        tone = ("efb8a8", "669260", "efa455", "6ba5be")[j // 7]
        rotor.panel(
            [
                (*_circle(0, 0, 0.078, a), 0),
                (*_circle(0, 0, 0.549, a), high),
                (*_circle(0, 0, 0.549, b), low),
                (*_circle(0, 0, 0.078, b), 0),
            ],
            (0, 0, 0.018),
            tone if j % 2 else tint(tone, 0.281),
            "Origami",
            CORE,
        )
        if j % 2:
            rotor.beam((0, 0, -0.011), (*_circle(0, 0, 0.53, a), high - 0.004), 0.014, SILL)
    for j in range(4):
        a = j * pi / 2 + pi / 4
        blossom(rotor, (*_circle(0, 0, 0.34, a), -0.069), 0.093, CUT, 5, 1, -Z, j)
    _knob(rotor)
    q = (-3.015, FLOOR, 2.102)
    stack = s.book.part("BoundVolumes", q)
    bookshelf(stack, 3.129, 163, 4)
    s.book.block(q, 3.207, 0.561, 2.246)
    for j, dx in enumerate((-0.79, 0.81)):
        book = s.book.part(f"PaperCodex{j}", (center[0] + dx, FLOOR + 0.456, 0.277), (0, 21 * j - 13, 0))
        open_book(book, 0.527, (RED, PINE)[j])


def computer_room(s: School) -> None:
    body = _desk(s, "Tabulator")
    _pedestal(body, NIGHT)
    p = s.exhibit
    p.oval((0, 0, 0.019), 0.548, 0.548, 0.053, NIGHT, "Kraft", 32, CORE)
    for i in range(16):
        a = i * tau / 16
        _fan(p, a + 0.024, a + 0.363, 0.179, 0.538, -0.015, SILL if i % 2 else CUT, n=2)
        for bit in range(4):
            q = _circle(0, 0, 0.226 + bit * 0.087, a + 0.194)
            if i & (1 << bit):
                p.oval((*q, -0.028), 0.032, 0.032, 0.024, NIGHT, "Punched", 7)
            else:
                p.oval((*q, -0.024), 0.017, 0.017, 0.021, "d59a64", "Kraft", 6)
    _fan(p, -0.11, 0.11, 0.12, 0.54, -0.041, RED, n=3)
    _knob(p, 0.151)
    # One dot is a separate laminated square in the terminal display.
    terminal = _backboard(s, "GreenScreen", "16394b", -2.899, 2.981)
    for j, row in enumerate(
        ("010000010", "011000110", "011111110", "110111011", "111101111", "101111101", "010000010")
    ):
        for i, dot in enumerate(row):
            if dot == "1":
                wall(
                    terminal,
                    -0.724 + (i - 4) * 0.117,
                    1.774 - 0.114 * j,
                    -0.044,
                    0.099,
                    0.096,
                    0.028,
                    MINT,
                    "Stationery",
                    CORE,
                )
    capitals(terminal, "1010", (0.631, 1.639, -0.043), 0.184, GOLD)
    capitals(terminal, "0101", (0.631, 1.267, -0.043), 0.184, CHINA)
    terminal.slab((0.934, 0.978, -0.054), (0.181, 0.073, 0.031), CUT)
    c = _cabinet(s, "DiskArchive", 3)
    for k in range(3):
        y = 0.427 + 0.663 * k
        for j in range(3):
            x = (j - 1) * 0.709
            wall(c, x, y, -0.19, 0.592, 0.543, 0.237, (NIGHT, AZURE, "437998")[(j + 2 * k) % 3], "Corrugated", CORE)
            wall(c, x, y + 0.103, -0.214, 0.443, 0.16, 0.034, PALE, "Stationery", SILL)
            wall(c, x, y - 0.137, -0.222, 0.229, 0.207, 0.048, CHINA, "Card", CORE)
            wall(c, x + 0.053, y - 0.151, -0.236, 0.067, 0.136, 0.024, NAVY, "Card", PINE)
    for side in (-1, 1):
        x = side * 0.809
        base = TABLE - AXLE.y
        body.slab((x, base + 0.228, 0.262), (0.37, 0.452, 0.311), CHINA, "Card", PINE)
        body.oval((x, base + 0.231, 0.064), 0.131, 0.131, 0.053, NIGHT, "Punched", 12)
        body.oval((x, base + 0.231, 0.05), 0.061, 0.061, 0.027, TEAL, "Punched", 10)
    keys = s.book.part("Keyboard", (AXLE.x, TABLE, 0.521), (0, 0, 0))
    keys.slab((0, 0.037, 0), (1.001, 0.065, 0.184), PINE, "Card", CORE)
    for row in range(2):
        for i in range(10):
            keys.slab(
                ((i - 4.5) * 0.093, 0.077, (row - 0.5) * 0.073),
                (0.083, 0.043, 0.059),
                RED if i == 9 and row == 1 else CREAM,
                "Card",
                CORE,
            )
    _wire_bench(s)


def radio_lab(s: School) -> None:
    body = _desk(s, "RadioConsole")
    wall(body, 0, -0.044, 0.036, 1.837, 1.126, 0.488, "477a74", "Corrugated", SILL)
    for x in (-0.644, 0.644):
        body.slab((x, -0.614, 0.293), (0.194, 0.113, 0.21), NIGHT)
        for j in range(6):
            wall(body, x, 0.418 - j * 0.117, 0.016, 0.275, 0.041, 0.037, NIGHT, "Punched", NIGHT)
        body.oval((x, -0.386, -0.011), 0.094, 0.094, 0.08, RED if x < 0 else CHINA, "Card", 10)
    body.oval((0, 0, -0.016), 0.501, 0.501, 0.067, NAVY, "Card", 28, SILL)
    for j in range(26):
        a = radians(-41 + 10.4 * j)
        body.beam(
            (*_circle(0, 0, 0.388 if j % 5 else 0.349, a), -0.026),
            (*_circle(0, 0, 0.463, a), -0.026),
            0.019,
            GOLD if j % 5 == 0 else PALE,
        )
    p = s.exhibit
    p.oval((0, 0, -0.069), 0.303, 0.303, 0.043, SILL, "Kraft", 24, CREAM)
    p.oval((0, 0, -0.091), 0.261, 0.261, 0.029, TEAL, "Card", 24, CORE)
    for i in range(12):
        a = tau * i / 12
        p.beam((*_circle(0, 0, 0.173, a), -0.096), (*_circle(0, 0, 0.243, a), -0.096), 0.019, CHINA)
    p.cut(
        [(-0.046, -0.147), (0.064, -0.122), (0.033, 0.366), (0, 0.465), (-0.028, 0.381)],
        -0.119,
        0.027,
        RED,
        "Origami",
        CORE,
    )
    p.oval((0, 0, -0.144), 0.083, 0.083, 0.035, GOLD, "Gold", 12)
    body.stroke([(0.689, 0.421, 0.313), (0.762, 0.573, 0.313), (0.977, 0.786, 0.313)], 0.031, NIGHT)
    body.oval((0.978, 0.786, 0.272), 0.045, 0.045, 0.064, GOLD, "Gold", 8)
    scope = _backboard(s, "PhosphorTrace", SLATE, -2.732, 2.644)
    for j in range(9):
        wall(scope, (j - 4) * 0.289, 1.393, -0.039, 0.014, 1.348, 0.024, "427780")
    for j in range(5):
        wall(scope, 0, 1.393 + (j - 2) * 0.298, -0.041, 2.343, 0.014, 0.024, "427780")
    for j, col in enumerate((GOLD, MINT)):
        scope.stroke(
            [((k - 22) * 0.053, 1.39 + 0.433 * sin(k * 0.349 + pi * j / 2), -0.059 - j * 0.019) for k in range(45)],
            0.029,
            col,
            "Lamplight",
        )
    c = _cabinet(s, "SignalKits", 3)
    for j in range(3):
        for k in range(2):
            x, y = (-0.566 if k == 0 else 0.566), 0.364 + 0.663 * j
            wall(c, x, y, -0.149, 0.922, 0.49, 0.31, STONE_BACK, "Card", SILL)
            wall(c, x - 0.116, y + 0.026, -0.17, 0.58, 0.331, 0.037, NIGHT, "Card", CORE)
            c.stroke(
                [(x - 0.361 + 0.063 * n, y + 0.029 + 0.114 * cos(j + 1.57 * n), -0.192) for n in range(9)], 0.029, MINT
            )
            for sign in (-1, 1):
                c.oval((x + 0.303, y + sign * 0.112, -0.205), 0.066, 0.066, 0.068, (AMBER, PINE)[k], "Card", 9)
    _sound_booth(s)


def flavour_room(s: School) -> None:
    center = (-2.637, FLOOR + 1.632, 1.459)
    s.place_exhibit(center, (-2.637, -0.404))
    p = s.exhibit
    for i, (r, col) in enumerate(((0.549, AMBER), (0.505, "ffca5f"), (0.471, CUT))):
        p.oval((0, 0, 0.043 - i * 0.026), r, r, 0.039, col, "Origami", 30, CORE)
    for j in range(9):
        a = tau * j / 9
        _fan(p, a + 0.039, a + 0.663, 0.057, 0.443, -0.037, ("fca53e", "f88a27", "ffb044")[j % 3])
        for i in range(3):
            q = a + 0.144 + 0.171 * i
            p.beam(
                (*_circle(0, 0, 0.141, q), -0.043),
                (*_circle(0, 0, 0.344 + 0.017 * (i + j) % 0.056, q), -0.043),
                0.012,
                "fbc16e",
                "Origami",
            )
        if j % 2:
            p.oval((*_circle(0, 0, 0.251, a + 0.413), -0.058), 0.024, 0.047, 0.023, PALE, "Origami", 7)
    p.oval((0, 0, -0.041), 0.061, 0.061, 0.052, CUT, "Card", 12, CORE)
    p.oval((0, 0, -0.064), 0.029, 0.029, 0.033, GOLD, "Gold", 8)
    p = _backboard(s, "FruitChart", "f9d9a2", -2.637, 2.788)
    p.rod((0, 1.632, -0.038), (0, 1.632, -0.817), 0.061, MAHOGANY, n=8)
    p.beam((0, 0.687, -0.052), (0, 1.632, -0.769), 0.064, PINE)
    for j, x in enumerate((-0.996, 0.996)):
        fruit = (RED, OLIVE)[j]
        p.oval((x, 1.353, -0.041), 0.294, 0.318, 0.047, fruit, "Origami", 18, CORE)
        p.blade((x, 1.619, -0.083), (x + 0.234, 1.879, -0.075), (0.072, -0.057, 0), (0, 0, -0.041), LEAF, "Leaf", True)
        wall(p, x, 0.889, -0.07, 0.457, 0.079, 0.046, CUT, "Stationery", CORE)
    _test_kitchen(s)
    shelf = _cabinet(s, "PreserveJars", 3)
    for j in range(3):
        for k in range(5):
            x = (k - 2) * 0.431
            base = 0.099 + j * 0.663
            c = (RED, "eb7841", "eab24f", OLIVE, "b7584a")[(k + j * 3) % 5]
            shelf.rod((x, base, -0.036), (x, base + 0.351, -0.036), 0.149, c, "Card", 9)
            shelf.rod((x, base + 0.35, -0.036), (x, base + 0.447, -0.036), 0.148, c, "Card", 9, 0.094)
            shelf.disc((x, base + 0.476, -0.036), 0.122, 0.067, GOLD, "Gold", 9, edge=CORE)
            wall(shelf, x, base + 0.176, -0.188, 0.208, 0.141, 0.041, PAPER, "Stationery", CORE)


def weather_station(s: School) -> None:
    center = (-2.296, FLOOR + 1.334, 0.996)
    s.place_exhibit(center, (-2.296, -0.386))
    body = s.book.part("WaterTable", center)
    _catchment(s, body, center)
    p = s.exhibit
    for j in range(6):
        a = tau * j / 6
        u = X * cos(a) + Y * sin(a)
        v = -X * sin(a) + Y * cos(a)
        p.blade(
            0.042 * u - 0.027 * Z,
            0.534 * u + 0.127 * v - 0.048 * Z,
            v * 0.125,
            Z * -0.069,
            (MINT, LEAF, "a5c04c")[j % 3],
            "Leaf",
            True,
        )
        p.rod(0.029 * u, 0.182 * u, 0.017, SILL, n=5)
    _knob(p, 0.111)
    _pot(body, (0.728, -0.751, 0.127), 6, 0.312)
    x = -0.754
    base = -0.751
    body.rod((x, base, 0.151), (x, base + 0.702, 0.151), 0.128, CHINA, "Cellophane", 12)
    body.rod((x, base + 0.018, 0.151), (x, base + 0.314, 0.151), 0.111, AZURE, "Ripple", 11)
    for j in range(9):
        body.slab((x, base + 0.112 + 0.058 * j, 0.017), (0.113 if not j % 2 else 0.081, 0.014, 0.021), NAVY)
    body.rod((x, base + 0.7, 0.151), (x, base + 0.857, 0.151), 0.128, TEAL, "Card", 12, 0.217)
    _leaf_wall(s)


def _projection(s: School) -> None:
    q = (-3.732, FLOOR, -0.356)
    screen = s.book.part("RouteProjection", q, (0, -43, 0))
    screen.slab((0, 0.058, 0.01), (0.551, 0.106, 0.369), PINE, "Card", SILL)
    screen.rod((0, 0.013, 0.083), (0, 2.213, 0.083), 0.051, PINE, n=6)
    for y in (0.848, 2.165):
        screen.rod((-0.671, y, 0), (0.671, y, 0), 0.039, PINE, n=8)
    wall(screen, 0, 1.493, -0.029, 1.264, 1.251, 0.051, "e1efd6", "Stationery", CORE)
    for j, dye in enumerate((TEAL, RED, "789556")):
        y = 1.359 + j * 0.193
        route = [
            (-0.514, y - 0.187, -0.077),
            (-0.303, y + 0.013, -0.077),
            (-0.014, y - 0.189, -0.077),
            (0.258, y + 0.157, -0.077),
            (0.449, y + 0.157, -0.077),
        ]
        screen.stroke(route, 0.023, dye)
        for pt in route:
            screen.oval((pt[0], pt[1], -0.087), 0.032, 0.032, 0.019, dye, n=6)
    mail_plane(screen, (0.311, 1.089, -0.079), 0.214, RED)
    s.book.block(q, 1.35, 0.25, 2.212, -43)


def _studio_drawers(s: School) -> None:
    q = (-3.876, FLOOR, -1.278)
    p = s.book.part("PrintRack", q, (0, 17, 0))
    for i in range(5):
        y = 0.081 + 0.107 * i
        p.slab((0, y, 0), (1.766, 0.089, 0.868), SPINES[i + 1], "Kraft", DUNE_EDGE)
        wall(p, 0, y, -0.487, 0.417, 0.041, 0.076, PALE, "Kraft", CORE)
    for i in range(4):
        x = -0.604 + 0.404 * i
        p.slab((x, 0.578, 0), (0.369, 0.031, 0.612), PAPER, "Stationery", SILL)
        p.disc((x, 0.603, 0), 0.141, 0.011, PALETTE[i * 3], "Origami", 9)
    p.rod((-0.636, 0.631, 0.355), (0.397, 0.631, 0.355), 0.036, KRAFT, "Kraft", 7)
    p.rod((0.397, 0.631, 0.355), (0.663, 0.631, 0.355), 0.051, "e2612c", "Kraft", 7)
    s.book.block(q, 1.811, 0.961, 0.672, 17, "Table")
    carpet = s.book.part("OverprintFloor")
    for j, col in enumerate((AZURE, "ce5757", "eeba51")):
        carpet.ring(
            (-3.122 + 0.517 * j, FLOOR + 0.021 + 0.003 * j, 0.061 - j * 0.137),
            0.849,
            0.157,
            0.014,
            col,
            "Washi",
            24,
            start=103,
            end=369,
            edge=CORE,
        )


def _reading_nook(s: School, center: P) -> None:
    x, _, z = center
    q = (x, FLOOR, z)
    p = s.book.part("ReadingAlcove", q)
    s.book.block((x, FLOOR, z - 0.659), 3.18, 3.844, 0.047, role="Deck")
    for i in range(3):
        y = 0.031
        dx = (i - 1) * 1.061
        p.slab((dx, y, -0.659), (1.058, 0.033, 3.844), "d9c38c", "Corrugated", CORE)
        for k in range(15):
            p.slab((dx + (k - 7) * 0.066, 0.049, -0.659), (0.018, 0.009, 3.667), "ede0ad", "Kraft")
        for sign in (-1, 1):
            p.slab((dx + sign * 0.503, 0.051, -0.659), (0.053, 0.01, 3.844), PINE, "Card")
    p.slab((0, 0.381, 0), (2.336, 0.13, 1.158), "a45933", "Kraft", SHADOW)
    p.slab((0, 0.449, 0), (2.363, 0.023, 1.179), SILL, "Kraft", MAHOGANY)
    for dx in (-1.026, 1.026):
        for dz in (-0.457, 0.457):
            p.slab((dx, 0.182, dz), (0.135, 0.286, 0.127), MAHOGANY, "Kraft", SHADOW)
    p.slab((0, 0.504, 0.081), (0.593, 0.084, 0.331), PINE, "Kraft", MAHOGANY)
    p.rod((0, 0.473, 0.096), (0, 1.109, 0.096), 0.056, OLD_BRASS, "Gold", n=8)
    p.rod((0, 1.093, 0.102), (0, 1.093, 0.011), 0.077, OLD_BRASS, "Gold", n=8)
    s.book.block(q, 2.371, 1.192, 0.463, role="Table")
    s.book.block((x, FLOOR + 0.456, z), 1.1, 0.253, 1.197)
    for i, dx in enumerate((-0.921, 0.727)):
        u = (x + dx, FLOOR, -1.544 + i * 0.107)
        cushion = s.book.part(f"RushPad{i}", u, (0, 13 - i * 24, 0))
        cushion.slab((0, 0.127, 0), (0.747, 0.163, 0.679), ("a45240", "657553")[i], "Washi", CORE)
        cushion.slab((0, 0.218, 0), (0.633, 0.024, 0.578), ("da8059", "b2b671")[i], "Washi", SILL)
        cushion.disc((0, 0.237, 0), 0.041, 0.027, SILL, "Kraft", 8)
        s.book.block(u, 0.742, 0.681, 0.228, 13 - i * 24, "Seat")
    screen = s.book.part("SlidingScreens", (-s.half + 0.411, FLOOR, -0.357), (0, -90, 0))
    for i in range(3):
        u = (i - 1) * 0.981
        wall(screen, u, 1.091, -0.036, 0.981, 2.166, 0.081, PALE, "Washi", CORE)
        for j in range(4):
            screen.slab((u + (j - 1.5) * 0.298, 1.081, -0.089), (0.033, 2.141, 0.037), MAHOGANY)
        for j in range(6):
            screen.slab((u, 0.206 + j * 0.351, -0.092), (0.983, 0.037, 0.044), MAHOGANY)
        _fan(screen, 0.054, pi - 0.054, 0.037, 0.347, -0.157, ("9e483c", "58735e", "bd7446")[i], dx=u, dy=0.921, n=12)
    s.book.block((-s.half + 0.396, FLOOR, -0.357), 2.941, 0.217, 2.163, -90)


def _wire_bench(s: School) -> None:
    q = (-3.194, FLOOR, -1.319)
    p = s.book.part("TerminalPair", q, (0, -17, 0))
    h = SCALE["desk"]
    p.slab((0, h - 0.067, 0), (2.124, 0.128, 0.84), PINE, "Card", DUNE_EDGE)
    for dx in (-0.917, 0.917):
        wall(p, dx, h * 0.437, -0.37, 0.108, h - 0.121, 0.762, NIGHT, "Card", SILL)
    for i in range(2):
        x = (i - 0.5) * 0.992
        p.slab((x, h + 0.067, 0.137), (0.671, 0.151, 0.366), CHINA, "Card", PINE)
        wall(p, x, h + 0.446, -0.099, 0.809, 0.621, 0.482, PAPER, "Card", SILL)
        wall(p, x, h + 0.463, -0.129, 0.716, 0.439, 0.037, NIGHT, "Card", PINE)
        for j in range(5):
            color = (MINT, GOLD, CHINA, "89bada")[j % 4]
            wall(
                p,
                x - 0.067 + 0.018 * j,
                h + 0.599 - 0.071 * j,
                -0.142,
                0.322 + 0.068 * sin(j + i),
                0.023,
                0.012,
                color,
            )
        p.slab((x, h + 0.037, -0.291), (0.697, 0.041, 0.151), PALE, "Card", SILL)
        for j in range(7):
            p.slab((x + (j - 3) * 0.089, h + 0.068, -0.287), (0.078, 0.023, 0.086), NIGHT)
        for j in range(3):
            p.slab((x + 0.18 + 0.053 * j, h + 0.763, 0.184), (0.022, 0.014, 0.283), TEAL)
    s.book.block(q, 2.151, 0.874, 1.564, -17)
    c = s.book.part("SignalPaths")
    for j in range(3):
        dye = (TEAL, "bf612e", NIGHT)[j]
        x = -1.227 - j * 0.09
        z = -0.783 + j * 0.14
        route = [
            (-3.898, FLOOR + 0.031, z),
            (x - 0.517, FLOOR + 0.031, z),
            (x, FLOOR + 0.031, z + 0.432),
            (x, FLOOR + 0.031, 1.462 + 0.129 * j),
            (-2.647, FLOOR + 0.031, 1.462 + 0.129 * j),
        ]
        c.stroke(route, 0.049, dye, "Card", 0.019, Y)
        for pt in (route[0], route[-1], route[2]):
            c.disc(pt, 0.081, 0.021, dye, "Card", 10)
            c.disc((pt[0], pt[1] + 0.014, pt[2]), 0.044, 0.016, GOLD, "Gold", 10)
    rack = s.book.part("CableComb", (s.half - 1.813, FLOOR, -2.369))
    for i in range(5):
        x = (i - 2) * 0.261
        wall(rack, x, 0.774, 0.001, 0.172, 1.184, 0.036, NIGHT)
        for j in range(5):
            wall(
                rack,
                x,
                0.358 + 0.188 * j,
                -0.021,
                0.098,
                0.067,
                0.031,
                MINT if (i + 2 * j) % 3 else GOLD,
                "Lamplight",
                CORE,
            )


def _sound_booth(s: School) -> None:
    q = (-2.812, FLOOR, -1.291)
    p = s.book.part("MixingConsole", q, (0, -16, 0))
    p.slab((0, 0.517, 0), (1.962, 0.777, 0.758), "356674", "Corrugated", PINE)
    p.slab((0, 0.077, 0), (2.076, 0.154, 0.822), NIGHT, "Card", DUNE_EDGE)
    p.panel(
        [(-1.069, 0.889, -0.428), (1.069, 0.889, -0.428), (1.069, 1.186, 0.383), (-1.069, 1.186, 0.383)],
        (0, -0.1, 0),
        NIGHT,
        "Card",
        CORE,
    )
    for j in range(9):
        x = (j - 4) * 0.209
        p.beam((x, 0.938, -0.332), (x, 1.103, 0.117), 0.036, CHINA)
        z = -0.126 + 0.167 * cos(j * 2.49)
        p.slab((x, 1.079 + 0.364 * z, z), (0.117, 0.071, 0.092), GOLD if j % 3 else RED)
        p.rod((x, 1.124, 0.267), (x, 1.237, 0.267), 0.061, TEAL if j % 2 else CORE, n=7)
    for sign in (-1, 1):
        x = 0.883 * sign
        wall(p, x * 0.857, 0.498, -0.399, 0.329, 0.618, 0.054, NAVY)
        for row in range(4):
            wall(p, x * 0.857, 0.283 + 0.133 * row, -0.416, 0.239, 0.046, 0.028, PINE)
    s.book.block(q, 2.183, 0.859, 1.247, -16)
    mic = s.book.part("DeskMicrophone", (-3.937, FLOOR, 0.843))
    mic.disc((0, 0.057, 0), 0.219, 0.079, PINE, "Card", 12, edge=CORE)
    mic.rod((0, 0.057, 0), (0, 1.748, 0), 0.039, NIGHT, n=7)
    mic.beam((0, 1.63, 0), (0.237, 1.953, -0.186), 0.038, KRAFT)
    mic.rod((0.224, 1.887, -0.15), (0.237, 2.103, -0.186), 0.113, CHINA, "Punched", 12)
    for j in range(4):
        mic.ring((0.231, 1.943 + 0.034 * j, -0.167), 0.119, 0.019, 0.013, NIGHT, "Card", 10)
    s.book.block((-3.937, FLOOR, 0.843), 0.387, 0.416, 2.107, role="Trunk")


def _test_kitchen(s: School) -> None:
    q = (-2.659, FLOOR, 0.767)
    h = SCALE["desk"]
    p = s.book.part("TastingBench", q, (0, 9, 0))
    p.slab((0, 0.361, 0), (2.68, 0.716, 0.923), CHINA, "Card", TEAL)
    p.slab((0, h - 0.041, 0), (2.834, 0.089, 1.07), CREAM, "Corrugated", CORE)
    for j in range(3):
        x = (j - 1) * 0.857
        wall(p, x, 0.377, -0.487, 0.815, 0.607, 0.061, PAPER, "Card", SILL)
        p.beam((x - 0.101, 0.571, -0.531), (x + 0.101, 0.571, -0.531), 0.031, PINE)
    for i in range(3):
        x = 0.758 + 0.334 * (i - 1)
        p.disc((x, h + 0.037, 0.103), 0.151, 0.033, SILL, "Kraft", 12)
        p.rod((x, h + 0.041, 0.103), (x, h + 0.379, 0.103), 0.087, CHINA, "Cellophane", 10, 0.142)
        p.rod((x, h + 0.055, 0.103), (x, h + 0.293, 0.103), 0.081, (GOLD, "f77855", "a4b957")[i], "Card", 10, 0.116)
        p.rod((x - 0.073, h + 0.061, 0.103), (x + 0.084, h + 0.568, 0.103), 0.016, KRAFT, n=5)
    x = -0.69
    p.rod((x, h, 0.117), (x, h + 0.472, 0.117), 0.291, "5b9383", "Card", 10, 0.242)
    p.oval((x, h + 0.256, -0.188), 0.219, 0.219, 0.1, TEAL, "Card", 16, SILL)
    p.oval((x, h + 0.256, -0.199), 0.186, 0.186, 0.019, CUT, "Card", 16)
    p.beam((x, h + 0.256, -0.218), (x + 0.079, h + 0.396, -0.218), 0.021, RED)
    p.rod((x, h + 0.407, 0.117), (x, h + 0.586, 0.117), 0.103, SILL, "Kraft", 8, 0.342)
    for j in range(3):
        _fruit(
            p,
            (x - 0.128 + j * 0.127, h + 0.693 + 0.09 * (j % 2), 0.161 - 0.136 * (j % 2)),
            (RED, OLIVE, AMBER)[j],
            0.144,
        )
    s.book.block(q, 2.863, 1.11, 1.522, 9)
    _patisserie(s)


def _fruit(p: Part, q: P, color: str, r: float) -> None:
    point = Vector(q)
    p.rod(point - Y * r * 0.839, point, r * 0.647, color, "Origami", 9, r)
    p.rod(point, point + Y * r * 0.837, r, tint(color, 0.111), "Origami", 9, 0.521 * r)
    p.rod(point + Y * 0.795 * r, point + Y * 1.375 * r + X * 0.171 * r, 0.014, KRAFT, n=5)
    p.blade(point + Y * r, point + Y * r * 1.353 + X * r, (0.031, -0.034, 0.023), (0, 0, -0.017), LEAF, "Leaf")


def _patisserie(s: School) -> None:
    q = (-3.461, FLOOR, -1.364)
    p = s.book.part("FruitShowcase", q, (0, -18, 0))
    p.slab((0, 0.283, 0), (1.748, 0.484, 0.695), PINE, "Kraft", "477e6c")
    p.slab((0, 0.533, 0), (1.837, 0.077, 0.742), PAPER, "Corrugated", CORE)
    for side in (-1, 1):
        p.slab((side * 0.831, 0.898, 0), (0.049, 0.679, 0.698), CREAM, "Card", SILL)
        p.slab((0, 0.886, side * 0.321), (1.683, 0.627, 0.026), CHINA, "Cellophane", CHINA)
        p.slab((0, 1.188, side * 0.328), (1.776, 0.037, 0.053), PINE)
    p.slab((0, 1.204, 0), (1.786, 0.031, 0.716), "b8d3ca", "Cellophane", CHINA)
    for j in range(4):
        x = (j - 1.5) * 0.388
        p.disc((x, 0.617, 0), 0.162, 0.034, PAPER, "Kraft", 10)
        _fruit(p, (x, 0.773, 0), (AMBER, RED, GOLD, OLIVE)[j], 0.163)
        wall(p, x, 0.337, -0.353, 0.257, 0.113, 0.018, PAPER, "Stationery", CORE)
    s.book.block(q, 1.819, 0.793, 1.218, -18)


def _catchment(s: School, p: Part, q: P) -> None:
    x, y, z = q
    p.disc((0, -0.898, 0.116), 0.982, 0.432, MINT, "Corrugated", 20, 0.658, PINE)
    p.disc((0, -0.847, 0.116), 1.097, 0.061, PAPER, "Card", 24, 0.697, CORE)
    p.ring((0, -0.749, 0.116), 1.108, 0.132, 0.106, CUT, "Kraft", 28, ratio=0.638, edge=CORE)
    p.disc((0, -0.767, 0.116), 0.978, 0.047, "58aaba", "Ripple", 24, 0.566, CHINA)
    for i in range(3):
        p.ring(
            (-0.128, -0.756, -0.119),
            0.226 + 0.127 * i,
            0.014,
            0.012,
            CHINA,
            "Card",
            25,
            start=147 + i * 41,
            end=347,
            ratio=0.69,
        )
    p.rod((0, -0.873, 0.147), (0, 0.117, 0.147), 0.053, PINE, n=8)
    p.rod((0, 0, 0.147), (0, 0, -0.051), 0.059, OLD_BRASS, "Gold", 8)
    for side in (-1, 1):
        p.disc((side * 0.734, -0.744, 0.126), 0.184, 0.104, STONE_BACK, "Card", 10, edge=CORE)
    s.book.block((x, FLOOR, z + 0.114), 2.038, 1.211, y - FLOOR + 0.547)
    for i in range(3):
        garden = s.book.part(f"TerracedHerbs{i}", (2.128 + 0.913 * i, FLOOR, -2.219))
        garden.slab((0, 0.299, 0), (0.788, 0.571, 0.253), "975432", "Kraft", CORE)
        for j in range(4):
            tuft(garden, ((j - 1.5) * 0.183, 0.583, 0), 0.422, CANOPY, 67 + i * 4 + j, 5)


def _leaf_wall(s: School) -> None:
    panel = _backboard(s, "RainCalendar", "e0e9d5", -2.117, 1.617)
    for j in range(12):
        x = (j - 5.5) * 0.112
        h = (0.416, 0.383, 0.601, 0.477, 0.739, 1.013, 0.626, 0.901, 0.674, 0.31, 0.221, 0.194)[j]
        wall(panel, x, 0.89 + 0.5 * h, -0.051, 0.081, h, 0.043, TEAL if j != 5 else AZURE)
    panel.stroke([((j - 5.5) * 0.112, 1.411 - 0.416 * cos((j + 0.414) * 0.49), -0.079) for j in range(12)], 0.031, RED)
    q = (-3.911, FLOOR, 2.199)
    p = s.book.part("LivingWall", q)
    wall(p, 0, 1.075, 0.011, 1.791, 2.16, 0.113, "2a564a", "Corrugated", CORE)
    for x in (-0.893, 0.893):
        p.rod((x, 0, -0.061), (x, 2.211, -0.061), 0.044, TEAL, n=6)
    for j in range(4):
        y = 0.122 + 0.491 * j
        p.slab((0, y, -0.111), (1.771, 0.164, 0.258), "9e6946", "Kraft", CORE)
        for k in range(4):
            x = (k - 1.5) * 0.416
            tuft(p, (x, y + 0.047, -0.16), 0.491, CANOPY, 17 * j + k, 8)
            if (j + k * 2) % 3 == 1:
                wildflowers(p, (x, y + 0.055, -0.284), 0.331, (RED, PALE, GOLD, MINT)[k], 7 + k + j)
    s.book.block(q, 1.859, 0.446, 2.201)
    for j in range(2):
        q = (-4.382 + 0.889 * j, FLOOR, 1.254)
        basin = s.book.part(f"LeafSample{j}", q)
        _pot(basin, (0, 0, 0), 13 + j, 0.637 - 0.104 * j)
        s.book.block(q, 0.583, 0.583, 0.484, role="Planter")
