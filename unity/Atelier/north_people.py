"""Postmates, a small cast of cut-paper neighbours for the Xiasha map."""
from __future__ import annotations

from craft import Book, Vector
from north_life import _press
from north_people_cat import calico
from north_people_clothes import arms, legs, tailor
from north_people_faces import portrait
from north_people_items import props
from north_people_stock import BASE, PEOPLE, STEPS, Person, child


def _actor(book: Book, who: Person, at: Vector) -> None:
    root = book.part(who.id, at)
    body = child(book, who, root, "Body", (0, BASE, 0))
    tailor(body, who)
    legs(book, who, root)
    hands = arms(book, who, body)
    props(book, who, body, hands)
    portrait(book, who, body)


def make() -> None:
    book = Book("Postmates")
    for i, person in enumerate(PEOPLE):
        _actor(book, person, Vector(((i-3.5)*STEPS, 0, 0)))
    calico(book, Vector((3.5*STEPS, 0, 0)))
    # Uniform stock keeps attached folds together in one batch per moving piece.
    for part in book.parts:
        if len(set(part.grades)) > 1:
            raise ValueError(f"Too many paper rolls on {part.name}")
    _press(book)
