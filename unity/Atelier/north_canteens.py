"""Two photographed dining halls, a curved lantern and an open terrace."""
from __future__ import annotations

from math import ceil, cos, pi, sin

from craft import Book, Part, Vector, Y, CORE, CREAM, CUT, GOLD, NAVY, PALE, TEAL
from joinery import SILL, wall
from north_meals import crane_game, dining, food_stall, fruit_bar, minimart, pan_tasting
from north_stock import (
    BRICK, GROUND, MOSS, OAK, OPEN, PLAN, RAIL, ROOF, SLATE, STOREY, TERRA, WARM, WINE, Site,
    cover, deck, edge_block, lantern, leaf_door, nameplate, pot, rails, ribbon, roof_vent,
    room_shell, sash, skylight, span, spine, stairs, tiles, trim_line,
)

_EDGE = 6.214
_BACK = 3.381
_FRONT = -3.416
_BOW = -1.706
_GROUND_H = 2.913
_COPPER = "be5129"
_PORCELAIN = "f1e7cd"


def _lobby(book: Book, site: Site, lid: Part, west: list[PLAN], pillar: float, color: str) -> None:
    y = site.floor
    slab = book.part("ServiceFloor")
    outline = [*west, (_BOW, _FRONT), (_EDGE, _FRONT), (_EDGE, _BACK), (-_EDGE, _BACK)]
    pads = [(-_EDGE, west[0][1], _EDGE, _BACK), (_BOW, _FRONT, _EDGE, west[0][1])]
    for (x1, z1), (x2, z2) in zip(west, west[1:]):
        n = max(1, ceil(abs(z2-z1)/.21))
        for i in range(n):
            t = (i+.5)/n
            pads.append((x1+(x2-x1)*i/n, z1+(z2-z1)*t, x1+(x2-x1)*(i+1)/n, west[0][1]+.021))
    deck(book, slab, outline, y, "f4deb5", pads)
    tiles(slab, (-6.04, -.833, 6.039, 3.216), y, "ddb889")
    tiles(slab, (-1.603, -3.379, 6.039, -.821), y, "dbb480")
    stairs(book, slab, (0, _FRONT), y, 2.871, trim=color)
    stairs(book, slab, (0, _BACK), y, 2.613, rear=True, trim=color)
    p = book.part("UprightReturn")
    room_shell(book, p, _EDGE, _BACK, y, _GROUND_H, dye=_PORCELAIN, rim=SLATE)
    a, b = (-_EDGE, _BACK), west[0]
    ribbon(p, a, b, y, _GROUND_H, 5, 12, low=.566, upper=.43, face=PALE, clear=True)
    edge_block(book, a, b, y, _GROUND_H)
    a, b = (_EDGE, site.door[2]), (_EDGE, _BACK)
    ribbon(p, a, b, y, _GROUND_H, 7, 2, low=.643, upper=.421, face=CREAM, clear=True)
    edge_block(book, a, b, y, _GROUND_H)
    for a, b in zip(west, [*west[1:], (_BOW, _FRONT)]):
        width, _ = span(p, a, b, y)
        p.slab((0, .138, 0), (width+.014, .276, .178), CUT, "Kraft", CORE)
        p.slab((0, .286, 0), (width+.017, .036, .179), SLATE)
    p.local()
    front = book.part("PocketDoorAndPortico", parent=lid)
    leaf_door(front, site.door, _GROUND_H, trim=color)
    for x1, x2, lights in ((_BOW, -OPEN*.5, 1), (OPEN*.5, _EDGE, 5)):
        a, b = (x1, site.door[2]), (x2, site.door[2])
        ribbon(front, a, b, y, _GROUND_H, lights, 6, low=.143, upper=.292,
               face=_PORCELAIN, rim=SLATE, clear=True, band=color)
        edge_block(book, a, b, y, _GROUND_H)
        p.slab(((x1+x2)*.5, y+.103, site.door[2]), (x2-x1, .206, .192), color, "Card", WARM)
    for x in (_BOW+.087, pillar, _EDGE-.107):
        front.slab((x, y+_GROUND_H*.5, _FRONT+.183), (.227, _GROUND_H, .264), CREAM, "Card", WARM)
        p.slab((x, y+.124, _FRONT+.184), (.264, .246, .301), color)
        front.slab((x, y+_GROUND_H-.21, _FRONT+.184), (.299, .211, .324), CORE)
        book.block((x, y, _FRONT+.183), .253, .303, _GROUND_H, role="Trunk")
    front.slab((2.255, y+2.755, _FRONT-.015), (7.966, .427, .226), color, "Card", CORE, PALE)
    front.slab((_EDGE+.009, y+2.753, _FRONT+.519), (.205, .431, 1.282), color, "Card", color)
    front.slab((2.261, y+2.508, _FRONT-.031), (8.024, .064, .243), GOLD, "Gold")
    for j in range(7):
        x = -1.223+j*1.127
        front.disc((x, y+2.813, -2.803), .103, .057, CUT, "Lamplight", n=8)
    nameplate(book, site, color, parent=lid, h=.528)
    for side in (-1, 1):
        at = (side*5.823, y, 1.301)
        pot(p, at, 1.073, color)
        book.block(at, .471, .471, .399, role="Planter")


def _rear(p: Part, west: list[PLAN], bottom: float, h: float, i: int, dye: str = CREAM) -> None:
    ribbon(p, (_EDGE, _BACK), (-_EDGE, _BACK), bottom, h, 14, 5+i, low=.673, upper=.523,
           face=dye, rim=SLATE, band=TERRA)
    ribbon(p, (-_EDGE, _BACK), west[0], bottom, h, 5, i, low=.727, upper=.426,
           face=dye, rim=SLATE, band=OAK)
    for x in (-_EDGE, -3.096, 0, 3.095, _EDGE):
        p.slab((x, bottom+h*.5, _BACK-.041), (.192, h, .223), CREAM, "Card", WARM)
    for s in (-1, 1):
        for j in range(2):
            z = 1.661+j*.538
            p.slab((s*(_EDGE+.081), bottom+h-.288, z), (.153, .347, .493), SLATE, "Punched")
            for k in range(3):
                p.slab((s*(_EDGE+.159), bottom+h-.387+k*.101, z), (.035, .025, .447), CORE)


def _curve() -> list[PLAN]:
    return [(-3.96 + 2.254*cos(pi+i*pi/10), -1.169+2.121*sin(pi+i*pi/10)) for i in range(11)]


def _atrium(book: Book, lid: Part, y: float, curve: list[PLAN]) -> None:
    p = book.part("CurvedDiningLantern", parent=lid)
    for j, (a, b) in enumerate(zip(curve, curve[1:])):
        ribbon(p, a, b, y, _GROUND_H, 1, j, low=.262, upper=.117,
               rim=SLATE, face=_PORCELAIN, clear=True)
        edge_block(book, a, b, y, _GROUND_H)
        for i in range(2):
            base = y+_GROUND_H+i*STOREY
            ribbon(p, a, b, base, STOREY, 1, j+i, low=.119, upper=.104,
                   face=SLATE, rim=SLATE)
        d = Vector((a[0], y, a[1]))
        p.beam(d+Y*.213, d+Y*(_GROUND_H+STOREY*2), .067, NAVY)
    arc_end = (_BOW, curve[-1][1])
    trip = (_BOW, _FRONT)
    ribbon(p, arc_end, trip, y, _GROUND_H, 2, 2, low=.278, upper=.223, clear=True)
    edge_block(book, arc_end, trip, y, _GROUND_H)
    for j in range(2):
        y0 = y+_GROUND_H+j*STOREY
        p.slab((_BOW, y0+STOREY*.5, -2.288), (.176, STOREY, 2.331), _PORCELAIN, "Card", WARM)
        p.slab((_BOW+.082, y0+.298, -2.672), (.071, .079, 1.465), TERRA)
    for h in (.263, _GROUND_H-.051, _GROUND_H+STOREY, _GROUND_H+2*STOREY):
        edge = [Vector((x, y+h, z)) for x, z in curve]
        p.stroke(edge, .093, CUT if h < 1 else SLATE, normal=Y)
    top = y+_GROUND_H+2*STOREY
    p.ring((-3.96, top+.197, -1.169), 2.357, .173, .242, CREAM, "Card", 20, 180, 360,
           ratio=.942, edge=WARM)
    for x in (-5.522, -4.406, -3.345, -2.543):
        p.slab((x, top+.403, -.438), (.142, .802, .138), CREAM)
    p.slab((-4.031, top+.756, -.432), (3.314, .166, .169), CUT, "Card", WARM)


def _shopwalk(book: Book, lid: Part, level: float, curve: list[PLAN]) -> None:
    p = book.part("CornerLoggia", parent=lid)
    plan = [*curve, (_BOW, _FRONT), (_EDGE, _FRONT), (_EDGE, _BACK), (-_EDGE, _BACK)]
    for i in range(2):
        y = level+i*STOREY
        _rear(p, curve, y, STOREY, i)
        p.flat(plan, y+.012, .113, CUT, "Card", CORE)
        ribbon(p, (_BOW, -2.003), (_EDGE-1.136, -2.003), y, STOREY, 8, i+9,
               low=.219, upper=.334, face=PALE, rim=SLATE)
        ribbon(p, (_EDGE-1.136, -2.003), (_EDGE-1.136, -.814), y, STOREY, 2, i, low=.253)
        ribbon(p, (_EDGE-1.136, -.814), (_EDGE, -.814), y, STOREY, 1, i, low=.259)
        ribbon(p, (_EDGE, -.814), (_EDGE, _BACK), y, STOREY, 5, i+5,
               low=.372, upper=.358, face=CREAM)
        for x in (_BOW+.087, 3.129, _EDGE-.107):
            p.slab((x, y+STOREY*.5, _FRONT+.183), (.258, STOREY, .289), CREAM, "Card", WARM)
        for z in (-.812, 1.247, 3.332):
            p.slab((_EDGE-.063, y+STOREY*.5, z), (.244, STOREY, .192), CUT, "Card", WARM)
        rails(p, (-1.561, y, _FRONT+.098), (_EDGE-.143, y, _FRONT+.098), bars=5)
        rails(p, (_EDGE-.127, y, _FRONT+.101), (_EDGE-.127, y, -.789), bars=5)
        p.slab((2.245, y+.099, _FRONT+.114), (7.915, .259, .201), WARM, "Card", CORE)
        for j in range(4):
            z = -2.645
            p.disc((-.673+j*1.977, y+STOREY-.096, z), .099, .043, PALE, "Lamplight", 8)
    top = level+2*STOREY
    _roof(book, lid, plan, top)
    p.slab((2.279, top-.134, _FRONT+.091), (8.053, .527, .337), CUT, "Card", "dbbb8f")
    p.slab((_EDGE-.019, top-.127, .016), (.269, .529, 6.881), CREAM, "Card", WARM)
    for j in range(15):
        p.slab((-1.442+j*.524, top-.128, _FRONT-.081), (.01, .477, .024), "ccb089")
    skylight(p, (-3.962, top+.081, -1.153), 2.692, 1.272, .447, 5)
    skylight(p, (2.026, top+.081, -.591), 3.016, 2.623, .562, 6)
    for x in (-5.029, -3.634, 4.896):
        roof_vent(p, (x, top+.091, 2.164), .911, .712)


def _roof(book: Book, lid: Part, plan: list[PLAN], top: float) -> None:
    p = book.part("FoldedRoof", parent=lid)
    p.flat(plan, top+.074, .176, ROOF, "Corrugated", SILL, PALE)
    trim_line(p, [*plan, plan[0]], top+.108, WARM, .159)
    p.slab((0, top+.217, _BACK-.016), (12.459, .283, .129), CREAM, "Card", CORE)
    for x in (-4.116, -2.051, 0, 2.061, 4.124):
        p.slab((x, top+.081, 1.432), (.021, .021, 3.621), CUT)


def _ramp(book: Book, level: float) -> None:
    p = book.part("SideRamp")
    left, joint, right = 1.472, 2.92, 6.241
    front, rear = -4.751, _FRONT
    centre = (front+rear)*.5
    deck(book, p, [(left, front), (joint, front), (joint, rear), (left, rear)],
         level, WARM, [(left, front, joint, rear)])
    p.cut([(joint, GROUND), (right, GROUND), (joint, level-.063)], front, rear-front, TERRA,
          "Kraft", OAK, BRICK)
    p.panel([(joint, level, front), (joint, level, rear), (right, GROUND+.016, rear),
             (right, GROUND+.016, front)], (0, -.074, 0), CUT, "Card", CORE, OAK)
    book.block(((right+joint)*.5, GROUND, centre), rear-front, right-joint+.019, .014, -90,
               "Ramp", rise=level-GROUND)
    for z in (front+.047, rear-.051):
        a, b = (joint, level, z), (right, GROUND, z)
        rails(p, a, b, bars=3)
        book.block(((right+joint)*.5, GROUND, z), right-joint, .088, RAIL+level, role="Rail")
    for x1, z1, x2, z2 in ((left, front, joint, front), (left, front, left, rear)):
        rails(p, (x1, level, z1), (x2, level, z2), bars=3)
        edge_block(book, (x1, z1), (x2, z2), GROUND, level+RAIL, .068, "Rail")
    for i in range(9):
        t = (i+.5)/9
        p.slab((joint+(right-joint)*t, level+(GROUND+.016-level)*t+.003, centre),
               (.026, .014, rear-front-.181), OAK)


def xingyun(site: Site) -> Book:
    book = Book(site.id)
    y, floor = site.floor+_GROUND_H, site.floor
    pivot = (0, y, _BACK+.061)
    lid = cover(book, pivot)
    spine(book, pivot, 12.372, SLATE)
    curve = _curve()
    _lobby(book, site, lid, curve, 3.129, "794632")
    _ramp(book, floor)
    _atrium(book, lid, floor, curve)
    _shopwalk(book, lid, y, curve)
    dining(book, "WindowTable", (-4.907, floor, -.163), TEAL, pedestal=True, snack=False)
    dining(book, "CornerTable", (-2.788, floor, -.812), TERRA, pedestal=True, snack=False)
    dining(book, "LunchBreak", (4.267, floor, -.546), WINE, pedestal=False, snack=False)
    food_stall(book, "CastIronCounter", (-3.866, floor, 2.631), WINE, buns=False)
    minimart(book, (4.388, floor, 2.732))
    pan_tasting(book, site)
    p = book.part("PendantTriplet", parent=lid)
    for x, z in ((-4.907, -.163), (-2.788, -.812), (4.267, -.546)):
        lantern(p, (x, y-.101, z), WINE, .417)
    return book


def _service_screen(book: Book, lid: Part, floor: float, west: list[PLAN]) -> None:
    p = book.part("FacetedDiningWing", parent=lid)
    path = [*west, (_BOW, _FRONT)]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        n = 2 if i == 1 else 1
        ribbon(p, a, b, floor, _GROUND_H, n, i, low=.354, upper=.211, face=PALE, rim=SLATE, clear=True)
        edge_block(book, a, b, floor, _GROUND_H)
    for j in range(2):
        y = floor+_GROUND_H+j*STOREY
        for i, (a, b) in enumerate(zip(west, west[1:])):
            ribbon(p, a, b, y, STOREY, 2 if i == 1 else 1, i+2+j*5, low=.273, upper=.257,
                   face=CUT, rim="45615d")
        p.slab((_BOW, y+STOREY*.5, -2.655), (.143, STOREY, 1.581), CREAM, "Card", WARM)
        trim_line(p, west, y+.037, OAK, .142)
    top = floor+_GROUND_H+2*STOREY
    trim_line(p, west, top+.131, CREAM, .266)
    for i in range(2):
        y = floor+_GROUND_H+i*STOREY
        for x in (-1.594, 1.876, _EDGE-.117):
            p.slab((x, y+STOREY*.5, _FRONT+.158), (.251, STOREY, .313), CREAM, "Card", "ebddbd")
        p.slab((_EDGE-.051, y+STOREY*.5, -1.171), (.259, STOREY, .205), PALE, "Card", WARM)
        p.slab((2.285, y+.085, _FRONT+.11), (8.002, .229, .242), WARM, "Card", CORE)
    for i in range(2):
        y = floor+_GROUND_H+i*STOREY
        _rear(p, west, y, STOREY, i, "f4dbc0")
        ribbon(p, (_EDGE, -1.157), (_EDGE, _BACK), y, STOREY, 6, i+9, low=.61,
               upper=.362, face=PALE, rim=MOSS, band=BRICK)
    y = floor+_GROUND_H
    ribbon(p, (_BOW, -3.042), (_EDGE-.164, -3.042), y, STOREY, 9, 2, low=.162, upper=.182,
           rim=SLATE, face=PALE, clear=True)
    ribbon(p, (_EDGE-.164, -3.042), (_EDGE-.164, -1.158), y, STOREY, 2, 0, low=.192,
           upper=.196, rim=SLATE, face=PALE, clear=True)
    # Deep walls behind the glass carry a printed teahouse frieze.
    wall(p, 2.197, y+1.263, -1.164, 7.667, STOREY-.037, .168, TERRA, "Kraft", WARM)
    for i in range(6):
        x = -.907+1.202*i
        p.oval((x, y+.951, -1.263), .485, .657, .106, PALE, "Card", 14, WARM)
        p.oval((x, y+1.128, -1.28), .211, .244, .041, BRICK, "Origami", 9)
        for s in (-1, 1):
            p.oval((x+s*.169, y+1.322, -1.271), .116, .092, .039, BRICK, "Origami", 7)
    for x in (.198, 2.47, 4.636):
        p.ring((x, y+2.313, -2.164), .702, .066, .113, CUT, "Lamplight", 16)
        p.rod((x, y+2.248, -2.164), (x, y+2.521, -2.164), .043, CORE, n=7)
    rails(p, (-1.553, y+.032, _FRONT+.087), (6.067, y+.032, _FRONT+.087),
          bars=4, height=.863, color=OAK)


def _terrace(book: Book, lid: Part, floor: float, west: list[PLAN]) -> None:
    plan = [*west, (_BOW, _FRONT), (_EDGE, _FRONT), (_EDGE, _BACK), (-_EDGE, _BACK)]
    p = book.part("SunTerrace", parent=lid)
    for i in range(2):
        p.flat(plan, floor+_GROUND_H+STOREY*i+.017, .142, PALE, "Card", WARM)
    level = floor+_GROUND_H+STOREY
    top = level+STOREY
    roof = [*west, (_BOW, _FRONT), (1.975, _FRONT), (1.975, -1.173),
            (_EDGE, -1.173), (_EDGE, _BACK), (-_EDGE, _BACK)]
    _roof(book, lid, roof, top)
    ribbon(p, (_BOW, -1.186), (_EDGE, -1.186), level, STOREY, 8, 3, low=.317,
           upper=.239, rim=MOSS, face=CUT)
    rails(p, (-1.593, level+.06, _FRONT+.117), (_EDGE-.097, level+.06, _FRONT+.117),
          color=SLATE, bars=5, height=.881)
    rails(p, (_EDGE-.081, level+.061, _FRONT+.127), (_EDGE-.081, level+.061, -1.144), color=SLATE, bars=5)
    p.slab((2.283, top-.126, _FRONT+.151), (8.023, .329, .263), CREAM, "Card", WARM)
    p.slab((_EDGE-.067, top-.127, -2.209), (.227, .327, 2.248), CREAM, "Card", WARM)
    p.slab((1.883, top-.051, -2.218), (.269, .213, 2.271), WARM)
    p.slab((-.029, top+.283, -3.073), (1.039, .653, .371), PALE, "Card", CUT)
    for j in range(2):
        p.oval((-.029, top+.141+j*.303, -3.271), .104, .104, .052, SLATE, n=10)
        p.oval((-.029, top+.141+j*.303, -3.28), .041, .041, .046, CORE, n=9)
    for x in (-.836, 2.357, 5.509):
        pot(p, (x, level+.019, -1.801), .847, _COPPER)
    for x in (-3.679, .396):
        skylight(p, (x, top+.069, .397), 2.422, 3.663, .411, 5)
    for x in (2.856, 4.197, 5.584):
        roof_vent(p, (x, top+.084, 1.949), .913, .791)
    p.slab((-4.101, top+.247, 2.941), (2.361, .445, 1.222), PALE, "Card", CORE)
    p.slab((-4.101, top+.488, 2.941), (2.613, .113, 1.354), CUT, "Card", WARM)
    for x in (-5.249, -2.953):
        p.slab((x, level, _BACK+.056), (.157, 5.061, .218), PALE, "Card", WARM)
    for i in range(4):
        y = level-STOREY+i*STOREY*.5
        a = Vector((-5.136 if i%2 == 0 else -3.071, y, _BACK+.138))
        b = Vector((-3.071 if i%2 == 0 else -5.136, y+STOREY*.5, _BACK+.138))
        p.beam(a, b, .086, _COPPER, depth=.075)
        for j in range(7):
            pt = a.lerp(b, (j+.5)/7)
            p.slab(pt, (.298, .061, .114), WARM, "Card", CREAM)
    p.local((-4.097, level, _BACK+.221), (0, 180, 0))
    sash(p, 2.118, -2.436, 2.431, 0, 3, 7, rim=SLATE, clear=True, transom=.5)
    p.local()


def qingfeng(site: Site) -> Book:
    book = Book(site.id)
    floor = site.floor
    pivot = (0, floor+_GROUND_H, _BACK+.061)
    lid = cover(book, pivot)
    spine(book, pivot, 12.372, MOSS)
    west = [(-_EDGE, -1.234), (-5.777, -2.116), (-3.456, -2.801),
            (-2.391, -2.407), (_BOW, -1.879)]
    _lobby(book, site, lid, west, 1.876, _COPPER)
    _service_screen(book, lid, floor, west)
    _terrace(book, lid, floor, west)
    dining(book, "TeaWindow", (-4.956, floor, -.294), MOSS, pedestal=False, snack=True)
    dining(book, "FriedDumplings", (-2.799, floor, -.396), BRICK, pedestal=False, snack=True)
    dining(book, "NightSupper", (4.261, floor, -.49), TERRA, pedestal=True, snack=False)
    food_stall(book, "PanFriedBuns", (-3.88, floor, 2.693), _COPPER, buns=True)
    fruit_bar(book, (4.384, floor, 2.676))
    crane_game(book, site)
    p = book.part("PendantRings", parent=lid)
    for x in (-4.956, -2.798, 4.261):
        p.ring((x, floor+_GROUND_H-.481, -.391), .432, .064, .113, PALE, "Lamplight", 18)
        for dx in (-.396, .396):
            p.rod((x+dx, floor+_GROUND_H-.482, -.391), (x+dx, floor+_GROUND_H, -.391),
                  .017, SLATE, n=5)
    return book
