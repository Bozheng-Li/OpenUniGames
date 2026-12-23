"""TwinHalls keeps the original race and replaces only the two folding sunflower pavilions."""

from __future__ import annotations

from craft import Book
from east_arena_court import games
from east_arena_frame import ARENA, PRACTICE
from east_arena_petal import sunflower
from east_arena_pleats import concertina
from east_arena_podium import box_office, parvis
from stadium import court_walk, pitch, ticket, tribune


def make() -> None:
    book = Book("TwinHalls")
    pitch(book)
    tribune(book)
    court_walk(book)
    parvis(book)
    for hall in (ARENA, PRACTICE):
        pivot, shell = sunflower(book, hall)
        box_office(book, hall, shell)
        games(book, hall, shell)
        if hall.main:
            concertina(book, pivot, hall)
    ticket(book)
    book.save()
