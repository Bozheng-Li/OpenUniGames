"""Table settings, serving bays, a crane game and the tasting counter."""
from __future__ import annotations

from math import cos, sin, tau

from craft import (
    Book, Part, P, Vector, X, Y, Z, CORE, CREAM, CUT, GOLD, LEAF, MINT, NAVY, PALE, RED, SHADOW,
    SUN, TEAL, bezier, tint,
)
from joinery import wall
from north_stock import AQUA, BRICK, CHAIR, DESK, MOSS, OAK, SLATE, TERRA, WARM, WINE, Site

_CORAL = "d85035"
_PLUM = "9a516d"
_LIME = "abca58"
SILL_DYE = "ca8d52"


def _bowl(p: Part, pos: P, dye: str, *, size: float = 1) -> None:
    q = Vector(pos)
    p.rod(q, q+Y*.134*size, .088*size, dye, n=10, top=.162*size)
    p.disc(q+Y*.14*size, .169*size, .021*size, CUT, "Card", 10)
    p.disc(q+Y*.149*size, .142*size, .016*size, SUN, "Card", 10)
    for j in range(6):
        a = tau*j/6
        spot = q + Vector((.089*cos(a), .151, .089*sin(a)))*size
        p.rod(spot, spot+Y*.029*size, .039*size, (LEAF, RED, PALE)[j%3], n=5, top=.019*size)
    for i in range(2):
        p.beam(q+Vector((-.173, .171, .128-i*.039))*size,
               q+Vector((.245, .172, -.039-i*.036))*size, .017*size, SHADOW, "Kraft")


def _bun(p: Part, q: Vector) -> None:
    p.rod(q, q+Y*.072, .089, "f5b55e", n=8, top=.113)
    p.rod(q+Y*.072, q+Y*.158, .114, PALE, n=8, top=.051)
    for i in range(5):
        a = tau*i/5
        d = Vector((cos(a), 0, sin(a)))
        p.beam(q+Y*.091+d*.094, q+Y*.162+d*.037, .016, WARM)
    p.disc(q+Y*.169, .026, .018, MOSS, n=5)


def _tray(p: Part, pos: P) -> None:
    q = Vector(pos)
    p.slab(q+Y*.023, (.534, .046, .346), MINT, "Card", TEAL)
    p.slab(q+Y*.046, (.487, .013, .292), CUT, "Card", CORE)
    _bun(p, q+X*.102+Y*.053)
    _bun(p, q-X*.122+Y*.053+Z*.019)


def _chair(p: Part, dye: str) -> None:
    for s in (-1, 1):
        x = s*.163
        p.stroke([(x*1.18, .022, .211), (x, CHAIR, .136), (x, CHAIR, -.171),
                  (x*1.14, .021, -.255)], .043, SLATE)
        p.beam((x, CHAIR, -.171), (x, CHAIR+.423, -.247), .039, SLATE)
    p.flat([(-.246, -.212), (.246, -.212), (.246, .163), (.197, .215),
            (-.197, .215), (-.246, .166)], CHAIR+.017, .076, dye, "Card", CORE)
    p.cut([(-.237, CHAIR+.267), (.237, CHAIR+.267), (.253, CHAIR+.438),
           (.212, CHAIR+.498), (-.212, CHAIR+.498), (-.254, CHAIR+.439)],
          -.248, .042, dye, "Card", CORE, tint(dye, .119))
    p.slab((0, CHAIR+.404, -.251), (.226, .028, .015), CUT)


def dining(book: Book, name: str, at: P, dye: str, *, pedestal: bool, snack: bool) -> None:
    p = book.part(name, at)
    if pedestal:
        p.disc((0, .057, 0), .316, .057, SLATE, n=12, edge=CORE)
        p.rod((0, .039, 0), (0, DESK-.037, 0), .083, SLATE, n=8)
        p.disc((0, DESK, 0), .537, .087, PALE, n=16, edge=OAK)
        p.ring((0, DESK+.004, 0), .505, .024, .012, dye, n=16)
        width, depth, seat = 1.008, 1.008, .768
    else:
        width, depth, seat = 1.124, .743, .614
        p.slab((0, DESK-.04, 0), (width, .08, depth), WARM, "Kraft", OAK)
        for x in (-.413, .413):
            p.slab((x, DESK*.5, 0), (.117, DESK-.079, .496), SLATE)
            p.slab((x, .06, 0), (.189, .12, .56), TEAL)
    if snack:
        _tray(p, (-.104, DESK+.002, -.037))
    else:
        _bowl(p, (-.137, DESK+.003, -.084), dye)
        _bowl(p, (.076, DESK+.003, .191), TEAL, size=.792)
    p.rod((.303, DESK, -.069), (.303, DESK+.231, -.069), .078, CREAM, n=8, top=.1)
    p.rod((.303, DESK+.07, -.069), (.303, DESK+.143, -.069), .091, dye, n=8, top=.096)
    p.disc((.303, DESK+.243, -.069), .102, .018, CUT, n=8)
    p.beam((.297, DESK+.225, -.053), (.345, DESK+.37, -.081), .017, RED)
    book.block(at, width, depth, DESK, role="Table")
    for side in (-1, 1):
        p.local((0, 0, side*seat), (0, 0 if side < 0 else 180, 0))
        _chair(p, dye)
        book.block(Vector(at)+Z*(side*seat), .493, .458, CHAIR, role="Seat")
        book.block(Vector(at)+Z*(side*(seat+.217))+Y*CHAIR, .475, .051, .484, role="Rail")


def _fruit(p: Part, at: P, hue: str, n: int) -> None:
    q = Vector(at)
    p.slab(q+Y*.083, (.536, .154, .441), TERRA, "Kraft", OAK)
    for j in range(n):
        spot = q+Vector(((j%3-1)*.137, .157+(j//6)*.114, ((j//3)%2-.5)*.152))
        p.rod(spot, spot+Y*.079, .067, tint(hue, .091*(j%3)), n=6, top=.056)
        if j%2 == 1:
            p.beam(spot+Y*.065, spot+Y*.11+X*.027, .021, MOSS)


def food_stall(book: Book, name: str, at: P, dye: str, *, buns: bool) -> None:
    p = book.part(name, at)
    p.slab((0, .423, 0), (4.162, .846, .797), dye, "Corrugated", OAK)
    p.slab((0, .113, 0), (4.195, .154, .842), SLATE)
    p.slab((0, .898, 0), (4.222, .117, .921), PALE, "Card", CORE)
    for i in range(4):
        x = -1.526+1.027*i
        wall(p, x, .513, -.411, .913, .491, .035, tint(dye, .141), "Kraft", CORE)
        p.oval((x, .639, -.437), .052, .041, .042, GOLD, "Gold", 8)
        p.slab((x, .979, -.124), (.841, .048, .491), CUT, "Card", SILL_DYE)
        if buns:
            for j in range(5):
                _bun(p, Vector((x+(j%3-1)*.233, 1.006, -.243+(j//3)*.244)))
        else:
            for j in range(2):
                _bowl(p, (x-.218+.386*j, 1.004, -.116), (WINE, TEAL)[j])
        wall(p, x, 1.559, -.417, .429, .165, .034, WARM, "Stationery", CORE)
        for j in range(3):
            wall(p, x-.094+.087*j, 1.557, -.423, .029, .068+.023*(j%2), .009, SLATE)
    for x in (-2.013, -.021, 2.013):
        p.slab((x, 1.544, .318), (.073, 1.164, .091), SLATE)
        p.beam((x, 1.611, .337), (x, 1.611, -.393), .052, SLATE)
    p.slab((0, 1.593, .207), (4.193, .044, .332), AQUA, "Cellophane")
    p.face([(-2.05, .977, -.394), (-2.05, 1.311, -.394),
            (2.05, 1.311, -.394), (2.05, .977, -.394)], AQUA, "Cellophane")
    p.slab((0, 2.159, .025), (4.419, .137, .88), SLATE, "Card", OAK)
    for j in range(9):
        x = (j-4)*.466
        p.cut([(x-.219, 2.158), (x+.219, 2.158), (x+.219, 1.877), (x, 1.811),
               (x-.219, 1.877)], -.433, .061, dye if j%2 == 0 else PALE, "Origami", SILL_DYE)
        p.oval((x, 2.007, -.449), .061, .055, .021, GOLD, "Gold", 8)
    book.block(at, 4.241, .881, 2.198)


def minimart(book: Book, at: P) -> None:
    p = book.part("CornerShop", at)
    p.slab((0, 1.119, .262), (2.934, 2.201, .096), SLATE, "Card", NAVY)
    for i in range(4):
        y = .243+i*.509
        p.slab((0, y, 0), (2.946, .082, .541), CUT, "Card", TERRA)
        for j in range(9):
            dye = (TEAL, WARM, _CORAL, MOSS, _PLUM)[(i*3+j//2)%5]
            x = (j-4)*.311
            if i%2:
                p.rod((x, y+.044, 0), (x, y+.339, 0), .091, dye, n=7, top=.116)
                p.disc((x, y+.372, 0), .119, .041, CUT, n=7)
                p.oval((x, y+.192, -.111), .049, .057, .024, CUT, "Stationery", 7)
            else:
                p.slab((x, y+.217, 0), (.237, .346, .255), dye, "Card", tint(dye, .134))
                wall(p, x, y+.244, -.139, .151, .121, .022, PALE, "Stationery", CORE)
    for x in (-1.449, 1.449):
        p.slab((x, 1.136, .009), (.082, 2.276, .573), TEAL)
    p.slab((0, 2.212, 0), (3.051, .149, .683), MOSS, "Card", MINT)
    book.block(at, 3.008, .622, 2.227)


def fruit_bar(book: Book, at: P) -> None:
    p = book.part("FruitAndTea", at)
    p.slab((0, .458, 0), (3.054, .917, .617), TEAL, "Corrugated", MOSS)
    p.slab((0, .943, 0), (3.122, .077, .671), PALE, "Card", WARM)
    for i, color in enumerate((SUN, LEAF, RED)):
        _fruit(p, (-1.163+i*.574, .983, 0), color, 7)
    for i, color in enumerate((_PLUM, _CORAL, _LIME)):
        x = .518+i*.347
        p.rod((x, .978, .019), (x, 1.546, .019), .119, color, "Washi", 10, .148)
        p.disc((x, 1.594, .019), .157, .061, CUT, n=10)
        p.disc((x, 1.639, .019), .073, .045, WINE, n=8)
        p.stroke([(x, 1.11, -.112), (x, 1.11, -.203), (x, 1.061, -.203)], .036, SLATE)
        wall(p, x, 1.339, -.122, .18, .137, .041, PALE, "Stationery", CORE)
    book.block(at, 3.108, .662, .986, role="Table")


def _bear(p: Part, q: Vector, dye: str) -> None:
    p.oval(q-Y*.243, .181, .174, .128, dye, "Origami", 10, CORE)
    for side in (-1, 1):
        p.oval(q+Vector((side*.158, .104, .013)), .087, .087, .089, dye, "Origami", 9)
        p.oval(q+Vector((side*.144, .107, .008)), .051, .051, .029, CUT, "Origami", 8)
        p.oval(q+Vector((side*.132, -.366, -.013)), .079, .072, .104, dye, "Origami", 7)
    p.oval(q-Z*.034, .217, .181, .166, dye, "Origami", 12, CORE)
    for side in (-1, 1):
        p.oval(q+Vector((side*.079, .006, -.041)), .019, .024, .022, NAVY, n=7)
    p.oval(q+Vector((0, -.066, -.046)), .082, .059, .029, CUT, n=10)
    p.oval(q+Vector((0, -.053, -.056)), .031, .022, .023, WINE, n=8)


def crane_game(book: Book, site: Site) -> None:
    at = Vector((1.917, site.floor, 1.176))
    p = book.part("PrizeArcade", at)
    p.slab((0, .361, 0), (1.314, .717, .956), _CORAL, "Card", BRICK)
    p.slab((0, .101, 0), (1.398, .176, 1.017), WINE)
    wall(p, -.164, .396, -.49, .665, .314, .049, NAVY)
    wall(p, -.164, .449, -.506, .606, .165, .028, SLATE)
    p.slab((0, .742, -.082), (1.367, .091, 1.174), WARM, "Card", CORE)
    p.rod((.329, .765, -.587), (.329, .891, -.587), .021, NAVY, n=6)
    p.rod((.329, .884, -.587), (.329, .951, -.587), .065, RED, n=8, top=.054)
    p.disc((.061, .808, -.588), .066, .043, TEAL, n=8)
    wall(p, 0, 1.472, .431, 1.277, 1.379, .052, "7cbdbe", "Origami", CORE)
    for s in (-1, 1):
        p.slab((s*.609, 1.456, 0), (.019, 1.351, .836), AQUA, "Cellophane")
        for z in (-.42, .416):
            p.slab((s*.616, 1.451, z), (.084, 1.362, .081), _CORAL)
    p.slab((0, .885, -.439), (1.149, .197, .017), AQUA, "Cellophane")
    for s in (-1, 1):
        p.face([(s*.569, .992, -.442), (s*.569, 2.052, -.442), (s*.419, 2.052, -.442),
                (s*.397, 1.211, -.442)], AQUA, "Cellophane")
    p.slab((0, 2.153, .116), (1.386, .236, .803), _CORAL, "Card", WINE)
    p.slab((0, 2.153, -.452), (1.386, .155, .146), _CORAL, "Card", WINE)
    for i in range(7):
        p.oval((.181*(i-3), 2.142, -.526), .044, .044, .029, PALE if i%2 else SUN, "Lamplight", 8)
    for i in range(9):
        q = Vector((.382*(i%3-1), .854+.096*(i//6), .238*((i//3)%3-1)))
        p.rod(q-Y*.079, q+Y*.071, .149, (SUN, MINT, PALE, RED)[i % 4], n=7, top=.101)
    arm = book.part("Exhibit", at+Vector((0, 2.047, -.237)))
    arm.rod((0, 0, 0), (0, -.29, 0), .027, SLATE, n=6)
    arm.rod((0, -.269, 0), (0, -.348, 0), .083, GOLD, "Gold", 8)
    for side in (-1, 1):
        arm.stroke([(0, -.29, 0), (side*.196, -.376, 0), (side*.162, -.526, 0)], .037, SLATE)
    _bear(arm, Vector((0, -.559, -.08)), SUN)
    book.block(at-Z*.053, 1.378, 1.126, 2.273)


def pan_tasting(book: Book, site: Site) -> None:
    at = Vector((1.943, site.floor, 1.104))
    p = book.part("SamplingTrolley", at)
    for x in (-.507, .507):
        for z in (-.318, .318):
            p.oval((x, .102, z-.036), .106, .106, .074, NAVY, n=9)
            p.oval((x, .102, z-.048), .046, .046, .091, WARM, n=8)
            p.slab((x, .533, z), (.088, .796, .087), SLATE)
    for y in (.243, .849):
        p.slab((0, y, 0), (1.312, .085, .817), WARM, "Kraft", OAK)
    for x in (-.348, .018, .351):
        for i in range(3):
            p.disc((x, .303+.055*i, 0), .164, .043, CUT, n=9, edge=CORE)
    p.disc((0, .948, 0), .292, .117, WINE, n=12, edge=OAK)
    p.disc((0, 1.012, 0), .252, .062, GOLD, "Lamplight", 12)
    pan = book.part("Exhibit", at+Y*1.121)
    pan.rod((0, -.119, 0), (0, .078, 0), .221, SLATE, n=16, top=.371)
    pan.disc((0, .079, 0), .337, .029, TERRA, n=16)
    pan.ring((0, .112, 0), .377, .031, .041, NAVY, n=16)
    for s in (-1, 1):
        pan.stroke([(s*.322, .048, -.103), (s*.489, .149, -.097), (s*.489, .149, .097),
                    (s*.322, .048, .103)], .053, NAVY)
    for j in range(19):
        a, r = j*2.407, .065*(j**.5)
        q = Vector((cos(a)*r, .081+(19-j)*.004, sin(a)*r))
        pan.rod(q, q+Y*.089, .066, (LEAF, RED, PALE, SUN)[j%4], n=5, top=.041)
    for j in range(3):
        x, z = (j-1)*.183, .086*(j%2)
        strip = bezier((x, .179, z), (x-.244, .41, z), (x+.211, .51, z), (x-.051, .733, z), 8)
        pan.band(strip, [q+X*.039 for q in strip], (0, 0, .013), CUT, "Frost")
    book.block(at, 1.293, .819, .901, role="Table")
