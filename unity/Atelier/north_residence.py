"""Small-scale residence facades and the two distinct campus block layouts."""
from __future__ import annotations

from craft import (
    Book, Part, P, Vector, X, Y, Z, CORE, CREAM, CUT, GOLD, MINT, PALE, ROSE, TEAL, tint, turn,
)
from joinery import WINDOWS, wall
from lettering import capitals
from north_stock import (
    AQUA, BRICK, MOSS, OAK, OPEN, ROOF, SLATE, STOREY, WARM, WINE, Site, cover, deck,
    edge_block, leaf_door, ribbon, roof_vent, room_shell, sash, skylight, spine, stairs, tiles,
)

_CLOVE = "995039"
_TAN = "e1b374"
_BUTTER = "ffe7af"
_FROST = "ceded9"
_DENIM = "2a6173"
_STONE = "d9c9ad"
_MARINE = "315568"
_FLOOR = 2.883
_FRONT, _BACK = 3., 8.746
_MIDDLE = (_FRONT+_BACK)*.5
_DEPTH = _BACK-_FRONT
_HALF = 5.641
_SOCKS = (TEAL, _BUTTER, ROSE, "7296cc", "f58a71", MINT)
_LAYERS = 6


def _rect(p: Part, left: float, bottom: float, right: float, top: float, z: float,
          color: str, stock: str = "Card") -> None:
    p.face([(left, bottom, z), (left, top, z), (right, top, z), (right, bottom, z)], color, stock)


def _casement(p: Part, x: float, sill: float, width: float, h: float, seed: int,
              rim: str = CUT, recess: float = .103) -> None:
    """Mitred, continuous outside trim. Every pane sits behind the four folded reveals."""
    a, b = x-width*.5, x+width*.5
    y = sill+h
    frame = .071
    f = [(a, sill), (a, y), (b, y), (b, sill)]
    g = [(a+frame, sill+frame), (a+frame, y-frame), (b-frame, y-frame), (b-frame, sill+frame)]
    for i in range(4):
        j = (i+1)%4
        p.face([(*f[i], -.006), (*f[j], -.006), (*f[j], -recess), (*f[i], -recess)], CORE)
        p.face([(*f[i], -recess), (*f[j], -recess), (*g[j], -recess), (*g[i], -recess)], rim)
        p.face([(*g[i], -recess), (*g[j], -recess), (*g[j], -.02), (*g[i], -.02)], _MARINE)
    color = WINDOWS[seed % len(WINDOWS)]
    _rect(p, a+frame, sill+frame, b-frame, y-frame, -.02, color, "Window" if seed%5 < 2 else "Card")
    _rect(p, x-.023, sill+frame, x+.023, y-frame, -.032, _FROST)
    _rect(p, a+frame, y-.426, b-frame, y-.388, -.034, _FROST)
    if seed%3:
        p.face([(a+.12, y-.085, -.024), (a+width*.394, y-.085, -.024),
                (b-.09, sill+.333, -.024), (b-.269, sill+.333, -.024)], tint(color, .136))
    else:
        _rect(p, a+.093, sill+.132, x-.025, y-.434, -.027, tint(_SOCKS[seed%6], .372))
        _rect(p, a+.108, sill+.161, a+.153, y-.438, -.033, CUT)


def _clothes(p: Part, x: float, y: float, z: float, width: float, seed: int) -> None:
    """Cut shirts and tea towels pinned along the unsupported central span."""
    p.beam((x-width*.449, y, z), (x+width*.449, y, z), .017, _DENIM)
    for side in (-1, 1):
        u = x+side*width*.449
        p.beam((u, y, z), (u, y, 0), .031, _DENIM)
    for j in range(2):
        u = x+(.179 if j else -.184)*width
        q = Vector((u, y, z))
        c = _SOCKS[(seed+j*3)%len(_SOCKS)]
        for dx in (-.089, .089):
            p.slab(q+X*dx, (.031, .088, .034), GOLD, "Gold")
        if (seed+j)%2:
            p.cut([(u-.144, y-.016), (u+.144, y-.016), (u+.293, y-.099), (u+.232, y-.259),
                   (u+.169, y-.22), (u+.155, y-.512), (u-.139, y-.512), (u-.15, y-.211),
                   (u-.239, y-.266), (u-.306, y-.105)], z-.015, .029, c, "Origami", CUT, c)
            p.oval((u, y-.182, z-.022), .054, .054, .017, CUT, n=7)
        else:
            p.cut([(u-.181, y), (u+.174, y), (u+.213, y-.557), (u-.149, y-.563)],
                  z-.014, .024, c, "Washi", CUT, tint(c, .179))
            _rect(p, u-.146, y-.523, u+.197, y-.479, z-.021, CUT)


def _balcony(p: Part, x: float, level: float, width: float, seed: int, *, boxed: bool) -> None:
    base, lip = level+.098, -.602
    p.slab((x, base-.052, -.303), (width+.049, .12, .654), CUT, "Card", WARM)
    h = .717 if boxed else .313
    p.slab((x, base+h*.5, lip), (width+.038, h, .113), CREAM, "Card", _FROST)
    if boxed:
        _rect(p, x-width*.368, base+.109, x+width*.368, base+h-.088, lip-.061, CORE)
        _rect(p, x-width*.352, base+.141, x+width*.352, base+h-.123, lip-.065, CUT)
    for i in range(6):
        u = x+width*(i/5-.5)
        _rect(p, u-.021, base+h-.012, u+.021, base+.963, lip-.026, SLATE)
    p.slab((x, base+.96, lip), (width+.083, .059, .064), SLATE, "Card", _DENIM)
    for s in (-1, 1):
        u = x+s*width*.5
        p.beam((u, base+.957, -.063), (u, base+.957, lip), .046, SLATE)
    if seed%4 == 1:
        _clothes(p, x, level+1.939, -.414, width, seed)
    elif seed%7 == 2:
        for j in range(2):
            u = x+(.257-.184*j)*width
            p.rod((u, base+h-.036, lip), (u, base+h+.173, lip), .081, BRICK, n=6, top=.109)
            for k in range(3):
                q = Vector((u, base+h+.169, lip))
                p.blade(q, q+X*(k-1)*.12+Y*(.157+.031*j), Z*.061, Y*.068, MOSS, "Leaf")


def _gable(p: Part, w: float, d: float, top: float) -> None:
    a, b = w*.5+.231, d*.5+.314
    ridge = top+.98
    for s in (-1, 1):
        u = s*b
        p.panel([(-a, ridge, 0), (a, ridge, 0), (a, top, u), (-a, top, u)],
                (0, -.114, 0), "a95a41" if s < 0 else "8e5446", "Corrugated", WARM, CUT)
        p.beam((-a, top, u), (a, top, u), .124, CUT)
        for j in range(round(w/.683)):
            x = -a+.289+.681*j
            p.beam((x, ridge+.021, 0), (x, top+.021, u), .048, "d18459")
        x = (w*.5-.044)*s
        p.panel([(x, top-.133, -d*.5), (x, top-.133, d*.5), (x, ridge-.091, 0)],
                (.073*s, 0, 0), _BUTTER, "Card", CORE)
        p.local((x+.092*s, top+.339, 0), (0, -90*s, 0))
        p.oval((0, 0, -.017), .297, .297, .048, CUT, "Card", 12, CORE)
        p.oval((0, 0, -.026), .229, .229, .033, _MARINE, "Window", 12)
        p.slab((0, 0, -.036), (.443, .031, .032), CUT)
        p.slab((0, 0, -.037), (.032, .443, .034), CUT)
        p.local()
    p.beam((-a-.076, ridge+.046, 0), (a+.076, ridge+.046, 0), .143, BRICK)


def _jinsha_upper(p: Part, width: float, depth: float, bays: int) -> None:
    top = _LAYERS*STOREY
    half, back = width*.5, depth*.5
    p.slab((0, top*.5, 0), (width, top, depth), WARM, "Card", _BUTTER, PALE)
    for row in range(_LAYERS):
        y = row*STOREY
        p.slab((0, y+.026, 0), (width+.134, .153, depth+.167), CREAM, "Card", WARM)
        p.local((0, y, -back))
        dx = (width-1.646)/bays
        for j in range(bays):
            u = -half+1.596+(j+.5)*dx
            k = j*5+row*3
            _casement(p, u, .431, dx*.784, 1.694, k, _DENIM)
            _balcony(p, u, .021, dx*.806, k+2, boxed=False)
        p.local((0, y, back), (0, 180, 0))
        for j in range(bays+1):
            x = -half+(j+.5)*width/(bays+1)
            _casement(p, x, .531, width/(bays+1)*.726, 1.462, row*5+j, CUT)
        for s in (-1, 1):
            p.local((half*s, y, 0), (0, -s*90, 0))
            _casement(p, .113*s, .553, 1.576, 1.426, row+s+4, _DENIM)
            p.slab((-.971*s, 1.263, -.059), (.146, 2.513, .129), _TAN)
            p.slab((1.09*s, 1.376, -.084), (.134, 2.229, .167), CREAM)
        p.local()
    p.slab((-half+.728, top*.5+.143, -back-.231), (1.449, top+.294, .537),
           _TAN, "Card", _TAN)
    for r in range(6):
        p.local((-half+.726, r*STOREY, -back-.501))
        _casement(p, 0, .373, 1.079, 1.808, r*5+3, CREAM)
        p.slab((0, .071, -.014), (1.49, .151, .171), CREAM, "Card", WARM)
    p.local()
    p.slab((-half+.697, top+.314, -back-.157), (1.737, .156, 1.088), CUT, "Card", _TAN)
    for s in (-1, 1):
        p.slab((s*(half-.061), top*.5, back+.064), (.171, top, .154), CREAM)
    _gable(p, width, depth, top)
    for x in (-width*.242, width*.281):
        p.slab((x, top+.946, .336), (.496, 1.132, .49), _BUTTER, "Card", _TAN)
        p.slab((x, top+1.553, .336), (.632, .141, .589), CUT, "Card", CORE)
        for j in range(3):
            p.slab((x, top+1.194+j*.103, .082), (.423, .036, .066), _DENIM)


def _paired_half(p: Part, width: float, depth: float, bays: int, seed: int) -> None:
    top = _LAYERS*STOREY
    half, back = width*.5, depth*.5
    p.slab((0, top*.5, 0), (width, top, depth), _STONE, "Card", BRICK, PALE)
    dx = (width-.314)/bays
    for i in range(_LAYERS):
        y = i*STOREY
        p.slab((0, y-.016, 0), (width+.107, .151, depth+.126), _FROST, "Card", CORE)
        p.local((0, y, -back))
        for j in range(bays):
            x = -half+.157+(j+.5)*dx
            k = i*5+j*3+seed
            _casement(p, x, .314, dx*.794, 1.797, k, CUT)
            _balcony(p, x, .013, dx-.12, k, boxed=True)
        p.local((0, y, back), (0, 180, 0))
        for j in range(bays):
            u = -half+.157+(j+.5)*dx
            _casement(p, u, .586, dx*.721, 1.431, seed+j*2+i, _FROST)
            if not j%2:
                p.slab((u, .381, -.122), (dx*.421, .301, .276), CREAM, "Card", _STONE)
                _rect(p, u-.203, .271, u+.201, .513, -.263, _MARINE, "Punched")
        for s in (-1, 1):
            p.local((s*half, y, 0), (0, -s*90, 0))
            _casement(p, -.811, .341, 1.239, 1.882, seed+3+i, CUT)
            _casement(p, .841, .552, 1.027, 1.413, seed+4+i, _FROST)
        p.local()
    for j in range(bays+1):
        x = -half+.157+j*dx
        p.slab((x, top*.5+.137, -back-.303), (.161, top+.376, .738), CREAM, "Card", _FROST)
        p.slab((x, top*.5, back+.071), (.103, top, .149), _STONE, "Card", WARM)
        p.slab((x, top+.399, -back-.183), (.234, .566, .588), _FROST)
    p.slab((0, top+.057, -.219), (width+.281, .209, depth+.849), ROOF, "Corrugated", _FROST)
    p.slab((0, top+.287, back+.089), (width+.268, .344, .131), CUT, "Card", _STONE)
    p.slab((0, top+.306, -back-.434), (width+.264, .311, .163), _FROST, "Card", WARM)
    for side in (-1, 1):
        x = (half+.082)*side
        p.slab((x, top+.347, -.181), (.145, .462, depth+.556), _STONE)
    skylight(p, (0, top+.158, -.263), width*.359, depth*.58, .462, 4)
    roof_vent(p, (-.334*width, top+.156, .944), .982, .713)
    roof_vent(p, (.334*width, top+.156, .944), .982, .713)


def _offset(base: P, yaw: float, local: P) -> Vector:
    return Vector(base)+turn(0, yaw, 0) @ Vector(local)


def _pilotis(book: Book, name: str, base: P, yaw: float, width: float, depth: float,
             color: str, number: int) -> None:
    p = book.part(name+"Arcade", base, (0, yaw, 0))
    half = width*.5
    p.slab((0, -base[1]*.5, 0), (width+.091, base[1], depth+.063), PALE, "Card", CORE)
    book.block((base[0], 0, base[2]), width+.091, depth+.063, base[1], yaw, "Deck")
    positions = (-half+.201, -1.317, 1.317, half-.201)
    for x in positions:
        for z in (-depth*.5+.214, depth*.5-.214):
            p.slab((x, _FLOOR*.5, z), (.255, _FLOOR, .247), CREAM, "Card", WARM)
            p.slab((x, .191, z), (.349, .382, .337), color)
            p.slab((x, _FLOOR-.125, z), (.401, .25, .406), WARM)
            book.block(_offset(base, yaw, (x, 0, z)), .337, .341, _FLOOR, yaw, "Trunk")
    p.slab((0, _FLOOR-.053, 0), (width+.123, .167, depth+.223), CUT, "Card", WARM)
    for z in (-depth*.5+.116, depth*.5-.126):
        p.slab((0, _FLOOR-.18, z), (width+.216, .227, .238), color)
        for x in (-.33*width, 0, .33*width):
            p.disc((x, _FLOOR-.304, z), .081, .033, PALE, "Lamplight", 7)
    # The central stairwell is enclosed. Both cycle arcades remain walkable.
    p.slab((0, 1.357, .411), (2.357, 2.726, 2.448), PALE, "Card", _STONE)
    book.block(_offset(base, yaw, (0, 0, .411)), 2.369, 2.451, 2.742, yaw)
    for face in (0, 180):
        p.local((0, 0, -.835 if not face else 1.674), (0, face, 0))
        wall(p, 0, 1.264, -.062, 1.914, 2.517, .103, color, "Card", CORE)
        for s in (-1, 1):
            wall(p, .444*s, 1.024, -.093, .812, 2.018, .051, _DENIM, "Card", CUT)
            wall(p, .444*s, 1.431, -.095, .541, .787, .029, AQUA, "Window", CORE)
            p.slab((s*.152, .871, -.117), (.041, .301, .049), GOLD, "Gold")
        capitals(p, str(number), (0, 2.291, -.101), .301, CUT)
        p.slab((0, 2.562, -.169), (2.112, .073, .376), CREAM, "Card", CORE)


def _hall(book: Book, site: Site, lid: Part, color: str, number: int) -> None:
    p = book.part("ResidenceCeramics")
    y = site.floor
    plan = [(-_HALF, _FRONT), (_HALF, _FRONT), (_HALF, _BACK), (-_HALF, _BACK)]
    deck(book, p, plan, y, "edd2a7", [(-_HALF, _FRONT, _HALF, _BACK)])
    tiles(p, (-_HALF+.086, _FRONT+.091, _HALF-.086, _BACK-.091), y, "cdac81")
    stairs(book, p, (0, _FRONT), y, 2.951, trim=color)
    stairs(book, p, (0, _BACK), y, 2.679, rear=True, trim=color)
    side = book.part("CommonRoomWalls")
    room_shell(book, side, _HALF, _BACK, y, _FLOOR, dye=CREAM, rim=_DENIM)
    for a, b in (((-_HALF, _BACK), (-_HALF, _FRONT)), ((_HALF, _FRONT), (_HALF, _BACK))):
        ribbon(side, a, b, y, _FLOOR, 5, 3, low=.915, upper=.418, clear=True, face=PALE,
               rim=_MARINE, band=color)
        edge_block(book, a, b, y, _FLOOR)
    front = book.part("ReceptionCasements", parent=lid)
    leaf_door(front, site.door, _FLOOR, trim=color)
    for s in (-1, 1):
        x = s*(_HALF+OPEN*.5)*.5
        w = _HALF-OPEN*.5
        wall(side, x, y+.323, _FRONT-.079, w, .647, .158, CREAM, "Card", WARM)
        side.slab((x, y+.107, _FRONT), (w, .212, .196), color)
        side.slab((x, y+.658, _FRONT), (w+.026, .064, .27), CUT, "Card", CORE)
        book.block((x, y, _FRONT), w, .163, _FLOOR)
        front.local((x, y, _FRONT))
        sash(front, w, .693, _FLOOR-.323, .016, 5, 7, rim=_DENIM, clear=True)
        wall(front, 0, _FLOOR-.151, -.061, w, .299, .196, WARM)
        front.local()
        for u in (s*1.867, s*4.641):
            front.slab((u, y+1.464, _FRONT-.174), (.195, 2.928, .416), CREAM, "Card", WARM)
            side.slab((u, y+.162, _FRONT-.174), (.266, .329, .46), color)
            p.slab((u, y-.047, _FRONT-.174), (.318, .118, .528), CUT, "Card", CORE)
            book.block((u, y, _FRONT-.174), .244, .436, _FLOOR, role="Trunk")
    front.flat(plan, y+_FLOOR+.033, .109, PALE, "Card", WARM)
    front.slab((0, y+2.653, _FRONT-.477), (4.257, .265, 1.151), CREAM, "Card", CORE)
    front.slab((0, y+2.673, _FRONT-1.036), (4.281, .357, .121), color)
    capitals(front, str(number), (0, y+2.667, _FRONT-1.113), .265, CUT, "Gold")
    for s in (-1, 1):
        front.slab((s*1.124, y+2.668, _FRONT-1.101), (1.364, .031, .014), GOLD, "Gold")
        front.disc((s*1.117, y+2.522, _FRONT-.641), .117, .059, CUT, "Lamplight", n=8)


def _rear_portico(book: Book, x: float, level: float, width: float) -> None:
    p = book.part("BicycleShedWest" if x < 0 else "BicycleShedEast", (x, level, _MIDDLE))
    p.slab((0, -level*.5, 0), (width-.042, level, _DEPTH), WARM, "Card", CORE)
    book.block((x, 0, _MIDDLE), width-.042, _DEPTH, level, role="Deck")
    for u in (-width*.5+.227, width*.5-.227):
        for v in (-_DEPTH*.5+.241, _DEPTH*.5-.241):
            p.slab((u, _FLOOR*.5, v), (.268, _FLOOR, .282), PALE, "Card", CORE)
            p.slab((u, .194, v), (.356, .412, .372), _CLOVE)
            book.block((x+u, level, _MIDDLE+v), .351, .377, _FLOOR, role="Trunk")
    p.slab((0, _FLOOR-.13, -_DEPTH*.5+.261), (width+.06, .199, .252), OAK)
    for j in range(4):
        p.slab((-.986+j*.674, _FLOOR-.09, 0), (.11, .061, 1.178), CUT, "Lamplight")


def jinsha_rows(book: Book, site: Site) -> None:
    top = site.floor+_FLOOR
    pivot = (0, top, _BACK+.087)
    lid = cover(book, pivot)
    spine(book, pivot, 11.202, WINE)
    _hall(book, site, lid, WINE, 1)
    main = book.part("ResidenceOne", (0, top, _MIDDLE), parent=lid)
    _jinsha_upper(main, 11.846, _DEPTH, 5)
    # Separate gabled buildings face each other over the long common.
    west = (-12.684, site.floor, -5.571)
    width, depth = 7.03, 5.432
    tower = book.part("GableFive", Vector(west)+Y*_FLOOR, (0, -90, 0))
    _jinsha_upper(tower, width, depth, 3)
    _pilotis(book, "Five", west, -90, width, depth, WINE, 5)
    for name, n, x, z, yaw in (("Six", 6, -12.684, 5.614, -90),
                                ("Two", 2, 12.684, -5.574, 90),
                                ("Four", 4, 12.684, 5.614, 90)):
        base = (x, site.floor, z)
        book.link(tower, "Gable"+name, Vector(base)+Y*_FLOOR, (0, yaw, 0))
        _pilotis(book, name, base, yaw, width, depth, WINE, n)


def qianjiang_rows(book: Book, site: Site) -> None:
    top = site.floor+_FLOOR
    pivot = (0, top, _BACK+.091)
    lid = cover(book, pivot)
    spine(book, pivot, 19.958, _DENIM)
    _hall(book, site, lid, _DENIM, 29)
    for s in (-1, 1):
        x = s*5.539
        block = book.part("Wing29" if s < 0 else "Wing30", (x, top, _MIDDLE), parent=lid)
        _paired_half(block, 8.825, _DEPTH, 4, 5+s)
        _rear_portico(book, s*7.812, site.floor, 4.383)
        block.slab((0, 1.516, -_DEPTH*.5-.706), (1.154, .767, .093), WINE)
        capitals(block, "29" if s < 0 else "30", (0, 1.508, -_DEPTH*.5-.789), .448, CUT)
    bridge = book.part("StairBetween29And30", (0, top, _MIDDLE), parent=lid)
    h = _LAYERS*STOREY
    bridge.slab((0, h*.5+.244, 0), (2.368, h+.488, _DEPTH+.442), PALE, "Card", _STONE)
    for i in range(_LAYERS):
        for sign in (-1, 1):
            bridge.local((0, i*STOREY, sign*(_DEPTH*.5+.223)), (0, 180 if sign > 0 else 0, 0))
            _casement(bridge, 0, .227, 1.828, 2.136, i+1, _DENIM, .163)
            bridge.slab((0, .157, -.116), (2.137, .154, .236), WARM, "Card", CORE)
            for side in (-1, 1):
                bridge.slab((side*1.056, 1.314, -.093), (.117, 2.583, .161), CUT, "Card", _FROST)
    bridge.local()
    bridge.slab((0, h+.523, 0), (2.607, .223, _DEPTH+.676), _FROST, "Card", WARM)
    for z in (-1.88, 1.88):
        roof_vent(bridge, (0, h+.635, z), 1.318, .729)
    width, depth = 10.144, 4.723
    for s in (-1, 1):
        pos = (s*9.887, site.floor, -5.291)
        mark = book.part("Court25" if s < 0 else "Court35", Vector(pos)+Y*_FLOOR)
        _paired_half(mark, width, depth, 5, s*3+5)
        _pilotis(book, "West" if s < 0 else "East", pos, 0, width, depth, _CLOVE, 25 if s < 0 else 35)
