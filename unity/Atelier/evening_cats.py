"""Two editable coats with the original paper hinges. Run Atelier/make.py -- evening_cats."""
from __future__ import annotations

from math import cos, sin, tau

from craft import Book, Part
from north_life import _press
from north_yeye import _collar, _streamer
from north_yeye_body import suit
from north_yeye_face import portrait
from north_yeye_stock import CREAM, GOLD, INK, Cat, Edition, cut, line, mark, score

SNOW = Edition("Snow", "fff2d5", "dabba4", "ad7172", "fffbea", "f79486", "fffcdf", "ec9297")
INKWELL = Edition("Inkwell", "43506a", "273654", "192741", "738caa", "f9927d", "fff2da", "e9918d")


def _camellia(head: Part) -> None:
    for sign in (-1, 1):
        cut(head, [(-.38, 1.26), (-.32, 1.44), (-.19, 1.47), (-.23, 1.32)],
            -.058, .006, "54907b", side=sign, edge="215d62")
    for i in range(5):
        angle = tau * i / 5
        mark(head, -.339 + .073 * sin(angle), 1.336 + .077 * cos(angle), -.061 - .001 * i,
             .061, .063, "d94953" if i % 2 else "ef626a", depth=.007, edge="933d42")
    mark(head, -.339, 1.336, -.069, .044, .044, GOLD, depth=.006)
    for sign in (-1, 1):
        line(head, [(.34, .98), (.359, 1.029), (.422, 1.051)], -.059, .016, "c07363", side=sign)


def _night(head: Part) -> None:
    cut(head, [(-.18, .956), (0, 1.264), (.18, .956)], -.051, .004, CREAM, edge="f4c28a")
    for sign in (-1, 1):
        mark(head, sign * .23, 1.05, -.049, .092, .102, "fde7ad", depth=.003, n=20)
    mark(head, .35, 1.301, -.059, .115, .114, GOLD, depth=.008, n=24, edge="dc9147")
    mark(head, .312, 1.343, -.062, .094, .096, INKWELL.fur, depth=.005, n=24)
    for x, y, r in ((-.38, 1.24, .05), (-.28, 1.32, .032), (.197, 1.261, .025)):
        cut(head, [(x, y+r), (x+r*.52, y), (x, y-r), (x-r*.52, y)], -.062, .007, CREAM, edge=GOLD)
    line(head, [(-.486, 1.063), (-.409, 1.074)], -.057, .012, INK)


def make() -> None:
    book = Book("EveningCats")
    for edition, x in ((SNOW, -1.), (INKWELL, 1.)):
        cat = Cat(book, edition, x)
        body = suit(cat)
        portrait(cat)
        _collar(body, cat)
        _streamer(cat)
        head = next(part for part in book.parts if part.name == edition.name + "_Head")
        if edition == SNOW:
            _camellia(head)
        else:
            _night(head)
    for part in book.parts:
        if part.parent and part.name.split("_")[1].startswith(("Body", "Head", "Ear", "Arm", "Tail", "Leg", "Stamp")):
            score(part)
    _press(book)
