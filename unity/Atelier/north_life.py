"""Produce the northern campus books from the Blender command line."""
from __future__ import annotations

from craft import Book
from north_activities import activities
from north_canteens import qingfeng, xingyun
from north_clinic import clinic
from north_gate import north_gate
from north_residence import jinsha_rows, qianjiang_rows
from north_rooms import common_room, welcome_room
from north_stock import SITES
from north_yards import jinsha_court, qianjiang_court


def _press(book: Book) -> None:
    # Abutting paper solids may share an entire cap. Cancel interior pairs and keep
    # a single layer for co-oriented seams, without touching UVs on exposed faces.
    for part in book.parts:
        unique: dict[tuple[int, ...], int] = {}
        for i, face in enumerate(part.faces):
            key = tuple(sorted(face))
            if key in unique:
                other = part.faces[unique[key]]
                if other[(other.index(face[0])+1) % len(other)] != face[1]:
                    del unique[key]
            else:
                unique[key] = i
        if len(unique) != len(part.faces):
            part.faces = [part.faces[i] for i in unique.values()]
            part.shades = [part.shades[i] for i in unique.values()]
            part.grades = [part.grades[i] for i in unique.values()]
    book.save()


def make() -> None:
    gate, breeze, cloud, health, theatre, west, east = SITES
    _press(north_gate(gate))
    _press(qingfeng(breeze))
    _press(xingyun(cloud))
    _press(clinic(health))
    _press(activities(theatre))

    jinsha = Book(west.id)
    jinsha_court(jinsha, west)
    jinsha_rows(jinsha, west)
    welcome_room(jinsha, west)
    _press(jinsha)

    qianjiang = Book(east.id)
    qianjiang_court(qianjiang, east)
    qianjiang_rows(qianjiang, east)
    common_room(qianjiang, east)
    _press(qianjiang)
