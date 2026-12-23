"""Layered lights and the staggered aprons in the library's curved court."""
from __future__ import annotations

from craft import (
    Book, Part, Y, CORE, CREAM, CUT, GOLD, KRAFT, PALE, TEAL, tint,
)
from fixtures import open_book, table_lamp
from joinery import BLUE_GREY, SAND, SHUTTER, SPINES, WINDOWS, arc_frame, wall
from lettering import letter_stamp
from library import BAY, LINTEL, PARCHMENT, SILL, at, bend
from north_stock import DESK, STOREY, pot

CAP = LINTEL+4*STOREY
FROST = "e4ebdf"
PAPER = "f6e4c4"
PEACH = "e4bc90"
EDGE = "b48966"
VENEER = "b76736"
BRASS = "c88735"
BIND = "234761"
INK = "143448"
WARM = "ffd089"
SURFACE = "536f7c"


def _tissue(p: Part, l: float, b: float, r: float, t: float, z: float, ink: str,
            stock: str = "Card") -> None:
    p.face([(l, b, z), (l, t, z), (r, t, z), (r, b, z)], ink, stock)


def casement(p: Part, x: float, bottom: float, width: float, height: float, z: float,
              seed: int, lights: int, *, clear: bool = False, dark: bool = False) -> None:
    """Fold a dark spill into the reveal, with a paper rebate and separate glass."""
    l, r, b, t = x-width/2, x+width/2, bottom, bottom+height
    band = .047 if width > .933 else .037
    outside = ((l, b), (l, t), (r, t), (r, b))
    inside = ((l+band, b+band), (l+band, t-band), (r-band, t-band), (r-band, b+band))
    for j in range(4):
        k = (j+1)%4
        p.face([(*outside[j], z+.122), (*outside[k], z+.122),
                (*outside[k], z), (*outside[j], z)], PAPER if j in (1, 3) else SILL)
        p.face([(*outside[j], z), (*outside[k], z),
                (*inside[k], z), (*inside[j], z)], SHUTTER)
        p.face([(*inside[j], z), (*inside[k], z),
                (*inside[k], z+.082), (*inside[j], z+.082)], INK)
    if not clear:
        _tissue(p, l, b, r, t, z+.105, INK)
    low, high = b+band, t-band
    spacing = (width-2*band)/lights
    k = .654 if seed%2 else .703
    transom = low+k*(high-low)
    for j in range(lights):
        a = l+band+j*spacing
        o = a+spacing
        active = not dark and ((seed % 7 in (0, 2, 5) and j != 3) or (seed+j*3)%11 in (2, 4))
        stock = "Cellophane" if clear else ("Window" if active else "Card")
        c = ("89b9bf", "9dc5c6", "8acabc")[j%3] if clear else WINDOWS[(seed*5+j*3)%len(WINDOWS)]
        _tissue(p, a, low, o, high, z+.077, c, stock)
        if j:
            p.slab((a, (high+low)/2, z+.038), (.028, high-low+.016, .091), BIND)
        if (seed+j)%4:
            # A cut corner glint deliberately stops short of both mullions.
            p.face([(a+.047*spacing, high-.039, z+.071), (a+.343*spacing, high-.039, z+.071),
                    (o-.084*spacing, transom+.037, z+.071), (o-.393*spacing, transom+.037, z+.071)],
                   tint(c, .212), "Cellophane" if clear else stock)
        if not clear and seed%3 == 2:
            shade = "8fa6a7" if not active else "f7cf95"
            _tissue(p, a+.017, high-height*.162, o-.017, high-.01, z+.061, shade,
                    "Stationery" if not active else "Window")
            _tissue(p, a+.015, high-height*.165, o-.015, high-height*.165+.018, z+.051, EDGE)
        if (seed+j*3)%7 == 3 and not clear:
            lining = "d9b387" if active else "96b1b5"
            p.face([(a+.018, transom-.035, z+.061), (a+spacing*.53, transom-.035, z+.061),
                    (a+spacing*.182, low+.073, z+.061), (a+.019, low+.049, z+.061)],
                   lining, "Washi")
    p.slab((x, transom, z+.016), (width+.019, .044, .109), SHUTTER, "Card", INK)
    p.slab((x, b-.016, z+.019), (width+.067, .063, .257), CUT, "Card", SAND)
    if width > 1.5:
        p.slab((x, b+.215, z+.027), (width+.034, .019, .063), BLUE_GREY)


def _course(p: Part, w: float, y: float, n: int) -> None:
    """The white fascia rises in front of each grouped light, clear of its pier."""
    wall(p, 0, y+.083, -.291, w+.035, .424, .622, CREAM, "Card", PAPER)
    wall(p, 0, y-.125, -.277, w+.032, .036, .354, EDGE, "Kraft", CORE)
    wall(p, 0, y-.071, -.299, w+.034, .024, .046, CUT)
    span = w-.497
    p.cut([(-span*.5, y+.264), (span*.5, y+.264), (span*.5, y+.564),
           (span*.5-.029, y+.598), (-span*.5+.029, y+.598), (-span*.5, y+.564)],
          -.302, .175, CREAM, "Card", FROST, PEACH)
    p.slab((0, y+.604, -.222), (span+.057, .036, .223), CUT, "Card", FROST)
    if n != 3:
        # Between the masonry lips, short horizontal tubular guardrails.
        for sign in (-1, 1):
            for k in range(3):
                p.slab((sign*(w*.5-.133), y+.329+k*.099, -.193), (.301, .023, .038), SHUTTER)
    for side in (-1, 1):
        u = side*(w*.5-.018)
        p.slab((u, y+1.334, -.036), (.101, STOREY-.179, .429), PAPER, "Card", SAND)
        for j in (0, 1):
            p.slab((u, y+1.056+.689*j, -.253), (.106, .015, .009), PEACH)


def _reading_balcony(p: Part, width: float, i: int) -> None:
    p.slab((0, .093, .357), (width+.034, .118, 1.229), PAPER, "Kraft", CORE)
    p.slab((0, .171, .357), (width+.031, .044, 1.238), PALE, "Card", CUT)
    wall(p, 0, 1.322, .913, width+.027, 2.267, .107, PARCHMENT)
    casement(p, 0, .299, width-.149, 1.969, .694, 3+i, 4)
    for k in range(3):
        p.slab(((k-1)*width*.456, .793, -.093), (.041, .834, .042), BIND)
    for h in (.811, 1.131):
        p.slab((0, h, -.097), (width+.027, .042, .04), BIND)
    p.slab((0, 1.183, -.099), (width+.025, .051, .053), BRASS)
    p.slab((0, 2.421, .179), (width+.052, .201, 1.278), CREAM, "Card", PAPER)
    for u in (-width*.478, width*.478):
        p.slab((u, 1.377, .528), (.078, 2.312, .521), PAPER, "Card", SAND)
    if i in (0, 2, 4):
        pot(p, (-width*.319, .193, .235), .811, TEAL)
    p.disc((0, 2.347, .138), .112, .054, WARM, "Lamplight", 9, edge=GOLD)


def curved_stacks(book: Book, upper: Part) -> None:
    p = book.part("CurvedStacks", parent=upper)
    balcony = book.part("OuterReadingGallery", parent=upper)
    for i in range(5):
        x = (i*2-6)*BAY
        a, b = at(x, LINTEL), at(x+2*BAY, LINTEL)
        for j in range(4):
            start = a+Y*(STOREY*j)
            end = b+Y*(STOREY*j)
            w, _ = arc_frame(p, start, end)
            _course(p, w, 0, j)
            if j == 3:
                arc_frame(balcony, start, end)
                _reading_balcony(balcony, w, i)
                continue
            casement(p, 0, .252, w-.133, STOREY-.358, .036, 3*i+5*j, 5)
            p.slab((0, .437, -.067), (w-.465, .158, .188), BIND)
            for k in range(2):
                p.slab((0, .581+k*.092, -.036), (w-.127, .024, .074), BLUE_GREY)
            p.slab((0, STOREY-.148, .064), (w+.021, .153, .304), CREAM, "Card", SILL)
        w, _ = arc_frame(p, at(x, CAP), at(x+2*BAY, CAP))
        p.slab((0, .142, -.042), (w+.044, .418, .617), CREAM, "Card", PAPER)
        p.slab((0, .357, -.022), (w+.067, .076, .727), CUT, "Card", SAND)
        p.slab((0, .247, -.359), (w+.062, .018, .038), PEACH)
        for k in range(3):
            u = (k-1)*w*.334
            p.slab((u, .1005, -.355), (.011, .275, .031), PEACH)
        if i in (0, 2, 4):
            p.slab((0, -.103, -.411), (.233, .177, .142), BIND)
            p.slab((0, -.133, -.491), (.162, .084, .035), WARM, "Lamplight", GOLD)
    # Mitred caps bridge the triangular inside returns of the curved cornice.
    p.local()
    knots = [j*BAY for j in (-6, -4, -2, 0, 2, 4)]
    p.band([at(x, CAP+.414, -.479) for x in knots], [at(x, CAP+.414, .418) for x in knots],
           (0, -.061, 0), CUT, "Card", FROST)
    p.band([at(x, CAP+.361, -.404) for x in knots], [at(x, CAP+.361, .381) for x in knots],
           (0, -.389, 0), CREAM, "Card", PAPER)
    for x in knots[1:-1]:
        p.beam(at(x, CAP+.418, -.466), at(x, CAP+.418, .373), .013, SAND, normal=Y)
    for i in range(4):
        h = LINTEL+i*STOREY
        p.slab((4.788, h+1.242, bend(4.72)-.046), (.203, 2.562, .475), CREAM, "Card", SILL)


def west_facade(book: Book, upper: Part) -> None:
    # Preserve the local Letter anchors. Only the pier's world height changes.
    offset = 3.96
    x, z, yaw = -7.347, -4.711, -11
    plinth = book.part("WestFoundation", (x, 0, z), (0, yaw, 0))
    title = book.part("WestEnd", (x, offset, z), (0, yaw, 0), upper)
    for p, base, top in ((plinth, .119, LINTEL), (title, LINTEL, CAP+.517)):
        origin = 0 if p is plinth else offset
        h = top-base
        p.local((0, -origin, 0))
        wall(p, 0, base+h*.5, -.638, 1.826, h, 2.179, PARCHMENT, "Card", PAPER, CUT)
        n = round(h/.471)
        for j in range(n):
            a, b = base+j*h/n, base+(j+1)*h/n
            for i in range(4):
                u = -.913+i*.4565
                dye = (PARCHMENT, PALE, PAPER, "f7e8cf")[(i*7+j*3+(j//6))%4]
                _tissue(p, u+.004, a+.004, u+.452, b-.004, -.647, dye)
                _tissue(p, u, a, u+.007, b, -.649, "edd1a6")
            p.slab((0, a, -.646), (1.835, .009, .014), PEACH)
        for side in (-1, 1):
            u = side*.913
            p.slab((u, base+h*.5, -.635), (.049, h, .047), CUT)
            p.local((u, -origin, .351), (0, -90*side, 0))
            for level in range(5):
                start = .127 if not level else LINTEL+(level-1)*STOREY
                if not base-.05 < start < top-.05:
                    continue
                casement(p, 0, start+.364, .921, 1.792, -.094, level+14, 2)
            p.local((0, -origin, 0))
        p.local()
    plinth.slab((0, .207, .394), (1.929, .361, 2.142), SHUTTER, "Card", BIND)
    plinth.slab((0, .43, .388), (1.917, .116, 2.191), CUT, "Card", SAND)
    title.local((0, -offset, 0))
    title.slab((0, CAP+.564, .422), (1.968, .169, 2.331), CREAM, "Card", CORE)
    title.slab((0, CAP+.682, .416), (1.982, .082, 2.342), CUT, "Card", PAPER)
    title.slab((0, 7.914, -.69), (.994, .047, .071), BRASS, "Gold", KRAFT)
    title.local()
    # The small paper flight sequence shares the raised brush cuts on the south gate.
    name = book.part("SchoolName", (-.697, 5.792, -.664), parent=title)
    wall(name, 0, -.661, -.025, .322, 1.93, .044, BIND, "Kraft", BRASS)
    for i in range(6):
        name.local((0, -.268*i, -.036), scale=(1, 1, .634))
        letter_stamp(name, i, .244)
    name.local()
    wall(name, 0, -1.775, -.025, .181, .172, .046, "b33136", "Origami", CUT)
    book.block((-7.357, .086, -4.384), 1.851, 2.257, LINTEL-.062, yaw)


def _bay(p: Part, x: float, y: float, w: float, seed: int, *, clear: bool = False) -> None:
    wall(p, x, y+.175, -.094, w+.012, .564, .318, PARCHMENT, "Card", SILL)
    wall(p, x, y+.375, -.112, w+.022, .051, .079, CUT)
    wall(p, x, y+STOREY-.081, -.104, w+.012, .233, .269, CREAM, "Card", PEACH)
    wall(p, x-w*.5+.038, y+1.295, -.113, .171, STOREY-.247, .294, PAPER, "Card", SILL)
    casement(p, x+.061, y+.451, w-.167, STOREY-.606, -.037, seed, 3, clear=clear)
    if w > 1.823:
        p.slab((x+.061, y+1.415, -.088), (.041, 1.881, .108), BIND)
    if seed%3 == 0:
        p.slab((x+.097, y+.287, -.126), (.361, .133, .054), BLUE_GREY, "Punched", INK)


def _east_end(book: Book, upper: Part) -> None:
    x, z = 7.325, -3.711
    ground = book.part("EastFoundation", (x, 0, z))
    body = book.part("EastEnd", (x, 0, z), parent=upper)
    width, depth = 1.152, 2.213
    for p, y, h in ((ground, .059, LINTEL-.059), (body, LINTEL, CAP-LINTEL+.426)):
        p.slab((0, y+h*.5, 0), (width, h, depth), CUT, "Card", PAPER)
        for j in range(round(h/.537)):
            p.slab((0, y+.238+j*.522, -depth*.5-.004), (width+.001, .013, .014), PEACH)
        for i in range(5):
            bottom = .091 if i == 0 else LINTEL+STOREY*(i-1)
            if not y-.03 < bottom < y+h-.053:
                continue
            p.local((width*.5, 0, .024), (0, -90, 0))
            casement(p, 0, bottom+.497, 1.261, 1.693, -.099, i+4, 3)
            p.local()
        for u in (-.166, .199):
            p.slab((u, y+h*.5, -depth*.5-.014), (.028, h, .033), SILL)
    ground.slab((0, .199, 0), (width+.058, .284, depth+.061), BLUE_GREY)
    body.slab((0, CAP+.527, 0), (width+.182, .207, depth+.157), PARCHMENT, "Card", SILL)
    body.slab((0, CAP+.642, 0), (width+.196, .033, depth+.163), CUT)
    book.block((x, .041, z), width, depth, LINTEL)


def _static_sides(book: Book) -> None:
    for s in (-1, 1):
        p = book.part(f"SideWindow{s}", (s*6.974, 0, .007), (0, -90*s, 0))
        for k in range(7):
            q = (k-3)*1.182
            wall(p, q, .41, -.082, 1.191, .783, .248, SAND, "Card", SILL)
            wall(p, q, 2.601, -.082, 1.191, .312, .247, CREAM, "Card", SILL)
            casement(p, q, .798, 1.075, 1.662, -.041, 9*k, 3, clear=True)
            wall(p, q-.573, 1.578, -.103, .112, 2.323, .282, PALE, "Card", CORE)
        book.block((s*6.974, .051, 0), .257, 8.19, 2.828)


def _office(book: Book, upper: Part, floor: int, x: float) -> None:
    """A real room behind each illuminated band of thin blue paper on the north side."""
    p = book.part(f"Office{floor}", (x, LINTEL+STOREY*floor, 4.093), (0, 180, 0), upper)
    p.slab((0, 1.269, 2.236), (3.531, 2.459, .092), PAPER, "Card", SILL)
    for sign in (-1, 1):
        p.slab((sign*1.733, 1.243, 1.184), (.093, 2.457, 2.223), PARCHMENT, "Card", SAND)
        p.slab((sign*1.62, 1.197, .453), (.237, 2.304, .148), KRAFT, "Kraft", SILL)
    p.slab((0, DESK+.041, .924), (2.714, .096, .828), VENEER, "Kraft", PEACH)
    for sign in (-1, 1):
        p.slab((sign*1.123, DESK*.501, .984), (.239, DESK, .461), PEACH)
        p.slab((sign*.919, 1.472, 2.011), (1.267, .077, .371), KRAFT, "Kraft", CORE)
        for j in range(9):
            u = sign*(.42+.119*j)
            h = .206+.055*((j*5+floor)%4)
            wall(p, u, 1.505+h*.5, 1.825, .105, h, .317, SPINES[(j*3+floor)%len(SPINES)], "Book")
    p.local((-.636, DESK+.091, .907), (0, -11, 0))
    open_book(p, .641, TEAL)
    p.local((.639, DESK+.093, 1.034), scale=(.718, .718, .718))
    table_lamp(p, BIND)
    p.local()
    p.slab((0, 2.321, 1.257), (1.791, .075, .341), WARM, "Lamplight", CUT)


def upper_ranges(book: Book, upper: Part) -> None:
    _static_sides(book)
    _east_end(book, upper)
    p = book.part("EasternAndWesternBays", parent=upper)
    for side in (-1, 1):
        # Four continuous courses run the full depth of each wing.
        p.local((side*7.029, 0, -.127), (0, -90*side, 0))
        for j in range(5):
            u = (j-2)*1.712
            for i in range(4):
                _bay(p, u, LINTEL+i*STOREY, 1.712, j*3+i*5+side)
        for u in (-4.221, 4.22):
            p.slab((u, LINTEL+5, -.128), (.227, CAP-LINTEL+.141, .325), PARCHMENT, "Card", SILL)
        p.slab((0, CAP+.038, -.035), (8.771, .349, .322), CREAM, "Card", PAPER)
    p.local((0, 0, 4.144), (0, 180, 0))
    for j in range(8):
        u = (j-3.5)*1.765
        for i in range(4):
            clear = (i == 1 and j in (1, 2)) or (i == 3 and j in (5, 6))
            _bay(p, u, LINTEL+i*STOREY, 1.765, j+5*i, clear=clear)
    for u in (-7.014, -.006, 7.014):
        p.slab((u, LINTEL+5.141, -.147), (.214, 10.419, .367), PARCHMENT, "Card", SILL)
        for k in range(9):
            p.slab((u, LINTEL+.278+k*1.193, -.344), (.227, .017, .034), PEACH)
    p.slab((0, CAP+.033, -.022), (14.431, .339, .39), CREAM, "Card", SAND)
    p.slab((0, CAP+.232, -.037), (14.456, .087, .427), FROST, "Card", SILL)
    _office(book, upper, 1, 3.53)
    _office(book, upper, 3, -3.53)
