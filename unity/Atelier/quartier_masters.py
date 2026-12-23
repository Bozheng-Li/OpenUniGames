"""Three independent replacement books. Door and exhibit geometry comes from the third edition."""
from __future__ import annotations

from dataclasses import replace
from math import cos, sin, tau

from craft import Book, Part, Matrix, Vector, X, Z, CREAM, CUT, CORE, GOLD, PALE, RED, TEAL
from garden import CANOPY, LEMON
from lettering import capitals, mail_plane
from north_clinic import clinic
from north_life import _press
from north_residence import (
    _BACK, _DEPTH, _DENIM, _FLOOR, _FROST, _MIDDLE, _STONE, _casement, _hall,
    _jinsha_upper, _paired_half, _rear_portico,
)
from north_rooms import common_room, welcome_room
from north_stock import SITES, STOREY, BRICK, OAK, WARM, WINE, Site, cover, deck, roof_vent, spine
from north_yards import (
    _CLOVE, _LAWN, _MULBERRY, _POST, _SUN, _cycle_stand, _dryer, _name_wall, _porter, _rest,
    _tree_pair, _welcome_rope,
)


def _parallel_lift(book: Book, lever: float, span: float, ink: str) -> None:
    """Mount the upper block on the second pin, keeping its bind-pose matrix unchanged."""
    hinge = next(p for p in book.parts if p.name == "Reveal")
    carrier = next(p for p in book.parts if p.name == "TurningLeaf")
    pivot = hinge.matrix.translation
    hinge_on_leaf = pivot-Z*lever
    pin = book.part("UpperFold", -Z*lever, parent=hinge)
    book.parts.remove(pin)
    book.parts.insert(book.parts.index(carrier), pin)
    carrier.parent = pin
    carrier.matrix = Matrix.Translation(-hinge_on_leaf)
    links = book.part("FoldArms", -pivot, parent=hinge)
    seats = book.part("PivotSeats")
    tangs = book.part("LiftGussets", parent=carrier)
    for sign in (-1, 1):
        x = sign*(span+.104)
        for i, q in enumerate((pivot+X*x, hinge_on_leaf+X*x)):
            mount = seats if not i else tangs
            mount.slab(q+Vector((-.118*sign, -.156 if not i else .154, 0)),
                       (.239, .29, .336), ink, "Card", WARM)
            mount.rod(q-X*.188, q+X*.188, .087, CREAM, n=10)
            links.rod(q-X*.211, q+X*.211, .055, GOLD, "Gold", n=9)
        z = pivot.z-lever*.5
        links.slab((x, pivot.y, z), (.125, .189, lever), ink, "Card", WARM)
        links.slab((x+sign*.071, pivot.y, z), (.026, .043, lever-.191), GOLD, "Gold")
        for i in range(5):
            links.slab((x, pivot.y+.098, pivot.z-.36-i*(lever-.72)/4),
                       (.114, .014, .061), PALE)


def _court(book: Book, half: float, dye: str) -> None:
    p = book.part("PressedCourtyard")
    v = _LAWN
    outline = [(-half, -9.73), (-half+.24, -9.94), (half-.24, -9.94), (half, -9.73),
               (half, 9.72), (half-.24, 9.93), (-half+.24, 9.93), (-half, 9.72)]
    deck(book, p, outline, v, "e7d6b0", [(-half+.018, -9.922, half-.018, 9.91)])
    for i in range(9):
        p.slab((0, v+.003, -8.768+2.064*i), (2*half-.236, .007, .017), "cfb389")
    for i in range(-3, 4):
        p.slab((i*(half-.74)/3, v+.006, .15), (.015, .007, 19.36), WARM)
    p.slab((0, v+.009, .016), (2*half-.046, .009, 2.655), PALE)
    p.slab((0, v+.016, -3.519), (2.591, .009, 12.782), CUT)
    for sign in (-1, 1):
        p.slab((0, v+.017, sign*1.286), (2*half-.038, .009, .062), dye)
        p.slab((sign*1.263, v+.027, -3.52), (.059, .009, 12.72), dye)
        n = round((half-1.72)/.8)
        for i in range(n):
            x = sign*(1.69+i*(half-1.78)/n)
            p.slab((x, v+.023, .016), (.018, .007, 2.496), CORE)
            p.slab((x+.182*sign, v+.027, .023), (.201, .007, .041), WARM)
    for i in range(15):
        p.slab((0, v+.023, -9.566+i*.797), (2.436, .006, .026), WARM)
    p.disc((0, v+.032, 0), 1.452, .012, WARM, n=28)
    p.ring((0, v+.041, 0), 1.433, .036, .014, dye, n=28)
    p.ring((0, v+.042, 0), 1.249, .061, .014, PALE, n=28)
    for i in range(8):
        a = i*tau/8
        p.flat([(0, 0), (.436*cos(a+.34), .436*sin(a+.34)), (1.07*cos(a), 1.07*sin(a)),
                (.436*cos(a-.34), .436*sin(a-.34))], v+.044, .009, dye if i%2 else OAK)
    p.disc((0, v+.051, 0), .181, .012, GOLD, "Gold", n=9)
    p.local((0, v+.035, 1.864), (90, 0, 0))
    mail_plane(p, (0, 0, -.019), .4, dye)


def _nine(site: Site) -> Book:
    book = Book("JinshaNine")
    _court(book, 7.88, _CLOVE)
    _name_wall(book, site, WINE, _SUN)
    _porter(book, (4.228, _LAWN, -8.747), _CLOVE)
    _tree_pair(book, [(-6.523, -3.036), (6.523, -3.036)], LEMON, 35)
    _welcome_rope(book)
    _rest(book, "West", (-3.882, -2.509), 0, BRICK)
    _rest(book, "East", (3.856, -2.537), 0, OAK)
    _cycle_stand(book, "Shore", (-6.714, site.floor, 4.75), 90, TEAL)
    _cycle_stand(book, "Tide", (6.762, site.floor, 6.015), 90, RED)
    top = site.floor+_FLOOR
    pivot = (0, top, _BACK+.087)
    carrier = cover(book, pivot)
    spine(book, pivot, 11.202, WINE)
    _hall(book, site, carrier, WINE, 9)
    main = book.part("ResidenceNine", (0, top, _MIDDLE), parent=carrier)
    _jinsha_upper(main, 11.846, _DEPTH, 5)
    main.local()
    main.slab((-5.196, 3.255, -_DEPTH*.5-.681), (1.266, .864, .151), CORE, "Card", WINE)
    capitals(main, "9", (-5.196, 3.25, -_DEPTH*.5-.792), .563, CUT)
    welcome_room(book, site)
    _parallel_lift(book, 4.017, 5.946, WINE)
    return book


def _spandrel(p: Part) -> None:
    height = 6*STOREY
    p.slab((0, height*.5+.243, 0), (2.368, height+.486, _DEPTH+.442), PALE, "Card", _STONE)
    for i in range(6):
        for sign in (-1, 1):
            p.local((0, i*STOREY, sign*(_DEPTH*.5+.223)), (0, 180 if sign > 0 else 0, 0))
            _casement(p, 0, .227, 1.828, 2.136, i+1, _DENIM, .163)
            p.slab((0, .157, -.116), (2.137, .154, .236), WARM, "Card", CORE)
            for side in (-1, 1):
                p.slab((side*1.056, 1.314, -.093), (.117, 2.583, .161), CUT, "Card", _FROST)
    p.local()
    p.slab((0, height+.523, 0), (2.607, .223, _DEPTH+.676), _FROST, "Card", WARM)
    for z in (-1.88, 1.88):
        roof_vent(p, (0, height+.635, z), 1.318, .729)


def _pair(site: Site) -> Book:
    book = Book("QianjiangPair")
    _court(book, 11.05, _POST)
    _name_wall(book, site, _MULBERRY, _CLOVE)
    _porter(book, (-3.142, _LAWN, -8.803), _POST)
    _tree_pair(book, [(-3.237, -4.764), (3.253, -6.19), (-8.97, -4.03),
                      (8.917, -3.762)], CANOPY, 67)
    _dryer(book, 3.19, -3.104)
    _rest(book, "TerraceWest", (-6.446, -3.074), 0, OAK)
    _rest(book, "TerraceEast", (6.52, -3.117), 0, BRICK)
    _cycle_stand(book, "Post", (-7.351, site.floor, 5.143), 90, RED)
    _cycle_stand(book, "River", (7.296, site.floor, 5.36), 90, TEAL)
    _cycle_stand(book, "Commuter", (8.238, site.floor, 5.517), 90, BRICK)
    top = site.floor+_FLOOR
    pivot = (0, top, _BACK+.091)
    carrier = cover(book, pivot)
    spine(book, pivot, 19.958, _DENIM)
    _hall(book, site, carrier, _DENIM, 29)
    for s, number in ((-1, 29), (1, 30)):
        wing = book.part(f"Wing{number}", (s*5.539, top, _MIDDLE), parent=carrier)
        _paired_half(wing, 8.825, _DEPTH, 4, 5+s)
        _rear_portico(book, s*7.812, site.floor, 4.383)
        wing.slab((0, 1.516, -_DEPTH*.5-.706), (1.154, .767, .093), WINE)
        capitals(wing, str(number), (0, 1.508, -_DEPTH*.5-.789), .448, CUT)
    stair = book.part("StairBetween29And30", (0, top, _MIDDLE), parent=carrier)
    _spandrel(stair)
    common_room(book, site)
    _parallel_lift(book, 4.017, 10.046, _DENIM)
    return book


def make() -> None:
    sites = {item.id: item for item in SITES}
    _press(_nine(sites["Jinsha"]))
    _press(_pair(sites["Qianjiang"]))
    hospital = clinic(replace(sites["Clinic"], id="ClinicLift"))
    _parallel_lift(hospital, 3.827, 6.36, "397b73")
    _press(hospital)
