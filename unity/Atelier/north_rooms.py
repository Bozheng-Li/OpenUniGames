"""Scale bunks, library lights, drying racks, a welcome desk and two mementoes."""
from __future__ import annotations

from math import cos, pi, sin

from craft import (
    Book, Part, P, Vector, X, Y, Z, CORE, CREAM, CUT, GOLD, MINT, PALE, RED, ROSE, SUN, TEAL,
    tint, turn,
)
from fixtures import open_book, table_lamp
from joinery import SPINES, wall
from lettering import capitals, mail_plane
from north_stock import AQUA, BRICK, CHAIR, DESK, OAK, SLATE, WARM, WINE, Site, pot

_NAVY = "3e6c88"
_TRIM = "346579"
_BIRCH = "d5aa76"
_APRON = "86b5bf"
_TEAL = "367c81"


def _books(p: Part, q: P, n: int, seed: int) -> None:
    for j in range(n):
        x, y, z = q
        h = .198+.039*((j*7+seed)%4)
        dye = SPINES[(j+seed*3)%len(SPINES)]
        wall(p, x+j*.071, y+h*.5, z, .063, h, .178, dye, "Book", CORE)
        if j%2:
            wall(p, x+j*.071, y+h*.76, z-.009, .042, .021, .028, CUT)


def _chair(p: Part, hue: str) -> None:
    for side in (-1, 1):
        x = .176*side
        p.stroke([(x*1.413, .028, -.208), (x, CHAIR-.06, -.137),
                  (x, CHAIR-.06, .143), (x*1.391, .028, .213)], .039, SLATE)
        p.beam((x, CHAIR-.13, -.151), (x, CHAIR+.421, -.282), .037, SLATE)
    p.slab((0, CHAIR-.021, 0), (.49, .061, .451), hue, "Card", CUT)
    p.cut([(-.217, CHAIR+.253), (.218, CHAIR+.253), (.273, CHAIR+.482),
           (.198, CHAIR+.539), (-.209, CHAIR+.539), (-.259, CHAIR+.471)], -.259, .058,
          hue, "Card", CUT, tint(hue, .132))
    wall(p, 0, CHAIR+.44, -.276, .177, .026, .037, _APRON)


def _safety_rail(p: Part, hue: str) -> None:
    # Four physical slots in the face of the bunk, with a thin birch lip.
    z = -.516
    for row in range(3):
        wall(p, -.04, 1.776+.184*row, z, 1.977, .121, .069, hue, "Card", CUT, _NAVY)
    for j in range(2):
        y = 1.866+j*.184
        for x, width in ((-.876, .306), (-.041, .452), (.771, .355)):
            wall(p, x, y, z, width, .093, .063, hue, "Card", _BIRCH)
    p.slab((-.04, 2.211, -.485), (2.014, .056, .093), CUT, "Card", CORE)


def _loft(book: Book, name: str, base: P, yaw: float, seed: int, *, curtain: bool = False) -> None:
    p = book.part(name, base, (0, yaw, 0))
    hue = (_NAVY, _TEAL, "53789b", _TRIM)[seed%4]
    p.slab((0, .821, .447), (2.131, 1.651, .047), WARM, "Kraft", OAK)
    for s in (-1, 1):
        p.slab((s*1.063, 1.088, 0), (.067, 2.174, .942), PALE, "Card", _BIRCH)
        p.slab((s*1.048, .059, -.022), (.11, .111, .946), _TRIM)
        wall(p, s*1.061, 1.092, -.481, .069, 2.191, .047, CUT, "Card", CORE)
    p.slab((0, 1.651, 0), (2.161, .119, .961), CUT, "Card", WARM)
    p.slab((0, 1.749, 0), (2.029, .089, .824), PALE, "Card", MINT)
    p.slab((-.188, 1.853, 0), (1.541, .122, .796), tint(hue, .389), "Washi", hue)
    for j in range(4):
        p.slab((-.849+j*.374, 1.919, 0), (.041, .011, .791), MINT)
    p.slab((.78, 1.854, .043), (.386, .157, .633), CUT, "Card", WARM)
    _safety_rail(p, hue)
    for x in (.607, .958):
        p.beam((x, 0, -.719), (x, 1.767, -.516), .039, _TRIM)
    for j in range(6):
        p.slab((.781, .247+.264*j, -.692+.03*j), (.39, .056, .071), CUT, "Card", _TRIM)
    if curtain:
        p.rod((-.977, 1.543, -.408), (.499, 1.543, -.408), .029, OAK, n=7)
        for i in range(14):
            a = -.988+i*.108
            d = .053*(1 if i%2 else -1)
            p.panel([(a, .243, -.381+d), (a+.108, .246, -.381-d),
                     (a+.108, 1.524, -.381-d), (a, 1.524, -.381+d)],
                    (0, 0, .01), _APRON if i%2 else _TRIM, "Washi", CORE)
            if i%2:
                p.beam((a, 1.484, -.395), (a, 1.57, -.438), .026, CUT)
        p.slab((-.277, .153, .018), (1.464, .093, .78), _BIRCH)
    else:
        p.slab((-.211, DESK-.027, .013), (1.626, .061, .779), PALE, "Card", _BIRCH)
        p.slab((-.311, 1.183, .301), (1.435, .056, .286), WARM, "Kraft", CORE)
        _books(p, (-.899, 1.216, .173), 7, seed)
        p.slab((-.786, .383, .027), (.473, .708, .673), _BIRCH)
        for j in range(3):
            wall(p, -.789, .153+.226*j, -.343, .43, .202, .042, CUT, "Card", WARM)
            p.slab((-.79, .198+.226*j, -.359), (.105, .022, .026), _TRIM)
        p.local((-.299, DESK+.003, -.1), (0, -11, 0))
        open_book(p, .493, WINE)
        p.local((.221, DESK+.003, .102), scale=(.602, .602, .602))
        table_lamp(p, hue)
        p.local((-.257, 0, -.716), (0, seed*.76-8, 0))
        _chair(p, hue)
        q = Vector(base)+turn(0, yaw, 0) @ Vector((-.257, 0, -.716))
        book.block(q, .526, .492, CHAIR, yaw, "Seat")
        book.block(q+turn(0, yaw, 0) @ Vector((0, CHAIR, -.244)), .476, .073, .506, yaw, "Rail")
        p.local()
    p.slab((.804, .812, .068), (.479, 1.544, .731), _BIRCH, "Kraft", _BIRCH)
    wall(p, .799, .818, -.321, .425, 1.511, .046, CUT, "Card", WARM)
    p.slab((.681, .987, -.36), (.039, .159, .038), _TRIM)
    book.block(base, 2.19, .99, 2.184, yaw)
    q = Vector(base)+turn(0, yaw, 0) @ Vector((.773, 0, -.591))
    book.block(q, .419, .191, 1.692, yaw, "Rail")


def _kettle(p: Part, at: P, dye: str) -> None:
    q = Vector(at)
    p.rod(q, q+Y*.339, .143, dye, n=9, top=.108)
    p.disc(q+Y*.072, .147, .045, WARM, n=9)
    p.disc(q+Y*.37, .131, .042, CUT, n=9)
    p.disc(q+Y*.407, .064, .053, _TRIM, n=7)
    p.stroke([q+X*.071+Y*.339, q+X*.214+Y*.292,
              q+X*.229+Y*.122, q+X*.116+Y*.09], .037, dye)


def _welcome(book: Book, site: Site) -> None:
    q = Vector((3.009, site.floor, 6.682))
    p = book.part("WelcomeTable", q)
    p.slab((0, DESK*.5, .073), (2.631, DESK, .704), OAK, "Kraft", BRICK)
    p.slab((0, DESK-.013, 0), (2.841, .086, .928), PALE, "Card", CORE)
    p.slab((0, .392, -.277), (2.468, .587, .061), WINE)
    mail_plane(p, (0, .387, -.339), .418)
    p.local((-.218, DESK+.036, -.039), (0, 15, 0))
    open_book(p, .763)
    p.local()
    _kettle(p, (.839, DESK+.031, .092), TEAL)
    _kettle(p, (.488, DESK+.031, -.126), WINE)
    p.rod((-1.153, DESK+.027, -.217), (-1.153, 1.732, -.217), .036, _TRIM, n=7)
    p.disc((-1.153, DESK+.112, -.217), .123, .082, WARM, n=8)
    book.block(q, 2.741, .877, DESK, role="Table")
    prop = book.part("Exhibit", q+Vector((-1.153, 1.699, -.296)))
    for j, color in enumerate((BRICK, TEAL, SUN, ROSE, _NAVY, "b3c764")):
        prop.local(rot=(0, 0, 60*j))
        prop.panel([(0, 0, 0), (.366, .087, .005), (.543, .283, -.073), (.173, .28, -.111)],
                   (0, 0, .019), color, "Origami", CUT, CORE)
        prop.panel([(.173, .28, -.111), (.543, .283, -.073), (.067, .147, -.186)],
                   (0, 0, .016), tint(color, .284), "Origami", WARM)
        prop.panel([(.173, .28, -.111), (.067, .147, -.186), (0, 0, -.051)],
                   (0, 0, .013), tint(color, .188), "Origami", CUT)
    prop.local()
    prop.oval((0, 0, -.149), .089, .089, .213, GOLD, "Gold", 9, WINE)
    prop.oval((0, 0, -.172), .041, .041, .047, CUT, n=8)


def _suitcase(p: Part, at: P, color: str) -> None:
    q = Vector(at)
    for s in (-1, 1):
        p.oval(q+Vector((s*.207, .069, -.063)), .069, .069, .137, SLATE, n=9)
    p.panel([q+Vector((x, y, -.191)) for x, y in
             ((-.329, .157), (-.279, .084), (.29, .084), (.334, .15), (.334, .907),
              (.26, .977), (-.266, .977), (-.329, .903))], (0, 0, .398), color, "Kraft", CORE)
    for s in (-1, 1):
        p.slab(q+Vector((s*.191, .532, .004)), (.056, .91, .418), WARM, "Card", OAK)
        p.slab(q+Vector((s*.103, 1.102, .104)), (.028, .37, .039), SLATE)
    p.slab(q+Vector((0, 1.278, .103)), (.258, .073, .058), _TRIM)
    p.oval(q+Vector((-.036, .709, -.211)), .109, .107, .044, PALE, "Card", 10, OAK)
    _rect_star(p, q+Vector((-.038, .707, -.219)))


def _rect_star(p: Part, q: Vector) -> None:
    points = [(cos(i*pi*.2), sin(i*pi*.2)) for i in range(10)]
    p.panel([q+Vector((x, y, 0))*(.084 if i%2 else .038)
             for i, (x, y) in enumerate(points)], (0, 0, .019), RED, "Origami", GOLD)


def _check_in(book: Book, site: Site) -> None:
    p = book.part("Bedrolls", (3.363, site.floor, 8.129))
    p.slab((0, .984, .193), (3.578, 1.979, .151), WARM, "Kraft", OAK)
    for j in range(3):
        p.slab((0, .121+.67*j, -.037), (3.451, .107, .601), CUT, "Card", CORE)
        for i in range(6):
            q = Vector((-1.415+.557*i, .433+.67*j, -.312))
            c = (_TEAL, _APRON, ROSE, _BIRCH)[(j*2+i)%4]
            p.oval(q, .242, .242, .49, c, "Kraft", 11, tint(c, .282))
            p.oval(q-Z*.021, .159, .159, .037, CUT, "Card", 9)
            p.oval(q-Z*.031, .116, .116, .033, c, "Origami", 9)
            p.oval(q-Z*.039, .052, .052, .019, PALE, "Card", 8)
    for side in (-1, 1):
        p.slab((side*1.766, 1.067, -.089), (.094, 2.138, .671), OAK)
    book.block((3.363, site.floor, 8.029), 3.592, .716, 2.128)
    p = book.part("NewArrivals")
    for i, color in enumerate((WINE, BRICK, _TEAL)):
        q = (2.791+i*.74, site.floor, 3.727+i*.096)
        _suitcase(p, q, color)
        book.block(q, .673, .419, 1.003, role="Table")
    pot(p, (-1.652, site.floor, 3.771), 1.331, BRICK)
    book.block((-1.652, site.floor, 3.771), .635, .636, .546, role="Planter")


def welcome_room(book: Book, site: Site) -> None:
    _loft(book, "FirstBunk", (-2.993, site.floor, 8.021), 0, 3)
    _loft(book, "EastSun", (-4.912, site.floor, 5.209), -90, 2)
    _welcome(book, site)
    _check_in(book, site)


def _key_rack(book: Book, y: float) -> None:
    q = Vector((2.386, y, 6.891))
    p = book.part("KeyDesk", q)
    p.slab((0, .431, 0), (2.176, .863, .826), _TRIM, "Corrugated", OAK)
    p.slab((0, .877, 0), (2.281, .074, .902), PALE, "Card", WARM)
    for j in range(6):
        x = (j-2.5)*.349
        p.slab((x, .481, -.419), (.301, .531, .039), _APRON)
        p.oval((x, .632, -.457), .037, .037, .054, GOLD, "Gold", n=7)
    wall(p, 0, 1.61, .173, 2.014, 1.397, .122, OAK, "Kraft", WARM)
    wall(p, 0, 1.624, .121, 1.918, 1.271, .062, WARM, "Punched", CORE)
    for i in range(3):
        x = (i-1)*.602
        wall(p, x, 2.099, .096, .476, .224, .048, _TRIM, "Stationery", CUT)
        capitals(p, str(i+1), (x, 2.102, .061), .134, CREAM)
        p.rod((x, 1.882, .132), (x, 1.882, -.076), .032, _TRIM, n=7)
        p.oval((x, 1.881, -.097), .044, .044, .047, GOLD, "Gold", 8)
        if i:
            p.oval((x, 1.781, -.048), .099, .123, .043, CORE, "Gold", 10)
            p.oval((x, 1.759, -.055), .063, .084, .026, WARM, n=10)
            p.slab((x, 1.481, -.041), (.049, .446, .044), OAK)
            p.slab((x+.046, 1.305, -.043), (.133, .076, .043), OAK)
    prop = book.part("Exhibit", q+Vector((-.602, 1.884, -.054)))
    prop.local((0, -.136, 0), (90, 0, 0))
    prop.ring((0, .019, 0), .159, .035, .032, _TRIM, "Card", n=18, edge=CUT)
    prop.local()
    prop.oval((0, -.293, -.023), .117, .117, .069, GOLD, "Gold", 12, CORE)
    prop.oval((0, -.271, -.041), .053, .048, .037, WARM, n=9)
    prop.cut([(-.037, -.341), (.037, -.341), (.037, -.519), (.123, -.519),
              (.123, -.603), (.059, -.603), (.059, -.656), (.117, -.656),
              (.117, -.719), (-.037, -.719)], -.031, .066, GOLD, "Gold", CORE)
    prop.stroke([(.114, -.204, 0), (.212, -.301, 0), (.199, -.41, 0)], .023, _TEAL)
    prop.oval((.196, -.443, -.064), .084, .084, .108, "2f94e0", "Origami", 10, AQUA)
    prop.oval((.17, -.419, -.069), .026, .025, .034, CUT, n=7)
    p.local((.426, .918, -.187), (0, -12, 0))
    open_book(p, .544)
    book.block(q, 2.197, .837, 2.308)


def _hydration(book: Book, site: Site) -> None:
    y = site.floor
    p = book.part("WaterAndTeacups", (-2.891, y, 8.141))
    p.slab((-.456, .681, 0), (.692, 1.33, .569), PALE, "Card", CORE)
    p.slab((-.456, .872, -.283), (.566, .559, .069), _TRIM)
    for i, color in enumerate((RED, TEAL)):
        p.slab((-.562+.219*i, 1.023, -.334), (.087, .138, .156), color)
    p.slab((-.451, .591, -.263), (.632, .047, .311), SLATE)
    p.rod((-.45, 1.322, 0), (-.45, 1.517, 0), .122, AQUA, "Frost", 11, .262)
    p.rod((-.45, 1.517, 0), (-.45, 1.927, 0), .263, AQUA, "Frost", 11)
    for j in range(4):
        p.ring((-.45, 1.552+j*.124, 0), .278, .029, .024, _APRON, n=11)
    p.slab((.563, .446, 0), (1.074, .876, .651), _BIRCH, "Kraft", OAK)
    p.slab((.563, .903, 0), (1.182, .081, .681), CUT, "Card", WARM)
    for j, color in enumerate((_TEAL, WINE, BRICK)):
        _kettle(p, (.192+j*.353, .946, -.077+.087*(j%2)), color)
    book.block((-3.341, y, 8.109), .707, .686, 1.941)
    book.block((-2.332, y, 8.141), 1.176, .692, .949, role="Table")
    p = book.part("SunlitFern")
    for x in (-2.107, 2.216):
        pot(p, (x, y, 3.616), 1.016, TEAL)
        book.block((x, y, 3.616), .454, .455, .398, role="Planter")


def common_room(book: Book, site: Site) -> None:
    for i, (x, z, yaw) in enumerate(((-4.893, 4.719, -90), (-4.893, 7.056, -90),
                                     (4.893, 4.719, 90), (4.893, 7.056, 90))):
        _loft(book, f"DeskBunk{i+1}", (x, site.floor, z), yaw, i+1, curtain=i == 3)
    _key_rack(book, site.floor)
    _hydration(book, site)
