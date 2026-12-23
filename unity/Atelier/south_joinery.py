"""Full-size south campus paper joints, thresholds, stairwell and leaded lights."""

from __future__ import annotations

import itertools
import json
from collections.abc import Sequence
from math import atan2, cos, degrees, sin
from pathlib import Path

from mathutils import Matrix

from craft import (
    CORE,
    CREAM,
    CUT,
    GOLD,
    PALE,
    Book,
    Part,
    Vector,
    X,
    arc,
    tint,
)
from fixtures import handrail
from joinery import SAND, SILL, WINDOWS, glass, wall
from south_canopies import bind_trim

Point = tuple[float, float]
Outline = Sequence[Point]

_SCALE_FILE = Path(__file__).resolve().parent.parent / "Assets" / "Resources" / "Measurements.json"
SCALE: dict[str, float] = json.loads(_SCALE_FILE.read_text(encoding="utf8"))
if not all(SCALE[n] > 0 for n in ("step", "tread", "storey", "door", "doorWidth", "chair", "desk", "rail")):
    raise ValueError("South school dimensions must be positive.")
STREET = 0.029
FLOOR = STREET + 2 * SCALE["step"]
PITCH = SCALE["storey"]
DOOR = SCALE["door"]
RAIL = SCALE["rail"]
if DOOR < SCALE["avatar"] or PITCH - DOOR < 0.113:
    raise ValueError("Check the lintel and ground clearance against the campus scale.")
LANDING = FLOOR + PITCH
FRONT = -2.62
REAR = 2.62
SPINE = Vector((0, LANDING, 2.95))
AXLE = Vector((-2.44, FLOOR + 1.44, 0.78))
GAP = SCALE["doorWidth"] / 2 + 0.198
TREADS = round(0.5 * PITCH / SCALE["step"])
RUN = TREADS * SCALE["tread"]
START = -RUN * 0.5
FINISH = RUN * 0.5
PLATFORM = REAR - 0.311
MID = FLOOR + PITCH / 2
STONE = "e5d6bf"
SHADE = "a15c40"
CHINA = "b9d7cf"
POWDER = "94bdbd"
NIGHT = "264960"
DUNE = "dac6a6"
PINE = "265d61"


class School:
    """Keep the outer hinge and the fixed furniture in separate spaces.

    From the Blender workshop directory::

        from south_joinery import School, PINE
        wing = School(name="SouthTrial", half=5.02, accent=PINE)
        print(wing.book.name, wing.cover.name)
    """

    def __init__(self, *, name: str, half: float, accent: str) -> None:
        if not 4.5 <= half <= 5.55:
            raise ValueError("The school width must fit the service alley.")
        self.book = Book(name)
        self.half = half
        self.accent = accent
        self.cover = self.book.part("Reveal", SPINE)
        self.stair = half - 1.115
        self.cut = self.stair - 2.301
        self.book.part("Entrance", (0, FLOOR, FRONT))
        self.book.part("Exit", (0, FLOOR, REAR), (0, 180, 0))
        self.book.part("Spot", (AXLE.x, FLOOR, -0.23))
        self.book.part("Lookout", (self.stair, LANDING, (START - PLATFORM) / 2))
        self.exhibit = self.book.part("Exhibit", AXLE)

    def leaf(self, name: str) -> Part:
        """Author the closed pose in campus coordinates."""
        return self.book.part(name, -SPINE, parent=self.cover)

    def ground(self, *, front: float = FRONT, porch: float = 0.55, bays: int = 2, west: bool = False) -> None:
        _parquet(self)
        _walk_in(self, front)
        _floor_lights(self, front, bays, west)
        _awning(self, front, porch)
        self.stairs_start = len(self.book.parts)
        _staircase(self)
        self.stairs_end = len(self.book.parts)

    def layout(self, *, west_stair: bool = False, north_start: bool = False) -> None:
        """Reflect a finished room in local space while retaining outward winding and positive scales."""
        if north_start:
            flights = self.book.parts[self.stairs_start : self.stairs_end]
            _mirror(flights, north=True)
            _mirror([next(p for p in self.book.parts if p.name == "Lookout")], north=True)
        if west_stair:
            _mirror(self.book.parts[self.stairs_start :], north=False)
            _mirror([p for p in self.book.parts if p.name in {"Spot", "Lookout", "Exhibit"}], north=False)

    def place_exhibit(self, at: tuple[float, float, float], spot: Point, *, lift: float = 0) -> None:
        self.exhibit.matrix = Matrix.Translation(at)
        view = next(p for p in self.book.parts if p.name == "Spot")
        view.matrix = Matrix.Translation((spot[0], FLOOR + lift, spot[1]))


def _mirror(parts: Sequence[Part], *, north: bool) -> None:
    rx = Matrix.Diagonal((-1, 1, 1, 1))
    rz = Matrix.Diagonal((1, 1, -1, 1))
    turn = rz if north else rx
    for p in parts:
        parent = p.parent.matrix if p.parent else Matrix.Identity(4)
        local = rx if p.role else turn
        p.matrix = parent.inverted() @ turn @ parent @ p.matrix @ local
        # The globe and printed clock faces must remain readable from the south.
        if not p.faces or p.name in {"Exhibit", "WorldClocks", "RouteProjection"}:
            continue
        p.vertices = [(x if north else -x, -z if north else z, y) for x, z, y in p.vertices]
        p.lookup = {tuple(round(v, 6) for v in pt): j for j, pt in enumerate(p.vertices)}
        for face in p.faces:
            face.reverse()


def _parquet(s: School) -> None:
    half = s.half
    bottom = s.book.part("Endpapers")
    bottom.slab((0, FLOOR / 2 - 0.008, 0), (half * 2, FLOOR + 0.011, REAR * 2), STONE, "Corrugated", SILL)
    s.book.block((0, 0, 0), half * 2, REAR * 2, FLOOR, role="Deck")
    colors = ("f1cb91", "fbe0b0", "fad5a0", "f4d6a9", "f9d9a6", "f4cc99")
    run = (2 * half - 0.08) / 6
    width = (2 * REAR - 0.06) / 10
    for j in range(10):
        z = (j - 4.5) * width
        for i in range(6 + j % 2):
            a = max(-half + 0.04, (i - 3 - j % 2 * 0.5) * run)
            b = min(half - 0.04, (i - 2 - j % 2 * 0.5) * run)
            bottom.slab(
                ((a + b) / 2, FLOOR - 0.002, z),
                (b - a - 0.012, 0.021, width - 0.012),
                colors[(3 * j + 7 * i) % 6],
                "Kraft",
                DUNE,
            )
    for side in (-1, 1):
        x = side * 0.842
        bottom.slab((x, FLOOR + 0.012, 0), (0.034, 0.009, 5.2), s.accent, "Card")
        for j in range(14):
            bottom.slab((x * 0.933, FLOOR + 0.012, j * 0.365 - 2.37), (0.016, 0.009, 0.192), CREAM)
        for z in (-1.91, 1.91):
            bottom.flat(
                [(x - 0.104, z), (x, z - 0.119), (x + 0.104, z), (x, z + 0.119)],
                FLOOR + 0.024,
                0.012,
                GOLD,
                "Gold",
                SHADE,
            )


def _walk_in(s: School, front: float) -> None:
    p = s.book.part("SouthSteps")
    start = FRONT - 1.35
    width = 2.92
    length = FRONT - start
    for j in range(2):
        y = STREET + SCALE["step"] * (j + 1)
        z = start + j * SCALE["tread"]
        end = z + SCALE["tread"] if not j else FRONT
        w = width - j * 0.198
        p.flat(
            [
                (-w / 2 + 0.143, z),
                (w / 2 - 0.143, z),
                (w / 2, z + 0.108),
                (w / 2, end),
                (-w / 2, end),
                (-w / 2, z + 0.108),
            ],
            y,
            y,
            CUT,
            "Corrugated",
            SILL,
        )
        p.slab((0, y + 0.007, z + 0.056), (w - 0.361, 0.011, 0.036), s.accent)
    tread = SCALE["tread"]
    s.book.block((0, STREET, start + tread), width - 0.29, 2 * tread, 0.014, role="Ramp", rise=FLOOR - STREET)
    s.book.block(
        (0, STREET, FRONT - length / 2 + tread), width - 0.29, length - 2 * tread, FLOOR - STREET, role="Threshold"
    )
    for sign in (-1, 1):
        x = sign * 1.242
        handrail(p, (x, STREET + SCALE["step"], start + 0.1), (x, FLOOR, FRONT), 0.731, RAIL, s.accent)
        s.book.block((x, STREET, FRONT - 0.62), 0.105, 1.267, FLOOR + RAIL, role="Rail")
    p.slab((0, FLOOR + 0.017, front + 0.108), (GAP * 1.94, 0.018, 0.413), tint(s.accent, 0.33), "Punched")
    for i in range(11):
        x = (i - 5) * 0.177
        p.slab((x, FLOOR + 0.03, front + 0.104), (0.025, 0.009, 0.358), s.accent)
    rear = (0, STREET, REAR + tread / 2)
    rise = SCALE["step"]
    p.slab((0, (STREET + rise) / 2, rear[2]), (2.42, STREET + rise, tread), CUT, "Corrugated", SILL)
    s.book.block(rear, 2.42, tread, rise, role="Threshold")


def _ground_run(s: School, p: Part, a: Point, b: Point, count: int, seed: int) -> None:
    length, yaw = align(p, a, b)
    bay = length / count
    h = DOOR
    plinth = p
    if p.parent == s.cover:
        plinth = s.book.part(f"LowApron{seed}")
        align(plinth, a, b)
        plinth.slab((0, FLOOR + 0.628, 0.082), (length + 0.03, 0.056, 0.212), CUT, "Card", SILL)
    wall(plinth, 0, FLOOR + 0.306, 0, length, 0.611, 0.157, STONE, "Corrugated", CORE, SAND)
    wall(p, 0, FLOOR + h - 0.126, 0, length, 0.257, 0.168, PALE)
    wall(plinth, 0, FLOOR + 0.117, -0.021, length, 0.142, 0.047, s.accent, "Card", DUNE)
    for i in range(count):
        x = (i - count * 0.5 + 0.5) * bay
        glass(
            p,
            bay - 0.116,
            1.556,
            x,
            FLOOR + 1.378,
            0.059,
            seed + i,
            columns=3,
            clear=True,
            timber=PINE,
            open_height=0.755,
        )
    for j in range(count + 1):
        x = (j - count * 0.5) * bay
        toe = 0.645 if plinth != p else 0
        wall(p, x, FLOOR + (h + toe) / 2, -0.049, 0.135, h - toe, 0.234, CREAM, "Card", CORE)
    p.local()
    cx, cz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    angle = atan2(b[1] - a[1], b[0] - a[0])
    s.book.block((cx - 0.069 * sin(angle), FLOOR, cz + 0.069 * cos(angle)), length, 0.207, h, yaw)


def _floor_lights(s: School, front: float, bays: int, west: bool) -> None:
    sides = s.book.part("GroundGlass")
    facade = s.leaf("SouthCasements")
    half = s.half - 0.115
    _ground_run(s, facade, (-half, front), (-GAP, front), bays, 3)
    _ground_run(s, facade, (GAP, front), (half, front), bays, 5)
    _ground_run(s, sides, (half, front), (half, REAR), 3, 9)
    _ground_run(s, sides, (half, REAR), (GAP, REAR), bays, 12)
    _ground_run(s, sides, (-GAP, REAR), (-half, REAR), bays, 18)
    if west:
        _west_door(s, sides, half, front)
    else:
        _ground_run(s, sides, (-half, REAR), (-half, front), 3, 22)
    for edge, z, sense in ((facade, front, 1), (sides, REAR, -1)):
        edge.local((0, FLOOR, z), (0, 90 * (1 - sense), 0))
        wall(edge, 0, DOOR + 0.061, -0.066, 2 * GAP, 0.122, 0.241, s.accent, "Card", CORE)
        for sign in (-1, 1):
            x = sign * (GAP - 0.065)
            wall(edge, x, DOOR / 2, -0.073, 0.112, DOOR, 0.183, s.accent, "Card", CORE)
            wall(edge, sign * (GAP - 0.103), 1.153, 0.058, 0.064, 2.295, 0.529, PINE, "Corrugated", DUNE)
            wall(edge, sign * (GAP - 0.141), 1.386, 0.104, 0.034, 1.457, 0.404, "a2d2c9", "Cellophane", CORE, CHINA)
            grip = sign * (GAP - 0.17)
            edge.rod((grip, 0.822, 0.487), (grip, 1.161, 0.487), 0.025, GOLD, "Gold", n=7)
            s.book.block((sign * (GAP - 0.108), FLOOR, z + sense * 0.244), 0.18, 0.687, DOOR)
        edge.local()
    seams = s.book.part("SpineFerrules")
    joints = s.leaf("SpineLeaves")
    for j in range(13):
        x = (j - 6) * s.half / 6.65
        seams.rod(
            (x - 0.309, LANDING, SPINE.z),
            (x + 0.309, LANDING, SPINE.z),
            0.069,
            GOLD if j % 2 == 0 else CORE,
            "Gold",
            8,
        )
        seams.slab((x, LANDING - 0.097, 2.744), (0.269, 0.086, 0.421), CORE, "Corrugated", SILL)
        joints.slab((x + 0.204, LANDING, 2.731), (0.107, 0.061, 0.476), CUT, "Corrugated", SILL)
        joints.slab((x - 0.204, LANDING, 2.731), (0.107, 0.061, 0.476), CUT, "Corrugated", SILL)


def _west_door(s: School, p: Part, half: float, front: float) -> None:
    z = -0.389
    _ground_run(s, p, (-half, REAR), (-half, z + GAP), 1, 25)
    _ground_run(s, p, (-half, z - GAP), (-half, front), 1, 26)
    p.local((-half, FLOOR, z), (0, 90, 0))
    for sign in (-1, 1):
        wall(p, sign * (GAP - 0.047), DOOR / 2, -0.126, 0.119, DOOR, 0.277, s.accent, "Card", CORE)
        s.book.block((-half, FLOOR, z + sign * (GAP - 0.047)), 0.296, 0.125, DOOR)
        p.beam((sign * 1.234, 2.353, -0.641), (sign * 1.234, 2.081, -0.047), 0.042, s.accent)
    p.slab((0, DOOR + 0.068, -0.246), (2.864, 0.131, 0.928), PALE, "Corrugated", CORE)
    p.slab((0, DOOR + 0.081, -0.707), (2.936, 0.112, 0.08), s.accent, "Card", CORE)
    tread = SCALE["tread"]
    for i in range(2):
        rise = SCALE["step"] * (2 - i)
        p.slab(
            (0, -FLOOR + rise * 0.5 + STREET, -0.105 - tread * (i + 0.5)),
            (2.711 + i * 0.248, rise, tread),
            CUT,
            "Corrugated",
            SILL,
        )
        p.slab(
            (0, -FLOOR + STREET + rise + 0.006, -0.072 - tread * (i + 1)), (2.643 + i * 0.231, 0.011, 0.033), s.accent
        )
    p.local()
    s.book.block((-s.half - tread, STREET, z), 2.709, 2 * tread, 0.016, 90, "Ramp", rise=FLOOR - STREET)
    s.book.part("WestDoor", (-half, FLOOR, z), (0, 90, 0))


def _awning(s: School, z: float, porch: float) -> None:
    p = s.leaf("PaperMarquee")
    face = z - porch
    p.flat(
        [
            (-1.726, z + 0.153),
            (-1.726, face + 0.161),
            (-1.516, face),
            (1.516, face),
            (1.726, face + 0.161),
            (1.726, z + 0.153),
        ],
        FLOOR + DOOR + 0.098,
        0.093,
        CREAM,
        "Corrugated",
        SILL,
        PALE,
    )
    for x in (-1.28, 1.28):
        p.beam((x, LANDING + 0.194, z), (x, LANDING - 0.135, face + 0.051), 0.036, s.accent)
        p.slab((x, FLOOR + DOOR - 0.02, face + 0.178), (0.286, 0.044, 0.161), "ffe2a7", "Lamplight")
    for i in range(12):
        x = (i - 5.5) * 0.264
        p.beam((x, FLOOR + DOOR + 0.109, face + 0.023), (x, FLOOR + DOOR + 0.109, z + 0.116), 0.019, CORE)
    wall(p, 0, LANDING + 0.084, face - 0.065, 3.126, 0.437, 0.092, SAND, "Card", SILL)
    wall(p, 0, LANDING + 0.088, face - 0.076, 3.036, 0.348, 0.025, s.accent, "Card", CORE)
    for x in (-1.454, 1.454):
        p.oval((x, LANDING + 0.083, face - 0.102), 0.023, 0.023, 0.027, GOLD, "Gold", 8)
    bind_trim(p, s.book.name, LANDING, face)
    s.book.part("Sign", Vector((0, LANDING + 0.087, face - 0.135)) - SPINE, parent=s.cover)


def _flight(s: School, p: Part, x: float, base: float, sense: int) -> None:
    tread = SCALE["tread"]
    rise = PITCH / (2 * TREADS)
    width = 1.376
    for j in range(TREADS):
        front = sense * (START + j * tread)
        z = front + sense * tread / 2
        h = (j + 1) * rise
        p.slab((x, base + h / 2, z), (width, h, tread), STONE, "Corrugated", SAND)
        p.slab((x, base + h - 0.027, z - 0.014 * sense), (width + 0.044, 0.059, tread + 0.027), CUT, "Card", SHADE)
        p.slab((x, base + h + 0.009, front + 0.013 * sense), (width - 0.05, 0.012, 0.027), s.accent)
    s.book.block((x, base, 0), width + 0.048, RUN, 0.016, 0 if sense > 0 else 180, role="Ramp", rise=PITCH / 2)
    for side in (-1, 1):
        edge = x + side * (width / 2 - 0.021)
        handrail(
            p, (edge, base + rise, sense * START), (edge, base + PITCH / 2, sense * FINISH), 0.745, RAIL, s.accent
        )
        s.book.block((edge, base, 0), 0.091, RUN, PITCH / 2 + RAIL, role="Rail")
        p.beam(
            (edge, base + 0.021, sense * START),
            (edge, base + PITCH / 2 - 0.073, sense * FINISH),
            0.089,
            s.accent,
            depth=0.108,
            normal=X,
        )


def _balustrade(s: School, p: Part, a: Point, b: Point, height: float) -> None:
    handrail(p, (a[0], height, a[1]), (b[0], height, b[1]), 0.813, RAIL, s.accent)
    s.book.block(
        ((a[0] + b[0]) / 2, height, (a[1] + b[1]) / 2),
        abs(b[0] - a[0]) + 0.077,
        abs(b[1] - a[1]) + 0.077,
        RAIL + 0.061,
        role="Rail",
    )


def _staircase(s: School) -> None:
    p = s.book.part("ReturnFlights")
    x = s.stair
    depth = PLATFORM - FINISH
    left, right = x - 2.214, x + 0.722
    _flight(s, p, x - 1.49, FLOOR, 1)
    _flight(s, p, x, MID, -1)
    p.slab((x, FLOOR + PITCH / 4, 0), (1.388, PITCH / 2, RUN), STONE, "Corrugated", DUNE)
    s.book.block((x, FLOOR, 0), 1.388, RUN, PITCH / 2, role="Pavilion")
    for mid, low, z, level in (
        ((left + right) / 2, left, FINISH + depth / 2, MID),
        (x, x - 0.722, START - depth / 2, LANDING),
    ):
        h = level - FLOOR
        p.slab((mid, FLOOR + h / 2, z), (right - low, h, depth), PALE, "Corrugated", DUNE)
        s.book.block((mid, level - 0.132, z), right - low, depth, 0.132, role="Deck")
        s.book.block((mid, FLOOR, z), right - low, depth, h - 0.243, role="Wall")
        for j in range(3):
            p.slab((mid, level + 0.007, z + (j - 1) * 0.293), (right - low - 0.145, 0.014, 0.034), s.accent)
        sign = 1 if z > 0 else -1
        for side in (low, right):
            _balustrade(s, p, (side, sign * FINISH), (side, sign * PLATFORM), level)
        _balustrade(s, p, (low, sign * PLATFORM), (right, sign * PLATFORM), level)
    # The inner partition encloses the underside of the upper landing without blocking the lower flight.
    p.local((x - 0.731, FLOOR, (START - PLATFORM) / 2), (0, 90, 0))
    for i in range(6):
        wall(p, 0, 0.192 + i * 0.351, -0.019, depth - 0.031, 0.294, 0.05, s.accent, "Card", SILL)
        wall(p, -0.238, 0.192 + i * 0.351, -0.039, 0.192, 0.119, 0.023, PALE, "Stationery", SAND)
        p.oval((0.062, 0.192 + i * 0.351, -0.067), 0.037, 0.037, 0.047, GOLD, "Gold", 7)
    p.local()
    cap = s.leaf("GalleryCeiling")
    cap.slab(
        ((-s.half + s.cut) * 0.5, LANDING - 0.061, 0),
        (s.half + s.cut, 0.122, 2 * REAR + 0.022),
        PALE,
        "Corrugated",
        SILL,
        CREAM,
    )
    for side in (-1, 1):
        cap.slab(
            ((s.half + s.cut) * 0.5, LANDING - 0.061, side * (REAR - 0.117)),
            (s.half - s.cut, 0.122, 0.234),
            PALE,
            "Corrugated",
            SILL,
            CREAM,
        )
    cap.slab((s.half - 0.094, LANDING - 0.061, 0), (0.188, 0.122, 4.781), PALE, "Corrugated", SILL)
    cap.slab(
        (x - 1.514, LANDING - 0.061, (START - 2.386) / 2),
        (1.571, 0.122, START + 2.386),
        PALE,
        "Corrugated",
        SILL,
        CREAM,
    )
    for dx in (-s.half + 0.35, s.cut - 0.11):
        cap.slab((dx, LANDING - 0.152, 0), (0.128, 0.053, 5.251), STONE, "Card", DUNE)


def align(p: Part, a: Point, b: Point) -> tuple[float, float]:
    dx, dz = b[0] - a[0], b[1] - a[1]
    yaw = -degrees(atan2(dz, dx))
    p.local(((a[0] + b[0]) * 0.5, 0, (a[1] + b[1]) * 0.5), (0, yaw, 0))
    return (dx * dx + dz * dz) ** 0.5, yaw


def clerestory(
    p: Part,
    x: float,
    y: float,
    z: float,
    width: float,
    height: float,
    seed: int,
    *,
    divisions: int = 3,
    frame: str = NIGHT,
    cross: float = 0.687,
) -> None:
    """Put a folded reveal around a single waxed pane and its transom."""
    if width <= 0.11 or height <= 0.15:
        raise ValueError(f"Uncuttable clerestory {width} by {height}")
    tone = WINDOWS[seed % len(WINDOWS)]
    wall(p, x, y, z + 0.071, width, height, 0.063, tone, "Window" if seed % 5 in (0, 3) else "Card", frame, POWDER)
    lo = x - width / 2
    head = y + height / 2
    if seed % 4 != 2:
        q = min(width * 0.83, height * 0.55)
        p.face(
            [
                (lo + 0.041, head - 0.028, z + 0.062),
                (lo + q * 0.39, head - 0.028, z + 0.062),
                (lo + q * 0.98, head - height * 0.47, z + 0.062),
                (lo + q * 0.691, head - height * 0.47, z + 0.062),
            ],
            tint(tone, 0.158),
        )
    for j in range(divisions + 1):
        u = lo + width * j / divisions
        p.slab((u, y, z + 0.014), (0.045, height + 0.015, 0.128), frame)
    for u in (-1, 1):
        p.slab((x, y + u * height / 2, z + 0.007), (width + 0.061, 0.052, 0.141), frame)
    if cross:
        p.slab((x, y + (cross - 0.5) * height, z + 0.006), (width, 0.034, 0.117), frame)
    p.slab((x, y - height / 2 - 0.059, z - 0.019), (width + 0.099, 0.067, 0.283), CUT, "Card", SILL)


def ribbon(
    p: Part,
    a: Point,
    b: Point,
    base: float,
    count: int,
    seed: int,
    *,
    height: float = PITCH,
    sill: float = 0.682,
    head: float = 0.389,
    posts: float = 0.162,
    depth: float = 0.207,
    sections: int = 3,
    tone: str = CREAM,
    frame: str = NIGHT,
    shade: str = SILL,
    trim: bool = True,
) -> None:
    length, _ = align(p, a, b)
    w = length / count
    y = base + height
    wall(p, 0, base + sill / 2, 0, length, sill, depth, tone, "Corrugated", SILL)
    wall(p, 0, y - head / 2, 0.002, length, head, depth, tone, "Card", SAND)
    for i in range(count):
        x = (i + 0.5 - count / 2) * w
        clerestory(
            p,
            x,
            (base + sill + y - head) / 2,
            0.046,
            w - posts - 0.042,
            height - sill - head,
            seed + i * 3,
            divisions=sections,
            frame=frame,
        )
    for i in range(count + 1):
        x = (i - count / 2) * w
        wall(p, x, base + height / 2, -0.015, posts, height - 0.016, depth + 0.018, tone, "Card", CORE)
    if trim:
        p.slab((0, base + 0.094, -0.066), (length + 0.011, 0.076, 0.189), tone, "Card", shade)
        p.slab((0, y - 0.078, -0.064), (length + 0.056, 0.104, 0.291), tone, "Corrugated", SILL)
    p.local()


def slits(
    p: Part,
    a: Point,
    b: Point,
    base: float,
    count: int,
    seed: int,
    *,
    width: float = 0.276,
    height: float = 1.375,
    tone: str = STONE,
    panels: int = 4,
) -> None:
    length, _ = align(p, a, b)
    wall(p, 0, base + PITCH * 0.5, 0.035, length, PITCH, 0.183, tone, "Corrugated", CORE)
    for end in (-1, 1):
        p.slab((end * (length / 2 - 0.013), base + PITCH / 2, 0.072), (0.087, PITCH, 0.205), tone, "Card", DUNE)
    for k in range(panels):
        y = base + (k + 0.5) * PITCH / panels
        p.slab((0, y, 0.023), (length, 0.015, 0.019), DUNE)
    for k in range(count):
        x = (k - (count - 1) / 2) * length / (count + 0.44)
        clerestory(p, x, base + PITCH / 2, -0.131, width, height, seed + k, divisions=1, cross=0.593)
    p.local()


def hem(p: Part, outline: Outline, y: float, width: float = 0.092, tone: str = DUNE, height: float = 0.186) -> None:
    for a, b in zip(outline, (*outline[1:], outline[0])):
        length, _ = align(p, a, b)
        p.slab((0, y + height / 2, 0), (length, height, width), tone, "Corrugated", CORE)
        p.slab((0, y + height + 0.019, 0), (length + 0.028, 0.043, width + 0.042), CREAM, "Card", SILL)
    p.local()


def roof(
    p: Part, outline: Outline, height: float, *, surface: str = "536875", trim: str = PALE, coping: bool = True
) -> None:
    p.flat(outline, height + 0.009, 0.168, trim, "Corrugated", SILL, CREAM)
    p.flat(outline, height + 0.047, 0.043, surface, "Kraft", DUNE)
    if coping:
        hem(p, outline, height + 0.048, tone=trim)


def curve(cx: float, cz: float, rx: float, rz: float, start: float, finish: float, steps: int) -> list[Point]:
    return [(v.x, v.z) for v in arc((cx, 0, cz), rx, steps, start, finish, depth=rz)]


def glass_drum(
    p: Part, run: Outline, y: float, *, tone: str, seed: int, low: float = 0.451, high: float = 0.344
) -> None:
    for i, (a, b) in enumerate(itertools.pairwise(run)):
        width, _ = align(p, a, b)
        wall(p, 0, y + low / 2, -0.046, width + 0.061, low, 0.224, tone, "Card", SILL)
        wall(p, 0, y + PITCH - high / 2, -0.051, width + 0.061, high, 0.23, tone, "Card", SILL)
        clerestory(
            p,
            0,
            y + (low + PITCH - high) / 2,
            0.009,
            width - 0.043,
            PITCH - low - high,
            seed + i,
            divisions=1,
            frame=PINE,
        )
        p.slab((0, y + PITCH - 0.08, -0.128), (width + 0.103, 0.068, 0.201), CREAM, "Card", SILL)
    p.local()


def grille(p: Part, x: float, z: float, y: float, width: float, depth: float, count: int, tone: str = CHINA) -> None:
    p.slab((x, y + 0.128, z), (width, 0.241, depth), PINE, "Corrugated", STONE)
    for j in range(count):
        loc = z + depth * ((j + 0.5) / count - 0.5)
        p.panel(
            [
                (x - width / 2, y + 0.249, loc - 0.071),
                (x + width / 2, y + 0.249, loc - 0.071),
                (x + width / 2, y + 0.39, loc + 0.046),
                (x - width / 2, y + 0.39, loc + 0.046),
            ],
            (0, -0.039, 0),
            tone,
            "Card",
            SILL,
        )


def beam_row(
    p: Part, y: float, x: float, z: float, width: float, depth: float, count: int, color: str = STONE
) -> None:
    for i in range(count):
        u = x + width * (i / (count - 1) - 0.5)
        p.slab((u, y, z), (0.107, 0.114, depth), color, "Corrugated", SILL)
    for sign in (-1, 1):
        p.slab((x, y - 0.089, z + sign * depth * 0.43), (width + 0.175, 0.097, 0.115), CREAM, "Card", CORE)
