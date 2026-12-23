"""Build the four outer residential plates without overwriting the three door masters."""
from __future__ import annotations

from craft import Book
from north_life import _press
from quartier_stock import STAMPS
from quartier_houses import houses
from quartier_landmarks import facilities
from quartier_links import galleries
from quartier_gardens import gardens


def build(page: str) -> None:
    book = Book(page)
    lots = [item for item in STAMPS.values() if item.page == page]
    houses(book, [item for item in lots if item.kind == "dorm"])
    galleries(book)
    facilities(book, [item for item in lots if item.kind != "dorm"])
    gardens(book)
    _press(book)


def make() -> None:
    for page in ("YupingCourt", "JinshaCourt", "QiantangWest", "QiantangEast"):
        build(page)
