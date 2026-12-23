"""Shared gauges and thin cardstock details for the seven street miniatures."""

from __future__ import annotations

import json
from math import cos, sin, tau
from pathlib import Path

from craft import P, Part, Vector

ATELIER = Path(__file__).resolve().parent
STUDY = ATELIER.parents[2] / "Studies" / "South" / "StreetKit"
MEASURE = json.loads((ATELIER.parent / "Assets" / "Resources" / "Measurements.json").read_text(encoding="utf8"))
CHAIR, DESK, BICYCLE = (float(MEASURE[key]) for key in ("chair", "desk", "bicycle"))
if not 0 < CHAIR < DESK < BICYCLE:
    raise ValueError("Street furniture measurements are inconsistent")

WOOD = ("7a402f", "995038", "b96135", "c98045", "e29d52", "f0bd71")
BLUE = ("0b334b", "135468", "277590", "37a3b5", "65c3c7", "abe2de")
PAPER = ("e9c991", "f5dfb9", "f9e9d0", "ffeed1", "fff8dc")
INKS = ("b23530", "294351", "146464", "337a90", "b76341")
TAB = (-0.514, 1.954, -0.188)
ANGLE = 23.0


def rect(p: Part, x: float, y: float, z: float, w: float, h: float, c: str, stock: str = "Card") -> None:
    """Small printed rectangle on a vertical face, centered at x,y."""
    a, b = w * 0.5, h * 0.5
    p.face([(x - a, y - b, z), (x - a, y + b, z), (x + a, y + b, z), (x + a, y - b, z)], c, stock)


def mat(p: Part, x: float, y: float, z: float, w: float, d: float, c: str, stock: str = "Card") -> None:
    """Small printed rectangle on a tabletop, centered at x,z."""
    a, b = w * 0.5, d * 0.5
    p.face([(x - a, y, z - b), (x - a, y, z + b), (x + a, y, z + b), (x + a, y, z - b)], c, stock)


def eye(p: Part, center: P, a: float, b: float, color: str, n: int = 10, stock: str = "Card") -> None:
    x, y, z = center
    p.face([(x + cos(i * tau / n) * a, y + sin(i * tau / n) * b, z) for i in range(n)], color, stock)


def tube(p: Part, start: P | Vector, end: P | Vector, width: float, color: str, stock: str = "Card") -> None:
    """A four-sided open-ended strut to tuck into a surrounding joint."""
    a, b = Vector(start), Vector(end)
    axis = (b - a).normalized()
    across = axis.cross(Vector((0, 0, 1)) if abs(axis.z) < 0.931 else Vector((0, 1, 0))).normalized()
    u = across * width * 0.5
    v = axis.cross(u)
    rim = [u + v, u - v, -u - v, -u + v]
    for index, d in enumerate(rim):
        e = rim[index - 1]
        p.face([a + d, b + d, b + e, a + e], color, stock)


def silhouette(p: Part, a: P | Vector, b: P | Vector, size: float, color: str, stock: str = "Card") -> None:
    """Two crossing profiles for narrow fittings in a distant cut."""
    start, end = Vector(a), Vector(b)
    axis = (end - start).normalized()
    side = axis.cross(Vector((0, 0, 1)) if abs(axis.z) < 0.931 else Vector((0, 1, 0))).normalized() * size * 0.618
    for v in (side, axis.cross(side)):
        p.face([start - v, start + v, end + v, end - v], color, stock)
