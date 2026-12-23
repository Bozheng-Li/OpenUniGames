"""The glazed spiral on the morning side of the library."""
from __future__ import annotations

from math import cos, sin, tau

from craft import Book, Part, Vector, Y, ZERO, CORE, CREAM, CUT, GOLD, PALE, TEAL, arc, tint
from joinery import SHUTTER, arc_frame
from library import LINTEL, PARCHMENT, SILL
from north_library_panels import BIND, BRASS, CAP, FROST, INK, PAPER, PEACH, WARM
from north_stock import RAIL, RISE, STOREY

CENTRE = (5.831, 0, -4.506)
RADIUS = 1.154
_SEGMENTS = 24
_GLASS = ("7fbabd", "73afba", "6aacc1", "81bfc5")


def _stairs(stair: Part, base: float, rise: float, i: int) -> None:
    count = round(rise/RISE)
    interval = tau/count
    dy = rise/count
    start = tau*.229
    inner, outer = .229, .981
    stair.rod((0, base, 0), (0, base+rise, 0), .236, PAPER, "Card", 12)
    stair.rod((0, base+.056, 0), (0, base+.201, 0), .279, BIND, "Card", 12)
    stair.rod((0, base+rise-.08, 0), (0, base+rise, 0), .266, BRASS, "Gold", 12)
    crown = []
    knee = []
    for j in range(count):
        a, b = start+j*interval, start+(j+1)*interval
        y = base+(j+1)*dy
        v = Vector((cos(a), 0, sin(a)))
        corners = [(r*cos(t), r*sin(t)) for r, t in
                   ((inner, a-.018), (outer, a-.018), (outer, b+.017), (inner, b+.017))]
        stair.flat(corners, y, .069, PALE if j%2 else PARCHMENT, "Card", SILL, CORE)
        stair.beam(v*inner+Y*(y-.001), v*outer+Y*(y-.001), .024, BIND, normal=Y)
        p = v*.899+Y*y
        knee.append(p+Y*(RAIL*.529-dy*.32))
        crown.append(p+Y*(RAIL-dy*.32))
        if j%2 == 0:
            stair.beam(p-Y*.027, p+Y*(RAIL-dy*.32), .029, SHUTTER)
        if j%4 == i%4:
            stair.beam(v*.522+Y*(y-.05), v*.911+Y*(y-.05), .036, WARM, "Lamplight", normal=Y)
    crown.append(crown[0]+Y*rise)
    knee.append(knee[0]+Y*rise)
    stair.stroke(crown, .054, BRASS, "Gold", normal=Y)
    stair.stroke(knee, .026, SHUTTER, normal=Y)
    stair.ring((0, base+rise+.023, 0), 1.173, .184, .169, PAPER, "Card", _SEGMENTS, edge=SILL)
    stair.slab((0, base+rise-.053, .754), (.953, .11, .644), CUT, "Card", PEACH)


def _cylinder(glass: Part, start: float, height: float, n: int) -> None:
    for i in range(_SEGMENTS):
        a, b = arc(ZERO, RADIUS, 1, 360*i/_SEGMENTS, 360*(i+1)/_SEGMENTS)
        w, _ = arc_frame(glass, a+Y*start, b+Y*start)
        c = _GLASS[(3*i+n)%len(_GLASS)]
        # The back of the shaft has an opaque landing and doors into the wing.
        panel = "Cellophane" if i not in (3, 4, 5, 6, 7, 8) else ("Window" if i == 5 else "Card")
        left, right = -.5*w, .5*w
        glass.face([(left, .053, 0), (left, height-.074, 0),
                    (right, height-.074, 0), (right, .053, 0)], c, panel)
        if (i*5+n)%4 == 2:
            glass.face([(left+.022, height-.123, -.006), (.011, height-.123, -.006),
                        (right-.019, height*.76, -.006), (right-.068, height*.76, -.006)],
                       tint(c, .338), panel)
        glass.slab((left, height*.5, -.008), (.026, height-.024, .058), BIND)
        glass.slab((0, height*.569, -.011), (w+.012, .029, .041), INK)
        if not i%4:
            glass.slab((left, height*.5, -.042), (.017, height-.087, .027), CUT)
        if i in (13, 18, 22):
            glass.slab((0, height-.181, .078), (w-.039, .069, .051), WARM, "Lamplight")
            if n%2 == (i%2):
                glass.face([(left+.026, height*.593, -.004), (left+.026, height-.227, -.004),
                            (right-.026, height-.227, -.004), (right-.026, height*.593, -.004)],
                           c, "Window")
    glass.local()
    glass.ring((0, start+.134, 0), 1.201, .133, .135, FROST, "Card", _SEGMENTS, edge=PAPER)
    glass.ring((0, start+height-.011, 0), 1.197, .109, .193, CREAM, "Card", _SEGMENTS, edge=SILL)
    glass.ring((0, start+height-.172, 0), 1.208, .069, .043, TEAL, "Card", _SEGMENTS)


def _crown(p: Part) -> None:
    p.ring((0, .145, 0), 1.224, .221, .246, PAPER, "Card", _SEGMENTS, edge=CORE)
    p.ring((0, .252, 0), 1.28, .228, .139, CUT, "Card", _SEGMENTS, edge=PALE)
    for j in range(12):
        a = tau*j/12
        q = Vector((cos(a), 0, sin(a)))*1.063
        p.beam(q+Y*.219, q+Y*.723, .072, BIND)
        if not j%3:
            p.disc(q+Y*.574, .076, .092, WARM, "Lamplight", 8)
    p.ring((0, .746, 0), 1.303, .374, .138, FROST, "Corrugated", _SEGMENTS, edge=PAPER)
    p.ring((0, .801, 0), 1.316, .172, .059, CUT, "Card", _SEGMENTS, edge=BRASS)
    p.ring((0, .784, 0), .979, .087, .118, BIND, "Card", _SEGMENTS)
    p.rod((0, .771, 0), (0, .963, 0), .943, "8cc8c7", "Frost", _SEGMENTS, .343)
    for j in range(12):
        side = Vector((cos(j*tau/12), 0, sin(j*tau/12)))
        p.beam(side*.946+Y*.786, side*.334+Y*.982, .048, PALE)
    p.disc((0, .994, 0), .369, .061, CREAM, "Card", 12, edge=CORE)
    p.disc((0, 1.037, 0), .261, .046, GOLD, "Gold", 12)


def rotunda(book: Book, upper: Part) -> None:
    fixed = book.part("GroundRotunda", CENTRE)
    lower = book.part("IntroductoryTurn", CENTRE)
    glass = book.part("GlassRotunda", CENTRE, parent=upper)
    stair = book.part("SpiralStair", CENTRE, parent=upper)
    fixed.disc((0, .182, 0), 1.223, .147, PALE, "Card", _SEGMENTS, edge=CORE)
    _cylinder(fixed, .177, LINTEL-.177, 0)
    _stairs(lower, .177, LINTEL-.177, 0)
    for i in range(4):
        y = LINTEL+i*STOREY
        _cylinder(glass, y, STOREY, i+1)
        _stairs(stair, y, STOREY, i+1)
    crown = book.part("LanternRoof", Vector(CENTRE)+Y*CAP, parent=upper)
    _crown(crown)
    # Stair treads are seen through glass. The ground circle stays closed to the path.
    x, _, z = CENTRE
    book.block((x, .035, z), 2.317, 1.367, LINTEL)
    book.block((x, .035, z), 1.384, 2.322, LINTEL)
