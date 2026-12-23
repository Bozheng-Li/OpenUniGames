"""The stepped student centre and its low theatre in a single pop-up."""
from __future__ import annotations

from math import cos, pi, sin

from craft import Book, Part, P, Vector, Y, CORE, CREAM, CUT, GOLD, NAVY, PALE, SHADOW, SUN, TEAL
from fixtures import open_book, table_lamp
from joinery import wall
from north_stock import (
    BRICK, CHAIR, DESK, OAK, OPEN, PLAN, ROOF, SLATE, STOREY, WARM, WINE, Site, cover, deck,
    edge_block, leaf_door, nameplate, pot, rails, ribbon, roof_vent, room_shell, sash, skylight,
    span, spine, stairs, tiles, trim_line,
)

_WEST = -4.816
_EAST = 4.816
_REAR = 3.296
_STORY = 3.047
_HALL = "743148"
_INK = "22334a"
_CURTAIN = "b43442"
_TILES = "e9c39b"
_CORNER = [(_WEST, -1.098), (-3.662, -1.098), (-3.662, -1.992),
           (-1.608, -2.69), (-OPEN*.5, -2.69), (OPEN*.5, -2.69),
           (1.629, -2.69), (2.688, -3.239), (3.734, -2.786), (_EAST, -.412)]


def _lobby(book: Book, site: Site, lid: Part) -> None:
    y = site.floor
    p = book.part("LobbyFloor")
    profile = [*_CORNER, (_EAST, _REAR), (_WEST, _REAR)]
    pads = [(_WEST, -1.119, 4.491, _REAR), (4.486, -.41, _EAST, _REAR),
            (-3.653, -1.991, 4.012, -1.117), (-2.548, -2.419, 3.875, -1.987),
            (-1.604, -2.686, 3.649, -2.411), (2.041, -2.949, 3.423, -2.674)]
    deck(book, p, profile, y, "edcca6", pads)
    tiles(p, (_WEST+.131, -.344, _EAST-.131, _REAR-.115), y, "d8a978", .511)
    stairs(book, p, (0, site.door[2]), y, 3.086, trim=_HALL)
    stairs(book, p, (0, _REAR), y, 2.51, rear=True, trim=_HALL)
    p.flat([(-1.029, -2.639), (1.029, -2.639), (1.029, 3.177), (-1.029, 3.177)],
           y+.009, .013, _HALL, "Kraft", SHADOW)
    for side in (-1, 1):
        for dx in (.911, .947):
            p.slab((dx*side, y+.014, .269), (.013, .013, 5.766), GOLD, "Gold")
    p.ring((0, y+.016, -.436), .615, .038, .018, WARM, "Gold", 24)
    for i in range(8):
        p.blade((0, y+.02, -.436), (.526*sin(i*pi/4), y+.021, -.436+.526*cos(i*pi/4)),
                (.087*cos(i*pi/4), 0, -.087*sin(i*pi/4)), (0, .009, 0), WARM)
    return_wall = book.part("GreenRoomReturn")
    room_shell(book, return_wall, _EAST, _REAR, y, _STORY, dye=PALE, rim=_INK)
    for a, b in (((_WEST, _REAR), _CORNER[0]), (_CORNER[-1], (_EAST, _REAR))):
        ribbon(return_wall, a, b, y, _STORY, 5, 1, low=.761, upper=.419, clear=True,
               face=CREAM, rim=_INK, band=_HALL)
        edge_block(book, a, b, y, _STORY)
    front = book.part("ConcertFoyer", parent=lid)
    for i, (a, b) in enumerate(zip(_CORNER, _CORNER[1:])):
        if i == 4:
            continue
        w, _ = span(return_wall, a, b, y)
        wall(return_wall, 0, .239, -.094, w+.053, .478, .191, PALE, "Card", CORE)
        return_wall.slab((0, .084, 0), (w+.039, .127, .224), _HALL)
        return_wall.slab((0, .482, 0), (w+.044, .067, .247), WARM)
        span(front, a, b, y)
        sash(front, w, .491, _STORY-.342, .006, max(1, round(w/.551)), i, rim=_INK, clear=True)
        wall(front, 0, _STORY-.17, -.07, w+.024, .34, .156, CREAM)
        edge_block(book, a, b, y, _STORY)
    front.local()
    return_wall.local()
    for i, (x, z) in enumerate(_CORNER):
        if i in (4, 5):
            continue
        return_wall.rod((x, y, z), (x, y+.493, z), .126, WARM, n=8)
        return_wall.disc((x, y+.517, z), .142, .044, CUT, n=8)
        front.slab((x, y+1.748, z), (.128, 2.578, .141), CUT, "Card", WARM)
    leaf_door(front, site.door, _STORY, trim=_HALL)
    front.flat(profile, y+_STORY+.04, .113, PALE, "Card", CORE)
    _fan(book, site, lid)


def _fan(book: Book, site: Site, lid: Part) -> None:
    y = site.floor
    p = book.part("ScoredMarquee", parent=lid)
    fans = [(-2.985, -1.419), (-3.113, -2.632), (-2.352, -3.321), (-1.128, -3.477),
            (0, -3.529), (1.131, -3.477), (2.353, -3.321), (3.016, -2.689), (2.693, -1.332)]
    for i, (a, b) in enumerate(zip(fans, fans[1:])):
        p.flat([(0, -.326), a, b], y+2.943, .234, CUT if i%2 else PALE, "Card", CORE, WARM)
        p.beam((0, y+2.954, -.326), (a[0], y+2.954, a[1]), .047, _HALL, normal=Y)
        p.disc((a[0]*.956, y+2.705, a[1]*.966), .077, .043, SUN, "Lamplight", n=8)
    trim_line(p, fans, y+2.715, WINE, .113)
    p.slab((0, y+2.778, -3.437), (4.413, .462, .216), WINE)
    nameplate(book, site, _HALL, parent=lid, h=.547)
    for side in (-1, 1):
        at = (side*1.847, y, -2.849)
        p.rod(at, (side*2.064, y+2.784, -3.073), .084, _HALL, n=8, top=.127)
        p.rod(at, (side*2.763, y+2.706, -2.475), .054, OAK, n=7, top=.092)
        post = book.part("FoyerFootWest" if side < 0 else "FoyerFootEast", at)
        post.slab((0, -.033, .138), (.426, .131, .693), WARM, "Card", CORE)
        post.slab((0, .181, 0), (.277, .36, .297), _HALL, "Card", WINE)
        post.disc((0, .366, 0), .148, .036, GOLD, "Gold", n=8)
        book.block(at, .315, .337, 2.681, role="Trunk")


def _small_panes(p: Part, a: PLAN, b: PLAN, y: float, i: int) -> None:
    w, _ = span(p, a, b, y)
    wall(p, 0, 1.243, -.039, w, 2.492, .174, _TILES, "Card", WARM)
    for j in range(2):
        for k in range(3):
            x, h = (k-1)*.456, .931+j*.51
            wall(p, x, h, -.092, .308, .326, .089, CREAM, "Card", CORE)
            wall(p, x, h, -.109, .236, .271, .032, SLATE if (i+k)%2 else TEAL, "Window", _INK)
    p.local()


def _office(book: Book, lid: Part, floor: float) -> None:
    p = book.part("RehearsalLoggias", parent=lid)
    for i in range(3):
        y = floor+STOREY*i
        z = -.959+i*.229
        rear = _REAR-.129
        right = 1.198-i*.079
        plan = [(_WEST, z), (-3.708, z), (-1.739, z-.806), (right, z-.806), (right, rear), (_WEST, rear)]
        balcony = [(_WEST, z-.182), (-3.723, z-.182), (-1.732, z-1.258),
                   (right, z-1.258), (right, rear), (_WEST, rear)]
        p.flat(balcony, y+.043, .151, CUT, "Card", WARM, PALE)
        ribbon(p, (right, rear), (_WEST, rear), y, STOREY, 8, i+8, low=.697,
               upper=.383, rim=SLATE, face=PALE, band=WINE)
        ribbon(p, (_WEST, rear), (_WEST, z), y, STOREY, 5, i*9, low=.536, upper=.43,
               rim=_INK, face=CUT, band=BRICK)
        ribbon(p, (right, z-.806), (right, rear), y, STOREY, 6, i*7, low=.687, upper=.314,
               rim=_INK, face=PALE, band=_HALL)
        ribbon(p, plan[0], plan[1], y, STOREY, 2, i+5, low=.417, upper=.451, face=PALE, rim=_INK)
        _small_panes(p, plan[1], plan[2], y, i)
        ribbon(p, plan[2], plan[3], y, STOREY, 4, i+3, low=.289, upper=.217, face=PALE, rim=_INK)
        rails(p, (-1.689, y, z-1.231), (right-.02, y, z-1.231), color=SLATE, height=.81)
        for x in (_WEST+.07, -3.741, -1.706, right-.073):
            zz = z-1.177 if x > -3 else z-.067
            p.slab((x, y+STOREY*.5, zz), (.194, STOREY, .281), CREAM, "Card", WARM)
        for x in (_WEST+.095, -2.813, -.895, right-.057):
            p.slab((x, y+STOREY*.5, rear+.048), (.207, STOREY, .239), PALE, "Card", WARM)
        for x in (-3.887, -1.997, .079):
            p.slab((x, y+.706, rear+.166), (1.544, .067, .343), WARM)
        p.slab((-.294, y+STOREY-.117, z-1.16), (2.84, .237, .256), CREAM, "Card", CORE)
    top = floor+3*STOREY
    roof = book.part("OverlookAndLantern", parent=lid)
    roof.flat(balcony, top+.064, .179, ROOF, "Corrugated", WARM, CUT)
    trim_line(roof, [*balcony, balcony[0]], top+.114, CREAM, .126)
    roof.slab((-2.701, top+.486, 1.107), (2.746, .817, 1.989), PALE, "Card", _TILES)
    roof.slab((-2.701, top+.899, 1.107), (2.939, .117, 2.158), CREAM, "Card", WARM)
    skylight(roof, (-2.704, top+.947, 1.053), 2.224, 1.483, .474, 5)
    roof_vent(roof, (-.173, top+.049, 2.265), 1.083, .733)
    roof_vent(roof, (-.173, top+.049, 1.151), 1.083, .733)
    rails(roof, (-1.498, top+.093, -1.577), (.961, top+.093, -1.577),
          color=_HALL, height=.501, bars=2)


def _auditorium(book: Book, lid: Part, floor: float) -> None:
    p = book.part("FacetedAuditorium", parent=lid)
    edge = [(1.201, -1.619), (1.794, -2.601), (2.713, -3.102), (3.59, -2.721),
            (4.282, -1.639), (4.727, -.407), (4.724, _REAR-.092), (1.201, _REAR-.092)]
    for i, (a, b) in enumerate(zip(edge, edge[1:])):
        ribbon(p, a, b, floor, STOREY, 4 if i >= 5 else 2, i, low=.84, upper=.941,
               rim=_INK, face=PALE, band=WINE)
        x, z = a
        p.slab((x, floor+STOREY*.5, z), (.162, STOREY+.074, .162), CREAM, "Card", WARM)
    top = floor+STOREY
    p.slab((1.196, floor+STOREY*.5, .782), (.161, STOREY, 4.877), PALE, "Card", WARM)
    p.flat(edge, top+.083, .184, _TILES, "Corrugated", WARM)
    trim_line(p, edge, top+.178, CREAM, .19)
    peak = (1.102, top+.926, 2.83)
    knee = Vector((1.132, top+.421, 2.809))
    for j, (a, b) in enumerate(zip(edge, edge[1:])):
        u = Vector((a[0], top+.213, a[1]))
        v = Vector((b[0], top+.213, b[1]))
        fold = u.lerp(v, .5)+Y*.297
        for source, other, c in ((u, fold, "c56943"), (fold, v, BRICK)):
            p.panel([peak, source, other], (0, -.074, 0), c, "Origami", WARM, OAK)
        p.beam(peak, fold, .039, CUT)
        p.panel([u, fold, v], (0, -.058, .023), WARM, "Kraft", CORE)
    p.rod(knee, peak, .08, GOLD, "Gold", 8)
    p.oval((2.68, floor+2.039, -3.204), .39, .39, .356, _HALL, n=16, edge=WARM)
    _notes(p, (2.704, floor+1.894, -3.229), .564)


def _notes(p: Part, at: P, scale: float) -> None:
    p.local(at, scale=(scale, scale, scale))
    for x, y in ((-.372, 0), (.212, .13)):
        p.oval((x, y, -.083), .153, .097, .077, GOLD, "Gold", 11, CORE)
        p.slab((x+.117, y+.302, -.03), (.062, .623, .081), GOLD, "Gold")
    p.beam((-.281, .61, -.038), (.36, .74, -.038), .136, GOLD, "Gold", .081)
    p.local()


def _audience(book: Book, y: float) -> None:
    p = book.part("VelvetStalls")
    for row in range(2):
        for i in range(3):
            x, z = 1.954+i*.749+.147*row, -1.688+row*1.154
            p.local((x, y, z))
            p.slab((0, .241, .023), (.361, .414, .337), _INK)
            p.slab((0, CHAIR-.035, 0), (.551, .098, .493), _CURTAIN, "Kraft", _HALL)
            p.cut([(-.283, .247), (.283, .247), (.283, .906), (.18, 1.011),
                   (-.18, 1.011), (-.283, .906)], -.254, .116, _CURTAIN, "Card", _HALL, WINE)
            p.slab((0, .83, -.263), (.151, .061, .027), GOLD, "Gold")
            for s in (-1, 1):
                p.beam((s*.272, .067, -.037), (s*.272, .651, -.087), .044, _INK)
                p.slab((s*.274, .651, 0), (.087, .064, .517), BRICK, "Card", WARM)
            book.block((x, y, z), .593, .541, CHAIR, role="Seat")
            book.block((x, y+CHAIR, z-.206), .547, .089, .544, role="Rail")


def _stage(book: Book, y: float) -> None:
    p = book.part("LittleStage", (2.894, y, 2.071))
    p.flat([(-1.682, -1.039), (1.689, -1.039), (1.794, -.853), (1.794, 1.061),
            (-1.794, 1.061), (-1.794, -.853)], .191, .191, OAK, "Kraft", _HALL)
    book.block((2.894, y, 2.089), 3.461, 2.073, .191, role="Deck")
    for i in range(9):
        p.slab((0, .192, -.922+i*.239), (3.373, .009, .016), CORE)
    wall(p, 0, 1.456, .91, 3.417, 2.527, .133, _INK, "Card", OAK)
    wall(p, 0, 1.474, .85, 2.693, 1.693, .073, "345a83", "Card", _HALL)
    book.block((2.894, y, 3.017), 3.417, .193, 2.714)
    _notes(p, (0, 1.213, .794), 1.127)
    for i in range(15):
        x = -1.132+i*.166
        yy = 1.074+.322*sin(i*1.627)+.671*(i%2)
        if abs(x) < .43:
            continue
        w = .045+.011*(i%3)
        p.cut([(x, yy+w*1.32), (x-w, yy), (x, yy-w*1.32), (x+w, yy)],
              .812, .045, CUT, "Gold", WARM)
    for s in (-1, 1):
        for i in range(6):
            x, z = s*(1.074+.109*i), .601+.117*(i%2)
            h = s*(1.181+.109*i)
            p.panel([(x, .196, z), (x, 2.824, z), (h, 2.824, 1.319-z), (h, .196, 1.319-z)],
                    (0, 0, .039), _CURTAIN if i%2 else _HALL, "Washi", GOLD)
        p.slab((s*1.426, 1.244, .592), (.569, .059, .171), GOLD, "Gold")
        book.block((2.894+s*1.429, y, 2.762), .617, .251, 2.766)
        p.slab((s*.996, .372, -.827), (.497, .353, .291), _INK)
        p.slab((s*.996, .369, -.991), (.449, .281, .027), NAVY, "Punched")
        p.oval((s*.996, .382, -1.013), .089, .089, .041, SLATE, n=11)
        book.block((2.894+s*.996, y+.185, 1.243), .501, .299, .358, role="Table")
    p.slab((0, 2.837, .502), (3.61, .093, .417), _INK)
    for j in range(5):
        x = (j-2)*.584
        p.rod((x, 2.843, .49), (x, 2.597, .274), .105, _INK, n=8, top=.131)
        p.rod((x, 2.596, .284), (x, 2.547, .229), .128, CUT, "Lamplight", 8)
    p.slab((0, 2.582, .75), (3.533, .399, .191), WINE, "Kraft", OAK)
    for j in range(6):
        p.oval((-.5*2.941+j*.588, 2.383, .629), .302, .128, .084,
               _CURTAIN if j%2 else WINE, "Kraft", 9, CORE)


def _score(book: Book, y: float) -> None:
    q = Vector((1.644, y, .736))
    p = book.part("ConductorRostrum", q)
    p.disc((0, .098, 0), .318, .098, _INK, n=10, edge=OAK)
    p.rod((0, .059, 0), (0, 1.053, 0), .041, _INK, n=8, top=.052)
    p.rod((0, .631, 0), (0, .722, 0), .076, GOLD, "Gold", 8)
    p.local((0, 1.044, -.021), (-51, 0, 0))
    p.slab((0, 0, 0), (.681, .064, .448), NAVY, "Card", GOLD)
    p.slab((0, .083, -.215), (.677, .123, .038), _INK)
    p.local((0, 1.079, -.061), (-51, 0, 0))
    open_book(p, .594, WINE, writing=False)
    for side in (-1, 1):
        for j in range(5):
            x, z = .143*side, -.079+j*.031
            p.beam((x-.086, .101, z), (x+.091, .101, z), .006, _INK)
            p.disc((x-.045+j*.017, .113, z), .011, .007, _INK, n=5)
    p.local()
    p.stroke([(.284, .99, .044), (.284, 1.286, -.037), (.116, 1.293, -.119)], .031, _INK)
    p.oval((.116, 1.293, -.131), .049, .049, .084, GOLD, "Gold", 9)
    baton = book.part("Exhibit", q+Vector((.116, 1.293, -.119)))
    baton.rod((-.068, -.034, 0), (.113, .072, 0), .045, OAK, "Kraft", 8, .037)
    baton.rod((.097, .065, 0), (.747, .513, .004), .032, CUT, "Card", 8, .009)
    baton.oval((.749, .513, -.011), .022, .022, .03, GOLD, "Gold", 8)
    book.block(q, .673, .441, 1.189)


def _salon(book: Book, y: float) -> None:
    p = book.part("ServiceIsland", (-2.916, y, 1.521))
    top = [(-1.417, -.18), (-1.013, -.541), (.983, -.541), (1.316, -.17),
           (1.316, .402), (-1.417, .402)]
    p.flat(top, .86, .856, _HALL, "Corrugated", WINE)
    p.flat([(x*1.06, z*1.082) for x, z in top], .906, .079, CUT, "Card", WARM)
    for j in range(19):
        p.slab((-.92+j*.101, .434, -.549), (.034, .69, .027), BRICK)
    p.local((-.581, .906, .053))
    open_book(p, .643)
    p.local((.731, .906, .041), scale=(.783, .783, .783))
    table_lamp(p, WINE)
    book.block((-2.919, y, 1.437), 2.808, .924, .906, role="Table")
    p = book.part("ProjectShowcase", (-3.001, y, 2.825))
    p.slab((0, 1.191, 0), (2.917, 2.359, .161), _HALL, "Kraft", OAK)
    p.slab((0, 1.271, -.094), (2.789, 2.021, .047), WARM, "Punched")
    for i in range(3):
        x = -.893+i*.889
        dye = (TEAL, BRICK, SLATE)[i]
        p.local((x, 1.239, -.134), (0, 0, (i-1)*4))
        wall(p, 0, 0, -.076, .759, 1.243, .043, CUT, "Stationery", CORE)
        p.cut([(-.306, -.271), (.321, -.271), (.04, .361)], -.105, .021, dye, "Origami", WARM)
        p.oval((.19, .279, -.12), .087, .087, .023, SUN, n=10)
        for j in range(2):
            wall(p, -.057*j, -.347-j*.094, -.091, .622-.113*j, .027, .038, _INK)
        p.oval((0, .536, -.126), .034, .034, .081, WINE, n=8)
    book.block((-3.001, y, 2.776), 2.965, .212, 2.382)
    p = book.part("QuietCorner", (-2.891, y, -.786))
    p.disc((0, .078, 0), .301, .081, _HALL, n=11)
    p.rod((0, .034, 0), (0, DESK, 0), .073, SLATE, n=8)
    p.disc((0, DESK, 0), .519, .083, WARM, "Kraft", 16, edge=OAK)
    p.local((0, DESK, 0), (0, -31, 0))
    open_book(p, .639, TEAL)
    book.block((-2.891, y, -.786), .989, .994, DESK, role="Table")
    p = book.part("DeskFern")
    pot(p, (-4.457, y, -.556), .964, WINE)
    book.block((-4.457, y, -.556), .427, .428, .392, role="Planter")


def activities(site: Site) -> Book:
    book = Book(site.id)
    top = site.floor+_STORY
    pivot = (0, top, _REAR+.071)
    lid = cover(book, pivot)
    spine(book, pivot, 9.573, _HALL)
    _lobby(book, site, lid)
    _office(book, lid, top)
    _auditorium(book, lid, top)
    _audience(book, site.floor)
    _stage(book, site.floor)
    _score(book, site.floor)
    _salon(book, site.floor)
    return book
