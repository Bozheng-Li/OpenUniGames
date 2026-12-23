"""Build both player characters as one resource with two independent roots."""
from __future__ import annotations

from craft import Book, Part, Vector, X, turn
from north_life import _press
from north_yeye_body import suit
from north_yeye_face import portrait
from north_yeye_stock import (
    BLUE, CREAM, GOLD, LAKE, LAPIS, MILK, MINT, NAVY, PLEAT, SUN,
    Cat, corner, cut, line, mark, pin, score,
)


def _collar(p: Part, cat: Cat) -> None:
    # Both faces have their own painted edge. The knot sits on the front only.
    for side in (1, -1):
        z = -.0554 if side < 0 else .049
        cut(p, [(-.37, .612), (-.366, .732), (-.114, .744), (.369, .742),
                (.373, .611), (.152, .605), (-.157, .609)],
            z, .0063, BLUE, edge=NAVY)
        line(p, [(-.349, .717), (-.096, .724), (.269, .725)],
             z+(.0076 if side > 0 else -.0011), .009, LAPIS)
        line(p, [(-.357, .622), (-.091, .617), (.281, .623)],
             z+(.0076 if side > 0 else -.0011), .007, "548099")
        cut(p, [(-.369, .723), (-.216, .723), (-.313, .695)],
            z+(.0056 if side > 0 else -.0011), .002, LAPIS, edge=LAPIS)
    for s in (-1, 1):
        # Wrap the folded collar around both sides of the core.
        p.slab((.351*s, .672, 0), (.029, .114, .1003), BLUE, "Card", LAPIS)
    knot = cat.part("Knot", (.308, .679, -.045))
    cut(knot, [(-.094, .063), (.061, .083), (.103, -.02), (.028, -.109), (-.077, -.067)],
        -.0134, .0146, LAPIS, edge=NAVY)
    cut(knot, [(-.08, .059), (.082, -.027), (.027, -.104), (-.069, -.062)],
        -.015, .0027, BLUE, edge=NAVY)
    cut(knot, [(-.079, .055), (-.044, .061), (.085, -.026)],
        -.0163, .0021, "6593b2", edge=LAPIS)
    if cat.ink.green:
        corner(knot, -.026, -.01, -.0175, .025, MINT)
    else:
        pin(knot, -.026, -.01, -.016, .017)


def _streamer(cat: Cat) -> None:
    q = Vector((.308, .679, .011))
    for j in range(4):
        rot = (0, 0, -22-j*7)
        p = cat.part(f"Scarf{j}", q, rot=rot)
        shape = [(0, .079), (PLEAT, .079)]
        if j == 3:
            shape.append((.085, 0))
        shape.extend([(PLEAT, -.079), (0, -.079)])
        if j:
            # An overlap behind the crease closes the wedge when the wind rises.
            mark(p, 0, 0, -.0041, .0774, .0792, NAVY, depth=.0082, n=16)
        edge = .0056 if j%2 == 0 else .0063
        cut(p, shape, -edge, 2*edge, BLUE if j != 1 else "254b72", edge=NAVY)
        for sign in (-1, 1):
            line(p, [(.011, -.056), (.113 if j == 3 else PLEAT-.006, -.056)],
                 sign*.007, .009, "6796a9")
            line(p, [(.004, .069), (.004, -.068)], sign*.007, .007, LAPIS)
            if j == 2:
                for k in range(2):
                    line(p, [(.083+k*.033, -.077), (.083+k*.033, .077)],
                         sign*.0084, .011, CREAM if k == 0 else MILK)
            if j == 3:
                line(p, [(.127, .062), (.078, 0), (.124, -.061)], sign*.008,
                     .008, MINT if cat.ink.green else GOLD)
        q += turn(*rot).to_3x3() @ (X*PLEAT)


def make() -> None:
    book = Book("PaperCats")
    for edition, position in ((SUN, -1.), (LAKE, 1.)):
        cat = Cat(book, edition, position)
        body = suit(cat)
        portrait(cat)
        _collar(body, cat)
        _streamer(cat)
    for p in book.parts:
        if p.parent and p.name.split("_")[1].startswith(("Body", "Head", "Ear", "Arm", "Tail", "Leg", "Stamp")):
            score(p)
    _press(book)
