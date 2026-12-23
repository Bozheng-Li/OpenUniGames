"""Folded trees and circular mail-plane rosettes on the two gate axes."""
from __future__ import annotations

from math import cos, sin, tau

from craft import Book, Part, CORE, CUT, Vector, X, Y, Z, tint
from garden import CANOPY, CYPRESS, LEMON
from lettering import mail_plane
from north_stock import BRICK, OAK, WARM
from quartier_stock import INK, PINE, local

_GROVES = {'YupingCourt': [(-223.5, 133.4), (-211.85, 144.56), (-224, 145.8), (-210.63, 154.96),
                 (-209.3, 163.8), (-201.12, 171.92)],
 'JinshaCourt': [(-158.36, 130.6), (-157.98, 136.01), (-166.32, 136.08), (-173.56, 150.62),
                 (-189.34, 163.98), (-189.5, 174.85), (-182.32, 179.92), (-175.85, 179.78),
                 (-148.26, 176.76)],
 'QiantangWest': [(-23.2, 120.87), (-16.89, 120.87), (-10.28, 120.87), (-22.9, 131.91),
                  (-16.43, 131.91), (-10.07, 131.91), (-12.9, 153.4), (-2.82, 121.1),
                  (3.53, 121.1), (10.42, 121.1), (17.19, 121.1), (37.91, 142.72),
                  (44.63, 141.66), (39.64, 146.01), (51.93, 120.52), (57.77, 120.52),
                  (63.49, 120.52), (65.56, 141.45), (65.56, 152.67), (64.79, 162.6)],
 'QiantangEast': [(72.32, 121.28), (79.49, 121.28), (86.39, 121.28), (93.01, 121.28),
                  (99.21, 121.28), (105.96, 121.28), (113.49, 121.28), (120.07, 121.28),
                  (127.01, 121.28), (133.62, 121.28), (142.4, 121.28), (71.81, 142.33),
                  (75.36, 141.51), (82.43, 141.54), (75.6, 161.31), (81.73, 161.18),
                  (90.81, 150.12), (96.08, 150.03), (101.59, 149.87), (106.39, 151.39),
                  (106.52, 145.22), (118.74, 149.87)]}

_ROSETTES = {
    "YupingCourt": [(-214.04, 148.39, 1.1), (-211.33, 161.43, 1.07)],
    "JinshaCourt": [(-177.38, 149.33, 1.15), (-162.6, 139.62, 1.47)],
    "QiantangWest": [(22, 137.87, 1.846), (68, 137.87, 2.067)],
    "QiantangEast": [(109.5, 137.87, 1.46)],
}


def _fold(p: Part, tip: Vector, radius: float, ink: tuple[str, ...], index: int) -> None:
    count = 7
    high = tip+Y*(radius*1.07)
    low = tip-Y*(radius*.753)
    def corner(j: int) -> Vector:
        a = tau*j/count+.4*index
        return tip+(X*cos(a)+Z*sin(a))*(radius*(.88+.16*sin(j*3.86)))+Y*(.19*cos(j*2.05))
    for j in range(count):
        a, b = corner(j), corner(j+1 if j < count-1 else 0)
        crease = (a+b)*.46+high*.08
        crease += (crease-tip)*.174
        base = ink[(index+j)%3+1]
        p.face([b, low, a], ink[(index+j)%3], "Leaf")
        p.face([crease, b, a], base, "Leaf")
        p.face([high, crease, a], tint(base, .061), "Leaf")
        p.face([high, b, crease], ink[2+(index+j+1)%3], "Leaf")


def _shade(p: Part, variant: int) -> None:
    palette = (CANOPY, LEMON, CYPRESS)[variant]
    p.rod((0, .017, 0), (.059, 3.044, -.023), .15, OAK, n=6, top=.089)
    for i in range(5):
        a = i*2.39
        tip = Vector((cos(a)*.967, 2.42+i*.241, sin(a)*.967))
        p.beam((0, 1.228+i*.293, 0), tip, .093, OAK)
        _fold(p, tip, .989-.067*(i%2), palette, i)
    _fold(p, Y*3.694, 1.081, palette, 5)
    p.disc((0, .051, 0), .747, .063, "7fa75f", n=12, edge="b6c688")
    p.ring((0, .083, 0), .774, .083, .067, WARM, n=12, edge=CORE)


def _roundel(p: Part, page: str, x: float, z: float, radius: float, index: int) -> None:
    at = local(page, x, z)
    p.local(at)
    for y, fraction, colour in ((.055, 1, CUT), (.063, .917, PINE), (.07, .871, WARM)):
        p.disc((0, y, 0), radius*fraction, .012, colour, n=24)
    for i in range(12):
        a = i*tau/12
        s = .786 if i%3 else .658
        p.flat([(radius*f*cos(t), radius*f*sin(t)) for t, f in
                ((a-.058, .813), (a, s), (a+.058, .813))], .086, .014, PINE)
    p.local(at+Y*.083, (90, 0, 0))
    mail_plane(p, (0, 0, -.016), radius*.536, BRICK if index%2 else PINE)


def gardens(book: Book) -> None:
    p = book.part("PaperGreen")
    for i, (x, z, radius) in enumerate(_ROSETTES[book.name]):
        _roundel(p, book.name, x, z, radius, i)
    for i, (x, z) in enumerate(_GROVES[book.name]):
        at = local(book.name, x, z)
        size = .746+.047*(i%5)
        p.local(at, (0, 37*i, 0), (size, size+.101, size))
        _shade(p, i%3)
        book.block(at, .294, .294, 2.862, role="Trunk")
        if i%3 == 1 and z < 125:
            p.local(at-Z*1.491)
            for side in (-1, 1):
                p.slab((side*.79, .28, 0), (.129, .529, .49), INK)
                p.slab((side*.79, .72, .247), (.088, .89, .098), INK)
            for j in range(3):
                p.slab((0, .499, (j-1)*.167), (1.981, .084, .148), OAK, "Card", BRICK)
                p.slab((0, .793+j*.158, .173), (1.976, .137, .086), BRICK, "Card", OAK)
            book.block(at-Z*1.491, 1.991, .569, 1.185, role="Bench")
