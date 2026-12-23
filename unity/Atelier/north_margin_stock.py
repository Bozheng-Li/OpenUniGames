"""Cut, score and pin the illustrated inserts in thousandths of an album unit."""
from __future__ import annotations

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from math import cos, radians, sin

from craft import Matrix, P, Part, Vector, turn, tint

IVORY = "fff1c9"
MILK = "fffbed"
NAVY = "193451"
BLUE = "315475"
INK = "3d2a3b"
GOLD = "ffcb42"
HONEY = "ffe397"
SUN = "ef9628"
PINK = "f48984"
RED = "df392b"
RUST = "a23b30"
COCOA = "733c30"
CORE = "d39657"
OAT = "edc78a"
KRAFT = "b67448"
TEAL = "267e83"
AQUA = "56b9ae"
CYAN = "a6dfcc"
PINE = "194955"
LEAF = "72a451"
UNIT = .001
Point = tuple[float, float]
Shape = Sequence[Point]


def unit(coords: P) -> P:
    x, y, z = coords
    return x*UNIT, y*UNIT, z*UNIT


def paper(p: Part) -> Part:
    p.local(scale=(UNIT, UNIT, UNIT))
    return p


@contextmanager
def place(p: Part, x: float = 0, y: float = 0, z: float = 0, angle: float = 0,
          sx: float = 1, sy: float = 1) -> Iterator[None]:
    original = p.frame
    p.frame = original @ Matrix.Translation((x, y, -z)) @ turn(z=angle)
    p.frame = p.frame @ Matrix.Diagonal((sx, sy, 1, 1))
    try:
        yield
    finally:
        p.frame = original


def cut(p: Part, outline: Shape, q: float, ink: str, h: float = 1.1,
        *, edge: str = CORE, grade: str = "Card", rear: str | None = None) -> None:
    p.cut(outline, -q-h, h, ink, grade, edge, rear or tint(ink, .18, KRAFT))


def rect(p: Part, x: float, y: float, w: float, h: float, q: float, ink: str,
         thick: float = 1, *, edge: str = CORE, grade: str = "Card") -> None:
    cut(p, [(x, y), (x+w, y), (x+w, y+h), (x, y+h)], q, ink, thick, edge=edge, grade=grade)


def oval(p: Part, x: float, y: float, rx: float, ry: float, q: float, ink: str,
         h: float = 1.05, *, edge: str = CORE, n: int = 20, grade: str = "Card") -> None:
    p.oval((x, y, -q-h), rx, ry, h, ink, grade, n, edge)


def trace(p: Part, path: Shape, width: float, q: float, ink: str, h: float = .68,
          *, grade: str = "Card") -> None:
    points = [Vector((x, y, -q-h)) for x, y in path]
    sides = [(b-a).normalized().cross(Vector((0, 0, 1))) for a, b in zip(points, points[1:])]
    joins = [sides[0]]
    for a, b in zip(sides, sides[1:]):
        joins.append((a+b)/max(.3, 1+a.dot(b)))
    joins.append(sides[-1])
    lo = [a-v*(width*.5) for a, v in zip(points, joins, strict=True)]
    hi = [a+v*(width*.5) for a, v in zip(points, joins, strict=True)]
    p.band(lo, hi, (0, 0, h), ink, grade, tint(ink, .34, KRAFT), KRAFT)


def arc(x: float, y: float, rx: float, ry: float, start: float, end: float, n: int = 14) -> list[Point]:
    return [(x+rx*cos(t), y+ry*sin(t)) for i in range(n+1)
            for t in [radians(start+(end-start)*i/n)]]


def curve(a: Point, b: Point, c: Point, d: Point, n: int = 9) -> list[Point]:
    return [((1-t)**3*a[0]+3*t*(1-t)**2*b[0]+3*t*t*(1-t)*c[0]+t**3*d[0],
             (1-t)**3*a[1]+3*t*(1-t)**2*b[1]+3*t*t*(1-t)*c[1]+t**3*d[1])
            for t in (i/n for i in range(n+1))]


def facet(p: Part, points: Sequence[P], ink: str, h: float = 1,
          *, edge: str = CORE, grade: str = "Card") -> None:
    p.panel([(x, y, -q) for x, y, q in points], (0, 0, h), ink, grade, edge, KRAFT)


def pin(p: Part, x: float, y: float, q: float, radius: float = 12) -> None:
    oval(p, x, y, radius, radius, q, INK, 1.2, n=12)
    oval(p, x, y, radius*.74, radius*.74, q+1.15, GOLD, 1.25, n=12, grade="Gold")
    oval(p, x-radius*.19, y+radius*.17, radius*.31, radius*.26, q+2.36, MILK, .5, n=9)


def gleam(p: Part, x: float, y: float, q: float, r: float = 20, color: str = GOLD) -> None:
    shape = [(x-r*.7, y), (x-r*.2, y+r*.21), (x, y+r), (x+r*.18, y+r*.22),
             (x+r*.7, y), (x+r*.19, y-r*.2), (x, y-r), (x-r*.17, y-r*.24)]
    cut(p, shape, q, color, .75)
    cut(p, [shape[0], shape[1], shape[2], shape[6], shape[7]], q+.75, MILK, .58)


def flower(p: Part, x: float, y: float, q: float, radius: float, ink: str = MILK) -> None:
    with place(p, x, y):
        for i in range(5):
            with place(p, angle=i*72, sx=radius, sy=radius):
                cut(p, [(-.1, 0), (-.5, .59), (-.43, .86), (-.21, 1), (0, .83),
                        (.22, .97), (.4, .78), (.41, .49), (.09, 0)], q+i*.12, ink, .8)
                cut(p, [(0, 0), (.24, .52), (0, .32), (-.21, .57)], q+i*.12+.79, PINK, .42)
    oval(p, x, y, radius*.24, radius*.24, q+1.65, GOLD, .8, n=10)


def frond(p: Part, origin: Point, tip: Point, width: float, q: float, ink: str) -> None:
    x, y = origin
    u, v = tip
    a = Vector((u-x, v-y))
    b = a.normalized()
    m = (x+a.x*.58, y+a.y*.58)
    for side, pigment in [(-1, ink), (1, tint(ink, .24, PINE))]:
        offset = width*.5*side
        lobe = (m[0]-b.y*offset, m[1]+b.x*offset)
        facet(p, [(x, y, q), (*lobe, q), (*m, q+2)], pigment, .88)
        facet(p, [(u, v, q), (*lobe, q), (*m, q+2)], pigment, .88)


def perforated(p: Part, coords: Point, size: Point, q: float, color: str) -> None:
    x, y = coords
    w, h = size
    for k in range(7):
        u = x+w*(k+.5)/7
        oval(p, u, y+6, 3.1, 3.1, q, color, .46, n=8)
        oval(p, u, y+h-6, 3.1, 3.1, q, color, .46, n=8)

