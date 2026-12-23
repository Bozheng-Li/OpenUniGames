"""A sail-shaped arc, two walking lanes, and a paper armillary globe."""
from __future__ import annotations

from craft import Book, Vector, Y, CORE, CREAM, CUT, GOLD, NAVY, PALE, RED, SUN, TEAL, bezier
from fixtures import open_book, table_lamp
from joinery import column, wall
from north_globe import armillary
from north_stock import OAK, SLATE, WARM, WINE, Site, cover, deck, nameplate, pot, rails, ribbon


def _beam(book: Book, site: Site) -> None:
    lid = cover(book, (0, 3.113, .084))
    p = book.part("SailCrown", parent=lid)
    xs = [i*site.width/32 for i in range(-16, 17)]

    def trace(y: float, z: float) -> list[Vector]:
        return [Vector((x, y+.0037*x*x, z+.026*x*x)) for x in xs]

    for y, lip, tail, depth, face, edge in (
        (3.185, -.946, .004, .092, SLATE, NAVY),
        (3.259, -1.004, .038, .089, CUT, CORE),
        (4.016, -1.025, .068, .781, PALE, "ead2ac"),
        (4.048, -1.05, .092, .064, CREAM, CUT),
        (4.104, -1.036, .081, .056, WARM, CORE),
    ):
        p.band(trace(y, lip), trace(y, tail), (0, -depth, 0), face, "Card", edge, CUT)
    for x in xs[1:-1]:
        y, z = .0037*x*x, .026*x*x
        p.beam((x, y+3.255, z-1.029), (x, y+4.027, z-1.029), .012, "ceb892")
        p.beam((x, y+3.255, z+.072), (x, y+4.027, z+.072), .012, CORE)
        p.beam((x, y+4.108, z-1.036), (x, y+4.108, z+.081), .011, OAK)
    for j in range(-7, 8):
        x = j*.827
        y, z = .0037*x*x, .026*x*x
        p.slab((x, 3.088+y, z-.457), (.119, .031, .634), "ffe1a7", "Lamplight")
    p.stroke(trace(3.238, -1.008), .021, GOLD, "Gold")
    p.stroke(trace(3.667, .08), .064, WINE, "Kraft")
    for x in (-1.74, 1.74):
        p.slab((x, 3.642, -1.005), (.081, .497, .183), OAK)
    nameplate(book, site, WINE)


def _gallery(book: Book, ground: float) -> None:
    p = book.part("GlobePortal")
    for side in (-1, 1):
        x = 1.279*side
        h = 3.146-ground
        p.slab((x, ground+h*.5, -.434), (.317, h, .701), CREAM, "Card", "ead6b6")
        p.slab((x, ground+.14, -.434), (.428, .28, .794), SLATE)
        for i in range(1, 5):
            p.slab((x, ground+h*i/5, -.434), (.323, .021, .718), CORE, "Kraft")
        p.slab((x, ground+h-.073, -.434), (.394, .164, .763), NAVY)
        book.block((x, ground, -.434), .358, .721, h)
        q = (side*3.956, ground, -.059)
        column(p, q, 3.16-ground, .268, CREAM)
        book.block(q, .342, .342, 3.12, role="Trunk")
        p.slab((side*4.383, 2.357, -.028), (1.076, .19, .461), PALE, "Card", CORE)
        p.slab((side*4.351, 2.231, -.021), (1.037, .068, .422), WARM)
        rail_x = side*3.778
        for k in range(3):
            z = .203+k*.499
            p.slab((rail_x, ground+.464, z), (.089, .885, .091), SLATE)
            p.disc((rail_x, ground+.926, z), .073, .086, GOLD, "Gold", 9)
            p.slab((rail_x, ground+.081, z), (.18, .156, .178), TEAL)
        rails(p, (rail_x, ground, .205), (rail_x, ground, 1.203),
              color=TEAL, height=.738, bars=2)
        book.block((rail_x, ground, .702), .137, 1.133, .895, role="Rail")
    p.slab((0, ground+.239, -.376), (2.488, .478, .691), PALE, "Card", WARM)
    p.slab((0, ground+.064, -.376), (2.484, .137, .748), SLATE)
    book.block((0, ground, -.376), 2.386, .727, .478)


def _orb(book: Book, ground: float) -> None:
    p = book.part("GlobeStand", (0, ground, -.4))
    p.cut([(-.728, 0), (.728, 0), (.492, .846), (-.492, .846)], -.623, 1.184, CUT,
          "Card", WARM, CREAM)
    p.cut([(-.668, .09), (.668, .09), (.619, .269), (-.619, .269)], -.643, .026, WINE,
          "Card", GOLD, WINE)
    p.slab((0, .872, 0), (1.122, .083, 1.199), CORE, "Corrugated", OAK)
    p.slab((0, .928, 0), (1.039, .052, 1.107), GOLD, "Gold")
    p.disc((0, .999, 0), .266, .112, SLATE, n=12)
    book.block((0, ground, -.412), 1.307, 1.197, 2.716)
    armillary(book, p, ground)


def _guardhouse(book: Book, ground: float) -> None:
    p = book.part("GateHouse")
    x, z = -5.382, -.452
    h, w = 3.16, 2.102
    for side in (-1, 1):
        u = x+side*w*.5
        ribbon(p, (u, .996 if side < 0 else z), (u, z if side < 0 else .996),
               ground, h, 2, 3, low=.843, upper=.961, clear=True, rim=SLATE, band=TEAL)
        book.block((u, ground, .269), .14, 1.448, h)
    ribbon(p, (x+w*.5, .996), (x-w*.5, .996), ground, h, 3, 8,
           low=.821, upper=.877, clear=True, rim=SLATE)
    book.block((x, ground, .996), w, .135, h)
    wall(p, x, ground+2.775, z-.028, w, .805, .153, CREAM)
    wall(p, x, ground+2.312, z-.073, w+.194, .178, .265, SLATE)
    p.slab((x, ground+2.42, -.594), (w+.16, .098, .557), CREAM, "Card", CORE)
    for i in range(4):
        p.slab((x-.817+i*.543, ground+2.3, -.655), (.218, .033, .052), GOLD, "Gold")
    p.slab((x, ground+h+.019, .271), (w+.217, .155, 1.742), PALE, "Card", CORE)
    counter = book.part("LostAndFound", (x, ground, .648))
    counter.slab((0, .368, 0), (1.865, .736, .481), WINE, "Kraft", OAK)
    counter.slab((0, .758, 0), (1.931, .079, .522), WARM, "Card", CORE)
    counter.local((.221, .798, -.031), (0, 8, 0))
    open_book(counter, .528)
    counter.local((-.56, .798, .067), scale=(.72, .72, .72))
    table_lamp(counter)
    book.block((x, ground, .648), 1.868, .517, .796, role="Table")


def _wave(book: Book, ground: float) -> None:
    p = book.part("EastCheek")
    x = 5.389
    p.slab((x, ground+1.611, .451), (2.104, 3.225, 1.197), PALE, "Card", "e6cca6")
    p.slab((x, ground+.153, .45), (2.151, .312, 1.227), SLATE, "Card", NAVY)
    p.slab((x, ground+3.213, .426), (2.178, .148, 1.317), CREAM, "Card", CORE)
    book.block((x, ground, .451), 2.104, 1.202, 3.225)
    for y in (.81, 1.45, 2.09, 2.73):
        p.slab((x, y, .45), (2.114, .011, 1.206), CORE)
    for dx in (-.734, -.241, .303, .763):
        for z in (-.151, 1.053):
            p.slab((x+dx, 1.648, z), (.009, 3.239, .013), WARM)
    for angle, z in ((0, -.164), (180, 1.081)):
        p.local((x, 0, z), (0, angle, 0))
        for i, (y, c) in enumerate(((.887, TEAL), (1.243, SUN), (1.58, RED))):
            path = bezier((-.963, y+.294, -.041*i), (-.153, y+.932, -.071*i),
                          (.232, y-.194, -.062*i), (.936, y+.376, -.091*i), 12)
            p.band(path, [v+Y*.171 for v in path], (0, 0, -.033), c, "Origami", GOLD)
        p.oval((.451, 2.423, -.041), .211, .211, .054, GOLD, "Gold", 16, CORE)
    p.local()
    for side in (-1, 1):
        q = (x+.605*side, ground, -.668)
        pot(p, q, 1.339, WINE)
        book.block(q, .559, .559, .52, role="Planter")


def north_gate(site: Site) -> Book:
    book = Book(site.id)
    ground = site.floor
    p = book.part("PedestrianLanes")
    deck(book, p, [(-6.49, -1.49), (6.49, -1.49), (6.49, 1.49), (-6.49, 1.49)],
         ground, "dccba8", [(-6.49, -1.49, 6.49, 1.49)])
    for side in (-1, 1):
        for i in range(7):
            p.slab((side*2.565, ground+.004, -1.344+i*.438), (1.55, .008, .172), CUT)
        for x in (1.683, 3.398):
            p.slab((side*x, ground+.006, 0), (.029, .011, 2.931), WINE)
    _beam(book, site)
    _gallery(book, ground)
    _orb(book, ground)
    _guardhouse(book, ground)
    _wave(book, ground)
    return book
