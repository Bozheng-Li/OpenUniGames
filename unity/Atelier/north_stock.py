"""Construction details shared by the seven northern books."""
from __future__ import annotations

import json
from collections.abc import Sequence
from dataclasses import dataclass
from math import atan2, cos, degrees, hypot, sin, tau
from pathlib import Path

from craft import (
    Book, Part, P, Vector, X, Y, Z, CORE, CREAM, CUT, GOLD, KRAFT, LEAF, PALE, SHADOW, TEAL,
    tint,
)
from joinery import SHUTTER, SILL, WINDOWS, wall

_FOLDER = Path(__file__).resolve().parent
_GAUGE = json.loads((_FOLDER.parent / "Assets" / "Resources" / "Measurements.json").read_text())
AVATAR, STOREY, CHAIR, DESK, RAIL, TREAD, RISE, DOOR, OPEN, PATH = (
    float(_GAUGE[key]) for key in
    ("avatar", "storey", "chair", "desk", "rail", "tread", "step", "door", "doorWidth", "path")
)
if min(CHAIR, DESK, RAIL, PATH, TREAD, RISE) <= 0 or not AVATAR < DOOR < STOREY or OPEN < AVATAR:
    raise ValueError("The paper scale cannot accommodate an open doorway")

GROUND = .029
PLAN = tuple[float, float]
BRICK = "b9563f"
SLATE = "2e546e"
AQUA = "83c6ca"
WARM = "edce9f"
TERRA = "cf8052"
ROOF = "627a85"
WINE = "8d3742"
MOSS = "3e8267"
OAK = "a66037"


@dataclass(frozen=True, slots=True, kw_only=True)
class Site:
    """Local building and path anchors in the same order as the workshop manifest.

    Example in Blender's Python console with Atelier on the module path::

        from north_stock import SITES
        print(SITES[0].door)
    """

    id: str
    width: float
    depth: float
    door: P
    approach: P
    visit: P
    sign: P
    sign_width: float
    angle: float
    floors: int

    @property
    def floor(self) -> float:
        return self.door[1]


SITES = tuple(
    Site(id=s["id"], width=s["width"], depth=s["depth"], door=tuple(s["door"]),
         approach=tuple(s["approach"]), visit=tuple(s["visit"]), sign=tuple(s["sign"]),
         sign_width=s["signWidth"], angle=s["angle"], floors=s["floors"])
    for s in json.loads((_FOLDER / "north_sites.json").read_text())
)


def cover(book: Book, hinge: P) -> Part:
    """Child geometry stays in global paper coordinates at the closed pose."""
    lid = book.part("Reveal", hinge)
    return book.part("TurningLeaf", -Vector(hinge), parent=lid)


def spine(book: Book, hinge: P, span: float, dye: str = TEAL) -> None:
    p = book.part("FoldBinding", hinge)
    p.slab((0, -.078, -.06), (span, .123, .148), dye, "Corrugated", SILL)
    for i in range(round(span / .46)):
        x = (i + .5) * span / round(span / .46) - span * .5
        p.rod((x - .153, 0, 0), (x + .153, 0, 0), .064, GOLD, "Gold", 7)
        p.beam((x, -.174, .031), (x, -.031, .031), .093, CORE, "Washi", .012)


def nameplate(book: Book, site: Site, dye: str, *, parent: Part | None = None, h: float = .59) -> None:
    q = site.sign
    if parent is not None:
        pivot = parent.parent
        book.part("Sign", Vector(q) - pivot.matrix.translation, parent=pivot)
    p = book.part("LetterpressBlank", q, parent=parent)
    w = site.sign_width + .39
    corners = [(-w/2, -h/2+.047), (-w/2+.05, -h/2), (w/2-.05, -h/2),
               (w/2, -h/2+.047), (w/2, h/2-.047), (w/2-.05, h/2),
               (-w/2+.05, h/2), (-w/2, h/2-.047)]
    p.cut(corners, .027, .102, dye, "Card", CORE, SHADOW)
    for side in (-1, 1):
        p.slab((0, side*(h*.5-.039), .024), (w-.114, .018, .012), GOLD, "Gold")
        p.oval((side*(w*.5-.092), 0, .016), .037, .037, .018, GOLD, "Gold", 8)


def stairs(book: Book, p: Part, edge: PLAN, height: float, width: float, *, rear: bool = False,
           rails: bool = True, trim: str = SLATE) -> None:
    """Anchor the highest riser to the deck edge and mirror the rear descent."""
    count = round(height / RISE)
    if count < 1:
        raise ValueError("Use a flush threshold instead of a zero-step stair")
    x, z = edge
    run = count * TREAD
    yaw = 180 if rear else 0
    sign = -1 if rear else 1
    start = Vector((x, GROUND, z - sign*run))
    p.local(start, (0, yaw, 0))
    for i in range(count):
        centre = (i+.5)*TREAD
        h = (height-GROUND)*(i+1)/count
        p.slab((0, h*.5-.021, centre), (width, h+.002, TREAD), PALE, "Kraft", SILL)
        p.slab((0, h-.018, centre-.013), (width+.02, .038, TREAD+.026), CREAM, "Card", CORE)
        p.slab((0, h+.004, centre-TREAD*.33), (width-.032, .008, .027), trim)
    book.block((x, GROUND, z-sign*run*.5), width, run+.012, .012, yaw, "Ramp", rise=height-GROUND)
    if rails:
        for side in (-1, 1):
            dx = side*(width*.5-.087)
            a = Vector((dx, (height-GROUND)/count, TREAD*.38))
            b = Vector((dx, height-GROUND, run-.026))
            for foot in (a, b):
                p.rod(foot, foot+Y*RAIL, .037, trim, n=6)
                p.rod(foot, foot+Y*.083, .065, CORE, n=8)
            for f, w, color in ((.44, .028, trim), (1, .052, trim), (1.03, .015, GOLD)):
                p.beam(a+Y*(RAIL*f), b+Y*(RAIL*f), w, color)
            book.block((x+dx, GROUND, z-sign*run*.5), .079, run, height+RAIL-.05, role="Rail")
    p.local()


def deck(book: Book, p: Part, outline: Sequence[PLAN], level: float, color: str,
         pads: Sequence[tuple[float, float, float, float]]) -> None:
    """A fit-to-outline paper plinth and rectangles measured from its inner corners."""
    p.flat(outline, level-.028, level-.016, SHADOW, "Corrugated", OAK)
    p.flat(outline, level, .037, color, "Card", CUT)
    for x1, z1, x2, z2 in pads:
        book.block(((x1+x2)*.5, GROUND-.015, (z1+z2)*.5), x2-x1, z2-z1, level-GROUND+.015, role="Deck")


def tiles(p: Part, rect: tuple[float, float, float, float], y: float, dye: str, size: float = .72) -> None:
    x1, z1, x2, z2 = rect
    count_x, count_z = round((x2-x1)/size), round((z2-z1)/size)
    for i in range(1, count_x):
        x = x1 + (x2-x1)*i/count_x
        p.face([(x-.006, y+.004, z1), (x-.006, y+.004, z2),
                (x+.006, y+.004, z2), (x+.006, y+.004, z1)], dye)
    for i in range(1, count_z):
        z = z1 + (z2-z1)*i/count_z
        p.face([(x1, y+.005, z-.006), (x1, y+.005, z+.006),
                (x2, y+.005, z+.006), (x2, y+.005, z-.006)], dye)


def span(p: Part, a: PLAN, b: PLAN, level: float) -> tuple[float, float]:
    dx, dz = b[0]-a[0], b[1]-a[1]
    yaw = -degrees(atan2(dz, dx))
    p.local(((a[0]+b[0])*.5, level, (a[1]+b[1])*.5), (0, yaw, 0))
    return hypot(dx, dz), yaw


def edge_block(book: Book, a: PLAN, b: PLAN, floor: float, height: float, depth: float = .136,
               role: str = "Wall") -> None:
    dx, dz = b[0]-a[0], b[1]-a[1]
    book.block(((a[0]+b[0])*.5, floor, (a[1]+b[1])*.5),
               hypot(dx, dz), depth, height, -degrees(atan2(dz, dx)), role=role)


def sash(p: Part, width: float, base: float, high: float, z: float, panes: int, seed: int = 0,
         *, rim: str = SHUTTER, clear: bool = False, transom: float = .685) -> None:
    """Economical multi-light window in a die-cut opening with reflective tissue."""
    h = high-base
    if min(h, width, panes) <= 0:
        raise ValueError("An opening has to be positive")
    for i in range(panes):
        left, right = width*(i/panes-.5), width*((i+1)/panes-.5)
        shade = (seed+i*5) % len(WINDOWS)
        c = (AQUA, "8cced4", "9dcac5")[i%3] if clear else WINDOWS[shade]
        stock = "Cellophane" if clear else ("Window" if shade in (1, 3, 5) else "Card")
        p.face([(left, base, z), (left, high, z), (right, high, z), (right, base, z)], c, stock)
        if (seed+i)%3 != 2:
            w = right-left
            p.face([(left+.055*w, high-.024, z-.007), (left+w*.34, high-.024, z-.007),
                    (left+w*.883, high-.46*h, z-.007), (left+w*.74, high-.46*h, z-.007)],
                   tint(c, .15), "Cellophane" if clear else stock)
    for i in range(panes+1):
        x = width*(i/panes-.5)
        p.slab((x, (high+base)*.5, z-.006), (.041 if 0 < i < panes else .061, h, .096),
               rim, "Card", rim)
    for y in (base, base+h*transom, high):
        p.slab((0, y, z-.013), (width+.048, .045, .097), rim)


def ribbon(p: Part, a: PLAN, b: PLAN, floor: float, height: float, lights: int, seed: int,
           *, low: float = .54, upper: float = .34, face: str = CREAM, rim: str = SHUTTER,
           clear: bool = False, band: str | None = None) -> None:
    w, _ = span(p, a, b, floor)
    wall(p, 0, low*.5, -.068, w+.012, low, .144, face)
    wall(p, 0, height-upper*.5, -.071, w+.012, upper, .148, face)
    sash(p, w, low, height-upper, .016, lights, seed, rim=rim, clear=clear)
    p.slab((0, low-.024, -.047), (w+.024, .066, .246), CUT, "Card", SILL)
    if band:
        wall(p, 0, .117, -.079, w+.008, .166, .017, band, "Card", CORE, band)
    p.local()


def leaf_door(p: Part, at: P, head: float, *, yaw: float = 0, trim: str = TEAL) -> None:
    """Open pair of pocket doors with a transom over a true void."""
    p.local(at, (0, yaw, 0))
    half = OPEN*.5
    for side in (-1, 1):
        x = (half + .049)*side
        wall(p, x, DOOR*.5, -.093, .096, DOOR, .201, trim, "Card", CORE, trim)
        p.slab((side*(half+.295), DOOR*.5, -.156), (.382, DOOR-.057, .025), AQUA, "Cellophane")
        for y in (.083, DOOR-.083):
            wall(p, side*(half+.29), y, -.183, .39, .086, .046, trim)
        a = Vector((x+side*.109, .91, -.219))
        p.stroke([a+Z*.051, a, a+Y*.49, a+Y*.49+Z*.051], .032, GOLD, "Gold")
    h = head-DOOR
    if h > .08:
        sash(p, OPEN+.13, DOOR+.026, head-.027, -.018, 3, 17, rim=trim, clear=True)
    p.slab((0, DOOR+.034, -.069), (OPEN+.264, .059, .255), trim, "Card", SILL)
    p.slab((0, .012, -.049), (OPEN+.046, .023, .227), WARM, "Punched", KRAFT)
    p.local()


def rails(p: Part, a: P, b: P, *, color: str = SLATE, height: float = RAIL, bars: int = 3) -> None:
    start, end = Vector(a), Vector(b)
    count = max(1, round((end-start).length/1.12))
    for i in range(count+1):
        q = start.lerp(end, i/count)
        p.beam(q, q+Y*height, .045, color)
    for i in range(1, bars+1):
        h = height*i/bars
        p.beam(start+Y*h, end+Y*h, .027 if i < bars else .063, color)
    p.beam(start+Y*(height+.034), end+Y*(height+.034), .017, CORE)


def pot(p: Part, at: P, size: float = 1, color: str = BRICK) -> None:
    q = Vector(at)
    p.rod(q, q+Y*.37*size, .143*size, color, "Kraft", 9, .235*size)
    p.rod(q+Y*.326*size, q+Y*.389*size, .25*size, CUT, "Card", 9)
    p.rod(q+Y*.388*size, q+Y*.401*size, .221*size, SHADOW, "Kraft", 9)
    for j in range(9):
        t = tau*j/9
        side = Vector((cos(t), 0, sin(t)))
        tip = side*(.256+.077*(j%3)) + Y*(.62+.127*(j%4))
        p.blade(q+Y*.39*size, q+tip*size, side.cross(Y)*.087*size,
                Y*.134*size, (LEAF, MOSS, "96b567")[j%3], "Leaf", j%3 == 0)


def lantern(p: Part, at: P, shade: str = WINE, cord: float = .37) -> None:
    q = Vector(at)
    p.rod(q, q-Y*cord, .017, SLATE, n=5)
    p.rod(q-Y*cord, q-Y*(cord+.216), .085, shade, n=9, top=.281)
    p.rod(q-Y*(cord+.207), q-Y*(cord+.24), .28, GOLD, "Gold", 9)
    p.rod(q-Y*(cord+.239), q-Y*(cord+.286), .229, "ffe39d", "Lamplight", 9, .113)


def roof_vent(p: Part, at: P, width: float, depth: float) -> None:
    q = Vector(at)
    p.slab(q+Y*.066, (width+.136, .117, depth+.143), SLATE, "Kraft", OAK)
    p.slab(q+Y*.326, (width, .433, depth), PALE, "Corrugated", CORE)
    for i in range(4):
        y = .194+i*.074
        for side in (-1, 1):
            p.slab(q+Y*y+Z*(side*(depth*.5+.011)), (width-.121, .034, .062), ROOF)
    p.slab(q+Y*.568, (width+.067, .079, depth+.081), CREAM, "Card", SILL)


def skylight(p: Part, at: P, width: float, depth: float, ridge: float, frames: int) -> None:
    """Fold a clear strip about a real longitudinal ridge with visible end gables."""
    q = Vector(at)
    x, z = width*.5, depth*.5
    p.slab(q+Y*.046, (width+.148, .136, depth+.123), SLATE, "Corrugated", WARM)
    for side in (-1, 1):
        a, b = q+Z*(side*z)+Y*.113, q+Y*ridge
        p.panel([a-X*x, a+X*x, b+X*x, b-X*x], (0, -.024, 0), AQUA, "Frost", CUT)
        p.beam(a-X*x, a+X*x, .057, CREAM)
        for i in range(frames+1):
            t = X*(i*width/frames-x)
            p.beam(a+t, b+t, .047, CREAM)
        p.panel([q+X*x*side+Z*z+Y*.105, q+X*x*side+Y*ridge,
                 q+X*x*side-Z*z+Y*.105], (side*.023, 0, 0), AQUA, "Cellophane")
    p.beam(q-X*x+Y*ridge, q+X*x+Y*ridge, .079, CUT)


def room_shell(book: Book, p: Part, x: float, back: float, floor: float, h: float,
               *, dye: str = CREAM, rim: str = SLATE) -> None:
    """An outward-facing rear service elevation with a usable through door."""
    for side in (-1, 1):
        a, b = max(x*side, OPEN*.5*side), min(x*side, OPEN*.5*side)
        ribbon(p, (a, back), (b, back), floor, h, round(abs(a-b)/.85), side+2,
               low=.827, clear=True, face=dye, rim=rim, band=rim)
        edge_block(book, (a, back), (b, back), floor, h)
    leaf_door(p, (0, floor, back), h, yaw=180, trim=rim)


def trim_line(p: Part, path: Sequence[PLAN], level: float, color: str, width: float = .046) -> None:
    p.stroke([(x, level, z) for x, z in path], width, color, normal=Y)
