"""Four independent, reversible mechanisms for the margin letters."""
from __future__ import annotations

from collections import defaultdict

from craft import Book, Part
from north_margin_lake import make_lake
from north_margin_seat import make_seat
from north_margin_vein import make_vein
from north_margin_light import make_light


def weld_stock(p: Part) -> None:
    """Erase shared interior thickness walls where adjacent paper facets meet."""
    groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for i, corners in enumerate(p.faces):
        groups[tuple(sorted(corners))].append(i)
    discard: set[int] = set()
    for indices in groups.values():
        if len(indices) == 1:
            continue
        left, right = p.faces[indices[0]], p.faces[indices[-1]]
        k = right.index(left[0])
        along = right[(k+1)%len(right)] == left[1]
        discard.update(indices[:-1] if along else indices)
    keep = [i for i in range(len(p.faces)) if i not in discard]
    p.faces = [p.faces[i] for i in keep]
    p.shades = [p.shades[i] for i in keep]
    p.grades = [p.grades[i] for i in keep]


def make() -> None:
    book = Book("Marginalia")
    make_lake(book)
    make_seat(book)
    make_vein(book)
    make_light(book)
    for part in book.parts:
        weld_stock(part)
    book.save()
