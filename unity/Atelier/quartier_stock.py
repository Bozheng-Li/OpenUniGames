"""World-to-book registration and small print runs shared by the north plates."""
from __future__ import annotations

import json
from dataclasses import dataclass
from math import atan2, degrees, hypot
from pathlib import Path
from typing import NamedTuple

from craft import Book, Part, P, Vector, CORE, CREAM, CUT, PALE, tint, turn
from joinery import WINDOWS
from north_stock import STOREY

DATA = json.loads(Path(__file__).with_name("quartier.json").read_text())
ORIGINS = DATA["origins"]
Point = tuple[float, float]
LEVEL = .155
LINTEL = 3.038
CAP = LINTEL+STOREY*6
INK = "284a59"
MILK = "fff7e0"
BLUSH = "df9471"
PINE = "34786a"
DUSK = "49627b"
WINE = "a13639"
FROST = "c8d7d3"
MALT = "dbaf7a"


class Dress(NamedTuple):
    """Papermaker's palette. Example: DYES["Y"][0].siding."""

    siding: str
    shoulder: str
    stair: str
    rail: str
    roof: str
    plate: str


DYES = {
    "Y": (
        Dress("ffe5b6", "d9a27a", "e7bf7e", "3c7777", "537577", "9f3f39"),
        Dress("f6dbaf", "bb7253", "d48255", "326768", "9e5b44", "2e655e"),
    ),
    "J": (
        Dress("ffdda6", "dfae7c", "d5925b", "396575", "b16047", "993b33"),
        Dress("fff1ca", "e1b274", "e3aa62", "305665", "445968", "a03730"),
    ),
    "Q": (
        Dress("deceae", "ac5541", "af4b3c", "365665", "546670", "923435"),
        Dress("f1e4ce", "bf6854", "c76a4b", "31727a", "8d6555", "276471"),
        Dress("e9d3be", "a84a41", "a65440", "385f76", "3b6171", "973535"),
        Dress("ffe4bc", "b8664c", "bd5b3f", "376665", "8c5642", "295561"),
    ),
}


@dataclass(frozen=True, slots=True)
class Stamp:
    """Coordinates on one paper plate. Example: Stamp.from_index("J05").origin()."""

    key: str
    page: str
    number: int
    position: Point
    yaw: float
    width: float
    depth: float
    kind: str
    floors: int

    @classmethod
    def from_index(cls, key: str) -> Stamp:
        p = next(item for item in DATA["places"] if item["id"] == key)
        return cls(key, p["group"], p["number"], tuple(p["centre"]), p["yaw"],
                   p["width"], p["depth"], p["kind"], p["floors"])

    def origin(self, offset: P = (0, 0, 0), page: str = "") -> Vector:
        return local(page or self.page, *self.position)+turn(0, self.yaw, 0) @ Vector(offset)

    def mark(self, book: Book, at: P, w: float, d: float, h: float, role: str = "Wall") -> None:
        book.block(self.origin(at), w, d, h, self.yaw, role)

    @property
    def series(self) -> str:
        return self.key[0]

    @property
    def version(self) -> int:
        alternate = (self.number+self.number//3) % 2
        return alternate+int(self.page == "QiantangEast")*2

    @property
    def dye(self) -> Dress:
        return DYES[self.series][self.version]


STAMPS = {item["id"]: Stamp.from_index(item["id"]) for item in DATA["places"]}


def local(page: str, x: float, z: float, y: float = 0) -> Vector:
    ox, oz = ORIGINS[page]
    return Vector((x-ox, y, z-oz))


def span(a: Vector, b: Vector) -> float:
    return degrees(atan2(b.x-a.x, b.z-a.z))


def rect(p: Part, x: float, y: float, z: float, width: float, h: float, dye: str,
         stock: str = "Card") -> None:
    x0, x1 = x-width*.5, x+width*.5
    y0, y1 = y-h*.5, y+h*.5
    p.face([(x0, y0, z), (x0, y1, z), (x1, y1, z), (x1, y0, z)], dye, stock)


def pane(p: Part, x: float, sill: float, w: float, h: float, seed: int,
         rim: str = MILK, *, front: float = 0, light: bool = True, tall: bool = False) -> None:
    """Layer a shallow open-backed window on the existing render without hidden caps."""
    a, b, t = x-w*.5, x+w*.5, sill+h
    r, z, v = .069, front-.103, front-.028
    colour = WINDOWS[seed % len(WINDOWS)]
    outside = ((a, sill), (a, t), (b, t), (b, sill))
    inside = ((a+r, sill+r), (a+r, t-r), (b-r, t-r), (b-r, sill+r))
    for i in range(4):
        j = (i+1) % 4
        p.face([(*outside[i], front+.004), (*outside[j], front+.004),
                (*outside[j], z), (*outside[i], z)], CORE)
        p.face([(*outside[i], z), (*outside[j], z), (*inside[j], z), (*inside[i], z)], rim)
        p.face([(*inside[i], z), (*inside[j], z), (*inside[j], v), (*inside[i], v)], INK)
    rect(p, x, (sill+t)*.5, v, w-2*r, h-2*r, colour, "Window" if light else "Card")
    rect(p, x, (sill+t)*.5, v-.013, .049, h-2*r, rim)
    if w > 1.14 or tall:
        rect(p, x, t-.391, v-.017, w-2*r, .039, rim)
    if seed%3 == 0:
        p.face([(a+r, t-r, v-.006), (a+w*.27, t-r, v-.006), (b-r, sill+.398, v-.006),
                (b-r, sill+r, v-.006)], tint(colour, .145))
    elif seed%5 == 1:
        side = 1 if seed%2 else -1
        rect(p, x+side*w*.307, (sill+t)*.5, v-.009, w*.181, h-.174, tint(colour, .34, CUT))


def roof_box(p: Part, x: float, y: float, z: float, w: float, d: float, h: float,
             colour: str = FROST) -> None:
    p.slab((x, y+h*.5, z), (w, h, d), colour, "Card", MALT)
    p.slab((x, y+h+.054, z), (w+.136, .113, d+.113), CREAM, "Card", CORE)
    for i in range(3):
        rect(p, x, y+h*(.249+i*.233), z-d*.5-.009, w*.746, h*.113, INK)


def eaves(p: Part, w: float, d: float, y: float, pitch: float, dye: str,
          *, ribs: int = 9) -> None:
    w, d = w*.5+.223, d*.5+.28
    for s in (-1, 1):
        p.panel([(-w, y+pitch, 0), (w, y+pitch, 0), (w, y, d*s), (-w, y, d*s)],
                (0, -.152, 0), dye, "Card", MALT, CUT)
        for i in range(1, ribs):
            x = -w+i*2*w/ribs
            p.face([(x-.027, y+pitch+.009, 0), (x+.027, y+pitch+.009, 0),
                    (x+.027, y+.009, d*s), (x-.027, y+.009, d*s)][::s*-1], tint(dye, .22))
        p.slab((0, y-.077, s*d), (w*2+.047, .176, .087), PALE, "Card", CORE)
        p.panel([(s*(w-.169), y-.065, -d+.169), (s*(w-.169), y+pitch-.103, 0),
                 (s*(w-.169), y-.065, d-.169)], (-s*.109, 0, 0), MALT, "Card", PALE)
    p.slab((0, y+pitch, 0), (w*2+.112, .173, .186), CUT, "Card", CORE)
