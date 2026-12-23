"""Survey and paper-cut contours for the two sunflowers north of the track."""

from __future__ import annotations

from dataclasses import dataclass
from math import cos, sin, tau

from craft import Vector
from east_binding import HEAD
from stadium import Z_HALL

RIM = HEAD + 0.183
STEEL, JEWEL, INDIGO = "456779", "1b6f84", "15344d"
BONE, SILK, STONE = "e7e7d8", "fffdf4", "d6c9b7"
MINT, CELADON, PETROL = "a4dfd3", "78c6c6", "305675"
PUMPKIN, COQUELICOT, LEMON = "fa8441", "d34a34", "ffe277"
BLADE, LINK = 0.95, 0.557
CHORD, STATIONS = 7.84, 10.23


@dataclass(frozen=True, slots=True, kw_only=True)
class Hall:
    """Define one footprint, including the physical hinge and the sliding roof track.

    Use ARENA.at(0) to find the east-facing foot of the larger facade.
    """

    name: str
    x: float
    z: float
    rx: float
    rz: float
    eave_x: float
    eave_z: float
    crown: float
    pin: float
    throw: float
    corners: float = 0

    def __post_init__(self) -> None:
        if self.pin < self.crown or self.throw < self.eave_z:
            raise ValueError("The axle must ride clear of the copper lip")
        if self.z + self.throw > 39 or not -15.1 < self.x - self.eave_x < self.x + self.eave_x < 15.3:
            raise ValueError("The pavilion has outgrown the common parvis")

    @property
    def main(self) -> bool:
        return not self.corners

    @property
    def base(self) -> Vector:
        return Vector((self.x, 0, self.z))

    @property
    def pivot(self) -> Vector:
        return Vector((0, self.pin, self.throw))

    @property
    def count(self) -> int:
        return 32 if self.main else 24

    @property
    def gates(self) -> dict[str, int]:
        offset = 2 if self.main else 0
        return {
            "South": 3 * self.count // 4,
            "East": offset,
            "North": self.count // 4,
            "West": self.count // 2 - offset,
        }

    def at(self, index: float, y: float = 0, spread: float = 0, inset: float = 0) -> Vector:
        """Trace one turn in bay units. Two half-bays meet at each crease of the crown."""
        rx = self.rx + spread * (self.eave_x - self.rx) - inset
        rz = self.rz + spread * (self.eave_z - self.rz) - inset
        if self.main:
            a = tau * index / self.count
            return Vector((rx * cos(a), y, rz * sin(a)))
        # For the smaller hall use straight lights and real quarter-circles at all four corners.
        t = index % 24
        east = 1 if t <= 6 or t >= 18 else -1
        north = 1 if t <= 12 else -1
        t = min(t, 24 - t)
        t = min(t, 12 - t)
        r = self.corners + spread * 0.61 - inset
        if t <= 2:
            x, z = rx, (rz - r) * t * 0.5
        elif t >= 4:
            x, z = (rx - r) * (6 - t) * 0.5, rz
        else:
            a = (t - 2) * tau / 8
            x, z = rx - r + r * cos(a), rz - r + r * sin(a)
        return Vector((x * east, y, z * north))

    def contour(self, y: float, spread: float = 0, inset: float = 0) -> list[Vector]:
        return [self.at(i / 2, y, spread, inset) for i in range(self.count * 2 + 1)]


ARENA = Hall(
    name="Arena",
    x=-6.66,
    z=Z_HALL,
    rx=6.59,
    rz=6.32,
    eave_x=8.16,
    eave_z=8.02,
    crown=7.55,
    pin=8.46,
    throw=8.32,
)
PRACTICE = Hall(
    name="Practice",
    x=9,
    z=Z_HALL + 2.4,
    rx=4.85,
    rz=4.52,
    eave_x=5.90,
    eave_z=5.64,
    crown=5.26,
    pin=5.99,
    throw=6.171,
    corners=1.94,
)
