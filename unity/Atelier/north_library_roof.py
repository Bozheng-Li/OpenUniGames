"""Paperboard floors, the gallery aperture and the lanterns on the roof."""
from __future__ import annotations

from math import cos, sin, tau

from craft import Book, Part, Vector, X, Y, Z, CORE, CUT, GOLD, PALE, TEAL, arc
from joinery import SHUTTER
from library import BAY, LINTEL, PARCHMENT, SILL, bend
from north_library_panels import (
    BIND, BRASS, CAP, FROST, INK, PAPER, PEACH, SURFACE, WARM, casement,
)
from north_library_stair import CENTRE
from north_stock import PLAN, RAIL, STOREY, rails, skylight


def _plan(opening: bool) -> list[PLAN]:
    court = [(j*BAY, bend(j*BAY)+.176) for j in (-6, -4, -2, 0, 2, 4)]
    arc_edge = [(v.x, v.z) for v in arc(CENTRE, 1.041, 11, 167, 13)]
    back = [(7.023, -4.191), (7.023, 4.136), (-7.024, 4.136)]
    # A true double-height void over the stairs, landing and original open book.
    gap = [(-7.024, 2.85), (-3.618, 2.85), (-3.618, -3.365), (-4.724, -3.632), (-7.024, -3.718)]
    return court+arc_edge+back+(gap if opening else [])


def floors(book: Book, upper: Part) -> None:
    under = book.part("StackSoffit", parent=upper)
    edge = book.part("UpperBalustrade", (0, LINTEL+.048, 0), parent=upper)
    for i in range(5):
        y = LINTEL+i*STOREY
        p = book.part(f"StackDeck{i+1}", parent=upper)
        profile = _plan(i == 0)
        p.flat(profile, y+.043, .129, PAPER if i != 4 else SURFACE, "Card", CORE, PALE)
        if i in (1, 2, 3):
            for x in (-4.681, -.463, 4.574):
                p.slab((x, y-STOREY*.5, .451), (.191, STOREY-.073, .231), PARCHMENT)
    for a, b in (((-6.876, 0, 2.84), (-3.623, 0, 2.84)),
                 ((-3.623, 0, 2.84), (-3.623, 0, -3.304)),
                 ((-3.623, 0, -3.304), (-4.735, 0, -3.58)),
                 ((-4.735, 0, -3.58), (-6.774, 0, -3.66))):
        rails(edge, a, b, height=RAIL, color=BIND)
        edge.beam(Vector(a)+Y*.068, Vector(b)+Y*.068, .116, BRASS)
    for z in (-2.71, -.689, 1.321, 3.317):
        left = -6.761 if z > 3 else -3.603
        under.slab(((left+6.759)*.5, LINTEL-.101, z), (6.759-left, .048, .117),
                   PALE, "Card", PEACH)
        for x in (-2.59, 0, 2.59, 5.16):
            under.slab((x, LINTEL-.127, z), (1.142, .043, .162), BIND)
            under.slab((x, LINTEL-.144, z), (1.032, .036, .191), "fff2ae", "Lamplight", GOLD)


def _vent(p: Part, x: float, z: float, size: float) -> None:
    p.local((x, CAP+.051, z), scale=(size, size, size))
    p.slab((0, .043, 0), (.945, .094, 1.049), BIND, "Card", SURFACE)
    p.slab((0, .291, 0), (.837, .423, .903), PARCHMENT, "Corrugated", CORE)
    for i in range(4):
        for side in (-1, 1):
            p.slab((0, .168+i*.079, side*.463), (.682, .043, .047), SURFACE, "Card", SHUTTER)
    p.disc((0, .536, 0), .347, .067, INK, "Punched", 16, edge=PEACH)
    for i in range(7):
        a = i*tau/7
        p.panel([(.043*cos(a), .557, .043*sin(a)),
                 (.312*cos(a+.258), .557, .312*sin(a+.258)),
                 (.293*cos(a+.529), .605, .293*sin(a+.529)),
                 (.062*cos(a+.543), .597, .062*sin(a+.543))],
                (0, -.023, 0), FROST, "Card", PAPER)
    p.disc((0, .613, 0), .104, .083, BRASS, "Gold", n=8)
    p.ring((0, .622, 0), .364, .036, .054, CUT, "Card", 16, edge=CORE)
    p.local()


def _truss(p: Part) -> None:
    # Series of raised roof lights set within a folded waterproofing kerb.
    p.slab((-.183, .129, -.035), (6.239, .174, 3.122), BIND, "Corrugated", SHUTTER)
    for i in range(5):
        x = -2.588+i*1.201
        skylight(p, (x, .193, -.041), 1.098, 2.873, .594, 3)
        for sign in (-1, 1):
            p.slab((x, .257, sign*1.428), (.983, .047, .113), WARM, "Lamplight")
    for sign in (-1, 1):
        p.slab((-.183, .228, sign*1.516-.044), (6.218, .213, .066), PEACH)
        p.slab((sign*3.064-.183, .224, -.043), (.062, .214, 3.034), PEACH)


def _window_house(p: Part, x: float, z: float) -> None:
    p.local((x, CAP+.053, z))
    p.slab((0, .472, 0), (1.912, .923, 1.377), PARCHMENT, "Card", SILL)
    p.slab((0, .95, 0), (2.134, .142, 1.565), FROST, "Card", PALE)
    p.slab((0, 1.024, 0), (2.153, .044, 1.584), CUT, "Card", CORE)
    for i in range(3):
        p.slab((-.587+i*.583, .52, -.713), (.439, .447, .117), SURFACE, "Punched", BIND)
        for j in range(4):
            p.slab((-.587+i*.583, .38+.095*j, -.773), (.461, .036, .054), FROST)
    p.local((x, CAP+.057, z+.677), (0, 180, 0))
    casement(p, 0, .253, 1.329, .519, -.128, 4, 4)
    p.local()


def _drain(p: Part, sign: int) -> None:
    q = Vector((6.577*sign, CAP+.12, 3.554))
    for i in range(3):
        p.stroke([q-Vector((1.242*sign, 0, .091*i)), q-Z*(.091*i),
                  q-Z*(.091*i+1.976), q-X*(.731*sign)-Z*(1.976+.091*i)],
                 .059, PAPER if i%2 else TEAL, normal=Y)
    p.slab(q-Z*.082, (.211, .121, .431), BIND)
    p.slab(q+Y*.069-Z*.082, (.136, .056, .351), CORE)


def roof(book: Book, upper: Part) -> None:
    p = book.part("RoofVeranda", parent=upper)
    lights = book.part("RoofLights", (0, CAP, 0), parent=upper)
    _truss(lights)
    service = book.part("RoofService", parent=upper)
    _window_house(service, -4.993, -2.861)
    _window_house(service, 4.822, -.133)
    for j in range(11):
        x = -6.613+j*1.296
        z = bend(x)+.237 if x <= 4.721 else -3.101
        p.slab((x, CAP+.067, (z+3.923)*.5), (.036, .049, 3.923-z), "798c89")
    for j in range(5):
        p.slab((0, CAP+.074, -2.932+1.582*j), (13.691, .041, .029), "869898")
    # A real parapet follows the back and side roof lines, with a narrow walk.
    for s in (-1, 1):
        x = s*6.912
        p.slab((x, CAP+.314, .274), (.184, .514, 7.694), PAPER, "Card", PEACH)
        p.slab((x, CAP+.595, .274), (.232, .065, 7.701), CUT, "Card", CORE)
        p.slab((x*.883, CAP+.117, .349), (.571, .087, 4.742), FROST, "Card", PAPER)
        for j in range(7):
            p.slab((x*.883, CAP+.168, -1.877+j*.724), (.567, .016, .026), PEACH)
        for i in range(3):
            _vent(service, s*(3.246+i*1.119), 2.816, .918)
        _drain(service, s)
        rails(p, (x, CAP+.233, -2.686), (x, CAP+.233, 3.862), color=SHUTTER, height=.771)
    p.slab((0, CAP+.322, 4.041), (13.922, .509, .132), FROST, "Card", PAPER)
    p.slab((0, CAP+.587, 4.047), (14.044, .073, .197), CUT, "Card", SILL)
    rails(p, (-6.897, CAP+.246, 4.014), (6.897, CAP+.246, 4.014), color=BIND, height=.752)
    for i in range(3):
        p.slab((0, CAP+.122, 2.092+i*.507), (3.776, .099, .432), PAPER, "Corrugated", CORE)
        for s in (-1, 1):
            p.slab((s*1.782, CAP+.173, 2.092+i*.507), (.166, .018, .359), BRASS, "Gold")
