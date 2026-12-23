"""A terraced outpatient building with a chamfered day room and a low dispensary."""
from __future__ import annotations

from math import cos, sin, tau

from craft import (
    Book, Part, P, Vector, Y, Z, CORE, CREAM, CUT, GOLD, MINT, NAVY, PALE, TEAL, bezier,
)
from joinery import column, wall
from north_stock import (
    AQUA, CHAIR, DESK, MOSS, OAK, OPEN, ROOF, SLATE, STOREY, WARM, WINE, Site, cover, deck,
    edge_block, leaf_door, nameplate, pot, rails, ribbon, roof_vent, room_shell, sash, skylight,
    span, spine, stairs, tiles, trim_line,
)

_CELADON = "b2d7c6"
_JADE = "397b73"
_PINE = "215761"
_MILK = "f4f7ec"
_EDGE = 6.216
_NORTH = 3.301
_TOP = 2.979
_CORNERS = [(-_EDGE, -2.721), (-5.546, -3.307), (-2.419, -3.307), (-1.706, -2.68),
            (-OPEN*.5, -2.68), (OPEN*.5, -2.68), (3.579, -2.68), (4.004, -3.094),
            (5.453, -3.094), (_EDGE, -2.419)]


def _pulse(p: Part, at: P, r: float) -> None:
    q = Vector(at)
    left = [(0, -.419), (-.504, .023), (-.561, .192), (-.44, .421), (-.204, .471), (0, .319)]
    for s, fill in ((-1, "e85b4b"), (1, "c83735")):
        p.panel([q+Vector((s*x*r, y*r, -.041 if x == 0 else 0)) for x, y in left],
                (0, 0, .057), fill, "Origami", CORE)
    path = ((-.437, .096), (-.226, .096), (-.115, .227), (.043, -.125),
            (.126, .163), (.212, .096), (.446, .096))
    p.stroke([q+Vector((x*r, y*r, -.073)) for x, y in path], .031*r, CREAM)


def _foundation(book: Book, site: Site, lid: Part) -> None:
    p = book.part("PorcelainFloor")
    y = site.floor
    outline = [*_CORNERS, (_EDGE, _NORTH), (-_EDGE, _NORTH)]
    deck(book, p, outline, y, "ebe6cf", [(-_EDGE, -2.419, _EDGE, _NORTH),
         (-_EDGE, -2.676, 5.861, -2.417), (-5.842, -3.298, -2.269, -2.671),
         (3.924, -3.081, 5.671, -2.671)])
    tiles(p, (-6.07, -2.407, 6.08, 3.221), y, "c3c6b0", .583)
    stairs(book, p, (0, site.door[2]), y, 3.122, trim=_JADE)
    stairs(book, p, (0, _NORTH), y, 2.528, rear=True, trim=_JADE)
    for i in range(7):
        z = -2.297+i*.739
        p.slab((-.637, y+.008, z), (.038, .009, .488), _JADE)
    p = book.part("WardBackAndReturns")
    room_shell(book, p, _EDGE, _NORTH, y, _TOP, dye=_MILK, rim=_PINE)
    for a, b in (((-_EDGE, _NORTH), _CORNERS[0]), (_CORNERS[-1], (_EDGE, _NORTH))):
        ribbon(p, a, b, y, _TOP, 7, 3, low=.956, upper=.312, face=_MILK,
               rim=_JADE, clear=True, band=_CELADON)
        edge_block(book, a, b, y, _TOP)
    front = book.part("OutpatientFacade", parent=lid)
    for j, (a, b) in enumerate(zip(_CORNERS, _CORNERS[1:])):
        if j == 4:
            continue
        width, _ = span(p, a, b, y)
        sill = .763 if j in (0, 1, 2) else .479
        wall(p, 0, sill*.5, -.091, width+.004, sill, .189, _MILK)
        p.slab((0, .119, -.011), (width+.009, .193, .203), _CELADON, "Card", _JADE)
        p.slab((0, sill+.016, -.012), (width+.011, .076, .282), CUT, "Card", WARM)
        span(front, a, b, y)
        sash(front, width, sill+.036, _TOP-.289, .006, max(1, round(width/.849)),
             j+4, rim=_PINE, clear=True)
        wall(front, 0, _TOP-.141, -.053, width+.002, .286, .149, _MILK)
        edge_block(book, a, b, y, _TOP)
    p.local()
    front.local()
    for i in (0, 1, 2, 3, 6, 7, 8, 9):
        x, z = _CORNERS[i]
        h = .763 if i < 4 else .479
        p.rod((x, y, z), (x, y+h+.024, z), .112, _MILK, n=8)
        p.disc((x, y+h+.057, z), .149, .062, CUT, n=8, edge=WARM)
    leaf_door(front, site.door, _TOP, trim=_JADE)
    for side in (-1, 1):
        x = 1.896*side
        column(front, (x, y, -3.009), 2.599, .217, _MILK)
        p.slab((x, y+.17, -3.009), (.342, .34, .341), _JADE)
        book.block((x, y, -3.009), .331, .336, 2.635, role="Trunk")
        p.slab((x, y-.032, -2.934), (.477, .098, .706), WARM, "Card", OAK)
    canopy = [(-2.171, -2.18), (-2.171, -3.263), (-1.937, -3.556),
              (1.937, -3.556), (2.171, -3.263), (2.171, -2.18)]
    front.flat(canopy, y+2.989, .439, _MILK, "Card", _JADE, PALE)
    trim_line(front, canopy, y+2.542, CORE, .059)
    nameplate(book, site, _PINE, parent=lid, h=.535)
    for x in (-1.286, 0, 1.286):
        front.disc((x, y+2.551, -3.158), .101, .049, "ffffc4", "Lamplight", 9)
    front.flat(outline, y+_TOP+.062, .118, MINT, "Corrugated", WARM, CUT)
    for x in (3.949, 4.801, 5.504):
        front.slab((x, y+2.243, -3.117), (.071, 1.048, .215), _MILK)
    for i in range(5):
        front.slab((-3.959, y+2.51+i*.075, -3.39), (3.137, .033, .208), _JADE)


def _upper(book: Book, site: Site, lid: Part) -> None:
    p = book.part("CeladonRibbonWard", parent=lid)
    low = site.floor+_TOP
    for i in range(site.floors-1):
        y = low+i*STOREY
        x1, x2 = -3.458+.122*i, 5.987-.121*i
        z = -2.507+.241*i
        ring = [(x1, z), (3.398, z), (4.034, z-.527), (5.196, z-.527),
                (x2, z+.193), (x2, _NORTH-.103), (x1, _NORTH-.103)]
        p.flat(ring, y+.079, .14, _MILK, "Card", CORE)
        for j, (a, b) in enumerate(zip(ring, [*ring[1:], ring[0]])):
            n = (8, 1, 2, 1, 6, 11, 5)[j]
            ribbon(p, a, b, y, STOREY, n, 17*i+j, low=.71, upper=.361,
                   face=_MILK, rim=_PINE, band=_CELADON)
        trim_line(p, [*ring, ring[0]], y+.476, _JADE, .093)
        for x in (-3.266+.123*i, .192, 3.358):
            p.slab((x, y+STOREY*.5, z-.048), (.124, STOREY, .283), _MILK, "Card", WARM)
        for x in (-2.705, .481, 3.517):
            p.slab((x, y+STOREY*.5, _NORTH-.061), (.179, STOREY, .208), _MILK, "Card", CORE)
        for x in (x1, x2):
            for z0 in (1.17, 1.682, 2.196):
                p.slab((x, y+.41, z0), (.503, .32, .469), _JADE, "Punched", _PINE)
                p.slab((x, y+.597, z0), (.533, .069, .478), CUT)
        p.slab((.342, y+2.137, z-.193), (6.021, .079, .521), PALE, "Card", WARM)
        for j in range(12):
            x = -2.441+.489*j
            p.beam((x, y+2.052, z-.014), (x, y+2.114, z-.419), .049, _JADE)
    top = low+(site.floors-1)*STOREY
    roof = book.part("RoofGardenAndWells", parent=lid)
    roof.flat(ring, top+.081, .141, ROOF, "Corrugated", CORE, WARM)
    trim_line(roof, [*ring, ring[0]], top+.116, _MILK, .244)
    roof.slab((1.352, top+.241, _NORTH-.122), (8.859, .253, .126), _CELADON)
    roof.slab((.859, top+.347, 1.181), (2.382, .519, 1.806), _MILK, "Kraft", _CELADON)
    roof.slab((.859, top+.654, 1.181), (2.586, .165, 2.064), PALE, "Card", CORE)
    for x in (3.621, 4.752):
        roof_vent(roof, (x, top+.082, 1.244), .887, 1.276)
    skylight(roof, (-1.792, top+.038, 1.011), 1.341, 3.07, .539, 4)
    for j in range(2):
        roof.rod((-.018+.627*j, top+.662, 1.113), (-.018+.627*j, top+1.075, 1.113),
                 .205, _JADE, n=10, top=.212)
        roof.disc((-.018+.627*j, top+1.116, 1.113), .25, .063, CUT, n=10, edge=CORE)
    _health_beacon(book, lid, low, top)
    _dispensary_roof(book, lid, low)


def _health_beacon(book: Book, lid: Part, low: float, top: float) -> None:
    p = book.part("FoldingHeartBeacon", parent=lid)
    x, z = -1.701, -2.604
    p.slab((x, (top+low)*.5, z+.328), (1.74, top-low+.024, .722), _JADE, "Card", _PINE)
    for dx in (-.894, .894):
        p.slab((x+dx, (top+low)*.5+.203, z+.201), (.174, top-low+.437, 1.063), _MILK, "Card", CORE)
    for i in range(3):
        y = low+i*STOREY
        p.local((x, 0, z-.075))
        sash(p, 1.611, y+.119, y+STOREY-.029, 0, 3, 6, rim=_CELADON, clear=True)
        p.slab((0, y+.066, .029), (1.719, .144, .164), _JADE)
    p.local()
    p.slab((x, top-.316, z-.226), (1.714, 1.413, .21), CUT, "Card", WARM)
    _pulse(p, (x, top-.367, z-.386), 1.133)
    p.slab((x, top+.454, z+.283), (2.197, .158, 1.513), CREAM, "Card", CORE)
    # A clock in the upstairs corridor faces the rear walk.
    p.local((1.362, top-1.379, _NORTH+.029), (0, 180, 0))
    p.oval((0, 0, -.028), .656, .656, .126, _PINE, n=24, edge=GOLD)
    p.oval((0, 0, -.051), .571, .571, .052, CUT, n=24)
    for j in range(12):
        t = j*tau/12
        p.beam((.451*sin(t), .451*cos(t), -.066), (.522*sin(t), .522*cos(t), -.066), .037, _PINE)
    p.stroke([(.114, .276, -.094), (0, 0, -.094), (.322, -.203, -.094)], .046, WINE)
    p.oval((0, 0, -.119), .056, .056, .042, GOLD, "Gold", 8)


def _dispensary_roof(book: Book, lid: Part, low: float) -> None:
    p = book.part("DispensaryTerrace", parent=lid)
    edge = [(-6.138, 3.14), (-6.138, -2.675), (-5.48, -3.211), (-3.356, -3.211)]
    for a, b in zip(edge, edge[1:]):
        rails(p, (a[0], low+.046, a[1]), (b[0], low+.046, b[1]), color=_PINE)
    p.slab((-4.868, low+.069, .124), (2.518, .094, 5.491), _MILK, "Kraft", WARM)
    for j in range(5):
        pot(p, (-5.669, low+.117, -2.157+j*.982), .919, _JADE)
    skylight(p, (-4.275, low+.127, .835), .842, 3.011, .419, 3)
    roof_vent(p, (-4.275, low+.128, -1.654), .822, 1.031)


def _dispensary(book: Book, y: float) -> None:
    p = book.part("MedicineDrawers", (-3.871, y, 2.897))
    p.slab((0, 1.064, .123), (4.173, 2.127, .316), _JADE, "Kraft", _PINE)
    for row in range(5):
        yy = .219+row*.412
        p.slab((0, yy, -.037), (4.248, .071, .552), PALE, "Card", WARM)
        for j in range(9):
            x = (j-4)*.452
            if row < 2:
                wall(p, x, yy+.189, -.331, .412, .316, .293, _MILK, "Card", CORE)
                wall(p, x, yy+.194, -.349, .173, .049, .031, _JADE)
            else:
                c = (_JADE, OAK, SLATE, WINE, TEAL)[(row*2+j)%5]
                p.rod((x, yy+.04, -.156), (x, yy+.273, -.156), .097, c, n=7, top=.091)
                p.disc((x, yy+.317, -.156), .098, .062, CUT, n=7)
                wall(p, x, yy+.173, -.259, .151, .089, .052, PALE, "Stationery", CORE)
    for s in (-1, 1):
        p.slab((s*2.091, 1.185, -.031), (.116, 2.359, .571), _JADE)
    book.block((-3.871, y, 2.872), 4.304, .59, 2.39)
    p = book.part("PrescriptionCounter", (-3.814, y, 1.299))
    p.slab((0, .462, 0), (4.124, .924, .581), _CELADON, "Corrugated", _JADE)
    p.slab((0, .931, 0), (4.276, .108, .736), _MILK, "Card", WARM)
    for x in (-1.952, .224, 1.952):
        p.slab((x, 1.611, 0), (.061, 1.324, .091), _JADE)
    p.slab((0, 2.191, .026), (4.037, .217, .113), _JADE)
    for x in (-.861, 1.064):
        p.slab((x, 1.791, .048), (1.781, .621, .018), AQUA, "Cellophane")
        p.oval((x, 2.186, -.079), .078, .078, .036, GOLD, "Gold", 9)
    for j in range(4):
        x = -1.693+j*.219
        p.slab((x, 1.116, .036), (.166, .257, .196), PALE, "Stationery", WARM)
        p.slab((x, 1.142, .031), (.176, .048, .198), MOSS)
    p.slab((.919, .992, -.119), (.614, .035, .343), WARM, "Kraft", CORE)
    p.slab((.901, 1.025, -.088), (.394, .053, .158), PALE, "Stationery", CORE)
    p.rod((1.612, .979, .013), (1.612, 1.086, .013), .098, GOLD, "Gold", 9, .047)
    p.rod((1.612, 1.066, .013), (1.612, 1.119, .013), .027, SLATE, n=7)
    book.block((-3.814, y, 1.299), 4.208, .684, 2.313)


def _seats(book: Book, at: P, count: int, yaw: float) -> None:
    p = book.part("DayroomSeats" if not yaw else "WaitingSeats", at, (0, yaw, 0))
    for s in (-1, 1):
        x = s*(count-1)*.354
        p.slab((x, CHAIR*.41, 0), (.073, CHAIR*.785, .293), _PINE)
        p.slab((x, .046, 0), (.138, .091, .589), SLATE)
    p.slab((0, CHAIR-.092, 0), (count*.721, .126, .166), _PINE)
    for j in range(count):
        x = (j-(count-1)*.5)*.731
        p.slab((x, CHAIR-.041, 0), (.647, .082, .48), _CELADON, "Card", _JADE)
        p.cut([(x-.317, CHAIR), (x+.317, CHAIR), (x+.314, CHAIR+.435),
               (x+.241, CHAIR+.518), (x-.241, CHAIR+.518), (x-.317, CHAIR+.449)],
              .192, .079, TEAL, "Card", MINT, _JADE)
        for i in range(3):
            p.slab((x, CHAIR+.258+i*.064, .187), (.46, .018, .014), AQUA)
        p.stroke([(x-.352, CHAIR-.077, -.102), (x-.352, CHAIR+.153, -.116),
                  (x-.352, CHAIR+.153, .248)], .037, _PINE)
    book.block(at, count*.725, .493, CHAIR, yaw, "Seat")
    q = Vector(at)+Z*(.239 if yaw == 0 else -.239)+Y*CHAIR
    book.block(q, count*.721, .08, .507, yaw, "Rail")


def _cot(book: Book, y: float) -> None:
    p = book.part("RecoveryCot", (4.393, y, 2.049))
    for x in (-.889, .889):
        for z in (-.356, .356):
            p.oval((x, .096, z-.027), .096, .096, .059, _PINE, n=8)
            p.slab((x, .354, z), (.063, .481, .073), SLATE)
        p.stroke([(x, .437, -.39), (x, 1.043, -.39), (x, 1.043, .39), (x, .437, .39)], .05, _JADE)
    p.slab((0, .604, 0), (1.929, .111, .792), _PINE)
    p.slab((0, .721, 0), (1.724, .174, .713), CREAM, "Card", WARM)
    p.slab((-.219, .837, 0), (1.303, .096, .703), _CELADON, "Washi", _JADE)
    p.slab((.578, .859, 0), (.379, .133, .528), CUT, "Card", PALE)
    for x in (-.619, -.558):
        p.slab((x, .887, 0), (.027, .018, .699), TEAL)
    book.block((4.393, y, 2.049), 1.924, .864, .887, role="Table")
    p = book.part("PleatedPrivacy", (5.557, y, 1.469))
    for z in (-.409, 1.316):
        p.rod((0, 0, z), (0, 2.319, z), .034, _JADE, n=7)
        p.disc((0, .067, z), .117, .067, SLATE, n=9)
    p.beam((0, 2.304, -.409), (0, 2.304, 1.316), .052, _JADE)
    for i in range(12):
        x = .056*(1 if i%2 == 0 else -1)
        a, b = -.374+i*.127, -.374+(i+1)*.127
        p.panel([(x, .431, a), (x, 2.241, a), (-x, 2.241, b), (-x, .431, b)],
                (.018, 0, 0), _CELADON if i%2 else AQUA, "Washi", CUT)
    book.block((5.556, y, 1.917), .154, 1.793, 2.321)


def _instrument(book: Book, y: float) -> None:
    q = Vector((1.903, y, .897))
    p = book.part("TriageDesk", q)
    p.slab((0, DESK*.46, 0), (1.444, DESK*.912, .646), _CELADON, "Corrugated", _JADE)
    p.slab((0, DESK-.03, 0), (1.565, .101, .749), PALE, "Card", WARM)
    p.slab((0, DESK+.606, .214), (1.161, 1.154, .103), _PINE, "Card", MOSS)
    p.slab((0, DESK+.619, .152), (1.034, 1.034, .074), PALE, "Card", WARM)
    p.rod((0, DESK+1.076, .106), (0, DESK+1.076, -.045), .046, GOLD, "Gold", 8)
    _pulse(p, (0, .372, -.36), .494)
    scope = book.part("Exhibit", q+Y*(DESK+1.076))
    scope.stroke([(-.174, -.015, -.029), (0, .013, -.024), (.174, -.015, -.029)],
                 .018, CORE, "Kraft")
    for s in (-1, 1):
        path = bezier((s*.176, -.013, -.066), (s*.419, .152, -.066),
                      (s*.339, -.465, -.066), (0, -.456, -.066), 10)
        scope.stroke(path, .043, TEAL)
        scope.oval((s*.173, -.013, -.098), .052, .045, .066, NAVY, n=8)
    loop = bezier((0, -.459, -.061), (-.059, -1.073, -.066),
                  (.429, -.937, -.063), (.327, -.538, -.066), 12)
    scope.stroke(loop, .047, NAVY)
    scope.oval((.307, -.551, -.116), .091, .091, .084, _JADE, n=12, edge=GOLD)
    scope.oval((.307, -.551, -.121), .059, .059, .029, CREAM, n=11)
    book.block(q, 1.479, .708, DESK+1.183)


def clinic(site: Site) -> Book:
    book = Book(site.id)
    y = site.floor
    pivot = (0, y+_TOP, _NORTH+.079)
    lid = cover(book, pivot)
    spine(book, pivot, _EDGE*2, _JADE)
    _foundation(book, site, lid)
    _upper(book, site, lid)
    _dispensary(book, y)
    _instrument(book, y)
    _cot(book, y)
    _seats(book, (-4.161, y, -1.743), 4, 180)
    _seats(book, (4.201, y, -.847), 3, 0)
    p = book.part("LeafyCorners")
    for x, z in ((-5.735, -.761), (5.761, -1.816), (-1.557, 2.766)):
        pot(p, (x, y, z), 1.184, _JADE)
        book.block((x, y, z), .559, .553, .486, role="Planter")
    return book
